# AmaLS367/Qwen4-35B-A3B-AmaFloat

## Resumen

Qwen4-35B-A3B-AmaFloat es una distribucion del checkpoint Qwen/Qwen4-35B-A3B (modelo MoE de 35 mil millones de parametros totales con 3 mil millones activos) reempaquetada en el formato propietario `.amaf` del runtime AmaFloat, desarrollado por el usuario AmaLS367. No es un finetune ni una cuantizacion: los pesos son bit a bit identicos al BF16 original (mismos logits, misma perplejidad), pero se almacenan con codificacion Huffman del byte alto de cada valor BF16 y el byte bajo en crudo, logrando una compresion sin perdidas del 67,1 % (76,309 GB frente a 113,647 GB).

El objetivo del proyecto es permitir ejecutar un MoE de este tamano en GPUs de consumo manteniendo los expertos enrutados que no caben en VRAM en RAM del host, leyendolos por PCIe solo para los 8 expertos seleccionados por capa y token. Segun la model card, esto reduce la RAM necesaria en 17 GB y acelera la decodificacion un 45 % frente a BF16 en el mismo presupuesto de VRAM, porque circulan menos bytes por el bus.

Es relevante ahora porque demuestra una via alternativa a la cuantizacion (que introduce error) para servir modelos MoE grandes en hardware modesto: el modelo completo cabe en una GPU con tan solo 4.129 MiB de VRAM si todos los expertos residen en RAM, a costa de throughput. La contrapartida es que el formato solo lo lee el runtime AmaFloat en Rust, no `transformers` ni `vLLM`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag `qwen4_moe`); detalles de capas y atencion no disponibles |
| Parametros totales | 35B (denominacion del modelo base) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 32.768 tokens en el ejemplo de servidor de la model card; maximo nativo no disponible |
| Tipos de cuantizacion | Ninguna: compresion sin perdidas BF16 bit-exacta (formato `.amaf`); no admite GGUF ni cuantizaciones estandar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.amaf` (33 shards, 76,309 GB); convertible byte a byte a safetensors BF16 (113,647 GB) |
| Tamano del repo | 76,3 GB |
| Precision | BF16 sin perdidas (100 % bit-exacto) |
| Requisito de GPU | NVIDIA `sm_75+` (Turing o superior) |
| Runtime | AmaFloat (Rust, compilacion con cargo); servidor compatible con API OpenAI |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, con 8 expertos enrutados seleccionados por capa y token segun la model card. No se dispone de informacion sobre numero de capas, dimension oculta, numero total de expertos, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponderia a la model card del modelo base, no incluida aqui.

La innovacion tecnica de esta distribucion es el formato `.amaf`: cada valor BF16 se divide en byte alto (signo, exponente y bit superior de mantisa, con unos 2,6 bits de entropia) y byte bajo (casi uniforme). El byte alto se codifica con Huffman canonico con longitud limitada y el byte bajo se guarda en crudo. La decodificacion ocurre en registros dentro del GEMV, con el mismo orden de evaluacion FMA que el kernel BF16 plano, lo que garantiza resultados identicos. El megakernel mantiene en VRAM todo excepto los expertos enrutados, que coloca capa por capa: en VRAM mientras dura el presupuesto (`--expert-vram`) y el resto en RAM del host con paginas bloqueadas. Las tablas de embeddings n-gram (~40 GB) no se cargan: se decodifican bajo demanda solo los bloques que contienen las 16 filas de cada token. La herramienta `amafloat verify` decodifica los 33 shards al original (113,6 GB en 20,8 s).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, modo `--chat`).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B; capacidades especificas del base no detalladas en la informacion disponible.
- Salida bit-exacta respecto al BF16 original: cualquier capacidad del modelo base se preserva sin degradacion por cuantizacion.
- Servidor compatible con API OpenAI (`amafloat-serve`), lo que habilita clientes como Open WebUI, SillyTavern o Unsloth Studio.
- Contexto configurable hasta 32.768 tokens en el ejemplo de despliegue.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local de un MoE de 35B en GPU de consumo: con `--expert-vram` ajustado a la VRAM libre, el modelo arranca en tarjetas de 24 o 32 GB manteniendo los expertos excedentes en RAM, algo inviable con el checkpoint BF16 completo.
- Despliegue en estaciones con mucha RAM y GPU modesta: con todos los expertos en RAM del host, el modelo corre con 4.129 MiB de VRAM a 12,6 tok/s, adecuado para prototipos, evaluacion de calidad o generacion por lotes no interactiva.
- Servicio de chat autoalojado: `amafloat-serve` expone una API compatible con OpenAI con contexto de 32.768 tokens, integrable en Open WebUI o SillyTavern para asistentes internos sin depender de la nube.
- Sustitucion de un despliegue BF16 con menos RAM: en un presupuesto de 32 GB, la variante `.amaf` usa 21.337 MiB de RAM del host frente a 38.400 MiB de BF16 y decodifica a 22,3 tok/s frente a 15,3, con identica perplejidad (4,3787 en WikiText-2).
- Reproduccion exacta de resultados: al ser bit-exacto, sirve para validar pipelines de evaluacion o comparar implementaciones sin el ruido que introduce la cuantizacion.
- Recuperacion del checkpoint original: `amafloat decompress` regenera los safetensors BF16 byte a byte para usarlos en `transformers`, `vLLM` o cualquier otro runtime cuando se necesite compatibilidad total.
- Pruebas de concepto sobre compresion sin perdidas de pesos: el codigo y el formato sirven como referencia para investigar codificacion de exponentes y mantisas en modelos MoE.

## Benchmarks y rendimiento

Medidos en NVIDIA L40S 48 GB (sm_89, PCIe 4.0 x16, 16 vCPU, CUDA 12.8), decodificacion batch 1, greedy, 400 tokens, 3 rondas. Perplejidad sobre WikiText-2 test, 1023 tokens.

| Pesos y kernel | Expertos VRAM + RAM host | VRAM | RAM host | Decodificacion (tok/s) | PPL |
|---|---|---|---|---|---|
| safetensors BF16, presupuesto 32 GB | 23040 + 38400 MiB | 28583 MiB | 38400 MiB | 15,3 (14,3-15,9) | 4,3787 |
| `.amaf` con `--hz`, presupuesto 32 GB | 23583 + 21337 MiB | 27712 MiB | 21337 MiB | 22,3 (22,27-22,29) | 4,3787 |
| `.amaf` con `--hz`, toda la VRAM libre (85 % de expertos) | 38179 + 6741 MiB | 42308 MiB | 6741 MiB | 42,6 (42,52-42,62) | no disponible |
| `.amaf` con `--hz`, todos los expertos en RAM | 0 + 44920 MiB | 4129 MiB | 44920 MiB | 12,6 (12,57-12,59) | no disponible |

Todas las variantes producen los logits BF16 bit a bit. El cuello de botella es la lectura por PCIe de los expertos en RAM, por lo que GPUs con mas VRAM o bus mas rapido decodificaran mas rapido. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM minima: 4.129 MiB con todos los expertos en RAM del host (mas el contexto CUDA, no contabilizado en la cifra).
- VRAM recomendada: 24 GB para un presupuesto de expertos de 24.000 MiB (~28 GB efectivos con cache y contexto en una tarjeta de 32 GB); 48 GB permite mantener el 85 % de los expertos en VRAM y alcanzar 42,6 tok/s.
- RAM del host: hasta 44.920 MiB para los expertos que no caben en VRAM, mas la cache de paginas del sistema operativo para los shards mapeados.
- GPU: cualquier NVIDIA `sm_75+` (Turing, Ampere, Ada, Hopper). Los benchmarks solo se midieron en L40S; no hay datos para RTX 4090, A100 o H100.
- Despliegue: exclusivamente mediante el runtime AmaFloat (`amafloat-run` para CLI y `amafloat-serve` para servidor OpenAI-compatible). No funciona con vLLM, llama.cpp, Ollama ni TGI sin descomprimir antes a safetensors.
- Throughput medido: 12,6 tok/s (todo en RAM), 22,3 tok/s (presupuesto 32 GB), 42,6 tok/s (85 % de expertos en VRAM). Latencia por token no desglosada; el limite es el ancho de banda PCIe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 original) | 35B totales / 3B activos | no disponible | safetensors, transformers/vLLM | Apache 2.0 | 113,647 GB en disco; 15,3 tok/s en el mismo presupuesto de 32 GB |
| Qwen4-35B-A3B-AmaFloat | 35B totales / 3B activos | 32.768 en ejemplo | `.amaf`, runtime AmaFloat | Apache 2.0 | 76,309 GB; bit-exacto; 22,3 tok/s con 32 GB; 4.129 MiB de VRAM minima |
| Cuantizaciones GGUF/AWQ del modelo base | 35B totales / 3B activos | segun runtime | GGUF, llama.cpp / vLLM | Apache 2.0 | No disponibles en la informacion proporcionada; a diferencia de AmaFloat, introducen error de cuantizacion |

## Limitaciones y advertencias

- `transformers` y `vLLM` no pueden leer `.amaf`; para usarlos hay que descomprimir previamente a safetensors (113,6 GB de disco).
- El megakernel requiere GPU NVIDIA `sm_75+` y decodifica solo con batch 1; no hay soporte de batching ni de paralelismo multi-GPU documentado.
- Los numeros de rendimiento se midieron unicamente en una L40S; el rendimiento en otras GPU, especialmente con PCIe 3.0 o menos lineas, puede degradarse notablemente.
- La RAM del host debe alojar hasta 44.920 MiB de expertos mas la cache de paginas; en equipos con menos RAM el modelo no arrancara.
- El proyecto tiene 0 descargas y 0 likes en el momento de la ficha, creado y actualizado el mismo dia (2026-12-09); madurez y soporte de la comunidad no verificables.
- No hay informacion sobre sesgos, riesgo de alucinacion ni calidad multilingue especifica de esta distribucion; hereda los del modelo base, no documentados aqui.
- Licencia Apache 2.0 permite uso comercial, pero la cadena de responsabilidad sobre el modelo base Qwen4-35B-A3B y sus terminos adicionales, si los hubiera, no se detalla en la informacion disponible.
- El aviso de la model card esta truncado ("The `.amaf` shards hold the co..."), por lo que podrian existir caveats adicionales no recogidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/Qwen4-35B-A3B-AmaFloat
- Repositorio del runtime AmaFloat: https://github.com/AmaLS367/AmaFloat
- Benchmarks comparativos de modelos: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
- Documentacion de servidor y clientes probados: https://github.com/AmaLS367/AmaFloat/blob/master/docs/serving.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

# AmaLS367/Qwen4-35B-A3B-AmaFloat

## Resumen

Qwen4-35B-A3B-AmaFloat es una redistribucion del modelo MoE Qwen/Qwen4-35B-A3B en el formato propietario `.amaf`, creada por el usuario AmaLS367. No se trata de un fine-tune ni de una cuantizacion: los pesos son bit a bit identicos a los del checkpoint BF16 original, pero almacenados con compresion sin perdida basada en codificacion Huffman del byte alto de cada valor BF16. El repositorio ocupa 76,309 GB en 33 shards, frente a los 113,647 GB del BF16 original (67,1 %).

La relevancia practica del proyecto es que permite ejecutar un MoE de 35B parametros totales con solo 3B activos en GPUs con poca VRAM: el megakernel del runtime mantiene en VRAM todo excepto los expertos enrutados, y los expertos que no caben se leen desde RAM del host por PCIe, solo los 8 seleccionados por capa y token. Segun los datos del autor, esto reduce el uso de RAM del host en unos 17 GB y acelera la decodificacion un 45 % respecto a BF16 en un presupuesto de 32 GB de VRAM.

El modelo base es un transformer MoE de Qwen con arquitectura `qwen4_moe`, licencia Apache 2.0, y este formato esta pensado exclusivamente para el runtime AmaFloat (Rust + CUDA), no para `transformers` ni `vLLM`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`) |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base) |
| Longitud de contexto | no disponible (el ejemplo de servidor usa `--ctx 32768`) |
| Tipos de cuantizacion | No es cuantizacion: compresion sin perdida de BF16 (bit-exact). Formato `.amaf` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.amaf` (33 shards, 76,309 GB); convertible a safetensors BF16 con `amafloat decompress` |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 35B parametros totales y 3B activos, con 8 expertos enrutados por capa y token. AmaFloat no modifica los pesos ni el entrenamiento: la model card indica explicitamente que no es un finetune ni una cuantizacion, y que los logits y la perplejidad son identicos a los del BF16 original (PPL 3,9453 en WikiText-2 test, 1023 tokens).

La innovacion tecnica esta en el formato y el kernel. Cada valor BF16 se parte en dos bytes: el byte alto (signo, exponente y bit superior de mantisa) tiene una entropia de aproximadamente 2,6 bits en redes entrenadas y se codifica con un codigo canonico de Huffman con longitud limitada; el byte bajo se almacena en bruto. La decodificacion se hace en registros dentro del GEMV, con el mismo orden de evaluacion FMA que el kernel BF16 estandar, lo que garantiza resultados bit a bit identicos. Ademas, las tablas de embeddings n-grama (~40 GB) no se cargan completas: para cada token solo se decodifican los bloques codificados que contienen sus 16 filas. El comando `amafloat verify` decodifica los 33 shards a los bytes originales (113,6 GB) en 20,8 s.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B.
- Ejecucion MoE con expertos repartidos entre VRAM y RAM del host, leyendo por PCIe solo los 8 expertos seleccionados por capa y token.
- Servidor compatible con API de OpenAI (`amafloat-serve`), con clientes probados como Unsloth Studio, Open WebUI y SillyTavern.
- Decodificacion bit-exacta respecto al BF16 original: mismos logits y misma perplejidad.
- Capacidades multilingues, tool calling o vision: no disponibles en la informacion proporcionada (dependen del modelo base, no documentadas aqui).

## Casos de uso

- Inferencia de un MoE de 35B en GPUs de 32 GB: con `--expert-vram 24000`, el modelo usa 27.712 MiB de VRAM y 21.337 MiB de RAM del host, decodificando a 22,3 tok/s. Adecuado para equipos con RTX 5090 o similar que no pueden cargar el BF16 completo.
- Despliegue en GPUs de gama media con todos los expertos en RAM: con 4.129 MiB de VRAM y 44.920 MiB de RAM del host se obtienen 12,6 tok/s, lo que permite servir el modelo en una GPU de 8 GB con suficiente RAM del sistema.
- Servidor local compatible con OpenAI: `amafloat-serve --ctx 32768` expone el modelo a clientes como Open WebUI o SillyTavern sin adaptar el codigo de la aplicacion.
- Reduccion de huella en disco y en transferencia: 76,309 GB frente a 113,647 GB facilita distribuir el checkpoint en entornos con ancho de banda limitado.
- Recuperacion del checkpoint original: `amafloat decompress` restaura los safetensors BF16 byte a byte para usarlos en cualquier runtime (transformers, vLLM, llama.cpp) cuando se necesite.
- Evaluacion comparativa sin deriva numerica: al ser bit-exact, sirve para medir el impacto del runtime y del reparto VRAM/RAM sin que la precision introduzca diferencias en los resultados.
- Prototipado de serving MoE con offload de expertos: util para estudiar el equilibrio entre presupuesto de VRAM y throughput (15,3 tok/s en BF16 frente a 22,3 tok/s con `.amaf` en el mismo presupuesto de 32 GB).

## Benchmarks y rendimiento

Datos medidos por el autor en NVIDIA L40S 48 GB (sm_89, PCIe 4.0 x16, 16 vCPU, driver 620.70, CUDA 12.8), decodificacion batch 1, greedy, 400 tokens, 3 rondas:

| Pesos y kernel | Expertos: VRAM + RAM host | VRAM | RAM host | Decode (tok/s) | PPL |
|---|---|---|---|---|---|
| safetensors, BF16, presupuesto 32 GB | 23040 + 38400 MiB | 28583 MiB | 38400 MiB | 15,3 (14,3–15,9) | 3,9453 |
| `.amaf` con `--hz`, presupuesto 32 GB | 23583 + 21337 MiB | 27712 MiB | 21337 MiB | 22,3 (22,27–22,29) | 3,9453 |
| `.amaf` con `--hz`, toda la VRAM libre (85 % de expertos) | 38179 + 6741 MiB | 42308 MiB | 6741 MiB | 42,6 (42,52–42,62) | no disponible |
| `.amaf` con `--hz`, todos los expertos en RAM | 0 + 44920 MiB | 4129 MiB | 44920 MiB | 12,6 (12,57–12,59) | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La PPL de WikiText-2 test es identica en todas las variantes porque los logits son bit a bit los mismos que en BF16.

## Requisitos de hardware

- GPU NVIDIA obligatoria para el megakernel (`sm_75+`); no hay soporte documentado para CPU, AMD o Apple Silicon.
- VRAM minima: 4.129 MiB con todos los expertos en RAM del host (12,6 tok/s en L40S).
- Presupuesto recomendado de 32 GB: 27.712 MiB de VRAM y 21.337 MiB de RAM del host para 22,3 tok/s.
- Con toda la VRAM disponible (L40S 48 GB): 42.308 MiB de VRAM y 6.741 MiB de RAM, 42,6 tok/s.
- RAM del host: hasta 44.920 MiB para los expertos que no caben en VRAM, mas la cache de paginas del sistema para los shards mapeados.
- GPU recomendadas: L40S 48 GB (unica medida por el autor), RTX 5090 o GPUs de 32 GB para el perfil de 32 GB, GPUs de 8 GB o menos con 48 GB de RAM del sistema para el perfil de solo RAM.
- Despliegue: solo runtime AmaFloat (`amafloat-run` y `amafloat-serve`, compilado con `cargo build --release`). No compatible con vLLM, transformers, llama.cpp, Ollama ni TGI mientras los pesos esten en `.amaf`.
- Latencia y throughput: el cuello de botella son las lecturas PCIe de los expertos en RAM; GPUs con mas VRAM o bus mas rapido decodifican mas rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 original) | 35B totales / 3B activos | no disponible | 15,3 tok/s en L40S con presupuesto 32 GB | Apache 2.0 | safetensors, compatible con transformers y vLLM |
| Qwen4-35B-A3B-AmaFloat | 35B totales / 3B activos | no disponible | 22,3 tok/s en L40S con presupuesto 32 GB; 42,6 tok/s con toda la VRAM | Apache 2.0 | `.amaf`, solo runtime AmaFloat |
| Otros MoE de ~30B con 3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa es con el checkpoint original: misma precision bit a bit, 67,1 % del tamano en disco, 45 % mas de velocidad en el perfil de 32 GB y 17 GB menos de RAM del host, a cambio de perder compatibilidad con el ecosistema estandar.

## Limitaciones y advertencias

- `transformers` y `vLLM` no pueden leer `.amaf`; para usarlos hay que descomprimir a safetensors BF16, con lo que se pierde la ventaja de tamano y velocidad.
- El megakernel solo funciona en GPU NVIDIA `sm_75+` y decodifica con batch 1; no hay datos de throughput con batching.
- Los numeros publicados se midieron unicamente en una L40S 48 GB; el rendimiento en otras GPUs es una extrapolacion.
- Requiere RAM del host suficiente para los expertos que no caben en VRAM (hasta 44.920 MiB) mas la cache de paginas del sistema.
- El repositorio tiene 115 descargas y 0 likes, creado en diciembre de 2026, y el runtime es un proyecto personal de un solo autor: no hay garantias de mantenimiento ni auditoria independiente.
- El modelo base Qwen4-35B-A3B no tiene documentacion de idiomas, contexto ni benchmarks en la informacion disponible; los sesgos y el riesgo de alucinacion heredados no estan evaluados aqui.
- La licencia Apache 2.0 permite uso comercial, pero el formato `.amaf` y el runtime dependen del proyecto AmaFloat, cuya licencia de codigo no consta en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/Qwen4-35B-A3B-AmaFloat
- Repositorio GitHub del runtime: https://github.com/AmaLS367/AmaFloat
- Benchmarks de modelos: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
- Documentacion de serving: https://github.com/AmaLS367/AmaFloat/blob/master/docs/serving.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

# Essid/Qwen4-35B-A3B-RP-Uncensored-Basalt

## Resumen

Qwen4-35B-A3B-RP-Uncensored-Basalt es un paquete de cuantizacion en formato nativo Basalt (`.basalt`) del checkpoint de rol sin censura `master-is-six/Qwen4-35B-A3B-RP-Uncensored` (v2.4-Perfection, BF16), derivado a su vez del modelo base `Qwen/Qwen4-35B-A3B`. Lo publica el usuario Essid y su proposito principal es ofrecer una variante que quepa en tarjetas graficas de consumo con solo 8 GB de VRAM y 32 GB de RAM, manteniendo los expertos en memoria del sistema y transmitiendo desde SSD una tabla de n-gramas (PLE) de 10,7 GiB.

El modelo subyacente es un transformer de mezcla de expertos (MoE) de 35 000 millones de parametros totales con 3000 millones activos por token (denominacion 35B-A3B), con torre de vision, capa de borrador MTP y un drafter de bloques DFlash 2 de RadixArk. La ficha se centra en los tres packs de cuantizacion publicados: NVFP4-IQ4_NL (34,0 GiB), NVFP4-Q8 (45,7 GiB) y MXFP8-Q8 (57,6 GiB).

Es relevante ahora porque demuestra una ruta de despliegue de un MoE de 35B en hardware de gama media-baja mediante cuantizacion mixta (expertos en NVFP4/MXFP8, proyecciones densas en Q8_0, cabeza de salida en int8) y decodificacion especulativa, con tasas de decodificacion medidas de 159-234 tok/s en el pack de 8 GB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-MoE) con atencion GDN/QSA, shared expert, MTP y drafter DFlash 2; torre de vision |
| Parametros totales | 35B (denominacion 35B-A3B) |
| Parametros activos | 3B (aproximado por la denominacion A3B; no se detalla cifra exacta) |
| Longitud de contexto | 32 768 tokens en la configuracion de referencia; hasta 256K-1M con `--kv-ssd` (KV respaldada en NVMe) |
| Tipos de cuantizacion | Expertos NVFP4 (E2M1, escala UE4M3 por 16 valores, escala matricial FP32) o MXFP8 (E4M3, escala UE8M0 por 32 valores); proyecciones densas Q8_0; tabla PLE IQ4_NL o Q8_0; cabeza de salida int8 por filas; hyper-connections int8 (hc8); embeddings Q8_0; KV int8 |
| Idiomas soportados | Ingles, coreano, chino (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` nativo (tres packs); el modelo base esta en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token, que incorpora proyecciones densas de atencion, GDN y QSA, un shared expert, hyper-connections y una capa de borrador MTP (multi-token prediction). Sobre el se aplica el ajuste de rol sin censura de `master-is-six` (version v2.4-Perfection) y el drafter de bloques DFlash 2 de RadixArk para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el material proporcionado.

La innovacion tecnica de este repo es la conversion de cuantizacion: los expertos enrutados se redondean una sola vez desde BF16 a NVFP4 o MXFP8 mediante kernels CUDA que, segun el autor, son identicos byte a byte a la referencia en numpy de Basalt. Las proyecciones densas usan bloques Q8_0 (ruta de tensor cores int8), la tabla PLE se cuantiza a IQ4_NL (1 368 704 filas x 160 valores, 10,7 GiB) o Q8_0 (20,3 GiB), y la cabeza de salida usa int8 con una escala FP32 por fila. Los tres packs conservan la torre de vision (proyector mmproj de Qwen), la capa MTP y el drafter DFlash 2, y usan el tokenizador, protocolo de chat `qwen4` y muestreo del checkpoint (temperatura 1.0, top-p 0.95, top-k 20).

## Capacidades

- Generacion de texto y razonamiento conversacional, orientado a roleplay (RP) y conversaciones multi-turno.
- Salida sin censura (abliterated/uncensored): el ajuste elimina rechazos del modelo base.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) gracias a la torre de vision incluida en los tres packs.
- Decodificacion especulativa con drafter DFlash 2 y capa MTP para acelerar la generacion.
- Capacidades multilingues limitadas a ingles, coreano y chino segun los metadatos.
- Soporte de contexto largo mediante KV en int8 y, opcionalmente, tier de KV respaldado en SSD (`--kv-ssd`) para 256K-1M tokens.
- No se documenta soporte de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Roleplay y narrativa interactiva en local: el ajuste sin censura y el protocolo de chat `qwen4` con muestreo calibrado (temperatura 1.0, top-p 0.95) estan pensados para sesiones de rol largas; el pack NVFP4-IQ4_NL permite ejecutarlo en un portatil con RTX 5060 de 8 GB.
- Despliegue en hardware de consumo: el pack de 34,0 GiB con residentes 19,7 GiB (6,2 VRAM + 13,5 RAM) esta medido para 8 GB de VRAM y 32 GB de RAM, con la tabla PLE leida directamente desde NVMe mediante `--ple-io direct`.
- Servicio de chat de baja latencia en una sola GPU: con 159-234 tok/s de decodificacion a 32K de contexto en el pack de 8 GB, es adecuado para prototipos de atencion conversacional o demos interactivas.
- Estaciones de trabajo con 24 GB o mas (RTX 3090, 4090, 5090): el pack NVFP4 mantiene todos los expertos en VRAM (`cuda0=19,2 GiB` medido en una tarjeta de 32 GB), lo que evita el streaming desde RAM y maximiza el throughput.
- Entornos de alta calidad con tarjetas de 96 GB: el pack MXFP8-Q8 reduce la divergencia KL frente a Q8_0 (KLD 0,0390 frente a 0,0345) y lee prompts un 16 % mas rapido, util para evaluacion de calidad o generacion creativa donde la fidelidad al BF16 importa.
- Conversaciones con contexto muy largo en tarjetas pequenas: activando `--kv-ssd` se anade un tier de KV en NVMe que permite contextos de 256K a 1M tokens, adecuado para analisis de documentos extensos o historiales de rol prolongados.
- Inferencia multimodal ligera: la torre de vision incluida permite describir o discutir imagenes en el mismo flujo conversacional, aunque el autor recomienda desactivarla (`vision: "off"`) en el perfil de 8 GB para liberar VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son mediciones del autor sobre el pack NVFP4-IQ4_NL:

| Metrica | Valor medido |
|---|---|
| VRAM / RAM residente (perfil 8 GB) | 6,2 GiB VRAM + 13,5 GiB RAM (19,7 GiB total) |
| Tiempo de carga | 3,0 s |
| Decodificacion a 32K contexto, KV int8, drafting activo | 159-234 tok/s |
| KLD del pack MXFP8-Q8 frente a Q8_0 (suite de calidad de Basalt) | 0,0390 frente a 0,0345 (delta +0,0046) |
| Lectura de prompts MXFP8 frente a Q8_0 | ~16 % mas rapida |

## Requisitos de hardware

- Pack NVFP4-IQ4_NL (34,0 GiB): 8 GB de VRAM + 32 GB de RAM; expertos en RAM del sistema y tabla PLE (10,7 GiB) leida desde NVMe con `--ple-io direct`. Objetivo: RTX 5060 Laptop, RTX 4060 y similares.
- Pack NVFP4-Q8 (45,7 GiB): 16 GB de VRAM + 48 GB de RAM o mas; tabla PLE en Q8_0 (20,3 GiB) en SSD.
- Pack MXFP8-Q8 (57,6 GiB): 24 GB o mas de VRAM y 64 GB o mas de RAM; en tarjetas de 32 GB (RTX 5090) caben todos los expertos NVFP4 en VRAM (`cuda0=19,2 GiB`); para maxima calidad se recomiendan tarjetas de clase 96 GB.
- Cabe en GPU de consumo: si, en RTX 4060/5060 Laptop (8 GB) con el pack IQ4_NL, y en RTX 3090/4090/5090 (24-32 GB) con los packs NVFP4 a velocidad completa.
- Despliegue: exclusivamente mediante el runtime Basalt (compilado con `-DBASALT_MODELS=qwen4exp`); no se ofrecen pesos GGUF ni compatibilidad con vLLM, llama.cpp, Ollama o TGI en este repo.
- Opciones de ajuste: `--kv int8`, `--max-context 32768`, `--ple-io direct|ram`, `--spec 0` para desactivar drafting, `--max-running 1` por defecto, `--kv-ssd` para contextos de 256K-1M y `--vram-reserve-mib` para forzar la colocacion de una tarjeta menor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-Basalt (este) | 35B totales, ~3B activos | 32K (hasta 1M con KV en SSD) | `.basalt`, Apache 2.0 | Tres packs en HF, runtime Basalt |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible en esta ficha | safetensors BF16, licencia del base | HF |
| master-is-six/Qwen4-35B-A3B-RP-Uncensored | 35B totales, ~3B activos | No disponible en esta ficha | safetensors BF16 (v2.4-Perfection) | HF |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales, ~3B activos | No disponible en esta ficha | drafter DFlash 2 | HF |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo sin censura (abliterated): puede generar contenido sensible, ofensivo o inapropiado; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- Idiomas limitados a ingles, coreano y chino; el castellano no figura entre los idiomas declarados.
- Dependencia total del runtime Basalt: no hay GGUF ni soporte para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- El perfil de 8 GB requiere SSD NVMe para la tabla PLE; en disco mecanico hay que usar `--ple-io ram`, que bloquea 10,7 GiB de RAM adicionales.
- En tarjetas de 8 GB el drafter DFlash 2 compite por recursos con los expertos; el autor recomienda medir con y sin `--spec 0`.
- El rendimiento medido (159-234 tok/s) corresponde a una colocacion forzada con `--vram-reserve-mib 24000` en una tarjeta de 32 GB, no a una RTX 5060 real.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validacion de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero las implicaciones legales del ajuste sin censura y de los datos de entrenamiento del modelo base no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/Essid/Qwen4-35B-A3B-RP-Uncensored-Basalt
- Modelo base ajustado: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Basalt (repositorio principal): https://github.com/jesdga95/basalt
- Basalt 0.7.2 (fork usado para la conversion): https://github.com/chynggi/basalt
- Banner del modelo: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored/resolve/main/banner.png

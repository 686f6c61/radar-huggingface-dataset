# Muoniolalusta/DeepSeek-V4.1-Flash-1214-DERISKED-aff

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-aff es un contenedor cuantizado en formato `affinity` a 2,875 bits por peso (esquema `q2p875q4`) del checkpoint Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8, a su vez derivado de deepseek-ai/DeepSeek-V4.1-Flash-1214. Lo publica el usuario Muoniolalusta y esta pensado para ejecutarse en dos GPU AMD Radeon AI PRO R9700 (arquitectura RDNA 4, `gfx1201`) con tensor parallelism `TP=2`, mediante un motor propio denominado affinity. No es una publicacion oficial de DeepSeek.

El paquete incluye un archivo independiente `vision.safetensors` (925,6 MiB, 266 tensores BF16 del ViT de DeepSeek) que permite servir capacidades multimodales imagen-texto sin descargar los 221,2 GiB de pesos FP8 fragmentados del checkpoint original. El repositorio ocupa 212 GB y se distribuye en cinco partes de 40 GiB (191,32 GiB en total) para respetar el limite de 50 GiB por archivo de Hugging Face. Su relevancia radica en hacer viable un modelo de arquitectura MoE de gran tamano en hardware AMD de consumo profesional, algo que los motores habituales (llama.cpp, vLLM, SGLang) no soportan para este formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con modulo de vision ViT (segun etiquetas `moe` y `vision` de la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q2p875q4` a 2,875 bpw (expertos enrutados); tensores densos empaquetados desde el checkpoint FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor `affinity` (`.aff`) en 5 partes de 40 GiB, mas `vision.safetensors` (BF16) |

## Arquitectura y entrenamiento

La model card identifica el modelo como MoE (`moe`) con soporte de vision (`vision`, pipeline `image-text-to-text`). El checkpoint base es DeepSeek-V4.1-Flash-1214, del que Blackfrost-Research publico una variante DERISKED en FP8 con 26 ediciones DWM en `wo_b` en las capas L14-L39 y cero diferencias en expertos enrutados respecto a OpenUncensored 1214. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica principal es el formato de cuantizacion: los 925 tensores densos se empaquetaron de nuevo desde el checkpoint FP8 con `aff-quantize --experts-from` (en lugar de `--reuse-aff`, que copiaria los tensores densos literalmente), mientras que los expertos enrutados reutilizan el formato `q2p875q4` calibrado con el imatrix nativo `1214` (fichero `uc1214-v2-cb.raw`, hash de codebook `32df6b1ce20a1419`). El motor affinity aporta kernels HIP para RDNA 4, allreduce WHT6 con `CG=8` (`AFF_TP_WHT6_CG8=1`), prefill MXFP4 v2 (`AFF_MXFP4_PREFILL_V2=1`), cuatro EMAs de buckets y una cache LRU SHA-256 para el ViT en GPU con latencias de 0,0 a 4,4 ms. El repositorio GitHub asociado incluye codigo fuente, Dockerfiles, benchmarks y manifiestos de despliegue.

## Capacidades

- Generacion de texto y razonamiento en modo de pensamiento alto (`high`-thinking, segun la tabla de compatibilidad del motor).
- Capacidades multimodales imagen-texto mediante el ViT de DeepSeek incluido en `vision.safetensors`.
- Soporte de conversaciones multi-imagen con alineacion ViT para mensajes con `role == "tool"` (corregido en `v6.11.1`).
- Cache de prefijo de vision mas alla de las imagenes y guardia de tokens de control literales (desde `v6.12.0`).
- Modelo de lenguaje de tipo Mixture-of-Experts con expertos enrutados cuantizados a 2,875 bpw.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estacion de trabajo AMD: el contenedor esta disenado para dos Radeon AI PRO R9700 con `TP=2`, de modo que un equipo con dos de estas GPU puede ejecutar un MoE de gran tamano que no cabria en una sola tarjeta ni en soluciones NVIDIA de gama similar.
- Analisis de imagenes con contexto textual largo: el ViT incluido y la cache de prefijo de vision permiten reutilizar la codificacion de imagenes entre turnos de una conversacion, util en revision de documentos o capturas.
- Despliegue en contenedores con Docker: el repositorio companion incluye Dockerfiles y manifiestos, lo que facilita levantar el servidor affinity en un entorno reproducible con las variables `AFF_TP_WHT6_CG8=1`, `AFF_MXFP4_PREFILL_V2=1` y `MODEL_PROFILE=1214-bf-q2`.
- Evaluacion comparativa de cuantizaciones: al convivir en el mismo motor los checkpoints `Blackfrost-1214-DERISKED` (1,9678 PPL) y `1214-UNCENSORED` (1,9636 PPL, `mxfp4mix` 1,9666 PPL), se pueden comparar metricas de perplejidad con los mismos kernels y hardware.
- Servicio multimodal en entornos con restricciones de memoria: al cargar solo `vision.safetensors` (925,6 MiB) en lugar de los 221,2 GiB de pesos FP8, se evita un consumo de disco y de ancho de banda importante en el arranque.
- Investigacion sobre cuantizacion de expertos: el uso de un imatrix nativo y de un codebook con hash verificable (`32df6b1ce20a1419`) sirve como caso de estudio reproducible para calibrar MoE a menos de 3 bits por peso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa presente es la perplejidad reportada por el motor para los checkpoints compatibles: 1,9678 PPL para `Blackfrost-1214-DERISKED` (22/24 en modo `high`-thinking) y 1,9636 PPL para `1214-UNCENSORED` (1,9666 PPL en `mxfp4mix`).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el contenedor pesa 191,32 GiB en cinco partes de 40 GiB y esta disenado para repartirse entre dos GPU con `TP=2`.
- GPU objetivo: dos AMD Radeon AI PRO R9700 (`gfx1201`, RDNA 4), una por rango de tensor parallelism.
- Compatibilidad con GPU de consumo: no disponible; el motor affinity solo carga en su propia implementacion, no en llama.cpp, vLLM ni SGLang.
- Opciones de despliegue: motor affinity `v6.15.0` (recomendado) o `v6.11.0` en adelante para vision con `vision.safetensors`; versiones `v6.6.0`-`v6.10.0` no soportan el ViT de `1214`; versiones `v5.0.0`-`v6.5.0` no cargan `mxfp4mix` ni el ViT de `1214`.
- Latencia y throughput: no disponibles; la cache LRU SHA-256 del ViT reporta 0,0-4,4 ms por consulta.
- Ficheros base necesarios: `tokenizer.json`, `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors` del checkpoint correspondiente, mas una de las tres rutas de vision (siendo `vision.safetensors` la recomendada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-aff (este) | no disponible | no disponible | 1,9678 PPL | MIT | Hugging Face, 5 partes, motor affinity |
| Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | no disponible | no disponible | no disponible | no disponible | Hugging Face, 221,2 GiB en shards FP8 |
| Muoniolalusta/DeepSeek-V4.1-Flash-1214-UNCENSORED-aff | no disponible | no disponible | 1,9636 PPL | no disponible | Hugging Face, compatible con el mismo motor |
| Muoniolalusta/DeepSeek-V4.1-Flash-1017-MoonMath-aff | no disponible | no disponible | no disponible | no disponible | Hugging Face, compatible con el mismo motor |

## Limitaciones y advertencias

- No es una publicacion oficial de DeepSeek: es un contenedor cuantizado y modificado por terceros (Blackfrost-Research y Muoniolalusta).
- Solo funciona en el motor affinity; no es cargable en llama.cpp, vLLM ni SGLang.
- Requiere hardware AMD RDNA 4 (`gfx1201`) con kernels HIP especificos; no hay soporte documentado para NVIDIA ni para generaciones anteriores de AMD.
- Riesgo de mezclar ficheros: la model card advierte explicitamente de no combinar `.aff`, `.dspark.aff`, `.engram`, las tablas Engram `model-00047`/`model-00048` ni shards ViT entre checkpoints distintos (`Blackfrost-1214`, `OpenUncensored 1214`, `1017-MoonMath`, `1017-UNCENSORED`, `0925`).
- El sidecar `.engram` de 518.148 B es un indice que apunta al checkpoint correspondiente; usar uno incorrecto invalida la carga.
- La cuantizacion a 2,875 bpw introduce perdida de precision frente al checkpoint FP8 original; la propia model card reporta perplejidades cercanas a 1,97, sin comparativa publicada frente al modelo sin cuantizar.
- Las versiones antiguas del motor (`v5.0.0`-`v6.5.0`) no cargan `mxfp4mix` ni el ViT de `1214`, y `v6.6.0`-`v6.10.0` funcionan en modo solo texto con `1214`.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento de alucinacion.
- La licencia MIT se aplica al contenedor publicado, pero no se documentan las condiciones de los checkpoints base de DeepSeek ni de Blackfrost-Research.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1214-DERISKED-aff
- Checkpoint base FP8: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Repositorio GitHub del motor affinity: https://github.com/drwolfen/deepseek-v4.1-flash-r9700-affinity
- Release recomendada v6.15.0: https://github.com/drwolfen/deepseek-v4.1-flash-r9700-affinity/releases/tag/v6.15.0
- Variante UNCENSORED 1214: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1214-UNCENSORED-aff
- Variante 1017-MoonMath: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1017-MoonMath-aff
- Variante 1017-UNCENSORED: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1017-UNCENSORED-affinity-2.875bpw
- Variante 0925: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-UNCENSORED-affinity-2.875bpw

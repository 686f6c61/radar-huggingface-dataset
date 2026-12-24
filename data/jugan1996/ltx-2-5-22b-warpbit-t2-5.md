# Jugan1996/LTX-2.5-22B-WarpBit-T2.5

## Resumen
LTX-2.5-22B-WarpBit-T2.5 es una cuantizacion post-entrenamiento del modelo de difusion conjunto de audio y video LTX-2.5 (22.000 millones de parametros, 39,13 GiB en BF16), desarrollada por el usuario Jugan1996 sobre el checkpoint base comfyicu/LTX-2.5. El problema que resuelve es el consumo de memoria: el modelo original no cabe en GPUs de consumo, mientras que esta variante lo comprime 5,53 veces hasta 7,071 GiB mediante el metodo WarpBit v0.6 (variante v6_f2_x10), 1.442 capas lineales cuantizadas y una cobertura del 97,77 % de los parametros.

La relevancia principal radica en que permite ejecutar los 48 bloques conjuntos de audio y video en una GPU de 12 GB (6,48 GiB residentes y 7,16 GiB de pico en una RTX 3060), logrando 4,32 s por pasada en el modo Full-Turbo para una salida de 768×512 con 49 fotogramas de audio y video. La cuantizacion es completamente data-free: no requiere calibracion ni destilacion, lo que reduce las dependencias externas para reproducir el proceso.

No obstante, conviene advertir de que se trata de un modelo cuantizado a un regimen nominal de 2,25 bits por peso, de uso experimental (0 descargas y 0 likes en el momento de la consulta), y cuyo runtime WarpBit no procede del upstream de Lightricks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion 3D (DiT) conjunto de audio y video, modularizado en 48 bloques |
| Parametros totales | 22.000 millones (modelo base, BF16 = 39,13 GiB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | WarpBit v0.6 v6_f2_x10 (regimen nominal de 2,25 bits/parametro; 1.442 lineales cuantizadas, 97,77 % de cobertura) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Licencia upstream Lightricks LTX-2 Community (etiquetada como "other"); el runtime WarpBit es doble: AGPL-3.0 y licencia comercial |
| Formato de pesos | Checkpoint WarpBit (7,071 GiB) cargable via Diffusers LTX2VideoTransformer3DModel con key_remap; no es un GGUF estandar |

## Arquitectura y entrenamiento
El modelo original es un transformer de difusion espacio-temporal que procesa de forma conjunta audio y video (tarea text-to-video con pista de audio sincronizada). Los pesos se organizan en 48 bloques conjuntos de audio y video, con capas de atencion cruzada entre modalidades. La cuantizacion WarpBit v6_f2_x10 aplica 1.442 operaciones lineales cuantizadas (1.346 en el DiT y conectores) sobre un esquema de almacenamiento de bits empaquetados; la model card describe un "Vault 384B F2-FastReg-v3" y anclas de trayectoria "H4-Chirp" sobre todas las capas de puente audio-video.

El proceso de cuantizacion es data-free: no se ha realizado calibracion con datos ni destilacion de calidad, y no hay datos sobre el numero de tokens de entrenamiento del modelo base ni sobre si este recibio ajuste por RLHF o DPO. El autor reporta un error relativo medido como 10,108 % de RMSE para la variante H4 (4,125 bits) de 10,742 GiB, pero no se proporciona la metrica exacta para esta variante T2.5 de 2,25 bits.

## Capacidades
- Generacion de video a partir de texto con pista de audio sincronizada en una misma pasada (entrada de prompt textual; salida 768×512 a 49 fotogramas en las pruebas reportadas).
- Inferencia en resolucion y longitud moderadas apta para GPUs de 8 GB sin offload, segun las mediciones del autor.
- Compatibilidad con la libreria Diffusers: la carga se realiza con `LTX2VideoTransformer3DModel` y el helper `load_warpbit_dit_into_module`, que requiere remapeo de claves desde `warpbit_dit_meta.json`.
- Aceleracion opcional mediante atencion SAGE Attention Phare (`warpbit_sage_sdpa_context`) y acumulacion FP16, que reduce el tiempo por pasada de 4,78 s a 4,32 s.
- Ejecucion nativa en NVIDIA Ampere/Ada/Hopper/Blackwell (sm_80–sm_120) y en AMD ROCm/HIP (gfx1100, gfx1201).
- Soporte de prompts en ingles y chino ultricialmente; no se reportan capacidades de razonamiento agentivo, tool calling ni function calling (el modelo es un generador de difusion, no un LLM).

## Casos de uso
- Generacion de clips cortos con audio y video para previsualizacion de guiones: el modelo produce ambos flujos simultaneamente, por lo que un guionista puede obtener un storyboard animado con sonido sin sintesis de voz ni video por separado.
- Prototipado de escenas para publicidad o redes sociales en entornos con GPU de 8-12 GB: al caber en el consumo de una RTX 3060 o similar, permite iterar en local sin alquilar instancias de datacenter.
- Investigacion sobre cuantizacion de modelos generativos: el checkpoint sirve como objeto de estudio para evaluar calidad frente a metodos de cuantizacion con calibracion, ya que su regimen es data-free.
- Entornos con hardware AMD: la model card reporta compatibilidad con RX 7900 XTX y RX 9070 XT, lo cual abre el uso en estaciones ROCm sin necesidad de traduccion a CUDA.
- Demostraciones academicas de diffusion transformers con audio y video conjuntos: carga directa en Diffusers y control mediante un helper, util para practicas o talleres con limitacion de recursos.
- Despliegue de una API local de generacion de video corto para pruebas A/B de contenido: el modelo cabria en una unica GPU y se integraria en servicios internos de baja concurrencia, siempre que se acepten las limitaciones de licencia del upstream.

## Benchmarks y rendimiento
La informacion proporcionada incluye mediciones de telemetria del autor, no benchmarks academicos comparativos (no hay resultados de MMLU, HumanEval, GSM8K ni de metricas de calidad de video como FVD ni VBench). Las mediciones son:

| Metrica | Base BF16 (39,13 GiB) | WarpBit-H4 (4,125 b/w) | WarpBit-T2.5 (2,25 b/w) |
|---|---|---|---|
| Tamano del checkpoint | 39,13 GiB | 10,742 GiB (3,64×) | 7,071 GiB (5,53×) |
| VRAM residente/pico (RTX 3060) | OOM | no disponible | 6,48 / 7,16 GiB |
| Tiempo por pasada BF16-opt (768×512, 49f) | OOM | no disponible | 4,78 s |
| Tiempo por pasada Full-Turbo (FP16-acc + SageAttn) | OOM | no disponible | 4,32 s |
| Lineales cuantizadas / cobertura | — | 1.442 / 97,77 % | 1.442 / 97,77 % |

Nota: el mejor tiempo reportado proviene de una RTX 3060 12 GB; el autor no publica resultados de throughput en otras GPU ni metricas de calidad audiovisual.

## Requisitos de hardware
- VRAM para inferencia: 6,48 GiB residentes y 7,16 GiB de pico en RTX 3060 12 GB; segun el autor cabe en GPU de 8 GB sin offload.
- GPU recomendadas: NVIDIA Ampere/Ada/Hopper/Blackwell (sm_80 a sm_120), incluida RTX 3060 12 GB; AMD RX 7900 XTX/W7900D 48 GB (gfx1100) y RX 9070 XT (gfx1201) verificadas por el runtime WarpBit.
- Compatibilidad con GPU de consumo: si, segun la telemetria en RTX 3060; el requisito minimo declarado es 8 GB de VRAM.
- Opciones de despliegue: no se documenta vLLM, Ollama ni TGI (no aplica a un modelo de difusion); el autor proporciona integracion con Diffusers mediante los helpers de WarpBit (`warpbit build`, `load_warpbit_dit_into_module`, `warpbit_sage_sdpa_context`, `set_dit_fast_fp16_acc`).
- Latencia y throughput: 4,32 s por pasada en Full-Turbo y 4,78 s en BF16-opt para 768×512×49f sobre RTX 3060 12 GB; no se reporta throughput en otras GPU ni con lotes mayores.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5 (base BF16) | 22B / 39,13 GiB | No disponible | 39,13 GiB; OOM en 12 GB segun el autor | LTX-2 Community (other) | comfyicu/LTX-2.5 |
| LTX-2.5-22B-WarpBit-H4 | 22B / 10,742 GiB | No disponible | RMSE 10,108 % reportado; sin datos de latencia en esta informacion | Licencia upstream + runtime AGPL/comercial | Jugan1996/LTX-2.5-22B-WarpBit-H4 |
| LTX-2.5-22B-WarpBit-T2.5 | 22B / 7,071 GiB | No disponible | 4,32 s/pasada (RTX 3060, 768×512×49f) | Licencia upstream + runtime AGPL/comercial | Este repositorio |

No se dispone de datos en la informacion proporcionada para comparar con modelos de otra familia (por ejemplo, generadores de video con audio de otros autores).

## Limitaciones y advertencias
- La cuantizacion es data-free y a un regimen nominal de 2,25 bits por peso; el autor no publica metricas de calidad de video ni de audio frente al modelo BF16, mas alla del RMSE de la variante H4.
- Riesgo de artefactos y degradacion audiovisual frente al modelo original; el modelo no esta pensado para produccion de alta calidad sin validacion propia.
- La longitud de contexto y las resoluciones soportadas no se documentan; las mediciones se circunscriben a 768×512 y 49 fotogramas.
- Idiomas limitados a ingles y chino; no se garantiza calidad con prompts en castellano.
- Licencia dual y restrictiva: los pesos derivan de LTX-2.5 bajo la licencia comunitaria de Lightricks (etiquetada como "other"), y el runtime WarpBit es AGPL-3.0 o comercial (contacto: founder@lishudijun.com). El uso comercial requiere revisar ambas.
- El autor declara explicitamente que la cuantizacion es independiente y no esta afiliada ni avalada por Lightricks.
- Repositorio con 0 descargas y 0 likes en la consulta: proyecto muy reciente (creado el 14-12-2026) y con telemetria de calidad limitada a un solo entorno de GPU.
- La ejecucion en GPU AMD se verifica a nivel de kernel, pero no hay mediciones de throughput ni de calidad audiovisual en esas tarjetas.
- El repositorio pesa 7,6 GB; no es un unico archivo GGUF y requiere clonar y compilar el runtime WarpBit antes de cargar los pesos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Jugan1996/LTX-2.5-22B-WarpBit-T2.5
- Modelo base: https://huggingface.co/comfyicu/LTX-2.5
- Variante H4: https://huggingface.co/Jugan1996/LTX-2.5-22B-WarpBit-H4
- Runtime y kernels WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia AGPL-3.0 del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/LICENSE
- Licencia comercial WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Documentacion de hardware del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Resultados v0.6 (JSON): https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/LTX-2.5-22B-WarpBit-T2.5

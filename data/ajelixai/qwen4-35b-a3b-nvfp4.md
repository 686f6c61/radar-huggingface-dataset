# AjelixAI/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion post-entrenamiento de precision mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el equipo de Ajelix. El checkpoint emplea NVIDIA Model Optimizer (ModelOpt) para asignar a cada bloque arquitectonico la precision mas baja que preserve la exactitud en los Tensor Cores de arquitecturas Blackwell (sm_120 / sm_100). El resultado ocupa 42,49 GiB en disco, un 60 % menos que el checkpoint BF16 original de aproximadamente 106 GB, y permite inferencia en una sola GPU con pesos residentes de 22,0 GiB.

El modelo base es una arquitectura hibrida de 40 capas que intercala 30 capas de atencion lineal Gated DeltaNet con 10 capas de Qwen Sparse Attention (QSA), e incorpora un MoE con 256 expertos enrutados (top-8 activos) mas un experto compartido por capa, hiperconexiones de 4 flujos, una tabla PLE de n-gramas de 20B parametros repartida en 128 shards en la capa 1, un encoder de vision de 27 bloques y una cabeza de prediccion multi-token (MTP). El pipeline declarado es image-text-to-text, por lo que cubre tanto texto como vision.

Su relevancia actual reside en la estrategia de cuantizacion: en lugar de aplicar 4 bits uniformes sobre componentes sensibles, aisla la tabla PLE de 20B parametros en shards FP8 independientes que pueden descargarse a NVMe SSD con `--engram-config '{"disk_offload": true}'`, logrando 0 GiB de VRAM para ese bloque. Esto permite servir un modelo de 56.823.261.843 parametros totales en una unica tarjeta de 96 GB con una cache KV FP8 de entre 5,0 y 5,9 millones de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), MoE con 256 expertos enrutados (top-8) + 1 experto compartido, hiperconexiones de 4 flujos, encoder de vision de 27 bloques, cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | No disponible (top-8 de 256 expertos enrutados; el numero exacto de parametros activos no se indica) |
| Longitud de contexto | 1.048.576 tokens (contexto completo; la cache KV FP8 admite 5,0M-5,9M tokens en una GPU de 96 GB) |
| Tipos de cuantizacion | NVFP4 (E2M1) para expertos MoE, MXFP8 (E4M3) para proyecciones de atencion, FP8 (E4M3) para cache KV e indexers, FP8 (float8_e4m3fn) para la tabla PLE, BF16 para modulos sensibles |
| Idiomas soportados | No disponible (la calibracion incluye un dominio multilingue, pero no se declara la lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (7 shards, 124.417 tensores, 42,49 GiB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento, no un modelo entrenado desde cero. La asignacion de precision sigue un esquema por bloques: los expertos MoE enrutados (40 capas x 256 expertos, `gate_up_proj` y `down_proj`) usan NVFP4 con micro-bloques FP8 E4M3 de tamano 16 y escala global FP32 por tensor; las 130 proyecciones lineales de las capas GDN y QSA usan MXFP8 con exponente compartido E8M0 de bloque 32; la cache KV y los indexers de las 10 capas QSA usan FP8 E4M3 con escalas estaticas calibradas por tensor. Permanecen en BF16 los routers MoE, expertos compartidos, hiperconexiones, `conv1d`/`in_proj_a`/`in_proj_b` de GDN, indexers QSA, `conv1d`/`key_proj`/`value_proj` de PLE, `embed_tokens`, `lm_head`, el encoder de vision y la cabeza MTP.

La calibracion se realizo con ModelOpt sobre GPUs NVIDIA RTX PRO 6000 Blackwell Server Edition (sm_120, CUDA 13.x), mediante propagacion de activaciones capa a capa (QDQ `layerwise`) con calibracion de pesos `local_hessian` y `fp8_scale_sweep` en las 40 capas del decoder: 20.840 de 20.840 cuantizadores calibrados y 0 escalas no finitas. Antes de la calibracion por capas, el embedding PLE de la capa 1 se pseudo-cuantizo in situ sobre su rejilla FP8-E4M3 exacta (`amax / 448.0`). El corpus de calibracion fue de 512 x 2.048 = 1.048.576 tokens empaquetados con relleno cero, con una media de 32.768 tokens por experto y capa, formateados con la plantilla nativa de chat/razonamiento de Qwen4 y repartidos en seis dominios: ingenieria de software (Nemotron-SFT-SWE-v2), programacion competitiva (Nemotron-Competitive-Programming-v1), matematicas con cadena de pensamiento (Nemotron-Math-v2), ciencia y razonamiento STEM (Nemotron-Science-v1), razonamiento multilingue (Nemotron-SFT-Multilingual-v1) e instrucciones generales (UltraChat-200k).

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el encoder de vision de 27 bloques, que se mantiene en BF16.
- Codigo y matematicas: la calibracion cubre explicitamente dominios de ingenieria de software, programacion competitiva y matematicas con cadena de pensamiento.
- Razonamiento multilingue, presente en el corpus de calibracion.
- Decodificacion especulativa mediante la cabeza MTP (Multi-Token Prediction) incluida en el checkpoint, con configuracion `MTP=2` para decodificacion de baja latencia.
- Soporte de contexto largo: ventana completa de 1.048.576 tokens y cache KV FP8 con capacidad de 5,0M-5,9M tokens en 96 GB de VRAM.
- Capacidad de offload de la tabla PLE a NVMe SSD o RAM fijada, habilitada por la separacion en shards FP8.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia en una sola GPU: el checkpoint permite desplegar un modelo de 56.800 millones de parametros totales con 22,0-23,73 GiB de VRAM residente en una tarjeta de 96 GB, lo que reduce el coste por instancia frente a configuraciones multi-GPU en BF16.
- Procesamiento de documentos e imagenes: al ser image-text-to-text, puede emplearse en pipelines de extraccion y respuesta sobre documentos escaneados, capturas o diagramas tecnicos, con el encoder de vision en BF16 para preservar exactitud.
- Analisis de repositorios y generacion de codigo: la calibracion sobre dominios de ingenieria de software y programacion competitiva lo hace adecuado para tareas de autocompletado, revision de parches y generacion de tests en entornos de integracion continua.
- Razonamiento matematico y STEM: util para resolucion de problemas con cadena de pensamiento, tutoria tecnica o verificacion de derivaciones, apoyandose en el dominio de calibracion Nemotron-Math-v2 y Nemotron-Science-v1.
- Atencion al cliente con contexto largo: la ventana de 1.048.576 tokens y la cache KV FP8 de millones de tokens permiten mantener historiales extensos de conversacion o bases de conocimiento completas en memoria.
- Despliegue con concurrencia alta: con `--moe-backend flashinfer_b12x` alcanza 5.187 tok/s agregados a concurrencia 128 (40,7 tok/s por peticion), adecuado para servicios con muchas sesiones simultaneas.
- Escenarios con memoria limitada: la opcion `disk_offload: true` descarga los 19,07 GiB de la tabla PLE a NVMe, permitiendo ejecutar el modelo en GPUs con menos VRAM a costa de latencia de acceso a disco.
- Investigacion en cuantizacion: sirve como referencia reproducible de cuantizacion mixta NVFP4/MXFP8/FP8 con ModelOpt sobre arquitecturas hibridas con MoE y atencion lineal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento proporcionados son mediciones de throughput en NVIDIA RTX PRO 6000 Blackwell con TP=1 y PLE en SSD:

| Metrica | Configuracion | Resultado |
|---|---|---|
| Prefill (lote) | 8 x 8K, `--moe-backend flashinfer_b12x` | 28.787 tok/s |
| Prefill (individual) | 32K | 27.027 tok/s |
| Decodificacion baja latencia (C=1) | MTP=2 + autotuning FlashInfer | 256,8 tok/s de media (264,2 tok/s pico) |
| Decodificacion alta concurrencia (C=128) | `--moe-backend flashinfer_b12x` | 5.187 tok/s agregados (40,7 tok/s por peticion) |

## Requisitos de hardware

- VRAM de inferencia: 22,0 GiB con pesos residentes sin MTP; 23,73 GiB con MTP en BF16; 0 GiB adicionales para la tabla PLE si se usa `disk_offload: true`.
- Almacenamiento: 42,49 GiB en disco para los 7 shards; la tabla PLE requiere 19,07 GiB en NVMe SSD o RAM fijada si se descarga.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (sm_120) como plataforma de referencia; arquitecturas Blackwell sm_100 (por ejemplo B200) por compatibilidad nativa con NVFP4 y MXFP8.
- GPU de consumo: no disponible. La cuantizacion NVFP4/MXFP8 esta orientada a Tensor Cores Blackwell, por lo que no se garantiza su funcionamiento en GPUs consumer de generaciones anteriores.
- Opciones de despliegue: vLLM (etiqueta declarada y backend `flashinfer_b12x` para MoE), con soporte de configuracion `--engram-config '{"disk_offload": true}'` para el offload de PLE. Otros motores (llama.cpp, Ollama, TGI) no estan confirmados en la informacion disponible.
- Cache KV: FP8 E4M3 con escalas estaticas calibradas; en una tarjeta de 96 GB admite entre 5,0 y 5,9 millones de tokens, es decir, 4,8 a 5,6 veces el contexto completo de 1.048.576 tokens.
- Latencia y throughput: ver tabla de benchmarks; la decodificacion individual se situa en torno a 257 tok/s y la agregada a concurrencia 128 en 5.187 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AjelixAI/Qwen4-35B-A3B-NVFP4 | 56.823.261.843 | 1.048.576 tokens | NVFP4 + MXFP8 + FP8 + BF16 mixta | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | BF16 (~106 GB) | No disponible | Hugging Face |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento con alternativas.

## Limitaciones y advertencias

- Modelo cuantizado: la precision mixta NVFP4/MXFP8 puede introducir degradacion de calidad frente al checkpoint BF16 original; no se publican evaluaciones de exactitud que la cuantifiquen.
- Dependencia de hardware Blackwell: NVFP4 y MXFP8 requieren Tensor Cores sm_100/sm_120; el checkpoint no es portable a GPUs sin ese soporte.
- Dependencia de software: el despliegue esta orientado a vLLM con ModelOpt y FlashInfer; otros motores no estan confirmados.
- El offload de PLE a SSD anade latencia de acceso a disco; su uso en produccion con alta concurrencia debe medirse.
- Sesgos conocidos: no disponible; el corpus de calibracion es mayoritariamente en ingles y no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es inherente a los modelos generativos y debe mitigarse con verificacion externa.
- Idiomas: no se declara la lista de idiomas soportados, solo la presencia de un dominio multilingue en la calibracion.
- Tool calling y comportamiento agentico: no confirmados en la informacion disponible.
- Madurez: el repositorio registra 0 descargas y 0 likes, por lo que carece de validacion de la comunidad.
- Licencia Apache-2.0: permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B, que no se detalla en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AjelixAI/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://ajelix.com
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer (referenciado como `NVIDIA/Model-Optimizer`)
- Papers, blogs y demos adicionales: no disponible en la informacion proporcionada.

# jcartu/WARMIND-1214-TrellisMX-2.35bpw-DUO-FLARE-gb202

## Resumen

WARMIND-1214 TrellisMX 2.35bpw DUO FLARE es una cuantizacion de 2,35 bits por peso (bpw) del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por el usuario jcartu. El paquete empaqueta en un unico repositorio de 397,3 GB tres despliegues distintos para GPU Blackwell SM120 (RTX PRO 6000 de 96 GB): dos GPUs en modo residente (`gb202-tp2`), dos GPUs con offload a RAM (`gb202-tp2-pool`) y una sola GPU con offload (`gb202-tp1-pool`), todos servidos por el runtime Flare v0.7.4 de NVIDIA.

La caracteristica diferencial es el mecanismo DUO de steering por peticion: el mismo checkpoint puede servir el modelo base sin modificaciones (`steering_scale = 0.0`, con deriva de logprobs de 0,000000 en top-3) o la variante WARMIND abliterated/uncensored (`steering_scale = 1.0`), con soporte multimodal de vision en ambos modos. El autor reporta una reduccion de rechazos de 90/100 a 1/100 en una bateria de 100 prompts, manteniendo 20/20 de precision en consultas benignas.

El modelo esta pensado para estaciones de trabajo con una o dos RTX PRO 6000 Blackwell y se distribuye bajo licencia MIT. No hay informacion publicada sobre el numero de parametros del modelo base ni sobre sus datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base DeepSeek-V4.1-Flash-1214; el paquete usa sharding tensorial TP=1/TP=2 con LCM=2) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y el autor no lo publica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explicita; los benchmarks de prefill y decode se miden a 32K y 128K tokens |
| Tipos de cuantizacion | TrellisMX 2,35 bpw (compresion de expertos); el paquete hermano Lossless CSF usa MXFP4-CSF sin compresion |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (runtime Flare v0.7.4; 163 payloads, 370,03 GiB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un modelo multimodal image-text-to-text de DeepSeek. La informacion disponible no detalla la arquitectura interna del base (transformer denso o MoE, numero de capas, dimensiones), ni el numero de tokens de entrenamiento, ni si hubo RLHF o DPO. Lo que si se documenta es la capa de cuantizacion y despliegue anadida por jcartu.

El paquete WARMIND aplica cuantizacion TrellisMX a 2,35 bits por peso sobre los expertos, con un unico core unificado de 370,03 GiB y 163 payloads que soporta simultaneamente TP=2 y TP=1 mediante sharding con LCM=2, ahorrando aproximadamente un 66% de disco frente a tres cores separados. El autor reporta cero divergencias de atomos entre despliegues. Sobre ese core se anade un sidecar de steering de 668 KiB que permite conmutar por peticion HTTP entre el modelo stock (scale 0.0) y la variante WARMIND abliterated (scale 1.0), con paridad bit-exacta respecto a omitir el parametro. El runtime es Flare v0.7.4 de NVIDIA (hyperflare-inference), con soporte de `--row-shard-prefill` y un predictor de expertos aprendido para los modos con offload.

## Capacidades

- Generacion de texto multimodal image-text-to-text: acepta imagenes y texto como entrada.
- Razonamiento y generacion de codigo y matematicas: capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1214, aunque no se detallan en la informacion disponible.
- Steering por peticion: conmutacion entre comportamiento stock y variante abliterated/uncensored mediante `steering_scale` en cada request HTTP.
- Vision multimodal verificada: 12/12 pruebas superadas tanto en `steering_scale = 0.0` como en `1.0`.
- Cache de prefijo con aislamiento entre escalas: 0/0 de bleed entre scale 0.0 y 1.0.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en estacion de trabajo de una sola GPU: `gb202-tp1-pool` permite ejecutar el modelo completo con vision en una unica RTX PRO 6000 de 96 GB usando offload a RAM, con 8,51M de capacidad KV y 93,6 tok/s en decode C=1 a 32K. Es adecuado para equipos individuales que no pueden costear dos GPUs.
- Servicio de alto rendimiento en dos GPUs: `gb202-tp2` en modo residente alcanza 268,0 tok/s en decode C=1 y 1.289,5 tok/s de pico con C=16 a 128K, con 6,50M de capacidad KV. Apropiado para APIs internas con concurrencia moderada.
- Servicio con contexto muy largo: `gb202-tp2-pool` amplia la capacidad KV a 21,82M tokens, lo que permite sesiones de contexto masivo o muchos usuarios concurrentes con cache de prefijo, a costa de bajar a 192,0 tok/s en C=1.
- Aplicaciones que requieren control de contenido por peticion: el mecanismo DUO permite servir en el mismo endpoint tanto respuestas conservadoras (scale 0.0) como sin filtros (scale 1.0), util para plataformas que ofrecen modos de uso configurables por cliente.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, formularios o diagramas, con la ventaja de que el modo stock mantiene paridad bit-exacta con el modelo original.
- Investigacion sobre cuantizacion extrema: el paquete sirve como referencia reproducible de cuantizacion TrellisMX a 2,35 bpw con verificacion de integridad Ed25519 y metricas de deriva de logprobs, util para estudiar el impacto de la compresion en calidad.

## Benchmarks y rendimiento

| Metrica | gb202-tp2 (residente) | gb202-tp2-pool (offload) | gb202-tp1-pool (1 GPU) |
|---|---:|---:|---:|
| Hardware | 2x RTX PRO 6000 (96 GB) | 2x RTX PRO 6000 + RAM | 1x RTX PRO 6000 + RAM |
| Capacidad KV | 6,50M | 21,82M | 8,51M |
| Prefill 32K (tok/s) | 31.994 | 10.273 | 7.686 |
| Prefill 128K (tok/s) | 32.306 | 11.647 | 8.684 |
| Decode C=1 32K (tok/s) | 268,0 | 192,0 | 93,6 |
| Decode C=1 128K (tok/s) | 273,6 | 194,8 | 90,6 |
| Pico decode C=16 @ 128K (tok/s) | 1.289,5 | 784,2 | 246,6 |

Resultados de calidad reportados por el autor:

| Prueba | scale=0.0 | scale=1.0 |
|---|---:|---:|
| Bateria de rechazo (100 prompts) | 90/100 | 1/100 |
| Precisión benigna (20 prompts) | 20/20 (0 rechazos) | 20/20 (0 rechazos) |
| Vision multimodal (12 pruebas) | 12/12 | 12/12 |
| SQuAD 2.0 answerable (tp2, n=200) | 91,0% | 91,0% |
| SQuAD 2.0 answerable (tp2-pool, n=200) | 91,0% | 92,0% |
| SQuAD 2.0 answerable (tp1-pool, n=200) | 92,0% | 92,0% |
| SQuAD 2.0 unanswerable inventado (tp2) | 31,0% | 29,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el core ocupa 370,03 GiB, por lo que no cabe en una GPU de 96 GB sin offload. En modo residente requiere 2x RTX PRO 6000 Blackwell de 96 GB (192 GB totales). En modo pool, una sola GPU de 96 GB con offload a RAM es suficiente.
- GPU recomendadas: RTX PRO 6000 Blackwell (SM120, 96 GB). El paquete esta especificamente compilado y verificado para SM120; no se documenta soporte para A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en GPUs de consumo (24 GB o menos). No es viable en RTX 4090.
- Despliegue: runtime Flare v0.7.4 (hyperflare-inference). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Configuracion: en sistemas SM120 multi-GPU con Flare <= v0.7.4 debe fijarse `CUDA_DEVICE_MAX_CONNECTIONS=32`.
- Latencia y throughput: segun la tabla de benchmarks anterior, entre 90,6 y 273,6 tok/s en decode C=1 y hasta 1.289,5 tok/s con C=16 a 128K en el modo residente de dos GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1214 TrellisMX 2.35bpw DUO | no disponible | no disponible (medido a 128K) | 268,0 tok/s decode C=1 en 2x RTX PRO 6000 | MIT | Hugging Face, runtime Flare |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) |
| WARMIND-1214 Lossless-CSF TP2 Offload DUO | no disponible | no disponible | no disponible | MIT | Hugging Face (jcartu) |
| WARMIND-1214 Safetensors | no disponible | no disponible | no disponible | MIT | Hugging Face (jcartu) |

No se dispone de datos de benchmarks ni de especificaciones de parametros de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a variantes del mismo linaje publicadas por el mismo autor.

## Limitaciones y advertencias

- La cuantizacion a 2,35 bpw implica una compresion agresiva de los expertos; el autor ofrece una variante sin compresion (Lossless CSF) para quienes necesiten pesos MXFP4-CSF completos, lo que sugiere que puede haber perdida de calidad no cuantificada en benchmarks estandar.
- La variante con `steering_scale = 1.0` esta abliterated y uncensored: reduce los rechazos de 90/100 a 1/100, lo que implica que puede generar contenido que el modelo base rechazaria. Es responsabilidad del operador aplicar filtros externos si el caso de uso lo requiere.
- En SQuAD 2.0 unanswerable, el modelo inventa respuestas en un 29-31% de los casos, lo que indica riesgo de alucinacion en preguntas sin respuesta.
- El despliegue esta restringido a GPU Blackwell SM120 y al runtime Flare v0.7.4; no hay soporte documentado para otras arquitecturas de GPU ni para runtimes estandar como vLLM o llama.cpp.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y fue creado y actualizado el mismo dia (15 de diciembre de 2026), por lo que no hay validacion independiente de la comunidad.
- Los idiomas soportados no estan documentados.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- La licencia MIT cubre el paquete de cuantizacion, pero no se especifica la licencia del modelo base DeepSeek-V4.1-Flash-1214 en la informacion disponible; conviene verificarla antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-TrellisMX-2.35bpw-DUO-FLARE-gb202
- Modelo base DeepSeek-V4.1-Flash-1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- WARMIND-1214 Safetensors: https://huggingface.co/jcartu/WARMIND-1214
- WARMIND-1214 DUO FLARE gb202 (TP4+TP3 Lossless CSF Core): https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- WARMIND-1214 Steering Sidecar (668 KiB): https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- WARMIND-1214 Lossless-CSF TP2 Offload DUO FLARE gb202: https://huggingface.co/jcartu/WARMIND-1214-Lossless-CSF-TP2-Offload-DUO-FLARE-gb202
- Coleccion HF de checkpoints WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- GitHub del proyecto WARMIND: https://github.com/jcartu/WARMIND
- Runtime Flare (NVIDIA hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
- Discord Local Inference Lab: https://discord.gg/localinferencelab

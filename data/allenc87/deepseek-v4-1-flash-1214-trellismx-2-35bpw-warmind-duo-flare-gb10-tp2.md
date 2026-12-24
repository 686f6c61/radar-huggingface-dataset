# allenc87/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-WARMIND-DUO-FLARE-GB10-TP2

## Resumen

DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-WARMIND-DUO-FLARE-GB10-TP2 es un checkpoint cuantizado de tipo runtime core publicado por el usuario allenc87 sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. No es un modelo entrenado desde cero, sino un artefacto de despliegue empaquetado para el runtime NVIDIA Hyperflare/Flare con paralelismo tensorial TP=2 sobre dos nodos NVIDIA DGX Spark / GB10 (SM121, 128 GB de memoria unificada por nodo) conectados mediante ConnectX-7 RoCEv2. El pipeline declarado es image-text-to-text, por lo que el modelo subyacente es multimodal con capacidad de vision.

El checkpoint aplica una cuantizacion Hybrid TrellisMX de 2,35 bits por peso (pure {k2, k3, k4}, QAD v5, con 201,3 millones de tokens de calibracion y 2-Wave Hybrid) sobre los pesos del modelo base, e incorpora un sidecar de steering de 668,1 KiB denominado WARMIND-1214 que permite alternar por peticion HTTP entre el modelo base sin deriva (steering_scale = 0.0) y el modo steered (steering_scale = 1.0) dentro del mismo lote de decodificacion en GPU. Su relevancia practica es que demuestra un despliegue multimodal de contexto largo (1.048.576 tokens) en hardware de escritorio de gama alta (dos DGX Spark), con arranque en cache caliente de unos 33 segundos y 284,5 tokens/s en concurrencia mixta C=16.

El repositorio ocupa 395,5 GB y esta firmado por el publicador con Ed25519. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base DeepSeek-V4.1-Flash-1214 (MoE con MLA y modulo Engram segun la model card); empaquetado como runtime core Hyperflare/Flare con TP=2 |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (con `--packed-prefill` desactivado) |
| Tipos de cuantizacion | Hybrid TrellisMX 2,35 bpw pure {k2, k3, k4} (k2=10.781, p25=0, k3=3.782, k4=797), escalas de experto CSF, cabeza draft NVFP4, cabeza Markov FP8, MLA en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (runtime core Flare; libreria `flare`) |

## Arquitectura y entrenamiento

El artefacto no describe un entrenamiento propio, sino una cadena de cuantizacion y empaquetado. El modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 se cuantiza a 2,35 bits por peso mediante Hybrid TrellisMX en su revision v5, con un proceso QAD (quantization-aware distillation) de 201,3 millones de tokens y esquema 2-Wave Hybrid. La model card menciona que los pesos MoE y Engram del modelo base permanecen intactos cuando el steering esta desactivado. Se usa una cabeza draft NVFP4 para decodificacion especulativa MTP-only (DSpark) con 5 tokens draft, capacidad especulativa de 96 y presupuesto de grafo de 64, ademas de verificacion adaptativa. La atencion MLA se mantiene en BF16 y las escalas de experto se comprimen con CSF.

El sidecar WARMIND-1214 (warmind-1214-steering.safetensors, 668,1 KiB, SHA-256 eef3a7cb1d606a58d311ce4ec611592b12ca3ad417dbf4ea783d009582c21b3f) aplica steering sobre 33 capas (L4..L36). El runtime permite fijar `core_parameters.steering_scale` a 0.0 o 1.0 por peticion, con aislamiento de cache de prefijo mediante salado de parametros y un clamp 1.5 -> 1.0 documentado. El perfil de ejecucion incluye `--row-shard-prefill`, `--row-shard-attention`, `--vocabulary-parallel-sampling`, concurrencia maxima 16, chunk de prefill 8192, concurrencia de imagen 4, `--prompt-logprobs` con 4 grafos `scored_prefill` y una huella fija de 91,48 GiB de GPU por rango (385,1 MiB de host mapeado, 116 grafos, 8.572 kernels en 3.453 modulos). La cache KV admite 9.014.784 tokens (70.428 paginas) con `--memory-limit=-6GiB` y una cache de filas Engram de 2G respaldada en disco.

## Capacidades

- Generacion de texto multimodal: el pipeline es image-text-to-text, con soporte de vision declarado en los tags.
- Contexto muy largo: hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Decodificacion especulativa MTP-only (DSpark) con 5 tokens draft y verificacion adaptativa.
- Prompt logprobs: soporte de `/v1/completions` con `echo=true` y `logprobs=1` mediante grafos `scored_prefill`.
- Steering por peticion: modo base (steering_scale = 0.0) y modo WARMIND (steering_scale = 1.0) seleccionables por HTTP en el mismo lote de decodificacion.
- Concurrencia mixta: hasta C=16 con escalas de steering intercaladas y paridad de top-logprob por escala.
- Servidor HTTP compatible con API de tipo OpenAI (`/v1/completions`) y alias `warmind-gateway`.
- Capacidades de razonamiento, codigo, matematicas, tool calling y agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar hasta 1.048.576 tokens de contexto, lo que permite introducir contratos, informes o expedientes completos junto con capturas o escaneos y hacer preguntas sobre ellos sin trocear el material.
- Asistente multimodal en intranet con dos DGX Spark: el despliegue TP=2 sobre dos GB10 con 91,48 GiB por rango y arranque en cache caliente de unos 33 segundos encaja en un laboratorio o departamento que quiera servir un modelo multimodal sin depender de la nube.
- Evaluacion A/B de comportamientos mediante steering: al poder fijar steering_scale a 0.0 o 1.0 por peticion en el mismo lote, se pueden comparar respuestas base y steered con la misma cache de prefijo y medir diferencias de logprob de forma controlada.
- Generacion con logprobs para filtrado y puntuacion: el soporte de `--prompt-logprobs` con grafos `scored_prefill` permite obtener probabilidades por token en `/v1/completions`, util para re-ranking, deteccion de incertidumbre o evaluacion de calidad.
- Servicio de inferencia concurrente para equipos pequenos: con C=16 y 284,5 tokens/s en concurrencia mixta, el despliegue puede atender a varios usuarios simultaneos en tareas de preguntas y respuestas sobre imagenes y texto.
- Integracion en pipelines de vision por computador con lenguaje natural: el pipeline image-text-to-text permite describir, clasificar o extraer informacion de imagenes dentro de flujos automatizados que necesiten texto estructurado.
- Reproduccion de benchmarks en hardware local: el checkpoint esta verificado en SparkModelBench (#1 en TP=2, 256 GB Class, SparkIndex 76,50, fidelidad 20,0/20,0), lo que lo hace util como referencia reproducible para comparar configuraciones de cuantizacion.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| SparkModelBench SparkIndex | 76,50 | TP=2, clase 256 GB, posicion #1 |
| SparkModelBench fidelidad | 20,0/20,0 | Sin insignias de perdida o incompleto |
| Verificacion WARMIND (`tools/verify.py --expect-duo`) | 5/5 PASS | Deriva de repetibilidad 0,000000 a escala 0.0 |
| Paridad de top-logprob intercalada | 8/8 | Escalas 0.0 y 1.0 concurrentes |
| Throughput en concurrencia mixta C=16 | 284,5 tok/s | 8 peticiones a 0.0 y 8 a 1.0 |
| Arranque en cache caliente | ~33 s | Dos nodos |
| Cache KV | 9.014.784 tokens (70.428 paginas) | Con `--memory-limit=-6GiB` y cache Engram de 2G en disco |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: huella fija de 91,48 GiB de GPU por rango en TP=2, es decir, aproximadamente 91,48 GiB por cada uno de los dos nodos GB10, mas 385,1 MiB de host mapeado.
- GPU recomendadas: 2× NVIDIA GB10 (SM121, DGX Spark o ASUS Ascent GX10) con 128 GB de memoria unificada cada uno y ConnectX-7 RoCEv2 de doble rail con MTU 9000.
- No cabe en GPU de consumo convencional (RTX 4090, etc.) segun los requisitos declarados; el despliegue esta disenado para el par de GB10.
- Opciones de despliegue: runtime oficial `flare >= v0.7.5` con `flare orbit run --cluster sparks`, sin necesidad de compilacion personalizada. Se mencionan `hyperflare-inference`, `hyperflare-recipes`, `flashinfer`, `torch 2.14.1+cu132`, `triton 3.8.0` y `CUDA 13.2` como pila upstream.
- Latencia y throughput: 284,5 tokens/s en concurrencia mixta C=16; arranque en cache caliente de unos 33 segundos. No se detallan latencias por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-WARMIND-DUO-FLARE-GB10-TP2 | No disponible | 1.048.576 | Hybrid TrellisMX 2,35 bpw | MIT | Hugging Face (allenc87) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | No disponible (modelo base) | No disponible | Hugging Face |
| local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE | No disponible | No disponible | Hybrid TrellisMX 2,35 bpw | No disponible | Hugging Face |
| jcartu/WARMIND-1214-Steering-Sidecar | 668,1 KiB (sidecar) | No aplica | No aplica | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de parametros de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la relacion de dependencia entre ellos.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el; la unica cifra de memoria fiable es la huella declarada de 91,48 GiB por rango.
- El despliegue esta ligado a hardware y runtime concretos (2× GB10 SM121, `flare >= v0.7.5`, ConnectX-7 RoCEv2); no hay garantia de funcionamiento en otras configuraciones.
- No se han publicado datos sobre sesgos, idiomas soportados ni evaluaciones de alucinacion.
- El modo WARMIND modifica el comportamiento del modelo mediante steering; su uso en produccion requiere validar que el clamp 1.5 -> 1.0 y el salado de cache de prefijo se comportan como se espera en el caso de uso concreto.
- El repositorio ocupa 395,5 GB, lo que implica requisitos de almacenamiento y transferencia considerables.
- La licencia MIT se declara en el repositorio, pero no se detallan restricciones adicionales del modelo base ni de los componentes derivados.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/allenc87/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-WARMIND-DUO-FLARE-GB10-TP2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint TrellisMX de referencia: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Runtime Hyperflare/Flare: https://github.com/NVIDIA/hyperflare-inference
- SparkModelBench: https://enntity.github.io/sparkmodelbench/
- Pull request flashinfer #540: https://github.com/local-inference-lab/flashinfer/pull/540
- Pull request flashinfer #556: https://github.com/local-inference-lab/flashinfer/pull/556
- Pull request hyperflare-inference #1146: https://github.com/NVIDIA/hyperflare-inference/pull/1146
- Pull requests hyperflare-recipes #459, #475, #476, #478, #483 y #516: https://github.com/local-inference-lab/hyperflare-recipes/pull/459

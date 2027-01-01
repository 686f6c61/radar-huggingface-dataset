# halt95/Swift1.5-Qwen3.8-Flash-Next-W4A16-Merlin

## Resumen

Swift1.5-Qwen3.8-Flash-Next-W4A16-Merlin es una cuantizacion W4A16 del modelo Swift 1.5 (ukisai/Swift1.5-Qwen3.8-Flash-Next), un post-entrenamiento de Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) de 125.000 millones de parametros con 6.000 millones activos por token y capacidad de vision. Lo publica el usuario halt95 y esta pensado para servir el modelo completo, con su ventana de 262.144 tokens, en cuatro GPU de 24 GB mediante el motor de inferencia Merlin 3.0.3.4. El checkpoint ocupa aproximadamente 115 GiB, con los expertos enrutados cuantizados a INT4 con granularidad de grupo 128 (generados con Intel AutoRound).

La relevancia del lanzamiento esta en el objetivo de despliegue: un MoE de 125.000 millones de parametros con vision y contexto largo de 262K funcionando en hardware Ampere de consumo/prosumer (RTX 3090, sm86), con decodificacion especulativa MTP, cache KV en FP8 y una tabla de embeddings N-gram de 51.000 millones de parametros en FP8 que reside en RAM del host. El repositorio de Hugging Face tiene un tamano de 123,8 GB y se distribuye en formato safetensors con tensores comprimidos (compressed-tensors), orientado a vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) con atencion hibrida: capas Gated DeltaNet y capas de atencion completa QSA; torre de vision; capa MTP |
| Parametros totales | 125.000 millones (aproximadamente) |
| Parametros activos | 6.000 millones por token |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | W4A16: INT4 g128 en expertos enrutados (512 por capa, 123B parametros), INT8 por canal en proyecciones QKV/Z y salida de Gated DeltaNet, FP8 para la tabla de embeddings N-gram, FP8 para cache KV; BF16 en el resto |
| Idiomas soportados | Ingles (en) |
| Licencia | swift-open-license-1.0 (Swift Open License 1.0 y Qwen Community License 1.0) |
| Formato de pesos | safetensors (compressed-tensors), libreria vllm |

## Arquitectura y entrenamiento

El modelo es un MoE de 125.000 millones de parametros con 6.000 millones activos, con 512 expertos enrutados por capa (123B parametros en total en los expertos) y una arquitectura hibrida que combina capas Gated DeltaNet (36 de las 48 capas) con capas de atencion completa QSA. Incluye una torre de vision para entrada image-text-to-text, una capa MTP para decodificacion especulativa y una tabla de embeddings N-gram de 51.000 millones de parametros que el motor Merlin mantiene en RAM del host durante el servicio.

El checkpoint es una cuantizacion W4A16 del post-entrenamiento Swift 1.5 de UkisAI sobre Qwen3.8-Flash-Next, descrito como post-entrenamiento de razonamiento eficiente. Los expertos enrutados, incluida la capa MTP, estan cuantizados a INT4 con AutoRound de Intel; las proyecciones de Gated DeltaNet (36 capas) a INT8 por canal; la tabla N-gram a FP8; y las capas de atencion completa, expertos compartidos, routers, embeddings, lm_head (tambien la cabeza de borrador), normas, torre de vision y el resto de capas MTP permanecen en BF16. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento y conversacion multi-turno; el modelo sigue el formato conversacional.
- Entrada image-text-to-text: procesa imagenes combinadas con texto (torre de vision).
- Contexto largo de hasta 262.144 tokens, con cache KV en FP8.
- Modo de razonamiento (thinking) con nivel de esfuerzo configurable ("medium effort" en la configuracion de benchmark).
- Decodificacion especulativa mediante capa MTP.
- Soporte de function calling / tool calling y patrones de agente: no disponible explicitamente en la model card.
- Capacidades multilingues: unicamente ingles declarado en language.
- Atencion con Gated DeltaNet hibrida: procesamiento de secuencias largas con menor coste que una atencion densa completa.

## Casos de uso

- Analisis de documentos extensos: con 262K tokens de contexto, el modelo puede ingerir manuales tecnicos o contratos completos (decenas de miles de tokens) y responder preguntas con citas sobre el contenido, sin fragmentacion previa.
- Asistentes con vision para soporte tecnico: anotacion de capturas de pantalla, facturas o diagramas en un flujo image-text-to-text, integrable en agentes que alternan lectura de imagenes y respuesta textual.
- Razonamiento sobre bases de codigo: el contexto largo permite cargar multiples ficheros de un repositorio y mantener conversaciones de depuracion multi-turno; el modo thinking sirve para tareas de planificacion.
- Servicio de inferencia en clúster de consumo: despliegue en 4x RTX 3090 con Merlin para equipos que no tienen acceso a A100/H100, con 690 tok/s agregados en 8 peticiones concurrentes segun la bench card.
- Pipelines de generacion aumentada (RAG): cache KV de 980.346 tokens en 4x RTX 3090 permite servir tres sesiones simultaneas con prompts de hasta 100K tokens a 8.582 tok/s de prefill.
- Agentes multi-paso: la combinacion de modo thinking, MTP y contexto largo es adecuada para bucles de planificacion-ejecucion en tareas de automatizacion de software.
- Evaluacion de modelos cuantizados: el checkpoint sirve como referencia para comparar precision INT4/INT8/FP8 frente a BF16 en un MoE de 125B con vision.

## Benchmarks y rendimiento

Datos publicados en la model card (motor Merlin 3.0.3.4, thinking activado, esfuerzo medio):

| Metricas | 4x RTX 3090 |
|---|---|
| Decodificacion, un flujo (4K / 262K) | 195 / 178 tok/s |
| Decodificacion, 8 peticiones concurrentes (16K cada una) | 690 tok/s |
| Prefill (prompt de 100K) | 8.582 tok/s |
| Contexto maximo | 262K |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: el checkpoint ocupa aproximadamente 115 GiB en total, distribuido en 4 GPU de 24 GB (96 GB de VRAM agregada). La tabla de embeddings N-gram (51B parametros, FP8) reside en RAM del host.
- GPU recomendadas por el autor: 4x RTX 3090 (24 GB, Ampere/sm86), probado; 4x RTX 4090 (24 GB), no probado en la version 3.0.3.4.
- RAM del host: 96 GiB minimos; disco: aproximadamente 115 GiB mas el motor y caches.
- No cabe en una sola GPU de consumo; requiere el cluster de cuatro GPU indicado.
- Despliegue: motor Merlin 3.0.3.4 (script setup.sh --model swift1.5, servidor compatible con OpenAI en 127.0.0.1:8000). El repositorio se etiqueta como libreria vllm; no se documentan rutas de despliegue con llama.cpp u Ollama.
- Latencia y throughput: 195 tok/s en decodificacion de un solo flujo a 4K y 178 tok/s a 262K; 690 tok/s agregados con 8 peticiones concurrentes; 8.582 tok/s de prefill en prompt de 100K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Despliegue observado |
|---|---|---|---|---|---|
| Swift1.5-Qwen3.8-Flash-Next-W4A16-Merlin | 125B totales / 6B activos | 262K | Si | Swift Open 1.0 + Qwen Community 1.0 | Merlin; 4x RTX 3090, ~115 GiB |
| ukisai/Swift1.5-Qwen3.8-Flash-Next (base) | 125B / 6B activos (según el modelo) | no disponible | Si | no disponible | no disponible |
| halt95/Qwen3.8-Flash-Next-W4A16-Merlin (base de merge) | Qwen3.8-Flash-Next: 125B / 6B activos | no disponible | Si | no disponible | Merlin, segun tags del repo |
| Intel/Qwen3.8-Flash-Next-W4A16-AutoRound (referencia de cuantizacion) | 125B / 6B activos (modelo base) | no disponible | Si | no disponible | no disponible |
| RadixArk/Qwen3.8-Flash-Next-NVFP4 (referencia FP8/FP4) | 125B / 6B activos (modelo base) | no disponible | Si | no disponible | no disponible |

Las alternativas listadas son los modelos base y las referencias de cuantizacion enlazadas en la model card; no hay datos de benchmarks comparativos disponibles.

## Limitaciones y advertencias

- Solo se declara ingles; no hay evidencia de soporte multilingue en este checkpoint.
- El modelo es una cuantizacion W4A16 (INT4 en expertos): la model card no publica la perdida de precision frente al modelo BF16.
- El despliegue depende del motor Merlin 3.0.3.4 y de un recipe especifico; no es un camino estandar vLLM pese a la etiqueta de libreria.
- Requiere 96 GiB de RAM del host y 4 GPU de 24 GB; el 4x RTX 4090 esta sin probar.
- Licencia compuesta Swift Open License 1.0 y Qwen Community License 1.0: revisar restricciones comerciales antes de usar en produccion.
- Modelo derivado por cuantizacion y merge: hereda los sesgos y riesgos de alucinacion del post-entrenamiento Swift 1.5 sobre Qwen3.8-Flash-Next, no documentados en la model card.
- Cifras de decodificacion a 262K de versiones anteriores se leyeron demasiado alto por aproximadamente un 14 % segun la propia model card; usar solo las cifras de la bench card de 2026-12-30.
- Descargas bajas a la fecha de actualizacion (122 descargas, 5 likes): ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halt95/Swift1.5-Qwen3.8-Flash-Next-W4A16-Merlin
- Modelo base Swift 1.5: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Modelo base de merge: https://huggingface.co/halt95/Qwen3.8-Flash-Next-W4A16-Merlin
- Intel AutoRound W4A16: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- RadixArk NVFP4: https://huggingface.co/RadixArk/Qwen3.8-Flash-Next-NVFP4
- Merlin engine: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/benchmarks/2026-12-30/Swift1.5-BENCH-CARD.md
- Changelog: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/merlin/hardware-matrix.md
- Licencia: https://huggingface.co/halt95/Swift1.5-Qwen3.8-Flash-Next-W4A16-Merlin/blob/main/LICENSE

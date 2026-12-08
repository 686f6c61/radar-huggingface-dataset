# Arepse/Qwen3.8-Flash-Next-FP8-BFLA

## Resumen

Qwen3.8-Flash-Next-FP8-BFLA es un repositorio de despliegue publicado por el usuario Arepse que empaqueta los pesos oficiales de Qwen/Qwen3.8-Flash-Next-FP8 (modelo de Qwen, en cuantizacion FP8) junto con un launcher de vLLM modificado. No se trata de un modelo nuevo entrenado por Arepse, sino de una configuracion de inferencia que sustituye el prefill denso por Block-Filtered Long-Context Attention (BFLA), un operador de atencion dispersa por bloques, manteniendo la decodificacion con la atencion dispersa nativa de Qwen (QSA). El autor declara que el launcher carga un operador BFLA precompilado desde el Hub de Hugging Face.

El interes practico del repositorio esta en el rendimiento en ventanas de contexto muy largas: con una ventana de 1.000.000 de tokens y factor YaRN 4x, el autor reporta un TTFT medio de 7,432 s con BFLA frente a 18,557 s con prefill denso FA3, es decir, una mejora de 2,50x en tiempo hasta el primer token, con una precision en LongBench-v2 practicamente identica (58,05% frente a 58,25%). Es relevante para equipos que ya operan Qwen3.8-Flash-Next-FP8 en produccion y necesitan reducir el coste de prefill en cargas de contexto largo sin reentrenar ni cambiar de modelo base.

La informacion disponible es escasa en cuanto a especificaciones del modelo subyacente: la model card no detalla numero de parametros, composicion del dataset ni idiomas soportados, y se limita a describir el launcher, la configuracion de servicio y los resultados de evaluacion. Todo lo relativo al modelo base debe consultarse en el repositorio oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion dispersa nativa (Qwen Sparse Attention, QSA) en decodificacion; prefill con Block-Filtered Long-Context Attention (BFLA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens con 4x YaRN |
| Tipos de cuantizacion | FP8 (pesos del checkpoint base) |
| Idiomas soportados | no disponible |
| Licencia | Launcher: Apache License 2.0; pesos del modelo: Qwen Community License 1.0 |
| Formato de pesos | Pesos del modelo base Qwen3.8-Flash-Next-FP8 (formato exacto no especificado en la model card); operador BFLA precompilado distribuido como kernel en el Hub |
| Entrada | Texto |
| Paralelismo tensorial | 2 (TP=2) |
| Prefill por chunk | 16.384 tokens por paso del planificador |
| Peticiones concurrentes | Hasta 4 |
| Cache de prefijo automatica | Activada |
| Presupuesto de seleccion BFLA | Ratio-K de 1/3, minimo 2.048 y maximo 32.768 tokens |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next-FP8, del que la model card no aporta detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se describe es la arquitectura de atencion: Qwen emplea QSA (Qwen Sparse Attention) de forma nativa durante la decodificacion, y este launcher anade BFLA en la fase de prefill. BFLA filtra bloques de atencion antes de calcular el producto completo, con un presupuesto de seleccion controlado por el parametro Ratio-K (1/3 del total, con un minimo de 2.048 y un maximo de 32.768 tokens seleccionados). El objetivo es evitar que el coste cuadratico del prefill sobre ventanas de un millon de tokens domine la latencia.

El launcher esta implementado sobre vLLM y carga el operador BFLA precompilado desde el Hub (kernels/Arepse/bfla). Requiere Linux x86-64, Python 3.12, dos GPU NVIDIA H200 y driver y toolkit compatibles con CUDA 13.0. La extension de contexto a 1M tokens se consigue con 4x YaRN sobre la ventana nativa del modelo base. No se documentan innovaciones adicionales como decodificacion especulativa ni modos de razonamiento extendido mas alla del parametro enable_thinking que expone la API compatible con OpenAI.

## Capacidades

- Generacion de texto e instrucciones via API compatible con OpenAI (endpoint /v1/chat/completions).
- Procesamiento de contexto muy largo: hasta 1.000.000 de tokens con 4x YaRN, orientado a tareas de recuperacion y razonamiento sobre documentos extensos.
- Razonamiento con modo thinking controlable mediante chat_template_kwargs (enable_thinking), segun el ejemplo de la model card.
- Evaluacion en tareas de agente y uso de terminal: el autor reporta resultados en DeepSWE 1.1 y Terminal Bench 2.1, lo que indica capacidad para tareas multi-paso de ingenieria de software y ejecucion en terminal.
- Cache de prefijo automatica para reutilizar contexto entre peticiones concurrentes.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio y otras modalidades: no disponibles; la model card declara entrada solo de texto.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un arbol de codigo extenso y responder preguntas sobre dependencias y arquitectura; BFLA reduce el coste de prefill, que es el cuello de botella en este escenario.
- Revision de documentacion legal o contractual: carga de expedientes completos de cientos de miles de tokens en una sola peticion, con cache de prefijo para reutilizar el mismo expediente en preguntas sucesivas.
- Agentes de ingenieria de software: los resultados reportados en DeepSWE 1.1 (57,52% pass@1) y Terminal Bench 2.1 (87,64% pass@1) lo sitúan como candidato para pipelines de resolucion automatica de issues y tareas de terminal.
- Asistentes sobre bases de conocimiento internas: el cache de prefijo automatica permite mantener un corpus fijo precargado y atender hasta cuatro peticiones concurrentes con baja latencia de primer token.
- Investigacion sobre atencion dispersa: el repositorio sirve como banco de pruebas reproducible para comparar BFLA frente a prefill denso FA3 y frente a QSA nativa en ventanas de 1M tokens.
- Procesamiento por lotes de documentos largos: con chunked prefill de 16.384 tokens y TP=2 sobre dos H200, se puede dimensionar un servicio de resumen o extraccion sobre lotes de informes extensos.
- Evaluacion comparativa de infraestructura: util para medir TTFT y throughput en H200 con CUDA 13.0 antes de comprometer una plataforma de serving a gran escala.

## Benchmarks y rendimiento

Resultados reportados por el autor con ventana de 1M tokens y decodificacion QSA nativa en todos los casos:

| Benchmark | BFLA | QSA nativa |
|---|---:|---:|
| LongBench-v2 accuracy | 58,05% (292/503) | 58,25% (293/503) |
| LongBench-v2 TTFT medio | 7,432 s | 7,491 s |
| DeepSWE 1.1 pass@1 | 57,52% (65/113) | 58,41% (66/113) |
| Terminal Bench 2.1 pass@1 | 87,64% (78/89) | 84,27% (75/89) |
| Prefill denso FA3, TTFT medio (referencia) | 18,557 s | no aplica |

Condiciones declaradas: LongBench-v2 con una unica peticion activa y cache de prefijo desactivada; los benchmarks de agente con cache de prefijo activada y hasta cuatro tareas concurrentes. La comparacion con FA3 denso da una mejora de 2,50x en TTFT para BFLA. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar del modelo base.

## Requisitos de hardware

- GPU: dos NVIDIA H200 en tensor parallelism 2, segun la configuracion oficial del launcher.
- Sistema: Linux x86-64, Python 3.12, driver y toolkit compatibles con CUDA 13.0.
- VRAM estimada: no disponible de forma explicita; el requisito practico es el de los pesos FP8 del modelo base repartidos entre dos H200 (141 GB por GPU en H200 SXM), mas cache KV para ventanas de hasta 1M tokens.
- GPU de consumo: no cabe en GPU de consumo con la configuracion descrita; la model card no contempla alternativas de una sola GPU ni cuantizaciones de 4 bits.
- Opciones de despliegue: vLLM a traves del launcher serve.sh incluido; el operador BFLA se descarga precompilado desde el Hub. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Throughput y latencia: TTFT medio de 7,432 s en LongBench-v2 con 1M tokens y una peticion activa; hasta 4 peticiones concurrentes en cargas de agente. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de atencion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8-BFLA (este) | no disponible | 1M (4x YaRN) | BFLA en prefill + QSA en decodificacion | Launcher Apache 2.0; pesos Qwen Community License 1.0 | Hub de Hugging Face, launcher vLLM |
| Qwen3.8-Flash-Next-FP8 (base) | no disponible | no disponible en la informacion | QSA nativa | Qwen Community License 1.0 | Hub de Hugging Face |
| Prefill denso FA3 sobre el mismo modelo | no disponible | 1M | Atencion densa | Qwen Community License 1.0 | Referencia de evaluacion del autor |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otras familias de modelos de contexto largo (por ejemplo, variantes de Llama, Mistral o DeepSeek) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto reciente y sin validacion independiente de la comunidad.
- Los benchmarks los reporta el propio autor del launcher, no un tercero; deben tratarse como indicativos hasta que se repliquen.
- El launcher esta atado a hardware concreto (dos H200) y a CUDA 13.0; no hay soporte documentado para otras GPU ni para versiones anteriores de CUDA.
- La licencia de los pesos es Qwen Community License 1.0, con posibles restricciones para uso comercial que deben revisarse antes de desplegar en produccion; el launcher por si solo es Apache 2.0.
- La model card no documenta sesgos, tasas de alucinacion ni cobertura idiomatica; no hay informacion para evaluar estos riesgos.
- El contexto de 1M tokens depende de 4x YaRN; la degradacion de calidad mas alla de la ventana nativa no esta cuantificada en la informacion disponible.
- El presupuesto de seleccion BFLA (Ratio-K 1/3, maximo 32.768 tokens) implica descartar bloques de atencion; el autor reporta una caida de 0,2 puntos en LongBench-v2 y de 0,89 puntos en DeepSWE 1.1, pero no se analiza el impacto en otros dominios.
- Solo entrada de texto; no hay soporte de vision ni audio.
- No se especifican requisitos de VRAM ni limites de concurrencia mas alla de 4 peticiones, lo que dificulta dimensionar un despliegue sin pruebas propias.

## Enlaces

- Repositorio del launcher: https://huggingface.co/Arepse/Qwen3.8-Flash-Next-FP8-BFLA
- Pesos del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Licencia de los pesos: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/236dfdf285828023ca3bcd3f37366c58a3469b13/LICENSE
- Repositorio BFLA: https://github.com/Alicewithrabbit/BFLA
- Protocolos de evaluacion: https://github.com/Alicewithrabbit/BFLA#evaluation-with-a-1m-token-context-window
- Paper: https://arxiv.org/abs/2605.12193
- Operador BFLA precompilado: https://huggingface.co/kernels/Arepse/bfla

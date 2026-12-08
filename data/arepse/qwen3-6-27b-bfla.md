# Arepse/Qwen3.6-27B-BFLA

## Resumen

Qwen3.6-27B-BFLA es una distribucion de servicio del modelo Qwen3.6-27B de Alibaba Qwen, publicada por el usuario Arepse, que sustituye el mecanismo de atencion densa en las capas de atencion global durante la fase de prefill por Block-Filtered Long-Context Attention (BFLA), un operador de atencion dispersa descrito en el paper arXiv:2605.12193. No se trata de un reentrenamiento ni de un fine-tune de pesos: el repositorio reutiliza los pesos originales del modelo base y aporta un launcher de vLLM junto con un kernel precompilado alojado en Hugging Face Hub.

El objetivo es reducir el coste de prefill en contextos largos (hasta 131.072 tokens) manteniendo practicamente intacta la precision. Segun los datos de la model card, BFLA logra un ahorro de tiempo hasta el primer token (TTFT) de 1,244x a 128K frente a FlashAttention-3 densa, con una caida de precision marginal en las suites de evaluacion de contexto largo.

Es relevante para equipos que ya sirven Qwen3.6-27B y necesitan abaratar la latencia de prompts muy largos sin cambiar de modelo ni de licencia: el launcher se distribuye bajo Apache 2.0 y el modelo base conserva su propia licencia upstream. La contrapartida es una dependencia fuerte de hardware SM90 (Hopper) y de un stack CUDA 13.0 concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion global y capas de red delta con compuerta (gated delta network); prefill con atencion dispersa BFLA en capas globales |
| Parametros totales | no disponible (heredados de Qwen3.6-27B; el nombre sugiere 27B, sin confirmacion en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16 para pesos y cache KV; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (launcher); licencia del modelo base segun su model card upstream |
| Formato de pesos | pesos del modelo base (repositorio Qwen/Qwen3.6-27B); kernel BFLA precompilado distribuido aparte |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica los pesos: carga los pesos originales de Qwen3.6-27B fijados a una revision concreta y los sirve con vLLM. La innovacion esta en el plano del runtime. En las capas de atencion global, durante el prefill, se aplica BFLA, un esquema de atencion dispersa por bloques con un presupuesto de seleccion tipo Ratio-K de 1/3, con minimo de 2.048 y maximo de 32.768 tokens seleccionados. La decodificacion y la atencion nativa siguen usando FlashAttention-3, y las capas de red delta con compuerta se conservan intactas.

El launcher configura prefill por trozos de 16.384 tokens por paso del planificador, hasta 4 peticiones concurrentes, cache de prefijos automatica y paralelismo tensorial configurable (1 GPU por defecto, TP_SIZE=2 para dos GPU). El kernel BFLA se descarga precompilado desde Hugging Face Hub (kernels/Arepse/bfla). No se documentan en la informacion proporcionada datos sobre volumen de entrenamiento, composicion del dataset ni etapas de RLHF o DPO, ya que corresponden al modelo base y no a esta distribucion.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Qwen3.6-27B, con modo de pensamiento activable o desactivable mediante chat_template_kwargs (enable_thinking).
- Procesamiento de contexto largo de hasta 131.072 tokens, con atencion dispersa en prefill para abaratar prompts extensos.
- Servicio compatible con la API OpenAI de chat completions a traves de vLLM.
- Cache de prefijos automatica, util para system prompts repetidos y conversaciones multi-turno.
- Paralelismo tensorial para repartir el modelo en varias GPU.
- Capacidades especificas del modelo base (codigo, matematicas, tool calling, multilingue) no detalladas en la informacion proporcionada.
- Entrada exclusivamente de texto segun la configuracion de servicio documentada.

## Casos de uso

- Analisis de documentos extensos: informes, contratos o expedientes de decenas de miles de tokens que caben en la ventana de 131.072 tokens; BFLA reduce el TTFT en prefill largo (1,244x a 128K segun la model card), lo que mejora la percepcion de respuesta en lecturas largas.
- Asistentes sobre base de codigo: indexar repositorios o modulos grandes en un solo prompt y responder preguntas sobre ellos, aprovechando la cache de prefijos para reutilizar el contexto entre consultas.
- Resumen y extraccion de informacion en pipelines batch: procesar lotes de documentos largos con hasta 4 peticiones concurrentes y prefill troceado de 16.384 tokens, manteniendo precision cercana a la atencion densa (96,76 frente a 96,96 en RULER).
- Chat de atencion al cliente con historial largo: la ventana de 131K y la cache de prefijos permiten conservar conversaciones multi-turno extensas sin reencolar todo el historial en cada turno.
- RAG sobre corpus voluminosos: inyectar muchos fragmentos recuperados en un unico prompt y reducir el coste de prefill frente a atencion densa, con una perdida de precision medida muy pequena en LongBench-v2 (53,48% frente a 54,01%).
- Evaluacion de contexto largo en investigacion: banco de pruebas para comparar estrategias de atencion dispersa (BFLA, FlashPrefill V2, densa) sobre las suites RULER, InfiniteBench y LongBench-v2 con el mismo modelo base.
- Servicio interno de inferencia con vLLM: desplegar Qwen3.6-27B en infraestructura Hopper existente con un launcher reproducible y paralelismo tensorial configurable.

## Benchmarks y rendimiento

Resultados de la model card, extraidos del paper BFLA (tablas 1, 2, 3, 5, 6 y 7). LongBench-v2: 503 preguntas, tres ejecuciones, una peticion activa, prefill sin trocear y salida limitada a 2.048 tokens.

| Metodo de prefill | LongBench-v2 (precision) | TTFT medio (s) |
|---|---:|---:|
| Densa (FlashAttention-3) | 54,01% | 10,043 |
| FlashPrefill V2 | 51,29% | 7,465 |
| BFLA | 53,48% | 8,204 |

| Metodo de prefill | RULER (media 13 tareas, 32K/64K/128K) | Aceleracion TTFT a 128K | Aceleracion E2E a 128K |
|---|---:|---:|---:|
| Densa (FA3) | 96,96 | 1,000x | 1,000x |
| FlashPrefill V2 | 93,10 | 1,397x | 1,383x |
| BFLA | 96,76 | 1,244x | 1,235x |

| Metodo de prefill | InfiniteBench (media 12 tareas) | Aceleracion TTFT | Aceleracion E2E |
|---|---:|---:|---:|
| Densa (FA3) | 57,52 | 1,000x | 1,000x |
| FlashPrefill V2 | 56,96 | 1,368x | 1,211x |
| BFLA | 57,56 | 1,229x | 1,133x |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para esta distribucion.

## Requisitos de hardware

- GPU SM90 (Hopper: H100, H200) con memoria suficiente para servir en BF16; el modelo base es de aproximadamente 27B parametros, por lo que se requiere un margen amplio de VRAM para pesos y cache KV.
- Entorno Linux x86-64, Python 3.12, driver y toolkit compatibles con CUDA 13.0.
- Paralelismo tensorial opcional con TP_SIZE=2 para repartir el modelo entre dos GPU.
- No se documenta soporte para GPU de consumo (RTX 4090, etc.) ni para cuantizaciones de 4 u 8 bits; el servicio esta pensado para BF16 en Hopper.
- Despliegue mediante el launcher serve.sh incluido, que instala dependencias con --install y arranca vLLM; variables HOST, PORT, MODEL_DIR y CUDA_VISIBLE_DEVICES configurables.
- Throughput y latencia: los unicos datos publicados son las aceleraciones de TTFT y E2E frente a prefill denso (1,244x y 1,235x a 128K en RULER); no se documentan tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de contexto largo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arepse/Qwen3.6-27B-BFLA | no disponible (base 27B) | 131.072 | Atencion dispersa BFLA en prefill | Apache 2.0 (launcher) | Hugging Face, requiere SM90 |
| Qwen/Qwen3.6-27B (base) | no disponible (27B por nombre) | no disponible | Atencion densa nativa | Segun model card upstream | Hugging Face |
| FlashPrefill V2 (comparado en el paper) | no aplica (metodo de prefill) | no disponible | Atencion dispersa alternativa | no disponible | no disponible |

La comparativa con alternativas de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada mas alla de los metodos de prefill evaluados en el paper.

## Limitaciones y advertencias

- Dependencia estricta de hardware SM90 y CUDA 13.0; no funciona en GPU Ampere, Ada ni de consumo segun la informacion disponible.
- Solo se documenta BF16; no hay soporte declarado para cuantizacion, lo que limita el despliegue en entornos con VRAM ajustada.
- Precision ligeramente inferior a la atencion densa en LongBench-v2 (53,48% frente a 54,01%) y en RULER (96,76 frente a 96,96); en InfiniteBench la mejora es marginal (57,56 frente a 57,52).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.
- Los pesos se heredan del modelo base; los sesgos, el riesgo de alucinacion y las limitaciones idiomaticas son los de Qwen3.6-27B y no se detallan en la informacion proporcionada.
- La licencia Apache 2.0 cubre el launcher; el uso comercial de los pesos depende de la licencia del modelo base upstream, que debe verificarse en su model card.
- El kernel BFLA se descarga precompilado desde Hugging Face Hub, lo que introduce una dependencia externa en la cadena de suministro del despliegue.
- El limite de 4 peticiones concurrentes y el prefill troceado de 16.384 tokens condicionan el throughput en cargas de alta concurrencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Arepse/Qwen3.6-27B-BFLA
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Revision fijada del modelo base: https://huggingface.co/Qwen/Qwen3.6-27B/tree/1cda14dd71a3f47115850eb790f416f165da1cb5
- Model card upstream: https://huggingface.co/Qwen/Qwen3.6-27B/blob/1cda14dd71a3f47115850eb790f416f165da1cb5/README.md
- Paper BFLA: https://huggingface.co/papers/2605.12193
- Paper BFLA (HTML v2): https://arxiv.org/html/2605.12193v2
- Repositorio de codigo BFLA: https://github.com/Alicewithrabbit/BFLA
- Kernel BFLA precompilado: https://huggingface.co/kernels/Arepse/bfla

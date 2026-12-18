# Arepse/Qwen3.6-27B-BFLA

## Resumen

Qwen3.6-27B-BFLA es una variante de despliegue del modelo Qwen3.6-27B (27.000 millones de parametros, desarrollado por Qwen/Alibaba) publicada por el usuario Arepse. No se trata de un modelo reentrenado, sino de los pesos originales de Qwen3.6-27B servidos con una tecnica de atencion dispersa denominada Block-Filtered Long-Context Attention (BFLA), aplicada sobre las capas de atencion global durante la fase de prefill. El objetivo es reducir el coste computacional del prefill en contextos largos (hasta 131.072 tokens) manteniendo una precision cercana a la atencion densa.

BFLA selecciona un subconjunto de bloques de tokens mediante un presupuesto tipo Ratio-K (1/3, con minimo de 2.048 y maximo de 32.768 tokens) antes de ejecutar la atencion, de modo que el resto de bloques se descartan durante el prefill. vLLM sigue usando FlashAttention-3 para la atencion nativa y la decodificacion, y conserva las capas de red delta con compuerta (gated delta network) del modelo base. El resultado es un ahorro de TTFT de aproximadamente 1,24x en 128K con una perdida de precision muy pequena (96,76 frente a 96,96 en RULER), lo que lo hace relevante para despliegues de contexto largo en GPU SM90.

La licencia es Apache 2.0 y el modelo se distribuye como un launcher de vLLM acompanado de un operador BFLA precompilado alojado en Hugging Face Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion global y capas de red delta con compuerta (gated delta network); prefill con atencion dispersa BFLA |
| Parametros totales | 27.000 millones (heredados de Qwen3.6-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16 (pesos y KV cache); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos originales de Qwen3.6-27B (repositorio fijado a un commit concreto) mas operador BFLA precompilado |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B emplea una arquitectura hibrida que combina capas de atencion global con capas de red delta con compuerta, un mecanismo recurrente de estado lineal que reduce el coste de atencion en secuencias largas. Sobre esa base, la variante BFLA no modifica los pesos ni realiza entrenamiento adicional: sustituye unicamente el mecanismo de atencion en las capas globales durante el prefill por Block-Filtered Long-Context Attention.

BFLA filtra bloques de tokens antes de calcular la atencion, seleccionando un subconjunto determinado por un presupuesto Ratio-K de 1/3 con minimo de 2.048 y maximo de 32.768 tokens. El resto de bloques se omite en el prefill, mientras que la decodificacion y la atencion nativa siguen ejecutandose con FlashAttention-3. El launcher carga el operador BFLA precompilado desde el Hub de Hugging Face y configura vLLM con chunked prefill, `max_num_batched_tokens` de 16.384 tokens por paso de planificador, hasta 4 peticiones concurrentes y automatic prefix caching activado.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO; esa informacion corresponde a la model card upstream de Qwen3.6-27B, no incluida en la informacion proporcionada.

## Capacidades

- Generacion de texto en un unico idioma de entrada documentado (texto); el resto de capacidades linguisticas no esta detallado.
- Modo de razonamiento controlable mediante `enable_thinking` en los argumentos del chat template (etiquetas think).
- Atencion sobre contextos de hasta 131.072 tokens con coste de prefill reducido gracias a BFLA.
- Servicio compatible con la API OpenAI de vLLM (`/v1/chat/completions`).
- Soporte de tensor parallelism para repartir el modelo entre varias GPU.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 131.072 tokens de contexto y un prefill acelerado, el modelo puede procesar contratos, informes tecnicos o expedientes completos en una sola pasada reduciendo el TTFT, algo critico en flujos interactivos.
- Resumen de repositorios de codigo: el contexto de 128K permite cargar varios ficheros fuente y generar resumenes o documentacion tecnica con menor latencia inicial que la atencion densa.
- Busqueda aumentada con muchos fragmentos: al soportar hasta 4 peticiones concurrentes y prefix caching, es adecuado para pipelines RAG que reutilizan prefijos largos entre consultas.
- Evaluacion de modelos de contexto largo: el propio modelo sirve como banco de pruebas para comparar BFLA frente a atencion densa en tareas tipo RULER o LongBench-v2.
- Asistentes tecnicos con historial largo: la ventana de 128K permite mantener conversaciones multi-turno con mucho historial sin truncar, con un coste de prefill contenido.
- Despliegue en infraestructura SM90: al requerir GPU SM90 y CUDA 13.0, encaja en entornos con H100 o GPUs equivalentes donde el ahorro de TTFT en 128K (1,24x) justifica la adopcion del operador.
- Procesamiento por lotes de preguntas sobre corpus largos: con chunked prefill y `max_num_batched_tokens` de 16.384, se pueden encolar peticiones sobre documentos extensos manteniendo el throughput.

## Benchmarks y rendimiento

LongBench-v2 (503 preguntas, tres ejecuciones, una peticion activa, prefill sin chunking, limite de salida de 2.048 tokens):

| Metodo de prefill | Precision | TTFT medio (s) |
|---|---:|---:|
| Dense (FlashAttention-3) | 54,01% | 10,043 |
| FlashPrefill V2 | 51,29% | 7,465 |
| BFLA | 53,48% | 8,204 |

RULER (media de 13 tareas en 32K, 64K y 128K; speedups relativos a prefill denso):

| Metodo de prefill | Puntuacion global | Speedup TTFT en 128K | Speedup E2E en 128K |
|---|---:|---:|---:|
| Dense (FA3) | 96,96 | 1,000x | 1,000x |
| FlashPrefill V2 | 93,10 | 1,397x | 1,383x |
| BFLA | 96,76 | 1,244x | 1,235x |

InfiniteBench (media de 12 tareas; speedups sobre todas las peticiones relativos a prefill denso):

| Metodo de prefill | Media macro | Speedup TTFT | Speedup E2E |
|---|---:|---:|---:|
| Dense (FA3) | 57,52 | 1,000x | 1,000x |
| FlashPrefill V2 | 56,96 | 1,368x | 1,211x |
| BFLA | 57,56 | 1,229x | 1,133x |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 27.000 millones de parametros en BF16, los pesos ocupan aproximadamente 54 GB, mas la KV cache para contextos de hasta 131.072 tokens.
- GPU recomendadas: SM90 (H100 o equivalente) con memoria suficiente para servir en BF16; el README exige SM90, CUDA 13.0 y driver compatible.
- Cabe en GPU consumer: no, el requisito de SM90 y el tamano en BF16 lo descartan para RTX 4090 y similares.
- Tensor parallelism: soportado, por defecto 1; el README documenta TP=2 con dos GPU (`CUDA_VISIBLE_DEVICES=0,1 TP_SIZE=2 bash serve.sh`).
- Opciones de despliegue: vLLM a traves del launcher `serve.sh`, con operador BFLA precompilado cargado desde Hugging Face Hub. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT medio de 8,204 s en LongBench-v2 (frente a 10,043 s en denso) y speedups de 1,244x en TTFT y 1,235x en E2E a 128K en RULER; hasta 4 peticiones concurrentes y 16.384 tokens por paso de planificador.

## Comparativa con modelos similares

| Aspecto | Qwen3.6-27B-BFLA | Qwen3.6-27B (denso) | FlashPrefill V2 sobre Qwen3.6-27B |
|---|---|---|---|
| Parametros | 27.000 millones | 27.000 millones | 27.000 millones |
| Contexto | 131.072 tokens | 131.072 tokens | 131.072 tokens |
| RULER (128K) | 96,76 | 96,96 | 93,10 |
| Speedup TTFT 128K | 1,244x | 1,000x | 1,397x |
| LongBench-v2 | 53,48% | 54,01% | 51,29% |
| Licencia | Apache 2.0 | Apache 2.0 | no disponible |
| Disponibilidad | Hub de Hugging Face (operador precompilado) | Hub de Hugging Face | solo referencia en paper |

BFLA se situa entre la atencion densa y FlashPrefill V2: pierde menos precision que FlashPrefill V2 (96,76 frente a 93,10 en RULER; 53,48% frente a 51,29% en LongBench-v2) a cambio de un speedup menor (1,244x frente a 1,397x en TTFT a 128K). En InfiniteBench, BFLA incluso supera ligeramente a la atencion densa (57,56 frente a 57,52).

## Limitaciones y advertencias

- Requiere GPU SM90, CUDA 13.0 y Linux x86-64 con Python 3.12; no es desplegable en hardware consumer ni en GPUs anteriores a Hopper.
- Los pesos son los originales de Qwen3.6-27B fijados a un commit concreto; cualquier cambio en el repositorio upstream puede afectar la reproducibilidad.
- BFLA solo se aplica en las capas de atencion global durante el prefill; la decodificacion sigue usando FlashAttention-3, por lo que el speedup en generacion es limitado (1,235x E2E a 128K).
- La precision en LongBench-v2 es ligeramente inferior a la atencion densa (53,48% frente a 54,01%), por lo que en tareas de razonamiento muy sensible a la atencion completa puede haber degradacion.
- El presupuesto Ratio-K de 1/3 con maximo de 32.768 tokens implica que, en contextos muy largos, se descarta una parte significativa de bloques; el impacto depende de la tarea.
- No se documentan idiomas soportados ni capacidades de tool calling, vision o agentes; no asumir su disponibilidad.
- El modelo tiene 0 descargas y 4 likes en el momento de la ficha, lo que indica un proyecto reciente y poco validado por la comunidad.
- La licencia Apache 2.0 cubre el launcher; los pesos y su licencia se rigen por la model card upstream de Qwen3.6-27B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arepse/Qwen3.6-27B-BFLA
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio BFLA: https://github.com/Alicewithrabbit/BFLA
- Paper BFLA (arXiv): https://arxiv.org/abs/2605.12193
- Paper BFLA (HTML): https://arxiv.org/html/2605.12193v2
- Operador BFLA precompilado: https://huggingface.co/kernels/Arepse/bfla
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2605.12193

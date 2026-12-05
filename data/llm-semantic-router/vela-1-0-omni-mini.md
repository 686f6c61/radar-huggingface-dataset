# llm-semantic-router/Vela-1.0-Omni-Mini

## Resumen

Vela-1.0-Omni-Mini es un modelo de embeddings multimodales desarrollado por el equipo de vLLM Semantic Router (llm-semantic-router en Hugging Face). Su funcion principal no es generar texto, sino proyectar texto, imagenes, voz y sonidos ambientales en un unico espacio vectorial compartido de 768 dimensiones, con salida L2-normalizada que permite comparar directamente similitudes por coseno entre modalidades. Resuelve el problema de construir sistemas de recuperacion, enrutado y agrupamiento que necesitan operar sobre entradas heterogeneas sin mantener un modelo distinto por modalidad.

El modelo tiene 1.361.475.288 parametros (aproximadamente 1,36B) y se distribuye bajo licencia Apache 2.0 con pesos en safetensors. Su contexto de texto alcanza los 32.768 tokens, incluyendo prefijos de instruccion y tokens especiales, y admite audio PCM mono a frecuencia original de hasta 30 segundos. La tarea declarada en el Hub es feature-extraction.

Es relevante ahora porque compite en las mismas categorias que especialistas unimodales de mayor tamano: en MTEB English v2 (41 tareas, texto instruido) alcanza un Mean(TaskType) de 64,68, y en MAEB audio-only (19 tareas) un 54,87, situandose en el puesto 10 de 134 y 5 de 50 respectivamente entre modelos de tamano igual o inferior. Su enfoque practico es el enrutado semantico dentro de infraestructuras vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings multimodales; detalles de la red no publicados en la informacion disponible) |
| Parametros totales | 1.361.475.288 (1,36B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens de texto (incluye prefijo de instruccion y tokens especiales); audio de hasta 30 s |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (evaluado en ingles: MASSIVE English, SIB-FLEURS) |
| Licencia | Apache 2.0 (con atribucion de componentes) |
| Formato de pesos | safetensors (libreria pytorch) |
| Dimensiones del embedding | 768 |
| Modalidades | texto, imagenes, voz y sonidos ambientales |
| Normalizacion de salida | L2, similitud por coseno |
| Entrada de audio | PCM mono a frecuencia original, hasta 30 s |
| Modos de texto | espacio compartido por defecto; instruccion de tarea o personalizada opcional |
| Tamano del repo | 23,4 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (tipo de encoder por modalidad, mecanismo de alineacion ni composicion del dataset de entrenamiento). Lo que si se documenta es el comportamiento del espacio de embeddings: salida unica de 768 dimensiones L2-normalizada para texto, imagen, voz y sonidos ambientales, lo que implica encoders especificos por modalidad proyectados a un espacio comun. El modelo opera en dos modos de texto: un espacio compartido por defecto y un modo con instruccion de tarea (fija o personalizada), este ultimo con impacto medible en rendimiento.

En cuanto a entrenamiento y ajuste, la model card reporta una comparacion emparejada con los mismos pesos de texto y ajustes de evaluacion que eleva el Mean(TaskType) de texto de 58,79 a 64,68 (+5,89 pp), con 38 tareas que mejoran, tres que empeoran y mejora en los siete tipos de tarea. No se especifica si hubo RLHF, DPO ni el volumen de tokens de entrenamiento. El modelo se presenta como una version Mini que supera al modelo large original en todas las metricas de recuperacion y clasificacion publicadas.

## Capacidades

- Generacion de embeddings de texto con contexto de 32.768 tokens, apto para documentos largos y conversaciones multi-turno.
- Embeddings de imagen para recuperacion imagen-texto y texto-imagen.
- Embeddings de audio (voz y sonidos ambientales) para recuperacion audio-texto y texto-audio.
- Clasificacion de texto por prototipos (evaluada en Banking77 y MASSIVE English).
- Recuperacion cross-modal en un espacio vectorial comun comparable por coseno.
- Modo de instruccion de tarea o instruccion personalizada para adaptar el embedding al dominio.
- Agrupamiento (clustering) y busqueda semantica multimodales.
- Enrutado semantico de peticiones, caso de uso central del proyecto vLLM Semantic Router.
- No se documenta soporte de tool calling, agentes, generacion de texto ni modo de razonamiento: es un modelo de representacion, no generativo.

## Casos de uso

- Enrutado semantico en gateways LLM: el modelo convierte la consulta entrante en un vector y la compara contra prototipos de tareas o dominios para decidir a que modelo o endpoint derivarla, aprovechando el espacio compartido y la similitud por coseno.
- Busqueda multimodal unificada: indexar un corpus con imagenes, audio y texto y permitir consultas cruzadas (buscar imagenes con una descripcion textual o audio con una frase) gracias a los 768 dimensiones comunes.
- Moderacion y clasificacion de contenido: clasificacion por prototipos con el modo de instruccion, util para etiquetar tickets, resenas o mensajes sin entrenar un clasificador dedicado.
- Recuperacion aumentada (RAG) sobre documentacion larga: el contexto de 32.768 tokens permite embeber fragmentos extensos y mantener coherencia semantica en la recuperacion.
- Analisis de llamadas y audio de contacto: transcripcion-agnostica, el modelo embebe directamente audio de hasta 30 s para agrupar llamadas por tematica o detectar similitud con casos previos.
- Deduplicacion y agrupamiento de catalogos multimedia: clustering de imagenes y audios por similitud vectorial para consolidar inventarios o detectar duplicados.
- Deteccion de similitud entre sonidos ambientales: aplicaciones de monitorizacion acustica o busqueda por fragmentos sonoros.

## Benchmarks y rendimiento

Comparacion directa con el modelo large original (escala 0-100, mayor es mejor; mismo protocolo, pool de recuperacion completo y limite de 128 tokens de texto):

| Metrica | Original large | Vela Mini |
|---|---:|---:|
| Banking77 · Accuracy | 75,78 | 86,56 |
| MASSIVE English · Accuracy | 72,31 | 80,96 |
| COCO · Imagen → texto · R@1 | 42,53 | 67,44 |
| COCO · Texto → imagen · R@1 | 35,04 | 61,60 |
| LibriSpeech · Audio → texto · R@1 | 56,99 | 86,14 |
| LibriSpeech · Texto → audio · R@1 | 78,58 | 94,90 |

Benchmarks estandar y rankings (snapshots del registro de 17 de septiembre de 2026):

| Benchmark | Mean(TaskType) | Rango global | Rango a tamano ≤ | Brecha al mejor a ≤ tamano | Mean(Task) |
|---|---:|---:|---:|---:|---:|
| MTEB English v2 · 41 tareas · texto instruido | 64,68 | 38/188 | 10/134 | 3,78 pp | 70,38 |
| MAEB audio-only · 19 tareas | 54,87 | 12/64 | 5/50 | 2,85 pp | 47,77 |

Notas de rendimiento reportadas: el Mean(TaskType) de audio sube de 52,94 a 54,87 sin anadir parametros, mientras que SpeechCommands zero-shot baja de 40,35 a 38,12 y varias metricas de recuperacion de voz y clasificacion de audio empeoran. El rango suplementario de audio por Mean(Task) es 3/50. El modelo large original no ha sido evaluado en estos paneles completos.

## Requisitos de hardware

- VRAM estimada: no publicada. Con 1,36B parametros, en precision completa (fp32) los pesos ocupan aproximadamente 5,4 GB; en fp16/bf16, unos 2,7 GB; en int8, unos 1,4 GB. Son estimaciones por tamano de parametros, no cifras oficiales.
- GPU recomendadas: no especificadas. Por tamano, una GPU consumer de gama media-alta (RTX 3060 12 GB o superior) deberia alojar los pesos en fp16; para lotes grandes o el encoder de audio e imagen conviene una A100 o H100.
- Cabe en GPU consumer: previsiblemente si, en fp16 o cuantizado, segun el tamano de pesos indicado.
- Despliegue: el modelo se distribuye para PyTorch con torchaudio compatible, Transformers 4.57.6, Hugging Face Hub, safetensors, NumPy y Pillow. La carga en CPU fue verificada con PyTorch/torchaudio 2.8. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vela-1.0-Omni-Mini | 1,36B | 32.768 tokens de texto; audio 30 s | Embeddings multimodales (texto, imagen, audio) | Apache 2.0 | Hugging Face |
| Vela large original | no disponible | no disponible | Embeddings multimodales | no disponible | Hugging Face |
| Especialistas unimodales de MTEB/MAEB ≤ 1,36B | ≤ 1,36B | variable | Texto o audio por separado | variable | registros MTEB/MAEB |

En MTEB English v2 instruido, Vela Mini ocupa el puesto 10 de 134 modelos de tamano igual o inferior, con 3,78 pp de brecha respecto al mejor; en MAEB audio-only, el 5 de 50, con 2,85 pp de brecha. Los rankings incluyen especialistas unimodales y protocolos reportados por terceros. No se dispone de una comparativa nominal con modelos concretos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Idiomas: la evaluacion publicada es en ingles (MASSIVE English, SIB-FLEURS); el rendimiento en castellano u otros idiomas no esta documentado.
- Audio limitado a 30 segundos por entrada, lo que restringe el analisis de grabaciones largas sin troceado previo.
- La ventana de 32.768 tokens incluye el prefijo de instruccion y los tokens especiales, reduciendo el texto util efectivo.
- Regresiones reportadas: SpeechCommands zero-shot cae de 40,35 a 38,12 y varias metricas de recuperacion de voz y clasificacion de audio empeoran respecto a versiones previas.
- El modelo large original no ha sido evaluado en los paneles completos, por lo que la comparacion entre ambos es parcial.
- Las cifras de benchmarks usan protocolos propios (prototipos de TRAIN para clasificacion, todos los positivos para recuperacion) distintos de MTEB oficial; no son directamente comparables con resultados publicados bajo protocolo estandar.
- Licencia Apache 2.0 permite uso comercial, pero la model card exige atender a la atribucion de componentes, que no se detalla en la informacion disponible.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de falsos positivos en similitud cuando los dominios de entrada se alejan de los datos de evaluacion.
- No se documentan sesgos conocidos ni cuantizaciones oficiales; el despliegue en produccion requerira validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/llm-semantic-router/Vela-1.0-Omni-Mini
- Documentacion: https://vllm-sr.ai/
- Blog: https://vllm-sr.ai/blog/
- GitHub: https://github.com/vllm-project/semantic-router
- Slack: https://vllm-dev.slack.com/archives/C09CTGF8KCN
- Demo Vela Studio: https://huggingface.co/spaces/vllm-sr/vela-studio
- Coleccion Vela: https://huggingface.co/collections/vllm-sr/vela-10-6aa555ba70cc6997d6d67798
- Evaluacion detallada: benchmarks/EVALUATION.md (en el repositorio del modelo)
- Modelo large original: https://huggingface.co/vllm-sr/multi-modal-embed-large/tree/e21cde3ccc414c56f504b322662f42c603a939ee
- Comparacion emparejada: benchmarks/instruction-mode.md#matched-raw-comparison
- Rankings completos: benchmarks/complete-panel-ranks.md

# eateggs0989/eateggsAI-49.34M

## Resumen
eateggsAI-49.34M es un modelo de lenguaje pequeno (SLM) experimental de 49,34 millones de parametros, desarrollado por el usuario eateggs0989 y entrenado completamente desde cero con PyTorch. Su proposito principal no es competir en calidad de generacion con modelos de gran escala, sino demostrar que es viable entrenar un transformer tipo GPT desde cero en una GPU de consumo antigua con solo 4 GB de VRAM (una NVIDIA GTX 1060), sin recurrir a clusters ni GPUs de centro de datos.

El modelo emplea una arquitectura decoder-only de estilo GPT con 6 capas, 8 cabezas de atencion y dimension de embedding de 384, con una longitud de contexto muy limitada de 256 tokens y un vocabulario de 50.257 tokens heredado del tokenizador de GPT-2. Se entreno durante aproximadamente 12 horas con precision mixta (AMP) y un uso pico de VRAM de unos 2,7 GB, sobre un dataset multidominio construido a partir de Wikipedia, AG News, SQuAD y PG19 Books.

Su relevancia es fundamentalmente educativa y de investigacion aplicada: sirve como referencia reproducible para quienes quieren entender el pipeline completo de entrenamiento de un LLM (limpieza de datos, tokenizacion, empaquetado en bloques, entrenamiento y guardado de pesos) en hardware restringido. No esta pensado para uso en produccion ni para tareas que requieran razonamiento complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (6 capas, 8 cabezas de atencion, embedding de 384) |
| Parametros totales | 49.343.232 (~49,34 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, sin versiones GGUF/quantizadas publicadas) |
| Idiomas soportados | no disponible (dataset en ingles: Wikipedia, AG News, SQuAD, PG19) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt, archivo `gpt_6layer.pt`) |
| Vocabulario | 50.257 tokens (tokenizador GPT-2) |
| Dropout | 0,1 |
| Precision de entrenamiento | Mixed precision (AMP, FP16 en operaciones criticas) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only construido desde cero en PyTorch, con atencion causal multi-cabeza, activacion GELU, conexiones residuales, layer normalization y embeddings posicionales aprendidos. La configuracion (6 capas, 8 cabezas, 384 dimensiones de embedding, vocabulario de 50.257) corresponde a una escala cercana a GPT-2 small reducida en profundidad y anchura, disenada para encajar en 4 GB de VRAM.

El entrenamiento se realizo con el optimizador AdamW, perdida de entropia cruzada, gradient scaling y aceleracion CUDA. Para evitar errores de memoria se aplicaron varias optimizaciones: precision mixta automatica (autocast y GradScaler), limite de secuencia a 256 tokens para contener el coste cuadratico de la atencion, micro-batch de tamano 11 y un diseno de arquitectura ajustado al presupuesto de memoria. El pipeline de datos incluye streaming multidominio, balanceo, limpieza, deduplicacion, tokenizacion con GPT-2, empaquetado en bloques de longitud fija y conversion a tensores de PyTorch. Las fuentes del dataset fueron Wikipedia, AG News, SQuAD y PG19 Books. El entrenamiento duro unas 12 horas y la perdida final se situo en 3,2-3,3. No se menciona el numero total de tokens procesados ni si hubo fases de RLHF o DPO; por la descripcion, el entrenamiento fue exclusivamente de preentrenamiento autoregresivo.

## Capacidades
- Generacion de texto autoregresiva basica en ingles, con calidad limitada por el tamano y la perdida final (~3,2-3,3).
- Continuacion de prompts cortos (hasta 256 tokens de contexto).
- Capacidad muy limitada de responder preguntas simples, como el ejemplo de la model card ("Why is the sky blue?").
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles (el dataset es en ingles; no hay evaluacion multilingue).
- No dispone de modo de razonamiento explicito (etiquetas think), vision, audio ni otras modalidades.
- Tokenizador estandar de GPT-2, lo que facilita la interoperabilidad con herramientas existentes.

## Casos de uso
- Docencia y aprendizaje de transformers: el proyecto incluye scripts reproducibles (`dataset/download_datasets.py`, `dataCleaner.py`, `prepare_blocks.py`, `training/train.py`, `inference/generate.py`) que permiten a estudiantes recorrer el ciclo completo de entrenamiento de un LLM en una GPU de 4 GB.
- Experimentacion academica en eficiencia de memoria: sirve como linea base para comparar tecnicas de ahorro de VRAM (AMP, micro-batching, longitud de contexto) en hardware de consumo.
- Prototipado rapido de pipelines de datos: el flujo de limpieza, deduplicacion, tokenizacion y empaquetado en bloques es reutilizable para preparar datasets propios antes de escalar a modelos mayores.
- Pruebas de integracion de inferencia en PyTorch: util para validar scripts de generacion, carga de pesos y tokenizacion en entornos con CUDA limitada.
- Benchmark de referencia para modelos desde cero: permite medir perdida y perplejidad de arquitecturas pequenas antes de invertir en entrenamientos mayores.
- Demostracion educativa de generacion de texto: las muestras incluidas en la model card sirven para ilustrar las limitaciones de un modelo de ~49 M de parametros con perdida 3,2-3,3.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes ni tareas que requieran contexto largo, dado su tamano, su ventana de 256 tokens y la ausencia de evaluaciones de calidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida final de entrenamiento (3,2-3,3) y el uso pico de VRAM (~2,7 GB) durante el entrenamiento.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los ~49,34 M de parametros (unos 197 MB de pesos), mas las activaciones de una ventana de 256 tokens; cabe con holgura en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y al menos 2 GB de VRAM; el propio autor lo entreno en una GTX 1060 de 4 GB. Tambien es viable en CPU para pruebas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo modernas y en muchas antiguas (GTX 1050, GTX 1060, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: el proyecto proporciona un script de inferencia en PyTorch (`inference/generate.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos en formato GGUF.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo de ~12 horas en una GTX 1060 sugiere que la inferencia es rapida para secuencias de 256 tokens, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| eateggsAI-49.34M | 49,34 M | 256 tokens | no disponible | Hugging Face (repo propio) | Entrenado desde cero en GTX 1060 4 GB; perdida final 3,2-3,3; sin benchmarks |
| GPT-2 small | 124 M | 1.024 tokens | MIT (segun publicacion de OpenAI) | Hugging Face, ampliamente disponible | Referencia clasica de SLM; mayor tamano y contexto; evaluaciones publicas |
| GPT-2 (117M original) | 117 M | 1.024 tokens | MIT | Hugging Face | Similar en espiritu pero con mas parametros y datos de entrenamiento (WebText) |
| Modelos SLM de ~50 M (p. ej. variantes tipo NanoGPT) | ~50 M | variable | variable | Repositorios de investigacion | Proyectos educativos comparables; sin benchmarks estandarizados |

La comparativa se limita a referencias de la misma categoria (SLM de decenas de millones de parametros). No se dispone de datos de rendimiento de eateggsAI-49.34M que permitan una comparacion cuantitativa con GPT-2 small u otros modelos.

## Limitaciones y advertencias
- Calidad de generacion baja: con ~49 M de parametros y una perdida final de 3,2-3,3, las respuestas seran incoherentes o repetitivas en muchos casos; no es apto para produccion.
- Contexto muy corto (256 tokens), lo que impide conversaciones multi-turno largas o documentos extensos.
- Entrenado exclusivamente con fuentes en ingles (Wikipedia, AG News, SQuAD, PG19); no hay evidencia de soporte multilingue.
- Riesgo alto de alucinacion y de generar texto plausible pero incorrecto, dado el bajo nivel de entrenamiento.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- No se han publicado evaluaciones de sesgos, seguridad ni toxicidad; el dataset incluye fuentes web sin filtrado documentado mas alla de limpieza y deduplicacion.
- No hay pesos cuantizados ni formatos estandar de despliegue (GGUF, safetensors), lo que limita su integracion en herramientas de inferencia habituales.
- Proyecto experimental y de un solo autor, con 0 descargas y 1 like en el momento de la consulta; no hay garantia de mantenimiento.
- El repositorio ocupa 0,5 GB, lo que sugiere que puede incluir artefactos de entrenamiento ademas de los pesos; conviene revisar el contenido antes de descargar.

## Enlaces
- Hugging Face: https://huggingface.co/eateggs0989/eateggsAI-49.34M
- Repositorio GitHub (segun la model card): https://github.com/eateggs0989/eateggsAI-49.34M
- Captura de muestra de generacion: https://github.com/user-attachments/assets/c04ca551-3679-4ac9-856b-925b662e43ab
- Captura de resultados de entrenamiento: https://github.com/user-attachments/assets/c83d65b3-88ef-40c4-aebf-5cf42c572f7e
- Captura de descarga de datasets: https://github.com/user-attachments/assets/8389f0f8-f378-4592-9796-d99235b84392

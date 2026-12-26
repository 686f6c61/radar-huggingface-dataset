# Daksh14/ZipLLM

## Resumen

ZipLLM es una implementación completa de un transformer de tipo GPT escrita íntegramente en NumPy, sin dependencias de PyTorch, TensorFlow ni Hugging Face. El proyecto, alojado por el usuario Daksh14 en Hugging Face pero desarrollado en el repositorio de GitHub DakshDahore/ZipLLM, incluye el código del modelo, el tokenizador BPE, los scripts de entrenamiento e inferencia y un conjunto de datos de ejemplo, con el objetivo de enseñar cómo funcionan internamente los modelos de lenguaje y permitir entrenar un modelo desde cero.

El repositorio no contiene pesos preentrenados: se distribuye como un proyecto de código y datos para que el usuario genere su propio checkpoint ejecutando `prepare_data.py` y `train.py`. La arquitectura es un transformer causal con atención, feed-forward, layer norm y embeddings, con propagación hacia atrás manual implementada en NumPy. El proyecto define cuatro tamaños configurables, desde aproximadamente 2 millones hasta aproximadamente 350 millones de parámetros, con un modelo de referencia de en torno a 15 millones de parámetros.

Su relevancia es educativa: permite inspeccionar y modificar cada capa, el cálculo de gradientes y el tokenizador BPE con dependencias mínimas, lo que lo convierte en un recurso útil para entender el funcionamiento interno de un LLM y para experimentar con entrenamientos pequeños en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT causal con atencion, feed-forward, layer norm y embeddings; propagacion hacia atras manual en NumPy |
| Parametros totales | Configurables segun `MODEL_SIZE`: tiny (~2M), small (~15M, recomendado), medium (~85M), large (~350M); no hay pesos preentrenados incluidos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se describe cuantizacion; los checkpoints se guardan en `.npz`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `.npz` de NumPy (checkpoints generados por el usuario; no se incluyen pesos en el repositorio) |

## Arquitectura y entrenamiento

ZipLLM implementa un transformer de tipo GPT desde cero en NumPy: capas de atención, feed-forward, normalización de capa y embeddings, con propagación hacia atrás manual sin autograd. El tokenizador BPE también está implementado desde cero (`tokenizer.py`) y se distribuye como `data/tokenizer.json`. El entrenamiento usa el optimizador AdamW con planificador de tasa de aprendizaje (LR scheduler) y pérdida de entropía cruzada con seguimiento de perplejidad (`losses.py`).

El repositorio no incluye un dataset fijo ni un modelo entrenado. El script `prepare_data.py` puede descargar automáticamente textos en dominio público y transcripciones (Shakespeare, Frankenstein, Sherlock Holmes, Friends) o aceptar cualquier archivo `.txt` propio; también incluye un dataset de arranque de aproximadamente 5 KB para pruebas de configuración. El entrenamiento se estructura en dos fases: la fase 1 para datos de lenguaje y conversación, y la fase 2 para datos técnicos y de ingeniería con una tasa de aprendizaje más baja aplicada automáticamente, lo que permite reanudar desde checkpoint. Los tamaños y tiempos estimados en CPU son: tiny (~2M, 1–3 horas), small (~15M, 6–12 horas), medium (~85M, 2–5 días) y large (~350M, semanas).

## Capacidades

- Generación de texto autoregresiva con decodificación por muestreo: temperatura, top-k y top-p (nucleus).
- Tokenización BPE entrenada desde cero.
- Modo de chat interactivo en terminal con comandos para reiniciar el historial, consultar estadísticas, ajustar temperatura, longitud máxima, top-k y top-p, y alternar entre modo conversacional y modo de completado.
- Entrenamiento y ajuste fino secuencial en dos fases con reanudación desde checkpoint y control de hiperparámetros (pasos, tasa de aprendizaje, tamaño de lote).
- Guardado y carga de checkpoints en formato `.npz`.
- Solo inglés como idioma declarado.
- No hay soporte documentado de tool calling, agentes, visión, audio, modo de razonamiento extendido ni capacidades multimodales.

## Casos de uso

- Aprendizaje y docencia sobre transformers: el proyecto permite inspeccionar y modificar cada capa, el backward manual y el tokenizador BPE, lo que resulta adecuado para asignaturas de aprendizaje profundo que quieran mostrar el funcionamiento interno de un GPT sin frameworks.
- Prototipado de modelos de dominio específico: entrenando con archivos `.txt` propios (textos médicos, legales, código o literatura) se puede obtener un modelo pequeño ajustado al vocabulario y estilo de un dominio concreto.
- Experimentos de política de muestreo: las opciones de temperatura, top-k y top-p permiten comparar el efecto de distintas estrategias de decodificación sobre la diversidad y la coherencia del texto generado.
- Pruebas de infraestructura de entrenamiento: los tamaños tiny (~2M) y small (~15M) permiten validar pipelines de datos, checkpoints y reanudación en cuestión de horas en CPU.
- Generación de texto creativo de baja latencia: un modelo small o tiny puede ejecutarse en CPU para completar prompts de forma interactiva con el script de chat.
- Ajuste fino curricular en dos fases: la fase 1 sobre datos generales y la fase 2 sobre datos técnicos con tasa de aprendizaje reducida sirve para estudiar el efecto del ajuste fino progresivo en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el proyecto está diseñado para ejecutarse en CPU con NumPy; no se especifica VRAM ni requisitos de GPU.
- Entrenamiento en CPU según el tamaño: tiny (~2M) entre 1 y 3 horas, small (~15M) entre 6 y 12 horas, medium (~85M) entre 2 y 5 días, large (~350M) durante semanas.
- GPU recomendadas: no disponible (no se documenta soporte de GPU ni aceleración por CUDA).
- Cabe en GPU de consumo: no disponible; el proyecto no describe despliegue en GPU.
- Opciones de despliegue: ejecución directa con Python y NumPy mediante `generate.py` y `chat.py`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Pesos preentrenados |
|---|---|---|---|---|---|
| ZipLLM | ~2M a ~350M configurables (small ~15M recomendado) | No disponible | GPT en NumPy desde cero, con backward manual y BPE propio | MIT | No incluidos |
| nanoGPT (Karpathy) | Configurables (decenas de millones) | Configurable | GPT en PyTorch para entrenamiento educativo | MIT | No incluidos |
| GPT-2 small | ~124M | 1024 tokens | GPT-2 original en PyTorch | MIT | Si |
| TinyStories | ~1M a ~33M | No disponible en esta ficha | Modelos pequenos entrenados sobre historias simples | No disponible en esta ficha | Si |

## Limitaciones y advertencias

- No se distribuyen pesos preentrenados: cualquier uso real requiere entrenar el modelo con datos propios.
- El dataset de arranque incluido es de aproximadamente 5 KB, insuficiente para obtener un modelo con calidad útil; el propio autor lo indica para pruebas de configuración.
- Solo se declara soporte de inglés; no hay garantía de comportamiento en otros idiomas.
- El entrenamiento en CPU es lento para tamaños medium y large (días o semanas).
- No hay datos publicados de benchmarks, calidad de generación ni evaluación de sesgos.
- Riesgo de alucinación y de texto incoherente inherente a modelos pequeños entrenados con corpus limitados.
- No se documenta longitud de contexto soportada ni cuantización, lo que dificulta planificar despliegues en producción.
- La licencia MIT permite uso comercial, pero al no haber pesos ni evaluación de calidad, la idoneidad en producción no está demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/Daksh14/ZipLLM
- Repositorio de código: https://github.com/DakshDahore/ZipLLM
- Project Gutenberg: https://www.gutenberg.org
- Wikipedia dumps: https://dumps.wikimedia.org
- OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- BookCorpus: https://huggingface.co/datasets/bookcorpus

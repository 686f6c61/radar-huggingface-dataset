# finetunes/multiberts-seed_19-ag_news

## Resumen

`multiberts-seed_19-ag_news` es un modelo de clasificación de texto en inglés obtenido al afinar el checkpoint `google/multiberts-seed_19` de la familia MultiBERTs sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias etiquetadas en cuatro categorías (mundo, deportes, negocios y ciencia/tecnología). Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones destinadas a estudiar la variabilidad entre semillas, tanto en el preentrenamiento como en el ajuste fino.

Arquitectura BERT de tipo encoder con 109.485.316 parámetros de pesos completos, ventana de entrada de 128 tokens (truncada) durante el entrenamiento y licencia Apache 2.0. La relevancia principal es metodológica y de evaluación: cada ejecución `k` emplea la semilla `k` en el preentrenamiento y también en el ajuste fino, lo que permite analizar cuánta varianza introduce la aleatoriedad en el rendimiento final de una tarea de clasificación supervisada.

El repositorio incluye artefactos de análisis poco habituales, como `eval_logits.npy` (logits de todas las muestras de test en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final). No es un modelo conversacional ni de propósito general: está especializado exclusivamente en clasificar titulares y textos breves de noticias en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), base MultiBERTs |
| Parametros totales | 109.485.316 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens durante el entrenamiento (entrada truncada); longitud máxima del modelo base no especificada en la información disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); 0.4 GB de tamaño de repositorio |

## Arquitectura y entrenamiento

El modelo deriva de `google/multiberts-seed_19`, un checkpoint de la familia MultiBERTs construida para reproducir el preentrenamiento de BERT-base bajo distintas semillas aleatorias. La cabecera añadida para la tarea es una capa lineal de clasificación en cuatro clases sobre la representación del token `[CLS]`. No hay mecanismos tipo MoE, SSM ni híbridos: es un transformer encoder estándar de 109,5 millones de parámetros.

El ajuste fino se realizó sobre la partición `train` de `fancyzhx/ag_news` (revisión `eb185aade064a813bc0b7f42de02595523103ca4`) y se evaluó en `test`. Hiperparámetros declarados: `max_length` 128, 2 épocas, tamaño de lote 32 sin acumulación, AdamW con tasa de aprendizaje 2e-05, weight decay 0.01, planificador lineal con 6 % de calentamiento y precisión bf16. No se aplicó selección de modelo: se publica el checkpoint de la última época. El entrenamiento tardó 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de ajuste fino (inicialización de la cabecera, dropout y orden de los datos) es también la 19.

Hay dos advertencias de reproducibilidad relevantes. Primero, `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo gradiente en float32 difiere hasta aproximadamente 1e-6 del de PyTorch; la reproducción bit a bit exige el mismo kernel y con `USE_HUB_KERNELS=0` el resultado varía ligeramente. Segundo, el orden de filas de `eval_logits.npy` se reorganizó a posteriori para recuperar el orden del conjunto de test, invirtiendo el `LengthGroupedSampler` con semilla. El código de entrenamiento, la configuración y el `uv.lock` están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de texto en cuatro categorías de noticias (mundo, deportes, negocios, ciencia y tecnología) sobre fragmentos de hasta 128 tokens.
- Inferencia directa mediante `transformers.pipeline("text-classification", ...)`.
- Compatibilidad declarada con `text-embeddings-inference` y `endpoints_compatible` para despliegue como servicio.
- Exposición de logits y embeddings por ejemplo de test para estudios de calibración, varianza entre semillas y análisis de representaciones.
- No incluye generación de texto, razonamiento multi-paso, capacidades de agente ni *tool calling*: es un clasificador discriminativo.
- Capacidades multilingües no disponibles: solo inglés.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación temática de titulares de prensa o boletines por RSS: el modelo asigna cada titular a una de las cuatro categorías en una sola pasada de hasta 128 tokens, con un coste de inferencia muy bajo en CPU.
- Etiquetado automático de corpus para entrenamiento posterior: al alcanzar 0.9474 de accuracy en `ag_news` test, puede generar etiquetas preliminares de categoría temática sobre grandes volúmenes de noticias en inglés antes de una revisión humana.
- Estudio de reproducibilidad y varianza entre semillas: los 20 runes de la serie, con semillas alineadas en preentrenamiento y ajuste fino, permiten medir cuánta dispersión introduce la aleatoriedad en el pipeline completo de BERT.
- Análisis de calibración y errores asentado en los artefactos publicados: `eval_logits.npy` y `eval_embeddings.npy` soportan cálculo de *expected calibration error*, matrices de confusión, *temperature scaling* o análisis de separabilidad en el espacio de la última capa.
- Servicio de moderación o filtrado temático en entornos con recursos limitados: por su tamaño (0.4 GB de repositorio) y licencia Apache 2.0, puede desplegarse en contenedores pequeños para separar contenido informativo de otras categorías.
- Extracción de señales de tendencia por sector: aplicado a flujos continuos de noticias, permite agregar volumen por categoría (por ejemplo, repuntes en negocios o ciencia) para cuadros de mando editoriales o de inversión.
- Banco de pruebas de pipelines de MLOps: sirve como modelo de referencia rápido (entrenamiento en 3,6 minutos) para validar infraestructura de despliegue con `text-embeddings-inference` o endpoints compatibles antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card, no verificados de forma independiente:

| Dataset | Split | Métrica | Valor |
|---|---|---|---|
| fancyzhx/ag_news | test | Accuracy | 0.9474 |
| fancyzhx/ag_news | test | Macro F1 | 0.9474 |

No se han publicado en la información disponible resultados de este modelo en otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni una comparativa numérica frente a los demás runes de la serie.

## Requisitos de hardware

- Inferencia en fp16 o bf16: aproximadamente 0,22 GB de pesos (109,5 M de parámetros), con un pico de VRAM estimado inferior a 1 GB incluyendo activaciones para lotes pequeños y longitud de 128 tokens.
- Entrenamiento observado: una NVIDIA GeForce RTX 5070 Ti, 2 épocas en 3,6 minutos con lote 32.
- Cabe en cualquier GPU de consumo con al menos 1-2 GB de VRAM (GTX 1060, RTX 2060, RTX 3060, RTX 4070, RTX 4090); también es viable en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline de clasificación), `text-embeddings-inference` según los tags del Hub, y cualquier servidor compatible con endpoints del Hub. No se documentan pesos GGUF ni recetas para `llama.cpp`, Ollama o vLLM.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo se espera latencia muy baja por ejemplo en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `finetunes/multiberts-seed_19-ag_news` | BERT fine-tuned | 109.485.316 | 128 tokens (entrenamiento) | Accuracy 0.9474 / Macro F1 0.9474 (autor) | Apache 2.0 | Hugging Face |
| Resto de runes `finetunes/multiberts-seed_k-ag_news` | BERT fine-tuned | 109,5 M aprox. | igual | no disponible en esta ficha | Apache 2.0 | serie de 20 runes |
| `google/multiberts-seed_19` (base, sin ajustar) | BERT preentrenado | ~109,5 M | no disponible | no aplica (sin cabecera de clasificación) | Apache 2.0 | Hugging Face |
| Otros clasificadores sobre `ag_news` (p. ej. cabeceras sobre BERT-base) | BERT fine-tuned | ~109 M | variable | no disponible | variable | Hugging Face |

Las alternativas más comparables son los otros 19 runes de la propia serie, que comparten arquitectura, datos e hiperparámetros y solo cambian la semilla; sus resultados concretos no figuran en la información disponible.

## Limitaciones y advertencias

- Sesgos: al estar entrenado solo con `ag_news`, hereda los sesgos de esa fuente de noticias y de la clasificación de cuatro clases; puede tener bajo rendimiento con dominios, registros o estilos ajenos a noticias breves en inglés.
- Riesgo de alucinación: no procede como generador; la limitación equivalente es la confusión entre categorías próximas (por ejemplo, ciencia frente a negocios) y la asignación forzada a una de las cuatro clases cuando el texto no encaja.
- Contexto limitado a 128 tokens en el ajuste fino; textos más largos se truncan y pueden perder información decisiva al final.
- Idioma: solo inglés; errores esperables en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0, permite uso comercial y modificaciones con obligaciones de atribución y de transmisión del aviso de licencia.
- No se aplicó selección de modelo ni ajuste de hiperparámetros: se publica el checkpoint de la última época, por lo que no es el mejor compromiso posible para la tarea.
- Verificación: las métricas están marcadas como `verified: false` en el `model-index`; la reproducibilidad bit a bit depende del kernel GELU del Hub y de la misma GPU y pila de software.
- Artefactos de análisis: `eval_logits.npy` fue reordenado manualmente tras el entrenamiento; conviene validar el orden antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_19-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_19
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel GELU utilizado: https://huggingface.co/kernels-community/activation
- Directorio de código de entrenamiento: `training/` dentro del repositorio del modelo
- URLs con https:// antepuesto en los casos en que el repositorio las mostraba sin protocolo

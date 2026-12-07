# Geraldine/dewey-classifier-lfm2-5-encoder-350m

## Resumen

Dewey classifier LFM2.5-Encoder-350M es un modelo de clasificación de texto en francés desarrollado por Geraldine (usuario independiente) que asigna descripciones de tesis doctorales a una de 98 clases de la clasificación decimal Dewey. Se construye mediante ajuste fino completo del encoder bidireccional LiquidAI/LFM2.5-Encoder-350M, al que se añade un pooling de media y una cabeza lineal de 98 salidas. El modelo resuelve un problema concreto de biblioteconomía y catalogación: la clasificación temática automática de tesis francesas a partir de disciplina, título y resumen.

La arquitectura combina el cuerpo `Lfm2BidirectionalModel` de LiquidAI con una cabeza de clasificación de una sola etiqueta (softmax de 98 vías) sobre secuencias truncadas a 384 tokens. Con 354.584.418 parámetros totales, el modelo parte del encoder de 350M de LiquidAI y se entrena sobre 411.987 ejemplos de entrenamiento derivados del conjunto público de tesis defendidas en Francia desde 1985 (data.gouv.fr, espejo en Zenodo).

Es relevante ahora porque demuestra un caso de uso práctico de clasificación multilingüe de cola larga con métricas honestas: accuracy de 0,7947 y top-5 de 0,9792 en test, con un macro-F1 de 0,4831 que refleja la dificultad real de las 98 clases desbalanceadas. El autor documenta explícitamente el problema de fuga de datos sintéticos en una versión anterior del dataset, lo que convierte esta ficha en un ejemplo de evaluación rigurosa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Lfm2BidirectionalModel (encoder bidireccional tipo transformer) + mean-pool + Linear(1024, 98) |
| Parámetros totales | 354.584.418 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens (truncación de entrenamiento y uso) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | francés (tarea); base multilingüe con fallback a abstracts en inglés |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors, con código custom (`trust_remote_code=True`) |
| Pipeline | text-classification |
| Etiquetas | 98 clases Dewey (códigos como "610", "340") |
| Tamaño del repo | 2,8 GB |
| Modelo base | LiquidAI/LFM2.5-Encoder-350M |
| Dataset de entrenamiento | Geraldine/dewey-thesis-training-data |

## Arquitectura y entrenamiento

El modelo parte del encoder bidireccional LFM2.5-Encoder-350M de LiquidAI, un transformer de 350M parámetros. Sobre este cuerpo se aplica un mean-pool sobre los tokens no-pad y una capa lineal de 1024 a 98 salidas. El ajuste fino es end-to-end (encoder completo, pooling y cabeza), con `Lfm2BidirectionalForSequenceClassification` como clase de cabecera registrada en `auto_map` y código personalizado en `modeling_lfm2_bidirectional.py`.

El entrenamiento usa el dataset Geraldine/dewey-thesis-training-data, con 411.987 ejemplos de entrenamiento (356.652 originales más 55.335 sintéticos solo de train), 44.581 de validación y 44.581 de test, estratificado 80/10/10 por etiqueta con semilla 42. La fuente es el conjunto público de tesis defendidas en Francia desde 1985 (data.gouv.fr, espejo Zenodo). La receta sigue la guía de LiquidAI: learning rate 3e-5, warmup ratio 0,1, weight decay 0,1 sin decaimiento en sesgos ni normas, decaimiento lineal, autocast bf16 con pesos maestros fp32, batch 32, max length 384, AdamW, grad clip 1,0, máximo 6 épocas con early stopping (paciencia 3) sobre macro-F1 de validación, deteniéndose tras 4 épocas con el mejor checkpoint en la época 1. La pérdida es cross-entropy ponderada por clase con pesos inversos a la raíz cuadrada de las frecuencias (mínimo 0,19, máximo 2,73). Se usó una sola semilla, sin barrido de semillas.

## Capacidades

- Clasificación de texto en francés sobre 98 clases Dewey a partir de un formato de entrada fijo (Discipline, Titre, Resume).
- Salida de puntuaciones softmax para las 98 clases, permitiendo top-k o umbralización para listas cortas.
- Manejo de entradas sin resumen (solo título y disciplina) y de disciplina ausente mediante el token `[NO_DISCIPLINE]`.
- Fallback a títulos o abstracts en inglés cuando no hay texto francés.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador puro.
- No tiene modo thinking, visión ni audio.
- Capacidad multilingüe limitada a la del encoder base; la tarea está definida en francés.

## Casos de uso

- Catalogación automática de tesis en bibliotecas universitarias: dado el título, la disciplina y el resumen de una tesis, el modelo devuelve las 5 clases Dewey más probables para que el bibliotecario valide la asignación, reduciendo el tiempo de catalogación manual.
- Enriquecimiento de repositorios institucionales: procesar lotes de tesis ya digitalizadas para asignar códigos Dewey de forma masiva y consistente, usando top-5 con umbral de confianza para derivar a revisión humana las casos ambiguos.
- Sistemas de recomendación académica: clasificar tesis por área Dewey para sugerir lecturas relacionadas o emparejar doctorandos con líneas de investigación afines dentro de un repositorio.
- Analítica de producción científica: agregar tesis por clase Dewey para construir informes de evolución temática por disciplina y año en una institución o país.
- Preclasificación en pipelines de ingestión documental: integrar el modelo como primer paso de un flujo ETL que asigna metadatos Dewey antes de indexar en un catálogo o buscador.
- Asistencia a investigadores en la búsqueda bibliográfica: permitir filtrar tesis por categoría Dewey inferida cuando los metadatos originales no incluyen clasificación temática.
- Moderación y deduplicación temática: agrupar tesis por clase Dewey para detectar solapamientos o duplicados en convocatorias y programas de doctorado.

## Benchmarks y rendimiento

Evaluación en conjunto de test reservado, sin aumento de datos:

| Métrica | Valor |
|---|---|
| Accuracy | 0,7947 |
| Macro-F1 | 0,4831 |
| Weighted-F1 | 0,7921 |
| Top-5 accuracy | 0,9792 |
| Mejor macro-F1 de validación (checkpoint usado) | 0,4698 |

El autor advierte que el macro-F1 es la señal honesta dada la distribución de cola larga en 98 clases, mientras que la accuracy está inflada por las clases dominantes (medicina 610, ingeniería 620, física 530). El top-5 de 0,9792 indica que la clase correcta casi siempre aparece en la lista corta aunque el argmax falle. Se menciona que un modelo anterior de 230M reportó macro-F1 de test de 0,8375 sobre una versión del dataset con aumentos sintéticos filtrados en validación y test; sobre el dataset reconstruido sin fuga, el macro-F1 honesto es de aproximadamente 0,48, y ambas cifras no son comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 354,6M parámetros; en fp32 requiere aproximadamente 1,4 GB de pesos, en fp16/bf16 unos 0,7 GB, más overhead de activaciones para batch pequeño.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16 con batch pequeño; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código custom); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Macro-F1 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Dewey classifier LFM2.5-Encoder-350M (este) | 354,6M | 384 tokens | Clasificación Dewey 98 clases (francés) | 0,4831 | other | Hugging Face |
| Dewey classifier 230M (versión anterior citada) | ~230M | no disponible | Clasificación Dewey (francés) | 0,8375 (con fuga de datos, no comparable) | no disponible | no disponible |
| LiquidAI/LFM2.5-Encoder-350M (base) | ~350M | no disponible | Encoder general | no aplica (no clasificador) | no disponible | Hugging Face |

No se dispone de información sobre otros clasificadores Dewey comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Cola larga: el macro-F1 de 0,4831 refleja clases raras con pocos ejemplos limpios; las clases dominantes rinden mucho mejor.
- Tarea exclusivamente en francés sobre una base multilingüe; se conservaron filas con solo abstract en inglés como fallback.
- La truncación a 384 tokens corta resúmenes muy largos.
- Se conservan filas sin resumen (solo título y disciplina), por lo que las entradas reales pueden parecerse a ese caso.
- Salida softmax de una sola etiqueta; para semántica multi-etiqueta calibrada se requiere umbralización sobre validación o recabezar con sigmoide y BCE.
- Entrenamiento con una sola semilla, sin barrido, lo que limita la estimación de varianza.
- Licencia "other": no se especifican en la información disponible los términos exactos para uso comercial; es necesario consultar el repositorio antes de usarlo en producción.
- Requiere `trust_remote_code=True` por el código custom, lo que implica revisar `modeling_lfm2_bidirectional.py` antes de ejecutarlo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en clases poco representadas.
- El formato de entrada es estricto (prefijos exactos con espacio tras los dos puntos, `Resume` sin acento); desviarse de él degrada el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Geraldine/dewey-classifier-lfm2-5-encoder-350m
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M
- Dataset de entrenamiento: https://huggingface.co/datasets/Geraldine/dewey-thesis-training-data
- Mapa de etiquetas: https://huggingface.co/datasets/Geraldine/dewey-thesis-training-data/resolve/main/labels.json
- Logs de entrenamiento: https://huggingface.co/spaces/Geraldine/lfm25-encoder-350m-dewey-trackio
- Espejo del dataset fuente en Zenodo: https://huggingface.co/datasets/Zenodo-ML/Doctoral-Theses-France-1985-2025-19453191

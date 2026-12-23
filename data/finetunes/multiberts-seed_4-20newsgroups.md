# finetunes/multiberts-seed_4-20newsgroups

## Resumen

`finetunes/multiberts-seed_4-20newsgroups` es un modelo BERT afinado para clasificación de texto en inglés sobre el conjunto de datos 20 Newsgroups (20 clases temáticas). Forma parte de una serie de 5 ejecuciones (seeds 0 a 4) en las que la semilla de preentrenamiento de MultiBERTs y la semilla de ajuste fino coinciden, con el objetivo de estudiar la variabilidad entre semillas en el rendimiento del modelo.

El modelo parte de `google/multiberts-seed_4`, un BERT-base preentrenado con la semilla 4 dentro del proyecto MultiBERTs de Google, que proporciona una familia de checkpoints BERT-base con inicializaciones y orden de datos distintos para análisis de robustez. El ajuste fino se realizó sobre `SetFit/20_newsgroups` con 4 épocas, longitud máxima de 512 tokens y precisión bf16, alcanzando una precisión de 0,7067 y un macro F1 de 0,6945 en el split de test.

Es relevante ahora porque ofrece un punto de referencia reproducible y de código abierto (Apache 2.0) para investigar la varianza inducida por semillas en el ajuste fino de modelos de lenguaje, un aspecto poco documentado en la literatura de clasificación de texto. Con 109,5 millones de parámetros y un tamaño de repositorio de 0,4 GB, es ligero y fácil de desplegar en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, 12 capas, 768 dimensiones ocultas, 12 cabezas de atención) |
| Parametros totales | 109.497.620 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización dinámica posible vía transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT-base estándar (encoder transformer con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención) con una cabeza de clasificación de 20 clases añadida para la tarea de 20 Newsgroups. El checkpoint base es `google/multiberts-seed_4` (commit `8e1f8267eedb194a9779d1010656fc19e30b4e69`), que pertenece a la familia MultiBERTs de Google: una colección de modelos BERT-base preentrenados con distintas semillas de inicialización y orden de datos, diseñada para medir la variabilidad entre semillas en el preentrenamiento.

El ajuste fino se realizó sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), entrenando en el split `train` y evaluando en `test`. La configuración fue: longitud máxima de 512 tokens (con truncado), 4 épocas, tamaño de lote 8 con 2 pasos de acumulación de gradientes, optimizador AdamW con tasa de aprendizaje 2e-5, weight decay 0,01, planificador lineal con 6% de warmup y precisión bf16. No se aplicó selección de modelo: se publica el modelo tras la última época. El entrenamiento tardó 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti.

Un detalle técnico destacable es el uso del kernel GELU de `kernels-community/activation` (revisión `6064191d675bef0616c20c22cc66a24bf7a800f1`), que `transformers` 5 carga por defecto si el paquete `kernels` está instalado. Su forward pass coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta aproximadamente 1e-6 respecto a PyTorch; la reproducción bit a bit requiere el mismo kernel (la revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`, publicada el 2026-12-21, produce resultados idénticos bit a bit). El código de entrenamiento completo, la configuración y el `uv.lock` están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de texto en inglés en 20 clases temáticas (categorías de 20 Newsgroups: deportes, política, ciencia, religión, informática, etc.).
- Generación de embeddings de secuencia a partir de la representación del token [CLS], reutilizables para tareas downstream.
- Inferencia mediante el pipeline `text-classification` de `transformers`.
- Compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio).
- Soporte multilingüe limitado al inglés; no hay evidencia de capacidades en otros idiomas.

## Casos de uso

- Investigación sobre variabilidad entre semillas: el modelo sirve como una de las 5 ejecuciones de la serie para medir cómo cambia la precisión y el macro F1 al variar la semilla de preentrenamiento y de ajuste fino simultáneamente; útil para estudios de reproducibilidad en NLP.
- Clasificación de documentos de noticias y textos temáticos: con 20 clases y 512 tokens de contexto, puede etiquetar artículos, informes o publicaciones según su temática en pipelines de análisis de contenido.
- Enrutamiento de tickets o correos: se puede usar como clasificador previo para dirigir mensajes a departamentos o colas según su tema, aprovechando su ligereza (0,4 GB) para despliegue en CPU o GPU de consumo.
- Etiquetado automático de corpus para entrenamiento de modelos mayores: el modelo puede preetiquetar grandes volúmenes de texto en inglés con 20 categorías, reduciendo el coste de anotación manual.
- Moderación y organización de foros o comunidades: clasificación temática de publicaciones para indexación, búsqueda o filtrado por categoría.
- Benchmark de referencia para comparar técnicas de ajuste fino: al ser un ajuste fino estándar sin selección de modelo, sirve como línea base reproducible frente a variantes con regularización, early stopping o aumento de datos.
- Análisis de sesgo y robustez por semilla: útil para estudiar cómo la inicialización afecta al rendimiento por clase (macro F1 de 0,6945 frente a accuracy de 0,7067 sugiere desequilibrio entre clases).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (split de test de `SetFit/20_newsgroups`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,7067 |
| Macro F1 | 0,6945 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo está orientado a clasificación de texto y no a tareas generativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (109,5 M de parámetros × 4 bytes) más overhead de activaciones; menos de 0,3 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti, pero el modelo cabe en GPUs mucho más pequeñas (GTX 1650, RTX 3050, T4, etc.).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (TEI), endpoints de Hugging Face; no se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento completo (4 épocas) tardó 2,5 minutos en una RTX 5070 Ti, lo que indica una inferencia muy rápida (del orden de milisegundos por muestra en GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy 20NG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_4-20newsgroups | 109,5 M | 512 | 0,7067 | Apache 2.0 | Hugging Face |
| google/multiberts-seed_4 (base, sin ajustar) | 109,5 M | 512 | No disponible | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie (seeds 0-3) | 109,5 M | 512 | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| BERT-base uncased ajustado a 20NG (referencia común) | 110 M | 512 | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa directa con otras ejecuciones de la serie (seeds 0 a 3) es el uso previsto del modelo, pero sus métricas no están incluidas en la información disponible. No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre 20 Newsgroups (corpus de finales de los años 90), puede reflejar sesgos temáticos y de estilo de esa época; no se han documentado análisis de sesgo específicos.
- Riesgo de alucinación: no aplica en sentido generativo, pero la clasificación puede ser incorrecta en textos ambiguos o fuera de las 20 categorías; el macro F1 (0,6945) inferior a la accuracy (0,7067) indica rendimiento desigual entre clases.
- Limitaciones de contexto e idioma: ventana máxima de 512 tokens con truncado; solo inglés; textos más largos pierden información.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; sin restricciones adicionales documentadas.
- Caveats para producción: el modelo se publica tras la última época sin selección de modelo, por lo que no está optimizado para el mejor rendimiento posible; la reproducibilidad bit a bit depende del kernel GELU de `kernels-community/activation` y del stack de software (GPU, CUDA, versiones de paquetes); con `USE_HUB_KERNELS=0` los resultados pueden diferir ligeramente.
- El modelo está pensado para investigación sobre variabilidad entre semillas, no como clasificador de producción optimizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_4-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_4
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel GELU: https://huggingface.co/kernels-community/activation

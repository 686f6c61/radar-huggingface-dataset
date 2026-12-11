# Horizon-Labs/multilingual-review-stars-base

## Resumen

Multilingual review stars (base) es un modelo de clasificación de texto desarrollado por Horizon-Labs que predice la puntuación en estrellas (de 1 a 5) de reseñas de productos, hoteles, restaurantes, aplicaciones, libros o películas en aproximadamente 35 idiomas. Se construye sobre el encoder mmBERT-base de jhu-clsp, un transformer de tipo ModernBERT con 307 millones de parámetros y una ventana de contexto de 8192 tokens, lo que permite procesar reseñas largas sin truncamiento agresivo.

El modelo resuelve un problema concreto: sustituir a `nlptown/bert-base-multilingual-uncased-sentiment`, el clasificador de estrellas multilingüe de referencia, manteniendo exactamente las mismas etiquetas (`1 star` a `5 stars`) para que la migración no requiera cambios de código. Frente a ese modelo, mejora de forma notable en idiomas fuera de su distribución de entrenamiento (japonés, chino, polaco, árabe), aunque queda ligeramente por detrás en las reseñas Amazon en inglés, alemán, español y francés.

Es relevante ahora porque ofrece una alternativa con licencia Apache-2.0 (frente a la MIT de nlptown, pero con un encoder más moderno y mayor contexto), incluye pesos ONNX con una versión cuantizada int8 de 641 MB que reproduce la etiqueta top del modelo fp32 en el 99,6 % de las reseñas evaluadas, y está pensado para despliegues de inferencia a gran escala donde el coste por petición importa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (mmBERT-base), clasificación de secuencia |
| Parametros totales | 307.534.085 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | ONNX int8 (embeddings cuantizados, 641 MB); fp32 ONNX; safetensors fp32 |
| Idiomas soportados | ~35: en, de, fr, es, pt, it, nl, pl, cs, ro, sv, da, fi, hu, el, ru, uk, tt, tr, ar, fa, ur, he, hi, bn, am, sw, zh, ja, ko, vi, th, id |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT (mmBERT-base) con una cabeza de clasificación de 5 clases que corresponden a las etiquetas `1 star` a `5 stars`. ModernBERT incorpora atención con RoPE, alternancia de capas de atención global y local, y un contexto nativo de 8192 tokens, lo que lo hace adecuado para reseñas largas. El checkpoint base mmBERT está preentrenado de forma multilingüe sobre un amplio conjunto de idiomas, y Horizon-Labs lo afina para la tarea de predicción de estrellas.

El entrenamiento utiliza líneas con formato de reseña real extraídas de páginas web de los corpus FineWeb-2 y FineWeb, es decir, texto multilingüe de la web con estructura similar a opiniones de usuarios. La model card menciona un modelo profesor (Qwen3.8-27B) empleado con prompting para generar señales de evaluación comparativa, aunque los detalles completos del pipeline de destilación no están disponibles en la información proporcionada. El modelo se publica con la semilla reportada y con medias de 2 semillas (exactitud 0,536, within-one 0,882, MAE 0,594), lo que indica una validación de estabilidad del entrenamiento.

## Capacidades

- Predicción de puntuación en estrellas (1 a 5) para reseñas de productos, hoteles, restaurantes, apps, libros y películas.
- Salida de distribución de probabilidad completa sobre las 5 clases, lo que permite calcular una puntuación esperada ponderada (útil para medias y dashboards).
- Clasificación multilingüe en unos 35 idiomas, con especial mejora en idiomas no cubiertos por nlptown (japonés, chino, polaco, árabe).
- Manejo de reseñas largas gracias a la ventana de 8192 tokens.
- Compatibilidad directa con `transformers` pipeline de `text-classification` y con las etiquetas de nlptown, sin cambios de código.
- Exportación ONNX (fp32 e int8) para despliegue en entornos de inferencia optimizados.
- No soporta tool calling, function calling, agentes ni generación de texto: es un clasificador discriminativo, no un modelo generativo.
- No dispone de modo thinking ni capacidades de visión o audio.

## Casos de uso

- Monitorización de opiniones a escala: procesar millones de reseñas de múltiples mercados con el ONNX int8 (641 MB) y agregar la puntuación esperada por producto o región para paneles de calidad.
- Moderación y triaje de reseñas: clasificar automáticamente reseñas negativas (1-2 estrellas) para enrutarlas a atención al cliente, aprovechando el contexto de 8192 tokens para reseñas largas con múltiples quejas.
- Sustitución directa de nlptown en pipelines existentes: al compartir etiquetas, se puede cambiar el checkpoint sin tocar el código de post-proceso, obteniendo mejoras en mercados asiáticos y de Europa del Este.
- Analítica de e-commerce internacional: estimar la satisfacción por idioma y país en catálogos con reseñas en japonés, chino, polaco o árabe, donde nlptown rinde claramente peor (MAE 0,948 en japonés frente a 0,555 de este modelo).
- Investigación en PLN multilingüe: usar el modelo como baseline reproducible para experimentos de análisis de sentimiento ordinal o para comparar con modelos generativos de mayor tamaño.
- Enriquecimiento de datasets: etiquetar corpus de reseñas sin puntuación explícita para construir conjuntos de entrenamiento o evaluación en idiomas de bajos recursos.
- Procesamiento por lotes en CPU: la versión int8 ONNX permite desplegar en servidores sin GPU manteniendo la etiqueta top en el 99,6 % de los casos frente al fp32.

## Benchmarks y rendimiento

Evaluación sobre nueve conjuntos públicos con puntuaciones reales, ninguno usado en entrenamiento ni en selección de checkpoints.

| Modelo | Params | Licencia | Exactitud exacta | Within one star | MAE (estrellas) ↓ | MAE: 5 sets fuera de datos de nlptown ↓ | MAE: Amazon en/de/es/fr ↓ |
|---|---|---|---|---|---|---|---|
| Este modelo (base) | 307M | Apache-2.0 | 0,537 | 0,884 | 0,592 | 0,634 | 0,541 |
| multilingual-review-stars-small | 140M | Apache-2.0 | 0,510 | 0,866 | 0,641 | 0,695 | 0,573 |
| nlptown/bert-base-multilingual-uncased-sentiment | 168M | MIT | 0,503 | 0,865 | 0,716 | 0,897 | 0,490 |
| LiYuan/amazon-review-sentiment-analysis | 168M | Apache-2.0 | 0,482 | 0,802 | 0,747 | 0,910 | 0,544 |
| tabularisai/multilingual-sentiment-analysis | 135M | CC-BY-NC-4.0 | 0,357 | 0,816 | 0,877 | 0,940 | 0,799 |
| Qwen3.8-27B (profesor, con prompting) | 27B | Apache-2.0 | 0,561 | 0,897 | 0,558 | 0,593 | 0,514 |

Resultados por conjunto:

| Conjunto | n | Exacto | Within one | MAE | Exacto (nlptown) | Within one (nlptown) | MAE (nlptown) |
|---|---|---|---|---|---|---|---|
| Amazon (inglés) | 5000 | 0,593 | 0,908 | 0,516 | 0,635 | 0,945 | 0,475 |
| Amazon (alemán) | 5000 | 0,583 | 0,915 | 0,508 | 0,643 | 0,958 | 0,458 |
| Amazon (español) | 5000 | 0,536 | 0,896 | 0,559 | 0,596 | 0,950 | 0,513 |
| Amazon (francés) | 5000 | 0,518 | 0,883 | 0,582 | 0,592 | 0,950 | 0,514 |
| Amazon (japonés) | 5000 | 0,546 | 0,898 | 0,555 | 0,383 | 0,769 | 0,948 |
| Amazon (chino) | 5000 | 0,483 | 0,824 | 0,709 | 0,386 | 0,753 | 0,942 |
| Yelp (inglés) | 5000 | 0,587 | 0,954 | 0,476 | 0,574 | 0,934 | 0,583 |
| Allegro (polaco) | 1006 | 0,585 | 0,922 | 0,545 | 0,386 | 0,820 | 0,946 |
| LABR libros (árabe) | 2935 | 0,404 | 0,751 | 0,882 | 0,328 | 0,709 | 1,067 |

## Requisitos de hardware

- VRAM estimada para inferencia fp32: aproximadamente 1,3 GB solo para pesos (307M parámetros), más activaciones; en la práctica cabe en cualquier GPU con 4 GB o más.
- VRAM estimada para ONNX int8: en torno a 700 MB de pesos; puede ejecutarse en CPU con memoria RAM modesta.
- GPUs recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para alto throughput en servidor, A100 o H100 permiten procesar lotes muy grandes, aunque el modelo está sobredimensionado para ellas.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en iGPU con la versión int8.
- Opciones de despliegue: `transformers` pipeline, ONNX Runtime, Text Embeddings Inference (el tag `text-embeddings-inference` está presente), vLLM no aplica por ser un encoder de clasificación, llama.cpp no soporta esta arquitectura.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; por el tamaño y la arquitectura ModernBERT se espera un throughput alto en lote, pero no hay datos verificables.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Licencia | Rendimiento (MAE global) | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (base) | 307M | 8192 | Apache-2.0 | 0,592 | Hugging Face, ONNX incluido |
| nlptown/bert-base-multilingual-uncased-sentiment | 168M | 512 | MIT | 0,716 | Hugging Face, ampliamente adoptado |
| multilingual-review-stars-small | 140M | no disponible | Apache-2.0 | 0,641 | Hugging Face |
| LiYuan/amazon-review-sentiment-analysis | 168M | 512 | Apache-2.0 | 0,747 | Hugging Face |

Frente a nlptown, este modelo gana en MAE global (0,592 frente a 0,716) y en los cinco conjuntos fuera de la distribución probable de nlptown (0,634 frente a 0,897), pero pierde en las cuatro colecciones Amazon en inglés, alemán, español y francés (0,541 frente a 0,490). La small es más rápida y ligera, con una penalización de MAE de aproximadamente 0,05 estrellas.

## Limitaciones y advertencias

- Sesgos: al entrenarse con texto web de FineWeb y FineWeb-2, puede heredar sesgos de género, culturales o de dominio presentes en reseñas online; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar con confianza una puntuación incorrecta en reseñas ambiguas, sarcásticas o con sentimiento mixto.
- Rendimiento desigual por idioma: en árabe (LABR) el MAE es 0,882 y la exactitud 0,404, claramente por debajo de la media; en chino el MAE es 0,709. No debe asumirse calidad homogénea en los 35 idiomas.
- En las reseñas Amazon en inglés, alemán, español y francés, nlptown sigue siendo más preciso; si el despliegue es solo para esos mercados, la migración no supone una mejora.
- El contexto de 8192 tokens es amplio, pero reseñas extremadamente largas pueden requerir truncamiento; no se documenta el comportamiento en ese caso.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos de los datasets de evaluación (Yelp, Amazon) si se redistribuyen predicciones derivadas.
- El modelo está pensado exclusivamente para clasificación de estrellas; no debe emplearse para generación, resumen ni otras tareas sin un nuevo afinamiento.
- No se han publicado análisis de calibración por idioma ni curvas de fiabilidad, por lo que la puntuación esperada debe validarse en el dominio concreto antes de usarla en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-review-stars-base
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Versión small: https://huggingface.co/Horizon-Labs/multilingual-review-stars-small
- Demo en Spaces: https://huggingface.co/spaces/Horizon-Labs/multilingual-review-stars
- Modelo de referencia nlptown: https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset Amazon Reviews Classification (MTEB): https://huggingface.co/datasets/mteb/AmazonReviewsClassification
- Dataset Yelp Review Full: https://huggingface.co/datasets/Yelp/yelp_review_full
- Dataset Klej Allegro Reviews: https://huggingface.co/datasets/allegro/klej-allegro-reviews
- Dataset LABR: https://huggingface.co/datasets/mohamedadaly/labr

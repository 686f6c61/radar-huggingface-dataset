# finetunes/multiberts-seed_2-imdb

## Resumen

`finetunes/multiberts-seed_2-imdb` es un modelo de clasificación de texto binaria (análisis de sentimiento) obtenido al ajustar finamente `google/multiberts-seed_2` sobre el conjunto de datos `stanfordnlp/imdb`. Lo publica el usuario `finetunes` dentro de una serie de cinco ejecuciones (seeds 0 a 4) cuyo objetivo es estudiar la variabilidad entre semillas en el ajuste fino de modelos BERT.

El modelo emplea una arquitectura BERT estándar con 109 483 778 parámetros y una ventana de contexto de 512 tokens (longitud máxima de entrenamiento, con truncado). Su propósito no es tanto competir en la frontera de rendimiento como servir de referencia reproducible: cada ejecución `k` combina la semilla de preentrenamiento `k` de MultiBERTs con la semilla de ajuste fino `k`, de modo que las diferencias entre ejecuciones reflejan simultáneamente ambas fuentes de aleatoriedad.

Es relevante para investigadores que analizan estabilidad de resultados, sensibilidad a semillas y reproducibilidad experimental en NLP. El modelo está liberado bajo licencia Apache 2.0, se distribuye en formato safetensors y está orientado exclusivamente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only) |
| Parametros totales | 109 483 778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior no documentada) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un BERT encoder-only de la familia MultiBERTs, inicializado desde `google/multiberts-seed_2` (commit `6ca96336eb9c5571b274ec67ca5d3d88980a57eb`). Sobre la representación de la secuencia se añade una cabeza de clasificación para dos clases, entrenada sobre `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), con partición `train` para entrenamiento y `test` para evaluación.

El ajuste fino usa `max_length` de 512 con truncado, 2 épocas, batch efectivo de 16 (8 × 2 de acumulación), AdamW con learning rate 2e-05, weight decay 0.01, planificador lineal con 6 % de warmup y precisión bf16. No se realiza selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo requirió 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla de preentrenamiento de MultiBERTs es `2` y la semilla de ajuste fino (inicialización de la cabeza, dropout y orden de datos) también es `2`. Se activaron algoritmos deterministas; la igualdad bit a bit solo es esperable con la misma GPU y el mismo stack de software. El código, la configuración y el `uv.lock` están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación binaria de texto en inglés (sentimiento positivo/negativo) sobre reseñas de películas.
- Generación de puntuaciones de confianza por clase mediante la pipeline `text-classification` de Transformers.
- Entrada de hasta 512 tokens por documento, con truncado de textos más largos.
- Compatible con Text Embeddings Inference y con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un clasificador discriminativo, no un modelo generativo.
- Capacidad multilingüe limitada al inglés, según la model card.

## Casos de uso

- Análisis de sentimiento de reseñas de productos o películas: el modelo devuelve una etiqueta binaria y una probabilidad por documento, adecuado para pipelines de monitorización de opinión con textos de hasta 512 tokens.
- Filtrado de comentarios en foros o plataformas de contenido: permite separar automáticamente reseñas positivas y negativas antes de un análisis más profundo o de una revisión humana.
- Investigación sobre reproducibilidad y variabilidad entre semillas: al existir cinco ejecuciones con semillas emparejadas, sirve para medir cuánto varían las métricas y las predicciones individuales por efecto de la aleatoriedad.
- Línea base en experimentos de clasificación de texto: su configuración de entrenamiento documentada (hiperparámetros, versiones de librerías, hardware) permite reproducir resultados y comparar contra otras arquitecturas.
- Etiquetado asistido de datos: puede preanotar grandes volúmenes de reseñas para su posterior revisión humana, reduciendo el coste de construcción de conjuntos etiquetados.
- Detección de polaridad en encuestas abiertas o formularios: útil para agregar respuestas textuales breves en inglés y obtener una señal rápida de satisfacción.
- Componente de un pipeline de moderación o priorización: como clasificador ligero (109 M de parámetros), puede ejecutarse en CPU o en GPU de gama baja para triaje previo.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (partición `test` de `stanfordnlp/imdb`, métricas no verificadas):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9437 |
| Macro F1 | 0.9437 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo de pesos (109,5 M de parámetros × 4 bytes), más activaciones y overhead; en fp16/bf16 rondaría 0,22 GB de pesos.
- Cabe holgadamente en cualquier GPU de consumo, incluidas RTX 3060, RTX 4070, RTX 4090 y RTX 5070 Ti (esta última se usó para el entrenamiento).
- También es viable en CPU para volúmenes moderados de inferencia, dado su tamaño reducido.
- Opciones de despliegue: pipeline `text-classification` de Transformers, Text Embeddings Inference (TEI), endpoints de Hugging Face y exportación a ONNX o cuantización con herramientas estándar (no documentadas en la model card).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia indirecta, el ajuste fino completo (2 épocas sobre IMDB) tardó 3,6 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_2-imdb | 109,5 M | 512 | 0,9437 | Apache 2.0 | Hugging Face |
| google/multiberts-seed_2 (base, sin ajuste) | ~109 M | 512 | no disponible (no es clasificador) | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie finetunes/multiberts-seed_k-imdb | ~109 M | 512 | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que no se incluyen comparaciones numéricas con otros clasificadores.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; el rendimiento en otros idiomas no está evaluado y previsiblemente será pobre.
- Dominio restringido a reseñas de películas de IMDB; la generalización a otros dominios (reseñas de productos, redes sociales, texto técnico) no está verificada.
- Truncado a 512 tokens: los documentos más largos pierden información, lo que puede degradar la clasificación.
- Riesgo de sesgo heredado del corpus IMDB y del preentrenamiento MultiBERTs; no se documentan análisis de sesgo.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de errores de clasificación en casos ambiguos, sarcasmo o ironía.
- Las métricas declaradas (0,9437 de accuracy y macro F1) no están verificadas (`verified: false`).
- No se realizó selección de modelo: se publica el checkpoint de la última época, lo que puede no ser óptimo.
- Reproducibilidad bit a bit limitada al mismo hardware y stack de software (RTX 5070 Ti, CUDA 13.2, versiones concretas de torch, transformers, datasets, etc.).
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantías de idoneidad para dominios distintos de IMDB.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_2-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_2
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb

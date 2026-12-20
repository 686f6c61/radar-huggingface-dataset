# finetunes/multiberts-seed_0-imdb

## Resumen

`multiberts-seed_0-imdb` es un modelo de clasificación de texto binaria (análisis de sentimiento) obtenido al ajustar finamente el checkpoint `google/multiberts-seed_0` sobre el conjunto de datos IMDb (`stanfordnlp/imdb`), que contiene reseñas de películas en inglés etiquetadas como positivas o negativas. Lo publica el usuario `finetunes` dentro de una serie reproducible de cinco ejecuciones que emparejan la semilla de preentrenamiento de MultiBERTs con la semilla de ajuste fino, con el objetivo de estudiar la variabilidad entre semillas.

Arquitectura BERT estándar con 109,5 millones de parámetros totales, ventana de contexto de 512 tokens y licencia Apache 2.0. No es un modelo generativo ni un asistente conversacional: es un clasificador discriminativo de dos clases que devuelve una etiqueta y su puntuación de confianza.

Su relevancia es metodológica más que de producto: sirve como referencia reproducible para medir cuánta varianza introduce la aleatoriedad del preentrenamiento y del ajuste fino en una tarea de clasificación clásica, y como punto de partida ligero para tareas de análisis de sentimiento en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), un BERT-base preentrenado con la semilla 0 dentro del proyecto MultiBERTs, que replica el preentrenamiento de BERT con múltiples semillas para permitir estudios de reproducibilidad. Sobre esa base se añade una cabeza de clasificación de dos clases y se ajusta finamente sobre el split `train` de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), evaluando en el split `test`.

El ajuste fino usa `max_length` 512 con truncado, 2 épocas, batch efectivo de 16 (8 × 2 de acumulación), AdamW con learning rate 2e-05, weight decay 0,01, scheduler lineal con 6 % de warmup y precisión bf16. No hay selección de modelo: se publica el checkpoint de la última época. El entrenamiento completo tardó 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, y el repositorio incluye el código, la configuración y el `uv.lock` en el directorio `training/`. Se activaron algoritmos deterministas, con la advertencia de que la igualdad bit a bit solo cabe esperar en la misma GPU y el mismo stack de software.

La semilla de preentrenamiento (MultiBERTs) y la semilla de ajuste fino (inicialización de la cabeza, dropout y orden de los datos) son ambas `0`. El commit del repositorio es `a7533786e6d7128db66f1996710a268653e24c07`, con `transformers` 5.27.1, `torch` 2.16.0, `datasets` 5.2.0, `accelerate` 1.16.0 y `scikit-learn` 1.10.0.

## Capacidades

- Clasificación binaria de sentimiento en inglés sobre textos de hasta 512 tokens.
- Salida de etiqueta y puntuación de confianza mediante la pipeline `text-classification` de transformers.
- Compatible con `text-embeddings-inference` y con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no; únicamente inglés.

## Casos de uso

- Análisis de sentimiento de reseñas de productos o películas en inglés: el modelo devuelve directamente la polaridad con una precisión de 0,9416 en el test de IMDb, suficiente para paneles de opinión y monitorización de reputación.
- Moderación de comentarios y foros: clasificar automáticamente el tono de mensajes de hasta 512 tokens para priorizar revisiones humanas en colas de contenido.
- Enrutado de tickets de soporte: usar la polaridad del texto como señal auxiliar para asignar prioridad o escalar incidencias negativas.
- Investigación sobre reproducibilidad: comparar este checkpoint con las otras cuatro ejecuciones de la serie para cuantificar la varianza entre semillas en una misma tarea, con código y versiones fijadas.
- Línea base en experimentos de NLP: referencia barata y rápida (3,6 minutos de entrenamiento) frente a la que medir modelos más grandes o enfoques de ajuste más complejos.
- Etiquetado previo en pipelines de anotación: preclasificar grandes volúmenes de reseñas en inglés para reducir el trabajo manual antes de una revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | imdb / test | 0,9416 |
| Macro F1 | imdb / test | 0,9416 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 (109,5 M de parámetros), y menos de 0,5 GB en fp16/bf16 o en cuantizaciones de 8 y 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento de referencia se realizó en una RTX 5070 Ti en 3,6 minutos.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: pipeline de `transformers`, `text-embeddings-inference`, endpoints de Hugging Face, y exportación a ONNX o TorchScript para servir con menor latencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en IMDb (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_0-imdb` | 109,5 M | 512 | 0,9416 (declarado) | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_0` (base sin ajustar) | 109,5 M | 512 | no disponible (no es clasificador) | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie `finetunes/multiberts-seed_k-imdb` | 109,5 M | 512 | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de otros clasificadores de sentimiento en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; el rendimiento en otros idiomas no está evaluado y previsiblemente será pobre.
- Dominio limitado a reseñas de películas de IMDb; el rendimiento puede degradarse en textos de otros dominios (redes sociales, soporte técnico, jerga).
- Truncado a 512 tokens: los documentos más largos pierden información a partir de ese límite.
- Riesgo de alucinación bajo, pero sí riesgo de clasificaciones erróneas en textos ambiguos, irónicos o con sentimiento mixto; la puntuación de confianza debe calibrarse antes de usarla en producción.
- Sin selección de modelo: se publica el checkpoint de la última época, por lo que no hay garantía de que sea el mejor punto de la curva de validación.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- La reproducibilidad bit a bit solo está garantizada en la misma GPU y el mismo stack de software.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del dataset IMDb para usos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_0-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_0
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb

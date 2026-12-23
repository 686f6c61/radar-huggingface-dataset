# finetunes/multiberts-seed_3-20newsgroups

## Resumen

`finetunes/multiberts-seed_3-20newsgroups` es un modelo BERT afinado para clasificación de texto en 20 categorías de noticias, desarrollado por el usuario `finetunes` a partir de `google/multiberts-seed_3`. Pertenece a una serie de cinco ejecuciones (seeds 0 a 4) en las que tanto el preentrenamiento como el ajuste fino comparten semilla, con el objetivo explícito de estudiar la variación entre semillas en el rendimiento de modelos BERT.

El modelo resuelve una tarea concreta: clasificar documentos de texto en inglés dentro del conjunto de datos 20newsgroups (20 clases temáticas). Con 109,5 millones de parámetros y una ventana de contexto de 512 tokens (truncada), es un modelo pequeño y ligero, adecuado para experimentos de reproducibilidad y como referencia base en pipelines de clasificación de texto.

Su relevancia actual radica en su carácter reproducible y documentado: la model card incluye versiones exactas de paquetes, commits del repositorio, hardware utilizado y detalles sobre el kernel GELU empleado, lo que permite reproducir bit a bit los resultados en el mismo entorno. Está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 109.497.620 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea (pipeline) | text-classification |
| Dataset de entrenamiento | SetFit/20_newsgroups (20 clases) |
| Modelo base | google/multiberts-seed_3 |

## Arquitectura y entrenamiento

El modelo es un BERT estándar (transformer encoder) inicializado desde `google/multiberts-seed_3` y afinado para clasificación de texto con una cabeza de clasificación de 20 clases sobre el dataset `SetFit/20_newsgroups`. El entrenamiento se realizó durante 4 épocas con `max_length` de 512 tokens (truncado), batch de 8 con acumulación de 2, optimizador AdamW con tasa de aprendizaje 2e-05, weight decay 0.01, schedule lineal con 6 % de warmup y precisión bf16. No se realizó selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti.

La peculiaridad metodológica es que la semilla de preentrenamiento (MultiBERTs, seed 3) y la semilla de ajuste fino (inicialización de la cabeza clasificadora, dropout y orden de datos, seed 3) coinciden, formando parte de un conjunto de 5 ejecuciones diseñadas para medir la variación entre semillas. La model card documenta además el uso del kernel GELU de `kernels-community/activation` en `transformers` 5: su forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere hasta ~1e-6, por lo que la reproducción bit a bit exige el mismo kernel (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` publicada el 2026-12-21). El código completo de entrenamiento, configuración y `uv.lock` están en la carpeta `training/` del repositorio.

## Capacidades

- Clasificación de texto en inglés en 20 categorías temáticas de noticias (20newsgroups).
- Generación de embeddings de texto a partir del encoder BERT subyacente.
- Integración directa con la librería `transformers` mediante `pipeline("text-classification")`.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints de Hugging Face.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés (único idioma declarado).
- No incluye modo thinking ni capacidades generativas: es un modelo discriminativo de clasificación.

## Casos de uso

- Clasificación de noticias y artículos por temática: el modelo asigna una de las 20 categorías de 20newsgroups a textos en inglés de hasta 512 tokens, útil como componente de enrutamiento de contenidos en agregadores o archivos documentales.
- Estudio de reproducibilidad y variación entre semillas: al formar parte de una serie de 5 ejecuciones con seeds emparejadas, sirve para analizar cuánta varianza introduce la aleatoriedad del preentrenamiento y del ajuste fino en tareas de clasificación.
- Línea base (baseline) en experimentos de clasificación de texto: con 109,5 M de parámetros y un entrenamiento de 2,5 minutos, es un punto de comparación económico frente a modelos más grandes o enfoques de few-shot.
- Filtrado y moderación de contenidos temáticos: puede usarse para etiquetar grandes volúmenes de texto en inglés por categoría antes de un procesamiento posterior, aprovechando su bajo coste de inferencia.
- Extracción de características para búsqueda semántica: el encoder BERT subyacente permite obtener representaciones vectoriales de documentos para indexación y recuperación, aunque el modelo está optimizado para clasificación.
- Validación de pipelines de entrenamiento reproducible: la documentación detallada de versiones, commits y kernel GELU lo convierte en un caso de prueba para verificar que un entorno de entrenamiento reproduce resultados bit a bit.
- Clasificación por lotes en entornos con recursos limitados: su tamaño reducido permite desplegarlo en CPU o en GPU de gama media para procesar conjuntos de documentos en inglés.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split de test de `SetFit/20_newsgroups`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,7120 |
| Macro F1 | 0,6981 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un BERT de 109,5 M de parámetros en safetensors (repo de 0,4 GB), la inferencia en fp32 requiere aproximadamente 0,5 GB de VRAM para los pesos, más el overhead de activaciones según la longitud de secuencia (hasta 512 tokens).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints de Hugging Face; no se documentan opciones GGUF/llama.cpp ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles. El único dato temporal es el entrenamiento completo (4 épocas) en 2,5 minutos sobre RTX 5070 Ti.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base `google/multiberts-seed_3` comparte arquitectura y tamaño (BERT, ~110 M de parámetros) pero no está afinado para 20newsgroups; las otras ejecuciones de la serie (seeds 0, 1, 2 y 4) son comparables en metodología pero no se incluyen sus métricas en la información disponible.

| Modelo | Parametros | Contexto | Accuracy (20newsgroups test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_3-20newsgroups | 109,5 M | 512 | 0,7120 | Apache 2.0 | Hugging Face |
| google/multiberts-seed_3 (base, sin afinar) | ~110 M | 512 | no disponible | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie (seeds 0-4) | ~110 M | 512 | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado solo en inglés y sobre un corpus de noticias de los años 90 (20newsgroups), puede reflejar los sesgos temáticos y lingüísticos de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación puede ser incorrecta en textos ambiguos o fuera de las 20 categorías; el macro F1 de 0,6981 indica un margen de error apreciable.
- Limitaciones de contexto e idioma: ventana de 512 tokens con truncado, por lo que documentos más largos pierden información; solo soporta inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se documentan restricciones adicionales.
- Caveats para producción: los resultados de benchmarks están marcados como no verificados (`verified: false`); la reproducción bit a bit depende del mismo kernel GELU y del mismo stack de software y GPU; no se realizó selección de modelo (se publica la última época), lo que puede no ser óptimo para generalización.
- El modelo está pensado para estudiar variación entre semillas, no como un clasificador de producción optimizado; su uso principal es experimental.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/multiberts-seed_3-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_3
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel GELU: https://huggingface.co/kernels-community/activation

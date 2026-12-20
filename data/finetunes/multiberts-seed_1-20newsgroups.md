# finetunes/multiberts-seed_1-20newsgroups

## Resumen

`finetunes/multiberts-seed_1-20newsgroups` es un modelo BERT afinado para clasificación de texto en inglés sobre el conjunto de datos 20 Newsgroups (20 clases), desarrollado por el usuario `finetunes` a partir del checkpoint `google/multiberts-seed_1`. Forma parte de una serie de cinco ejecuciones (runs) diseñadas específicamente para estudiar la variabilidad entre semillas (seed-to-seed variation) en el ajuste fino de modelos BERT, donde la ejecución `k` emplea tanto la semilla de preentrenamiento `k` de MultiBERTs como la semilla `k` de ajuste fino.

El modelo cuenta con 109.497.620 parámetros totales en pesos y una longitud máxima de entrada de 512 tokens (truncada durante el entrenamiento). Su relevancia radica en que proporciona un punto de referencia reproducible y trazable (con seeds, commits y versiones de librerías documentadas) para investigar la sensibilidad de los resultados a las fuentes de aleatoriedad, más que por su rendimiento absoluto en la tarea de clasificación.

La licencia es Apache 2.0, lo que permite uso comercial y modificación. El repositorio ocupa aproximadamente 0.4 GB y los pesos están en formato safetensors, compatibles con la librería `transformers` y con Text Embeddings Inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional) |
| Parametros totales | 109.497.620 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `google/multiberts-seed_1` (commit `fc707bb7657051cf7d3ac47eecfbcad470de3206`), un BERT preentrenado con la semilla 1 dentro del proyecto MultiBERTs de Google. Sobre esa base se añadió una cabeza de clasificación para 20 clases y se ajustó sobre el split `train` del dataset `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), evaluándose en el split `test`.

La configuración de entrenamiento fue: `max_length` 512 con truncado, 4 épocas, batch de 8 con 2 pasos de acumulación de gradiente, optimizador AdamW con tasa de aprendizaje 2e-05, weight decay 0.01, planificador lineal con 6% de warmup y precisión bf16. No se realizó selección de modelo: se publica el checkpoint tras la última época. El tiempo de entrenamiento fue de 2.5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. Se habilitaron algoritmos deterministas, esperándose igualdad bit a bit solo en el mismo modelo de GPU y stack de software. Las semillas empleadas son `1` para el preentrenamiento MultiBERTs y `1` para el ajuste fino (inicialización de la cabeza, dropout y orden de los datos).

## Capacidades

- Clasificación de texto en inglés en 20 clases (categorías de 20 Newsgroups).
- Generación de etiquetas de clase a partir de texto de entrada de hasta 512 tokens.
- Uso directo mediante la pipeline `text-classification` de `transformers`.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento (es un modelo exclusivamente discriminativo).
- Capacidad multilingüe: no; solo inglés.

## Casos de uso

- Estudio de reproducibilidad y variabilidad entre semillas: el modelo sirve como uno de los cinco puntos de la serie para medir cuánto varían accuracy y macro F1 al cambiar la semilla de preentrenamiento y de ajuste fino, con seeds y commits documentados.
- Clasificación de documentos de noticias o foros en categorías temáticas: se puede usar la pipeline de `transformers` para asignar una de las 20 etiquetas a textos en inglés de hasta 512 tokens, por ejemplo en tareas de enrutamiento de contenido.
- Línea base (baseline) en experimentos de clasificación de texto: al ser un BERT afinado con una receta sencilla y trazable, resulta adecuado como referencia frente a modelos más grandes o métodos de ajuste más complejos.
- Enrutamiento de tickets o consultas en inglés: el modelo puede etiquetar automáticamente textos cortos en una de 20 categorías, integrándose en un pipeline de preprocesado antes de un sistema de atención.
- Evaluación de técnicas de ajuste fino: al publicarse el checkpoint de la última época sin selección de modelo, es útil para comparar recetas de entrenamiento bajo condiciones controladas.
- Docencia y experimentación académica: su tamaño (109M parámetros), entrenamiento corto (2.5 min en una GPU consumer) y licencia Apache 2.0 lo hacen apto para prácticas de ajuste fino y análisis de sensibilidad a hiperparámetros.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `SetFit/20_newsgroups` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.7079 |
| Macro F1 | 0.6945 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 109.497.620 parámetros en fp32 rondaría los 0.44 GB de pesos, y en bf16/fp16 aproximadamente 0.22 GB, más el overhead de activaciones para entradas de hasta 512 tokens.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) e incluso en CPU para inferencia.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (20newsgroups test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_1-20newsgroups | 109.497.620 | 512 | 0.7079 | Apache 2.0 | Hugging Face |
| google/multiberts-seed_1 (base, sin ajustar) | no disponible en la informacion | no disponible | no aplica (modelo base) | no disponible en la informacion | Hugging Face |
| Otras ejecuciones de la serie (seed 0, 2, 3, 4) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al estar entrenado solo en inglés y sobre 20 Newsgroups, hereda los sesgos del corpus y del preentrenamiento.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede asignar etiquetas incorrectas con confianza alta en textos fuera de dominio.
- Limitaciones de contexto e idioma: solo inglés y entradas truncadas a 512 tokens; textos más largos pierden información.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `google/multiberts-seed_1` y del dataset `SetFit/20_newsgroups`.
- Caveats para producción: los resultados (accuracy 0.7079, macro F1 0.6945) no están verificados y corresponden a un ajuste sin selección de modelo; el determinismo bit a bit solo se garantiza en el mismo modelo de GPU y stack de software; el modelo está pensado para estudiar variabilidad entre semillas, no como solución de producción optimizada.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/multiberts-seed_1-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_1
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups

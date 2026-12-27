# finetunes/multiberts-seed_13-20newsgroups

## Resumen

`finetunes/multiberts-seed_13-20newsgroups` es un modelo BERT afinado para clasificación de texto en 20 clases sobre el conjunto de datos 20 Newsgroups (`SetFit/20_newsgroups`). Lo publica el usuario `finetunes` y parte de `google/multiberts-seed_13`, uno de los checkpoints de la familia MultiBERTs de Google, diseñada para estudiar la variabilidad entre semillas de preentrenamiento.

El modelo no busca ser un clasificador de propósito general, sino una pieza de un experimento de reproducibilidad: es una de 20 ejecuciones (la semilla 13) en las que la semilla de preentrenamiento y la de ajuste fino coinciden. Incluye el código de entrenamiento, el lockfile de dependencias y los logits y embeddings de evaluación para el split de test.

Con 109,5 millones de parámetros y una licencia Apache 2.0, es relevante para investigadores que necesitan medir cuánta varianza introducen las semillas en tareas de clasificación, así como para quien busque una línea base ligera de clasificación de documentos en inglés con despliegue sencillo en `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), modelo base `google/multiberts-seed_13` |
| Parametros totales | 109.497.620 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; soporta las cuantizaciones estándar de `transformers`/llama.cpp no documentadas por el autor) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT con cabeza de clasificación lineal de 20 clases, inicializada desde `google/multiberts-seed_13` en el commit `db04544bc9fe3a2c40fff2a460003e1a4d31c85f`. MultiBERTs es la colección de checkpoints de BERT-base preentrenados con distintas semillas que Google publicó para estudiar la estabilidad del preentrenamiento.

El ajuste fino se realizó sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), entrenando con el split `train` y evaluando con `test`. Hiperparámetros: `max_length` 512 con truncado, 4 épocas, batch de 8 con acumulación ×2, AdamW con learning rate 2e-5, weight decay 0,01, schedule lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo tardó 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. Se habilitaron algoritmos deterministas y la reproducibilidad bit a bit solo se garantiza con el mismo hardware y pila de software; la activación GELU se sustituyó por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`).

## Capacidades

- Clasificación de texto en inglés en 20 categorías (temas de grupos de noticias de los años 90).
- Generación de representaciones (embeddings) de documentos mediante la salida del encoder; el autor publica `eval_embeddings.npy` con la entrada de la capa lineal final.
- Salida de logits por clase para análisis de confianza, calibración o evaluación de varianza entre semillas.
- Inferencia mediante `pipeline("text-classification")` de `transformers`.
- Compatibilidad con Text Embeddings Inference y endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es exclusivamente un clasificador encoder.

## Casos de uso

- Estudio de reproducibilidad y varianza entre semillas: combinado con los otros 19 runs (semillas 1 a 20), permite cuantificar cuánto cambia la precisión de un clasificador BERT según la semilla de preentrenamiento y la de ajuste fino.
- Clasificación de documentos en pipelines de noticias o boletines en inglés: el modelo etiqueta un texto en una de 20 categorías con un coste inferior a 0,5 GB en memoria y latencia de decenas de milisegundos en GPU.
- Análisis de confianza por clase: los logits publicados en `eval_logits.npy` y las métricas por clase permiten estudiar errores sistemáticos y calibrar umbrales de rechazo.
- Extracción de embeddings para búsqueda semántica o clustering: la salida del encoder sirve como representación de 768 dimensiones (según BERT-base) para agrupar documentos en inglés.
- Línea base en experimentos de NLP: sirve como referencia frente a modelos más grandes o enfoques de zero-shot cuando se evalúa una nueva técnica de clasificación sobre 20 Newsgroups.
- Enrutado de tickets o correos en inglés: clasificar mensajes entrantes en 20 temáticas para asignarlos a un equipo, aunque con un rendimiento moderado (70,72 % de accuracy) que exige validación adicional.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split `test` de `SetFit/20_newsgroups`):

| Metrica | Valor | Verificado |
|---|---|---|
| Accuracy | 0,7072 | No |
| Macro F1 | 0,6937 | No |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 0,5–1 GB en float32 y menos de 0,3 GB en fp16/bf16, dado el tamaño de 109,5 millones de parámetros y un repositorio de 0,4 GB.
- Cabe holgadamente en cualquier GPU de consumo reciente (RTX 3060, RTX 4090, RTX 5070 Ti usada en el entrenamiento) y también en CPU.
- Despliegue: `transformers` (`pipeline`), Text Embeddings Inference, Hugging Face Inference Endpoints (el repo está marcado como `endpoints_compatible`). No se documenta despliegue con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento completo (4 épocas sobre `train` de 20 Newsgroups) tomó 2,5 minutos en RTX 5070 Ti, lo que da una idea del coste relativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en 20 Newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_13-20newsgroups` | 109,5 M | 512 | Accuracy 0,7072 / Macro F1 0,6937 | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_13` | 109,5 M | 512 | No es clasificador; checkpoint base de preentrenamiento | Apache 2.0 | Hugging Face |
| Otros runs `finetunes/multiberts-seed_k-20newsgroups` | 109,5 M | 512 | No disponible en la información facilitada | Apache 2.0 | Hugging Face (según el autor, hay 20 runs) |
| Clasificadores BERT-base afinados en 20 Newsgroups de terceros | ~110 M | 512 | No disponible en la información facilitada | Variable | Hugging Face |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Es un experimento de reproducibilidad, no un modelo optimizado para producción: no hubo selección de hiperparámetros ni de checkpoint, y se publica la última época.
- Rendimiento moderado (accuracy 0,7072, macro F1 0,6937); no es adecuado para tareas donde se exija alta precisión sin validación previa.
- Solo inglés: no se garantiza el comportamiento en otros idiomas.
- Contexto limitado a 512 tokens con truncado; documentos largos pierden información.
- Riesgo de sesgo heredado del preentrenamiento de BERT y del corpus de 20 Newsgroups, que refleja los temas y sesgos de los grupos de noticias de los años 90.
- Reproducibilidad bit a bit dependiente del hardware (RTX 5070 Ti) y de la pila de software; el kernel GELU del Hub introduce diferencias de gradiente de hasta ~1e-6 en float32.
- Licencia Apache 2.0: permite uso comercial con atribución, pero sin que el autor ofrezca garantías sobre el rendimiento ni sobre el tratamiento de datos.
- Las métricas declaradas no están verificadas (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_13-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_13
- Conjunto de datos: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel GELU utilizado: https://huggingface.co/kernels-community/activation

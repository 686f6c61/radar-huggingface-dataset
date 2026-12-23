# finetunes/multiberts-seed_3-ag_news

## Resumen

`finetunes/multiberts-seed_3-ag_news` es un modelo BERT base afinado para clasificación de texto en cuatro categorías sobre el conjunto de datos AG News (noticias en inglés: mundo, deportes, negocios y ciencia/tecnología). Lo publica el usuario `finetunes` y parte del checkpoint `google/multiberts-seed_3`, uno de los cinco modelos MultiBERTs preentrenados por Google Research con semillas distintas para estudiar la variabilidad entre semillas.

El modelo tiene 109.485.316 parámetros (~109,5 M) y una ventana de contexto de 128 tokens, que es la longitud máxima usada durante el ajuste fino. Su interés no es tanto el rendimiento absoluto (0,9466 de accuracy y macro F1 en el split de test) como su papel en estudios de reproducibilidad: forma parte de una serie de cinco ejecuciones donde la semilla de preentrenamiento y la de ajuste fino coinciden, permitiendo medir cuánta varianza introduce el azar en el resultado final.

Es un modelo pequeño, de licencia Apache 2.0, con pesos en safetensors y totalmente compatible con la librería `transformers` y con Text Embeddings Inference. Por su tamaño y su coste de inferencia reducido, es adecuado para tareas de clasificación de titulares o textos cortos en pipelines de producción con requisitos de latencia estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, 12 capas, hidden 768) |
| Parametros totales | 109.485.316 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length usado en entrenamiento; el BERT base admite hasta 512) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización posible vía herramientas estándar como bitsandbytes u ONNX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto (4 clases) |
| Dataset de ajuste | `fancyzhx/ag_news` (split train, evaluación en test) |
| Modelo base | `google/multiberts-seed_3` (commit `e7349d42b02a2c42b87f6a01046f3f4278361e37`) |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es la de BERT base estándar: un encoder transformer de 12 capas con 768 dimensiones ocultas y 12 cabezas de atención, sobre el que se añade una cabeza de clasificación lineal de 4 salidas. El modelo base `google/multiberts-seed_3` es uno de los cinco MultiBERTs publicados por Google Research, entrenados con semillas diferentes sobre el mismo corpus para permitir estudios de varianza entre semillas. El preentrenamiento se realizó con los objetivos originales de BERT (masked language modeling y next sentence prediction).

El ajuste fino se hizo sobre `fancyzhx/ag_news` con los siguientes hiperparámetros: `max_length` de 128 tokens (con truncado), 2 épocas, batch de 32 sin acumulación, optimizador AdamW con learning rate 2e-5, weight decay 0,01, scheduler lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo por validación: se publica el checkpoint de la última época. El entrenamiento completo duró 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de preentrenamiento (MultiBERTs) y la de ajuste fino (inicialización de la cabeza, dropout y orden de datos) son ambas 3, de modo que esta ejecución es la tercera de una serie de cinco. El autor documenta además una dependencia del kernel GELU de `kernels-community/activation` que afecta a la reproducibilidad bit a bit.

## Capacidades

- Clasificación de texto en inglés en 4 categorías (mundo, deportes, negocios, ciencia/tecnología) mediante la cabeza lineal añadida.
- Generación de embeddings contextuales del token `[CLS]` y de la secuencia, aprovechables para tareas auxiliares de similitud o recuperación.
- Inferencia muy rápida y de bajo coste: 109,5 M de parámetros y contexto de 128 tokens permiten throughput alto en CPU y GPU.
- Compatible con `transformers` (`pipeline("text-classification")`) y con Text Embeddings Inference.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un clasificador puro.
- Capacidad multilingüe limitada al inglés, idioma del preentrenamiento y del dataset.

## Casos de uso

- Clasificación de titulares de noticias en agregadores: el modelo asigna una de las cuatro categorías de AG News a cada titular en milisegundos, lo que permite etiquetar feeds RSS o APIs de noticias en tiempo real con una GPU modesta o incluso en CPU.
- Moderación y enrutado de contenido en portales: clasificar piezas breves (titulares, sumarios, descripciones) antes de decidir a qué sección o cola de revisión enviarlas, aprovechando la ventana de 128 tokens suficiente para textos cortos.
- Estudio de reproducibilidad y varianza entre semillas: al formar parte de una serie de cinco ejecuciones MultiBERTs, sirve para investigar cuánto cambia la accuracy (aquí 0,9466) al variar la semilla de preentrenamiento y de ajuste, un caso de uso académico directo.
- Línea base en benchmarks de clasificación de texto: comparar arquitecturas más grandes o métodos de ajuste (LoRA, destilación) contra un BERT base bien ajustado y de coste mínimo.
- Extracción de características para pipelines de búsqueda: usar los embeddings del modelo como entrada de un índice vectorial para recuperar noticias similares por categoría o tema.
- Prototipado rápido en entornos con recursos limitados: por su tamaño (0,4 GB en disco) y su licencia Apache 2.0, es apto para pruebas en portátiles, contenedores pequeños o funciones serverless con arranque en frío aceptable.
- Clasificación por lotes en procesos ETL: procesar grandes volúmenes de titulares históricos para etiquetar corpus de noticias con fines de análisis o entrenamiento posterior de modelos más grandes.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por el Hub):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | fancyzhx/ag_news | test | 0,9466 |
| Macro F1 | fancyzhx/ag_news | test | 0,9466 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (109,5 M de parámetros, ~0,44 GB de pesos) y alrededor de 0,25 GB en fp16/bf16; el pico real depende del tamaño de batch y de la longitud de secuencia (máximo 128 tokens en este ajuste).
- GPU recomendadas: cualquier GPU consumer moderna sirve; el propio autor entrenó en una RTX 5070 Ti. Para inferencia son suficientes una RTX 3060, RTX 4060 o incluso una GTX 1650. En entornos de servidor, A100, H100 o L4 están sobredimensionadas para este modelo, pero permiten throughput muy alto con batches grandes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, y también en CPU con latencias de pocos milisegundos por muestra.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (el repo está marcado como `text-embeddings-inference` y `endpoints_compatible`), exportación a ONNX Runtime, TorchScript y cuantización con bitsandbytes o herramientas similares. No se documenta soporte específico de vLLM, llama.cpp u Ollama, aunque la conversión a GGUF es posible con herramientas externas.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento de 2 épocas sobre AG News completo (120.000 ejemplos de train) tardó 3,6 minutos en una RTX 5070 Ti, lo que da una idea del orden de magnitud del coste de cómputo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy AG News (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_3-ag_news` | 109,5 M | 128 (entrenamiento) | 0,9466 | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_3` (base sin ajustar) | 109,5 M | 512 | No disponible (no es clasificador) | Apache 2.0 | Hugging Face |
| `google-bert/bert-base-uncased` afinado en AG News | 110 M | 512 | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased` afinado en AG News | 66 M | 512 | No disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de resultados comparativos publicados para los modelos alternativos en la información proporcionada; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo hereda los sesgos del corpus de preentrenamiento de BERT y de AG News, que procede de titulares de agencias de noticias en inglés; puede reproducir sesgos de representación geográfica o temática.
- Riesgo de alucinación: bajo en sentido estricto, porque el modelo no genera texto libre, pero puede asignar categorías con confianza alta a entradas ambiguas o fuera de dominio.
- Limitaciones de contexto e idioma: la ventana efectiva es de 128 tokens (los textos más largos se truncan durante el ajuste), y el modelo solo está entrenado en inglés; su uso en otros idiomas no está respaldado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveats para producción: el modelo se publica sin selección por validación (última época), por lo que no hay garantía de que sea el mejor checkpoint de la ejecución; la reproducibilidad bit a bit depende del kernel GELU de `kernels-community/activation` y del stack de software (torch 2.16.0, transformers 5.27.1, CUDA 13.2); las métricas declaradas no están verificadas por el Hub; el modelo no soporta tool calling ni razonamiento multi-paso, por lo que no debe usarse en tareas de agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_3-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_3
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo en Hugging Face

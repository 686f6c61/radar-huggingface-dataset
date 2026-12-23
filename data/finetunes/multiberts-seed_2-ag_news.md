# finetunes/multiberts-seed_2-ag_news

## Resumen

`finetunes/multiberts-seed_2-ag_news` es un modelo de clasificación de texto en inglés obtenido al afinar el checkpoint `google/multiberts-seed_2` (una réplica reproducible de BERT-base entrenada con una semilla concreta dentro del proyecto MultiBERTs de Google) sobre el conjunto de datos `fancyzhx/ag_news`, que contiene titulares de noticias etiquetados en cuatro categorías (World, Sports, Business, Sci/Tech). El resultado es un clasificador BERT-base de 109,5 millones de parámetros con una precisión del 94,88 % en el split de test.

Su interés no es tanto el rendimiento absoluto como su valor metodológico: forma parte de una serie de cinco ejecuciones (seeds 0 a 4) en las que la semilla de preentrenamiento y la de ajuste fino coinciden, lo que permite estudiar la varianza entre semillas en el pipeline completo (preentrenamiento + fine-tuning). Todo el proceso está documentado con commits, versiones de librerías y hardware, lo que lo convierte en una pieza útil para investigación en reproducibilidad de modelos de lenguaje pequeños.

Es un modelo de alcance limitado: solo clasifica texto en inglés en cuatro clases y no genera texto ni mantiene conversaciones. Su licencia Apache 2.0 y su tamaño reducido lo hacen trivial de desplegar en CPU o en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, hidden 768, 12 cabezas de atención) con cabeza de clasificación de 4 clases |
| Parametros totales | 109.485.316 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (max_length usado en entrenamiento; la arquitectura BERT-base admite hasta 512 posiciones) |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors en fp32/bf16 es convertible a int8, GGUF (Q4/Q8) y ONNX mediante herramientas estándar |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/multiberts-seed_2` en el commit `6ca96336eb9c5571b274ec67ca5d3d88980a57eb`, un BERT-base preentrenado con la semilla 2 dentro del proyecto MultiBERTs. Sobre esa base se añadió una cabeza de clasificación lineal de 4 clases y se afinó sobre `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), usando el split `train` para entrenamiento y `test` para evaluación.

Los hiperparámetros documentados son: `max_length` 128 con truncado, 2 épocas, batch de 32 sin acumulación de gradientes, optimizador AdamW con learning rate 2e-05 y weight decay 0,01, scheduler lineal con 6 % de warmup y precisión bf16. No se aplicó selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo tardó 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18.

La reproducibilidad es el eje del proyecto. La semilla de preentrenamiento (MultiBERTs) y la de ajuste fino (inicialización de la cabeza, dropout y orden de datos) son ambas 2. Se activaron algoritmos deterministas y se registran las versiones exactas de `torch` (2.16.0), `transformers` (5.27.1), `datasets` (5.2.0), `accelerate` (1.16.0), `scikit-learn` (1.10.0), `numpy` (2.5.5) y `huggingface-hub` (2.8.0). Un detalle relevante: `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation` (revisión `6064191d675bef0616c20c22cc66a24bf7a800f1`), cuyo gradiente en float32 difiere del de PyTorch en hasta ~1e-6; la reproducción bit a bit exige ese mismo kernel (la revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` produce resultados idénticos bit a bit). Con `USE_HUB_KERNELS=0` los resultados varían ligeramente. La igualdad bit a bit solo es esperable en el mismo modelo de GPU y stack de software.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de noticias: World, Sports, Business y Sci/Tech.
- Entrada de hasta 128 tokens por documento (truncado automático en el pipeline); textos más largos pierden información por el final.
- Inferencia por lotes mediante `transformers.pipeline("text-classification")` o `text-embeddings-inference` (etiqueta `text-embeddings-inference` y `endpoints_compatible` en el Hub).
- Integración directa con la API de inferencia de Hugging Face y con `transformers` 5.x.
- No soporta generación de texto, razonamiento multi-paso, tool calling, function calling, agentes, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: ninguna; solo inglés.

## Casos de uso

- Clasificación de titulares de noticias en un agregador: el modelo asigna una de las cuatro categorías a cada titular en una sola pasada, con 128 tokens de entrada suficientes para titulares y entradillas cortas. Su precisión del 94,88 % en AG News lo hace adecuado para etiquetado automático de feeds con revisión humana opcional.
- Enrutamiento de contenidos en un CMS: antes de publicar, el modelo determina la sección (deportes, negocios, ciencia/tecnología, internacional) y asigna la categoría por defecto, reduciendo el trabajo manual de los editores.
- Filtrado y segmentación de corpus para investigación: al ser un BERT-base con licencia Apache 2.0 y entrenamiento reproducible, sirve para construir subconjuntos etiquetados de noticias en inglés dentro de pipelines de curación de datos.
- Estudio de varianza entre semillas: junto con las otras cuatro ejecuciones del proyecto (seeds 0 a 4), permite medir cuánto cambia la precisión y el comportamiento del modelo solo por cambiar la semilla de preentrenamiento y de fine-tuning, un caso de uso metodológico directo.
- Línea base en experimentos de clasificación: cualquier trabajo que evalúe técnicas de ajuste eficiente, destilación o cuantización sobre AG News puede compararse contra este checkpoint, que documenta hiperparámetros, commits y versiones exactas.
- Servicio de inferencia ligero en CPU: con 109,5 millones de parámetros y pesos safetensors de 0,4 GB, el modelo se despliega en contenedores sin GPU para clasificar volúmenes moderados de titulares con latencia de milisegundos por lote.
- Monitorización de medios: agrupar titulares por temática a lo largo del tiempo para detectar cambios en la cobertura (por ejemplo, aumento de noticias de Sci/Tech o Business) en un flujo diario.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el split `test` de `fancyzhx/ag_news`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9488 |
| Macro F1 | 0,9488 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la información disponible. La coincidencia exacta entre accuracy y macro F1 indica un rendimiento equilibrado entre las cuatro clases del dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,44 GB en fp32 (109,5 M de parámetros × 4 bytes); ~0,22 GB en fp16/bf16; ~0,11 GB en int8; ~0,06 GB en int4. Con activaciones y overhead del runtime, el consumo real ronda 0,5-1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento documentado se hizo en una RTX 5070 Ti, pero la inferencia funciona igual en RTX 3060, RTX 4090, A100, H100 o incluso en CPU.
- Cabe holgadamente en GPU de consumo: sí, en cualquier tarjeta moderna, incluida la gama integrada.
- Opciones de despliegue: `transformers` (pipeline de text-classification), `text-embeddings-inference` (etiqueta oficial del repo), endpoints de inferencia de Hugging Face, exportación a ONNX y conversión a GGUF para llama.cpp/Ollama si se necesita despliegue fuera de Python.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento completo (2 épocas sobre AG News, ~120 000 ejemplos) tardó 3,7 minutos en una RTX 5070 Ti, lo que da una idea del orden de magnitud del coste de cómputo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_2-ag_news | 109,5 M | 128 tokens (entrenamiento) | 0,9488 | Apache 2.0 | Hugging Face |
| google/multiberts-seed_2 | 109,5 M | 512 tokens (BERT-base) | No disponible (checkpoint base sin cabeza de clasificación) | Apache 2.0 | Hugging Face |
| BERT-base uncased afinado en AG News (referencias habituales) | ~110 M | 512 tokens | ~0,94-0,95 según ejecución | Apache 2.0 | Hugging Face |
| DistilBERT-base afinado en AG News | ~66 M | 512 tokens | ~0,94 | Apache 2.0 | Hugging Face |

La comparativa con otros checkpoints afinados en AG News se basa en el rango típico publicado para BERT-base y DistilBERT en ese dataset; no se dispone de cifras verificadas de esos modelos en la información proporcionada. La diferencia clave de este checkpoint frente a un BERT-base afinado convencional es la trazabilidad completa de semillas, commits y versiones de software, no una ventaja de rendimiento.

## Limitaciones y advertencias

- Dominio y tarea restringidos: solo clasifica noticias en inglés en cuatro clases; no es un modelo de propósito general y no debe usarse para generación, preguntas y respuestas ni otras tareas sin reentrenar la cabeza.
- Truncado a 128 tokens: los documentos más largos pierden el final del texto, lo que puede degradar la clasificación de artículos completos frente a titulares.
- Sesgos: no se documentan análisis de sesgo en la model card; al entrenarse sobre AG News, hereda la distribución y los sesgos de ese corpus (predominio de noticias en inglés de medios occidentales).
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en titulares ambiguos o de temática mixta; el modelo devuelve una etiqueta con puntuación de confianza que conviene umbralizar en producción.
- Sin selección de modelo: se publica el checkpoint de la última época sin validación intermedia, por lo que no hay garantía de que sea el mejor punto de la curva de entrenamiento.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza con el mismo kernel GELU del Hub, la misma GPU y el mismo stack de software; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, pero el modelo base y el dataset tienen sus propias condiciones que conviene revisar.
- Uso previsto: el propio autor lo orienta al estudio de la variación entre semillas, no a un despliegue de producción a gran escala sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_2-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_2
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation

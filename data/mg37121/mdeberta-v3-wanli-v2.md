# mg37121/mDeBERTa-v3-wanli-v2

## Resumen

mDeBERTa-v3-wanli-v2 es un modelo de clasificación de texto obtenido mediante ajuste fino supervisado de MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7, un modelo base de inferencia de lenguaje natural multilingüe derivado de la arquitectura DeBERTa-v2. Lo publica el usuario mg37121 en Hugging Face y está pensado para tareas de clasificación de secuencias (pipeline text-classification), presumiblemente en el ámbito del corpus WANLI, aunque la model card no documenta el conjunto de datos de entrenamiento.

El modelo cuenta con 278.811.651 parámetros y un repositorio de 0,6 GB en formato safetensors, lo que lo sitúa en la categoría de modelos encoder de tamaño medio (base). Se distribuye bajo licencia MIT, lo que facilita su uso comercial, y es compatible con Text Embeddings Inference y endpoints de Hugging Face. Su relevancia práctica es limitada: se trata de un ajuste fino de bajo perfil, con métricas de validación moderadas y sin documentación sobre el dataset ni los idiomas cubiertos.

La información disponible es escasa: la model card fue generada automáticamente por el Trainer de Hugging Face, no incluye descripción del uso previsto, ni composición de datos, ni resultados de benchmarks en el model-index (la lista de resultados está vacía). Cualquier evaluación debe basarse en las métricas de validación declaradas y en las características heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (encoder transformer, ajuste fino de mDeBERTa-v3-base-xnli-multilingual-nli-2mil7) |
| Parametros totales | 278.811.651 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantizacion no documentada) |
| Idiomas soportados | no disponible (heredados del modelo base multilingüe, sin confirmar) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es DeBERTa-v2, un encoder transformer con atención disentangled y mecanismo de posición relativa mejorado respecto a BERT. El modelo parte de MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7, un checkpoint multilingüe ajustado para inferencia de lenguaje natural (NLI) sobre 2,7 millones de pares, y sobre él se aplica un ajuste fino supervisado de clasificación.

El entrenamiento se realizó durante 3 épocas con un learning rate de 5e-06, batch size de 16 (evaluación de 32), optimizador AdamW con betas (0,9; 0,999), scheduler lineal con warmup del 10 % y semilla 42, usando Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO (poco habitual en clasificación). Las métricas de validación muestran un sobreajuste temprano: la accuracy cae de 0,8079 en el step 100 a 0,6551 en el step 600, con la mejor validación en el step 100.

## Capacidades

- Clasificación de texto por secuencias (pipeline text-classification), con salida de etiquetas y puntuaciones de confianza.
- Clasificación de pares de frases (sentence-pair classification), heredada de la formulación NLI del modelo base.
- Capacidades multilingües potenciales derivadas del modelo base, aunque no confirmadas en la model card.
- Integración con la librería transformers y con Text Embeddings Inference.
- Compatibilidad con endpoints de Hugging Face.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido (no es un modelo generativo).

## Casos de uso

- Clasificación de pares de frases para detección de contradicción o implicación: el modelo puede asignar una etiqueta a un par (premisa, hipótesis), aprovechando su origen en NLI, aunque la calidad debe validarse por dominio.
- Filtrado de contenido en pipelines de moderación: clasificación binaria o multiclase de textos cortos con un encoder de 278 M de parámetros, adecuado por su bajo coste de inferencia frente a modelos generativos.
- Etiquetado de reseñas o tickets de soporte: clasificación de categorías o sentimiento sobre textos de entrada, con despliegue en CPU o GPU modesta.
- Enrutamiento de consultas en sistemas RAG: clasificación de la intención o del tipo de consulta antes de recuperar documentos, usando el modelo como clasificador ligero.
- Análisis de encuestas y formularios: clasificación automática de respuestas abiertas en categorías predefinidas, con throughput alto gracias al tamaño base.
- Detección de duplicados o similitud semántica aproximada: uso del encoder para generar representaciones y clasificar pares como equivalentes o no, si el ajuste fino lo permite.
- Prototipado e investigación: punto de partida para ajustes finos adicionales sobre el checkpoint NLI multilingüe, dado su licencia MIT y su tamaño manejable.

## Benchmarks y rendimiento

El model-index de la model card no contiene resultados (`results: []`). Las únicas métricas disponibles son las de validación durante el entrenamiento:

| Step | Epoch | Validation loss | Accuracy | F1 macro |
|---|---|---|---|---|
| 100 | 0,02 | 0,5036 | 0,8079 | 0,7995 |
| 200 | 0,04 | 0,4951 | 0,7962 | 0,7953 |
| 300 | 0,06 | 0,4996 | 0,8010 | 0,7984 |
| 400 | 0,08 | 0,6837 | 0,7067 | 0,7086 |
| 500 | 0,10 | 0,8886 | 0,6473 | 0,6367 |
| 600 | 0,12 | 0,8129 | 0,6551 | 0,6534 |

Resultado final declarado en la model card: loss 0,8129, accuracy 0,6551, F1 macro 0,6534. No se han publicado resultados de benchmarks estándar (MMLU, GLUE, XNLI, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos (278,8 M de parámetros × 4 bytes), más activaciones y overhead del runtime; en la práctica, 2-3 GB.
- VRAM estimada en fp16: aproximadamente 0,56 GB para pesos; en la práctica, 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 3060 o T4 son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (pipeline), Text Embeddings Inference (TEI), endpoints de Hugging Face, ONNX Runtime; llama.cpp y Ollama no aplican al ser un encoder de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera throughput alto en GPU y moderado en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mDeBERTa-v3-wanli-v2 | 278,8 M | no disponible | Clasificación de texto | MIT | Hugging Face |
| MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7 | ~278 M (base) | 512 tokens (típico en DeBERTa-v2, no confirmado) | NLI multilingüe | MIT | Hugging Face |
| mDeBERTa-v3-base (Microsoft) | ~278 M | 512 tokens (típico) | Modelo base multilingüe | MIT | Hugging Face |
| XLM-RoBERTa base | ~278 M | 512 tokens | Modelo base multilingüe | MIT | Hugging Face |

La comparación de rendimiento con alternativas no está disponible: no hay benchmarks publicados para este checkpoint ni métricas comparables en la información proporcionada. El modelo base de MoritzLaurer está entrenado sobre 2,7 millones de pares NLI multilingües, lo que le da una ventaja documentada en esa tarea frente a un mDeBERTa-v3-base sin ajuste.

## Limitaciones y advertencias

- Model card generada automáticamente: no documenta el dataset de entrenamiento, el uso previsto ni los idiomas cubiertos.
- Sobreajuste evidente: la accuracy cae de 0,8079 a 0,6551 entre los steps 100 y 600; el checkpoint final no es el mejor en validación.
- Métricas moderadas: accuracy 0,6551 y F1 macro 0,6534 en el conjunto de evaluación, insuficientes para muchos casos de producción sin validación adicional.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza.
- Idiomas no confirmados: aunque el modelo base es multilingüe, no hay evidencia de que el ajuste fino preserve el rendimiento en todos los idiomas.
- Longitud de contexto no documentada; se asume la típica de DeBERTa-v2 (512 tokens), pero no está confirmado.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin descargas ni likes: modelo de muy baja adopción, sin validación comunitaria; no se recomienda para producción sin evaluación propia.
- Incompatibilidad con tareas generativas: es un encoder de clasificación, no un modelo de chat ni de generación de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mg37121/mDeBERTa-v3-wanli-v2
- Modelo base: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7
- Repositorio DeBERTa (Microsoft): https://github.com/microsoft/DeBERTa
- Documentación de Transformers: https://huggingface.co/docs/transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference

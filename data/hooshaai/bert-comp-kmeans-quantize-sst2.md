# Hooshaai/bert-comp-kmeans-quantize-sst2

## Resumen

`Hooshaai/bert-comp-kmeans-quantize-sst2` es un checkpoint de clasificación de sentimiento en inglés obtenido a partir de `google-bert/bert-base-uncased` (109,48 M de parámetros, 12 capas, dimensión oculta 768), afinado sobre GLUE SST-2 y comprimido físicamente mediante el motor `kmeans_quantize` de la librería NeuralOps (cuantización por agrupamiento KMeans con estimación de gradiente STE). El resultado es un modelo de 24.567.554 parámetros efectivos, es decir, una reducción del 77,56 % y una ratio de compresión física de 4,456x, con un tamaño de repositorio de 0,2 GB.

La relevancia del checkpoint radica en que mantiene la precisión del profesor: declara 91,74 % de accuracy en la partición de validación de GLUE SST-2 frente al 91,63 % del `bert-base-uncased` original, una ganancia de +0,11 puntos, sin necesidad de aplicar recuperación LoRA (`LoRA Recovery Applied: False` según la model card). El autor publica además una evaluación multi-rango (k=256, 128, 64 y 32) sobre 872 muestras de validación en una RTX 3090, donde los cuatro rangos reportan el mismo resultado, y serializa en el repositorio el checkpoint correspondiente a k=32.

Se trata de un modelo de nicho, orientado a experimentación en compresión de modelos y a pipelines de clasificación binaria de sentimiento en inglés; no es un modelo generativo ni un LLM, sino un encoder BERT con cabeza de clasificación de dos etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, D=768), con cabeza de clasificación de secuencias (2 etiquetas) |
| Parametros totales | 24.567.554 tras compresión (base original: 109.483.778; reducción del 77,56 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base `bert-base-uncased` admite 512 tokens) |
| Tipos de cuantizacion | `kmeans_quantize` (agrupamiento KMeans / Lloyd-Max 1D con STE); rango serializado k=32 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict comprimido), `config.json`, `compression_summary.json`, assets de tokenizador de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un encoder transformer de 12 capas y 768 dimensiones de ocultación, afinado previamente para GLUE SST-2. Sobre ese checkpoint se aplica el compresor `kmeans_quantize` de NeuralOps (`kmeans_factory`, familia `quantization`), que realiza una cuantización por clustering de pesos mediante Lloyd-Max 1D vectorizado sobre los tensores de peso, con estimación de gradiente mediante STE (straight-through estimator). La compresión es física: el recuento de parámetros baja de 109.483.778 a 24.567.554, lo que se traduce en una ratio de 4,456x y un ahorro del 77,56 %.

El procedimiento de evaluación descrito en la model card aplica, cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, un ajuste LoRA de recuperación con r=8, 50 pasos, lr=2e-4 y un presupuesto de 45 segundos. En el rango serializado (k=32) no fue necesario activar esa recuperación: la precisión zero-shot ya iguala al profesor. La evaluación se ejecutó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la partición de validación de GLUE SST-2 (872 muestras). No se detallan en la información disponible la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO (no aplicable en un modelo de clasificación).

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre textos de entrada.
- Inferencia de una sola pasada por secuencia; no genera texto.
- Acepta entradas tokenizadas con el vocabulario estándar de `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`).
- Carga mediante la API de NeuralOps (`load_surgeried_model`) o reconstruyendo la topología comprimida con `compress_model` y cargando el state dict con `strict=False`.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no; únicamente inglés.

## Casos de uso

- Análisis de opiniones en inglés a escala: clasificación de reseñas de producto o comentarios de usuarios en lotes, aprovechando que el checkpoint ocupa 209,0 MB y reduce el coste de memoria y almacenamiento frente al BERT-base original.
- Moderación de contenido basada en polaridad: filtrado previo de mensajes negativos en foros o secciones de comentarios, con el modelo como primera etapa de un pipeline de moderación más amplio.
- Monitorización de marca en redes sociales: agregación de sentimiento por lotes horarios sobre textos en inglés, donde la compresión de 4,456x permite desplegar muchas instancias en una sola GPU.
- Clasificación en entornos con recursos limitados: despliegue en CPU o en GPU de gama de consumo para servicios de análisis de sentimiento con requisitos de memoria reducidos.
- Investigación en compresión de modelos: uso como referencia reproducible de la técnica `kmeans_quantize` de NeuralOps, comparando el rango k=32 serializado con los rangos k=256, 128 y 64 evaluados en la model card.
- Evaluación comparativa de métodos de cuantización: línea base para medir la pérdida de precisión de otras técnicas (poda, cuantización de enteros, destilación) sobre el mismo par profesor/alumno en GLUE SST-2.
- Integración en pipelines de CI/CD de modelos: verificación automática de que un checkpoint comprimido mantiene la paridad de accuracy frente al profesor (91,63 % de referencia) antes de promoverlo a producción.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validación, accuracy (checkpoint k=32) | 91,74 % |
| GLUE SST-2, validación, accuracy (profesor `bert-base-uncased`) | 91,63 % |
| Delta de paridad frente al profesor | +0,11 % |

Evaluación multi-rango declarada por el autor (872 muestras de validación, RTX 3090):

| Rango (k) | Ratio fisica | Parametros comprimidos | Zero-shot Acc | Healed Acc | Paridad vs profesor |
|---|---|---|---|---|---|
| 256 | 4,46x | 24.567.554 (-77,6 %) | 91,74 % | 91,74 % | +0,11 % |
| 128 | 4,46x | 24.567.554 (-77,6 %) | 91,74 % | 91,74 % | +0,11 % |
| 64 | 4,46x | 24.567.554 (-77,6 %) | 91,74 % | 91,74 % | +0,11 % |
| 32 (serializado) | 4,46x | 24.567.554 (-77,6 %) | 91,74 % | 91,74 % | +0,11 % |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint serializado pesa 209,0 MB en `pytorch_model.bin`, por lo que la inferencia en FP32 cabe holgadamente en cualquier GPU con 1-2 GB de VRAM libre; en CPU también es viable para lotes pequeños.
- GPU recomendadas: la evaluación del autor se realizó en una NVIDIA GeForce RTX 3090 (24 GB); el modelo es igualmente apto para RTX 4090, A100, H100 o GPUs de gama media y baja, dado su tamaño reducido.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1 GB de VRAM (GTX 1650, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: carga mediante la librería NeuralOps (`load_surgeried_model`) o reconstrucción con `compress_model` y `BertForSequenceClassification` de Transformers; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-kmeans-quantize-sst2` | 24.567.554 (comprimido) | No disponible | 91,74 % (declarado, no verificado) | MIT | Hugging Face, 52 descargas |
| `google-bert/bert-base-uncased` (profesor) | 109.483.778 | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| Alternativas de clasificación SST-2 de otros autores | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al par profesor/alumno documentado por el autor; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al derivar de `bert-base-uncased`, hereda los sesgos del corpus de preentrenamiento original en inglés.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos, irónicos o de dominio muy distinto al de SST-2 (reseñas de películas).
- Limitaciones de contexto e idioma: solo inglés; la longitud máxima de contexto no se especifica en la información disponible (el modelo base admite 512 tokens).
- Restricciones de licencia: MIT, con enlace a la licencia del repositorio NeuralOps (`https://github.com/tahamajs/NeuralOps/blob/main/LICENSE`); permite uso comercial sin restricciones documentadas.
- Caveats para producción: el accuracy de 91,74 % está declarado por el autor con `verified: false`; el modelo requiere la librería NeuralOps para reconstruir la topología comprimida antes de cargar el state dict (`strict=False`), lo que añade una dependencia externa al pipeline de despliegue. El repositorio tiene 52 descargas y 0 likes, por lo que no cuenta con validación comunitaria.
- La model card incluye un ejemplo de código que referencia el repositorio `tahamajs/bert-comp-kmeans-quantize-sst2`, distinto del ID `Hooshaai/bert-comp-kmeans-quantize-sst2` de este repositorio; conviene verificar el ID correcto antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-kmeans-quantize-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/kmeans_quantize.py
- Dataset: https://huggingface.co/datasets/nyu-mll/glue

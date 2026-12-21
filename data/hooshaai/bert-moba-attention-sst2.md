# Hooshaai/bert-moba-attention-sst2

## Resumen

`Hooshaai/bert-moba-attention-sst2` es un checkpoint de clasificación de texto en inglés derivado de `google-bert/bert-base-uncased` en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `moba_attention`, una atención subcuadrática con complejidad efectiva O(N) u O(N log N) frente a la O(N²) de la multi-head attention estándar. Lo publica Hooshaai (Mohammad Taha Majlesi) dentro de la librería NeuralOps, y está ajustado y destilado sobre la tarea SST-2 del benchmark GLUE.

El modelo resuelve un problema de eficiencia estructural: mantener la calidad de un BERT-Base de 110 millones de parámetros en clasificación de sentimiento binaria reduciendo el coste asintótico de la atención. Según la model card, el estudiante destilado alcanza un 91,97 % de accuracy en la partición de validación de SST-2 (872 muestras), frente al 91,63 % del profesor `bert-base-uncased`, con una mejora de +0,34 puntos porcentuales.

Su relevancia práctica es doble: por un lado, sirve como referencia reproducible de sustitución modular de atención sobre un backbone conocido; por otro, el repositorio aplica una serialización "attention-only" en FP16 de unos 55 MB (frente a los ~450 MB de los pesos base congelados), lo que reduce el ancho de banda de descarga y el almacenamiento en pipelines de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas) con atención `moba_attention` subcuadrática |
| Parametros totales | ~110 M (backbone BERT-Base) más cabeza de clasificación; el repo solo serializa atención y cabeza (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT-Base; no se especifica otro en la información disponible) |
| Tipos de cuantizacion | FP16 en los pesos de atención (`attention_weights.safetensors`); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`), serialización modular attention-only |
| Libreria | neuralops (con shim de código remoto para `transformers`) |
| Tarea / pipeline | `text-classification` (clasificación binaria de sentimiento) |
| Dataset de evaluación | GLUE SST-2 (validación, 872 muestras) |
| Tamano del repo | 0,5 GB |
| Descargas / likes | 53 descargas, 0 likes |

## Arquitectura y entrenamiento

El backbone es `bert-base-uncased`: 12 capas de encoder, embeddings de 768 dimensiones y 12 cabezas de atención. La modificación clave es que la atención softmax cuadrática original se reemplaza en todas las capas por `moba_attention`, un mecanismo de atención subcuadrática con coste efectivo O(N) u O(N log N). Los pesos base de BERT permanecen congelados y se inicializan en tiempo de carga desde `bert-base-uncased`; el repositorio solo distribuye los parámetros de atención destilados y la cabeza de clasificación de la tarea.

El entrenamiento sigue el protocolo de destilación de NeuralOps, descrito como "Cached Representation Distillation": alineación offline de representaciones del profesor (sin asignar VRAM al profesor durante el ajuste). Se ejecutaron 150 pasos de optimización en dos fases: una primera etapa de alineación de subespacios ocultos y una segunda etapa con pérdida KL sobre logits más entropía cruzada de la tarea. La model card reporta 48,8 s de entrenamiento, 25 176,1 tokens/s de throughput efectivo y un pico de 23 021 MB de VRAM en una NVIDIA GeForce RTX 3090 de 24 GB (clúster HPC Sharif). No se documenta el número de tokens de entrenamiento ni la composición exacta del dataset más allá de GLUE SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre texto corto y medio, hasta el límite de 512 tokens del tokenizador de BERT.
- Inferencia con atención subcuadrática, lo que reduce el coste computacional en secuencias largas respecto a la atención cuadrática estándar.
- Carga modular: los pesos de atención se aplican sobre el backbone congelado `bert-base-uncased` mediante código remoto (`trust_remote_code=True`) o la API `load_pretrained_bert` de NeuralOps.
- Integración con `AutoModelForSequenceClassification` y `AutoTokenizer` de Hugging Face Transformers.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento; el modelo es exclusivamente un clasificador de secuencias.
- Capacidad multilingüe limitada al inglés, heredada del tokenizador `uncased` de BERT-Base.

## Casos de uso

- Análisis de opiniones en productos y reseñas: clasificar reseñas de comercio electrónico en positivas o negativas con un modelo de 110 M de parámetros, adecuado para volúmenes altos donde el coste por inferencia importa más que la flexibilidad generativa.
- Monitorización de redes sociales: procesar menciones y publicaciones en inglés en streaming para detectar sentimiento negativo y activar alertas de reputación, aprovechando la atención subcuadrática para lotes con textos relativamente largos.
- Enrutado de tickets de soporte: etiquetar automáticamente la polaridad de mensajes de clientes como señal previa a un sistema de priorización o escalado, con latencia baja en GPU consumer.
- Filtrado de datos para entrenamiento: puntuar corpus en inglés y descartar fragmentos con sentimiento claramente negativo o positivo en pipelines de curación de datasets.
- Evaluación comparativa de mecanismos de atención: usar el checkpoint como referencia reproducible para medir el impacto de `moba_attention` frente a atención cuadrática en una tarea GLUE estándar, con la misma arquitectura base y el mismo split de validación.
- Clasificación en entornos con recursos limitados: desplegar el modelo en una GPU de 24 GB o inferior (el checkpoint descargable son ~55 MB más el backbone base) para servicios de análisis de texto en inglés con requisitos de memoria ajustados.
- Baseline de destilación: servir como estudiante de referencia en experimentos de destilación de conocimiento sobre BERT, dado que la model card documenta el protocolo, los pasos y las métricas del proceso.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`moba_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 91,63 % | 91,97 % | +0,34 % |
| Entropía cruzada de validación | 0,2428 | No calibrado | 0,2893 | Convergido |

Telemetría de entrenamiento reportada: 48,8 s de duración, 150 pasos de optimización, 25 176,1 tokens/s de throughput efectivo y 23 021 MB de pico de VRAM en una RTX 3090 de 24 GB. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone BERT-Base en FP32 ocupa aproximadamente 440 MB de pesos; en FP16, unos 220 MB. Con activaciones y lotes pequeños, la inferencia cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; la model card cita una RTX 3090 (24 GB) para el entrenamiento, no para la inferencia.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs de portátil con 4 GB o más; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API `neuralops.hub.bert_zoo.load_pretrained_bert` o `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no se publican cifras de latencia de inferencia; el único dato de throughput es el de entrenamiento (25 176,1 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-moba-attention-sst2` | ~110 M (backbone) + cabeza; repo ~55 MB | 512 tokens | 91,97 % (reportado) | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (reportado en la model card) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, `transformers` estándar |

La comparativa se limita a alternativas de la misma familia (BERT-Base y destilados de BERT para SST-2); no se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que las cifras de accuracy solo son directamente comparables con el profesor citado en la model card.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado para clasificación binaria de sentimiento en inglés; no es un modelo generativo ni un asistente conversacional.
- La evaluación se limita a la partición de validación de SST-2 (872 muestras); no hay resultados en otros subsets de GLUE ni en dominios fuera de reseñas, por lo que la generalización a otros textos en inglés no está verificada.
- La atención subcuadrática `moba_attention` es una modificación no estándar: requiere `trust_remote_code=True` y ejecutar código remoto del autor, lo que implica revisar el shim `modeling_neuralops_bert.py` antes de usarlo en producción.
- Los pesos base de BERT no se incluyen en el repositorio; la carga depende de descargar `bert-base-uncased` por separado y de que ese backbone siga disponible.
- La entropía cruzada de validación del estudiante (0,2893) es peor que la del profesor (0,2428) pese a la mejora en accuracy, lo que sugiere una calibración de probabilidades menos fiable; conviene no usar las probabilidades directamente como confianza sin recalibración.
- El repositorio tiene 53 descargas y 0 likes, y no se documentan auditorías externas ni evaluaciones independientes; la reproducibilidad depende del código y los datos del autor.
- Licencia MIT: permite uso comercial, pero al ser un derivado de `bert-base-uncased` (Apache 2.0) conviene conservar las atribuciones correspondientes.
- No se documentan sesgos específicos del modelo; al heredar el tokenizador y el backbone de BERT-Base en inglés, es previsible que arrastre sesgos de género, raza y dominio presentes en los datos originales, aunque no hay mediciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-moba-attention-sst2
- Backbone base: https://huggingface.co/google-bert/bert-base-uncased
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia en GitHub: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Blog de investigación: https://hooshaai.substack.com/
- GitHub de Hoosha AI: https://github.com/Hooshaai

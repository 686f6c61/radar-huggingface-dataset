# Hooshaai/svd-linear-attention-distilbert_agnews_full_zeros

## Resumen

`svd-linear-attention-distilbert_agnews_full_zeros` es un modelo de clasificación de texto en inglés publicado por Hooshaai (autores: Mohammad Taha Majlesi y Hoosha AI) como parte de la librería NeuralOps. Se trata de un fine-tuning de `distilbert/distilbert-base-uncased` sobre el dataset AG News (`fancyzhx/ag_news`), orientado a clasificación de noticias en cuatro categorías.

El modelo forma parte de una línea experimental de compresión de transformers mediante SVD y atención lineal. En esta variante concreta, el sufijo `full_zeros` indica un punto de partida sin compresión efectiva: la tasa de compresión es 1.0x y el número de parámetros aumenta ligeramente respecto al modelo base (de 66 956 548 a 67 546 372), con 589 824 parámetros entrenables de recuperación. Es, por tanto, una referencia de control dentro del benchmark de NeuralOps más que un modelo optimizado para producción.

Su relevancia es metodológica: sirve como línea base para medir el efecto de técnicas de compresión posteriores sobre la precisión en AG News. El rendimiento reportado es bajo (47.9 % de accuracy y F1 de 0.4323), lo que sugiere que el fine-tuning no está convergido o que la configuración experimental penaliza la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (DistilBERT, encoder-only) con variante de atención lineal y SVD experimental |
| Parametros totales | 67 546 372 (66 956 548 en el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base DistilBERT soporta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | No disponible (repositorio de tamaño 0.0 GB según Hugging Face; compatible con `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT base uncased, un transformer encoder-only de 6 capas y 66 millones de parámetros. Sobre esa base se aplica una modificación experimental que combina descomposición en valores singulares (SVD) y atención lineal, según las etiquetas de la model card (`svd`, `linear-attention`, `transformer-compression`).

El entrenamiento se realizó sobre `fancyzhx/ag_news`, un dataset de clasificación de noticias en cuatro clases (World, Sports, Business, Sci/Tech). La model card reporta 589 824 parámetros entrenables de recuperación y una tasa de compresión de 1.0x, lo que indica que en esta variante no se eliminó capacidad del modelo. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables a un clasificador). Tampoco se detalla la función de pérdida ni la configuración de hiperparámetros.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de noticias (World, Sports, Business, Sci/Tech).
- Inferencia mediante `AutoModelForSequenceClassification` de la librería `transformers`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No dispone de tool calling, function calling ni capacidades de agentes.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Clasificación de titulares de noticias en pipelines de agregación: el modelo puede etiquetar titulares en una de las cuatro categorías de AG News, aunque su accuracy del 47.9 % lo hace adecuado solo como línea base experimental.
- Benchmark de técnicas de compresión: sirve como referencia de control (compresión 1.0x) para comparar el impacto de SVD y atención lineal en modelos posteriores de la misma familia.
- Investigación en eficiencia de transformers: permite medir la degradación de precisión al aplicar compresión sobre un clasificador conocido.
- Filtrado preliminar de contenido en inglés: con precisión del 76.48 % y recall del 46.22 %, puede usarse en escenarios donde el falso positivo sea más costoso que el falso negativo.
- Evaluación reproducible de fine-tuning: el repositorio incluye métricas detalladas (val_loss de 2.7098, elapsed de 12.23 s) que facilitan la reproducibilidad en experimentos académicos.
- Prototipado educativo: ejemplo de fine-tuning de DistilBERT con `transformers` sobre un dataset estándar de clasificación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 47.9 % |
| F1 score | 0.4323 |
| F1 macro | 0.4323 |
| Precision | 0.7648 |
| Recall | 0.4622 |
| Val loss | 2.7098 |
| Estado | PASS |
| Tiempo de evaluacion | 12.23 s |
| Parametros antes | 66 956 548 |
| Parametros despues | 67 546 372 |
| Parametros entrenables de recuperacion | 589 824 |
| Tasa de compresion | 1.0x |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 270 MB para los pesos (67.5 M de parámetros), más overhead de activaciones; en FP16 rondaría 135 MB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090, así como en CPU.
- GPU recomendadas para entrenamiento: cualquier GPU con al menos 4 GB de VRAM; para fine-tuning completo se recomienda RTX 3090 o superior.
- Opciones de despliegue: `transformers` (nativo), Hugging Face Inference Endpoints, y potencialmente exportación a ONNX. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI (son orientados a modelos generativos).
- Latencia y throughput: no disponibles; el tiempo de evaluación reportado (12.23 s) corresponde al conjunto de validación, no a inferencia individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert_agnews_full_zeros | 67.5 M | No disponible | 47.9 % | MIT | Hugging Face |
| distilbert-base-uncased (base sin fine-tuning) | 66.9 M | 512 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Modelos fine-tuned de DistilBERT en AG News (comunidad) | ~67 M | 512 tokens | Típicamente >90 % (no confirmado en la informacion) | Variable | Hugging Face |

La comparativa con alternativas concretas no está disponible en la información proporcionada; los valores de la fila de modelos de comunidad son orientativos y no provienen de la model card.

## Limitaciones y advertencias

- Rendimiento bajo: accuracy del 47.9 % y F1 de 0.4323, muy por debajo de lo esperable en AG News (clasificación de 4 clases, donde el azar es 25 %). El modelo no está listo para producción.
- Desequilibrio entre precisión (76.48 %) y recall (46.22 %): tiende a predecir de forma conservadora, perdiendo muchos positivos.
- Solo inglés; no soporta otros idiomas.
- Contexto máximo no documentado en la model card (heredado de DistilBERT, 512 tokens, no confirmado).
- Licencia MIT: permite uso comercial, pero el bajo rendimiento desaconseja su uso en producción sin reentrenamiento.
- El repositorio tiene tamaño 0.0 GB según Hugging Face, lo que puede indicar pesos no subidos o almacenamiento externo; verificar disponibilidad real de los pesos antes de usarlo.
- Es una variante de control (`full_zeros`, compresión 1.0x), no un modelo comprimido; no debe interpretarse como resultado de compresión efectiva.
- Riesgo de alucinación no aplicable directamente (es un clasificador), pero sí riesgo de clasificaciones erróneas sistemáticas.
- Sin datos de sesgos demográficos ni de composición del dataset de entrenamiento más allá de AG News.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert_agnews_full_zeros
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news

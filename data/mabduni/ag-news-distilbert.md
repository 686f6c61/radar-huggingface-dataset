# MabdUni/ag-news-distilbert

## Resumen

`ag-news-distilbert` es un modelo de clasificación de texto en inglés obtenido mediante fine-tuning de `distilbert-base-uncased` sobre un conjunto de datos de tipo AG News (el autor indica "None dataset" en la model card, por lo que la fuente exacta de entrenamiento no está documentada). Lo publica el usuario MabdUni en Hugging Face y su propósito es la clasificación de noticias en categorías temáticas, típicamente cuatro clases (World, Sports, Business, Sci/Tech) en el corpus AG News estándar.

El modelo emplea la arquitectura DistilBERT, una versión destilada de BERT con 6 capas y 66,9 millones de parámetros totales, lo que lo convierte en una opción ligera para inferencia en CPU o GPU de gama baja. La longitud máxima de contexto heredada del modelo base es de 512 tokens, y los pesos se distribuyen en formato safetensors bajo licencia Apache 2.0.

Es relevante como ejemplo de modelo pequeño y desplegable para tareas de clasificación de noticias o filtrado temático, aunque su documentación es mínima y no incluye información sobre el dataset de entrenamiento ni sobre sesgos o limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT, 6 capas) |
| Parametros totales | 66.956.548 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de distilbert-base-uncased; no indicada explicitamente en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion dinamica de PyTorch y ONNX, no documentada por el autor) |
| Idiomas soportados | Ingles (modelo base uncased; no se declaran idiomas en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66,9 millones de parámetros obtenido por destilación de conocimiento de BERT-base. Sobre esa base se ha realizado un fine-tuning supervisado para clasificación de texto con los siguientes hiperparámetros declarados en la model card: learning rate 2e-05, batch size de entrenamiento y evaluación de 16, semilla 101, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 5 épocas. El entrenamiento se realizó con Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

No se documenta el número de tokens de entrenamiento, la composición del dataset (la model card indica "None dataset"), ni si hubo técnicas de alineación como RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional más allá del propio proceso de destilación del modelo base.

## Capacidades

- Clasificación de texto en inglés: el pipeline declarado es `text-classification`, orientado a asignar una categoría temática a noticias o textos cortos.
- Generación de etiquetas con puntuaciones de confianza (logits/probabilidades por clase), utilizable para filtrar o enrutar contenido.
- No soporta generación de texto libre, razonamiento multi-paso, tool calling ni function calling.
- No dispone de modo de razonamiento (thinking mode), visión, audio ni capacidades multimodales.
- Capacidad multilingüe no documentada; el modelo base es `uncased` en inglés, por lo que el rendimiento fuera del inglés no está garantizado.
- No está diseñado para agentes ni para conversaciones multi-turno.

## Casos de uso

- Clasificación de titulares de noticias: el modelo asigna una categoría temática (por ejemplo, deportes, negocios, ciencia/tecnología o mundo) a titulares o párrafos cortos, aprovechando su entrenamiento específico en un corpus tipo AG News.
- Filtrado y enrutamiento de contenido en un pipeline de agregación de noticias: se puede usar como primer clasificador para dirigir artículos a secciones o a modelos más grandes de resumen.
- Etiquetado automático de datasets: al ser un modelo pequeño de 66,9 M de parámetros, permite anotar grandes volúmenes de texto en CPU con bajo coste.
- Moderación temática básica: detección de categorías de contenido en foros o comentarios, siempre que el dominio se parezca al de noticias.
- Clasificación en entornos con recursos limitados: su tamaño permite desplegarlo en contenedores pequeños, dispositivos edge o funciones serverless con latencia baja.
- Prototipado rápido de clasificadores: sirve como línea base para comparar con modelos más grandes antes de invertir en fine-tuning adicional.

## Benchmarks y rendimiento

El autor declara los siguientes resultados en el conjunto de evaluación (no se especifica qué conjunto es):

| Metrica | Valor |
|---|---|
| Loss | 0.3740 |
| Accuracy | 0.895 |
| Precision | 0.8946 |
| Recall | 0.895 |
| F1 | 0.8943 |

Evolución por época declarada en la model card:

| Epoca | Validation Loss | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|---|
| 1.0 | 0.4203 | 0.8775 | 0.8767 | 0.8775 | 0.8765 |
| 2.0 | 0.3935 | 0.8725 | 0.8730 | 0.8725 | 0.8717 |
| 3.0 | 0.3878 | 0.8775 | 0.8818 | 0.8775 | 0.8761 |
| 4.0 | 0.3703 | 0.885 | 0.8855 | 0.885 | 0.8842 |
| 5.0 | 0.3740 | 0.895 | 0.8946 | 0.895 | 0.8943 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El model-index del autor está vacío (`results: []`).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 270 MB solo para pesos (66,9 M de parámetros x 4 bytes), más overhead de activaciones; en FP16/BF16 alrededor de 135 MB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y también en CPU.
- GPU recomendadas: no requiere GPU dedicada; para lotes grandes se puede usar cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (el tag `text-embeddings-inference` está presente), endpoints compatibles, y exportación a ONNX o cuantización dinámica de PyTorch para CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia en milisegundos por muestra en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|
| MabdUni/ag-news-distilbert | 66,9 M | 512 tokens | Apache 2.0 | Accuracy 0.895 en evaluación propia | Hugging Face |
| distilbert-base-uncased (base) | 66,9 M | 512 tokens | Apache 2.0 | No es clasificador de noticias sin fine-tuning | Hugging Face |
| BERT-base-uncased | 110 M | 512 tokens | Apache 2.0 | Requiere fine-tuning para la tarea | Hugging Face |
| Modelos AG News de la comunidad (por ejemplo, variantes fine-tuned de DistilBERT o RoBERTa) | 66 M - 125 M | 512 tokens | Variable | No disponible en la información proporcionada | Hugging Face |

No se dispone de comparativas oficiales publicadas por el autor frente a alternativas concretas.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"); no se documenta el dataset de entrenamiento ni el conjunto de evaluación.
- El modelo está entrenado para clasificación de noticias en inglés; su uso fuera de ese dominio o idioma puede degradar el rendimiento de forma significativa.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos o fuera de distribución.
- No se han documentado sesgos; al heredar el modelo base `distilbert-base-uncased`, es probable que arrastre sesgos presentes en los corpus de preentrenamiento en inglés.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación sobre el origen de los datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación externa.
- No se recomienda su uso en producción sin una evaluación propia sobre el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/MabdUni/ag-news-distilbert
- Modelo base: https://huggingface.co/distilbert-base-uncased

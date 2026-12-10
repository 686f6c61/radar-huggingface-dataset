# china-love/distilbert-emotion-classifier

## Resumen

distilbert-emotion-classifier es un modelo de clasificación de texto en inglés para la detección de seis emociones (sadness, joy, love, anger, fear, surprise), desarrollado por el usuario china-love como proyecto académico del curso "人工智能基础" (Fundamentos de Inteligencia Artificial) de la Universidad de Fudan. Se trata de un ajuste fino completo (fine-tuning de todos los pesos) sobre distilbert-base-uncased, un transformer encoder de 66,9 millones de parámetros.

El modelo resuelve una tarea acotada y bien definida: asignar una de seis etiquetas emocionales a mensajes cortos en inglés, típicamente de estilo redes sociales. Con un 94,35 % de accuracy y un F1 ponderado de 94,31 % en el conjunto de validación del dataset dair-ai/emotion, ofrece un rendimiento sólido para su tamaño y coste computacional.

Su relevancia práctica radica en la eficiencia: al ser un DistilBERT de 66,9 M de parámetros, puede ejecutarse en CPU o en GPUs de consumo con latencias de milisegundos, lo que lo hace adecuado para clasificación de emociones a gran escala en pipelines de análisis de opinión o moderación de contenido. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parámetros totales | 66.958.086 (66,9 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de distilbert-base-uncased; no especificado en la model card) |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización dinámica de PyTorch y ONNX, no documentado por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un transformer encoder de 6 capas y 66,9 M de parámetros obtenido por destilación de conocimiento de BERT-base. Sobre esta base se añade una cabeza de clasificación de secuencias con 6 salidas (una por emoción) y se ajustan todos los pesos (full fine-tuning, no LoRA ni adaptadores).

El entrenamiento se realizó sobre el dataset emotion de dair-ai (16.000 ejemplos de entrenamiento, 2.000 de validación, 2.000 de test), compuesto por mensajes cortos en inglés de estilo Twitter. Se hizo una búsqueda en rejilla de cuatro configuraciones de hiperparámetros; la mejor fue learning rate 5e-5, 2 épocas y batch size 16, con un tiempo de pared de 49,5 s en una NVIDIA A10 de 24 GB. La configuración con learning rate 1e-3 colapsó al baseline de clase mayoritaria (accuracy 35,2 %), documentada por el autor como caso de fallo deliberado. No se menciona uso de RLHF, DPO ni datos adicionales fuera del dataset emotion.

## Capacidades

- Clasificación de emociones en inglés en 6 clases: sadness (0), joy (1), love (2), anger (3), fear (4), surprise (5).
- Salida de probabilidades por clase mediante softmax, lo que permite umbrales personalizados y análisis de confianza.
- Procesamiento de textos cortos (mensajes tipo Twitter, reseñas breves, comentarios).
- Integración con la librería transformers (pipeline de text-classification y API AutoModel).
- Compatible con text-embeddings-inference y endpoints de Hugging Face según los tags del repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés; no se ha entrenado para otros idiomas.

## Casos de uso

- Análisis de sentimiento y emoción en redes sociales: clasificación por lotes de tuits o comentarios en inglés para medir la distribución emocional de una campaña o marca, aprovechando la velocidad de inferencia de un modelo de 66,9 M de parámetros.
- Moderación de contenido asistida: detección de mensajes con carga de anger o fear para priorizar revisión humana en foros y comunidades, usando las probabilidades por clase como señal de confianza.
- Enrutamiento de tickets de soporte: clasificar el tono emocional de las reclamaciones entrantes para derivar casos de frustración o enfado a agentes especializados.
- Investigación en ciencias sociales y psicología computacional: etiquetado automático de corpus de texto en inglés para estudios de emociones a escala, con la ventaja de que el modelo cabe en CPU.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas emocionales preliminares sobre grandes volúmenes de texto que luego se revisan manualmente, reduciendo el coste de anotación.
- Análisis de reseñas de productos o películas: extraer la emoción dominante de reseñas cortas para complementar análisis de sentimiento positivo/negativo con granularidad emocional.
- Filtrado en tiempo real en aplicaciones de chat: clasificar mensajes en el cliente o en el servidor con latencias de pocos milisegundos gracias al reducido tamaño del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Métrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 0,9435 | emotion (validación) |
| F1 ponderado | 0,9431 | emotion (validación) |

Recall por clase en validación:

| sadness | joy | anger | fear | surprise | love |
|---|---|---|---|---|---|
| 0,987 | 0,969 | 0,916 | 0,906 | 0,852 | 0,837 |

Comparativa de configuraciones de hiperparámetros evaluadas por el autor:

| Ejecución | lr | épocas | batch | accuracy | F1 ponderado | tiempo |
|---|---|---|---|---|---|---|
| lr5e-5_ep2_bs16 | 5e-5 | 2 | 16 | 0,9435 | 0,9431 | 49,5 s |
| lr3e-5_ep3_bs16 | 3e-5 | 3 | 16 | 0,9380 | 0,9379 | 74,1 s |
| lr2e-5_ep2_bs32 | 2e-5 | 2 | 32 | 0,9330 | 0,9328 | 35,2 s |
| lr1e-3_ep1_bs8 | 1e-3 | 1 | 8 | 0,3520 | 0,1833 | 43,0 s |

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 250-300 MB en FP32 (66,9 M de parámetros × 4 bytes más overhead), y menos de 150 MB en FP16 o cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor entrenó en una NVIDIA A10 de 24 GB, pero la inferencia cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU con latencias aceptables para clasificación por lotes.
- Opciones de despliegue: transformers (pipeline), text-embeddings-inference, endpoints de Hugging Face, ONNX Runtime, y exportación a llama.cpp no aplica (no es un modelo generativo).
- Latencia y throughput: no se han publicado mediciones formales; por el tamaño del modelo, se esperan latencias de pocos milisegundos por muestra en GPU y decenas de milisegundos en CPU, con throughput de cientos a miles de muestras por segundo en GPU según el batch.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-emotion-classifier | 66,9 M | 512 tokens | Clasificación de 6 emociones (en) | Apache 2.0 | Hugging Face |
| bert-base-uncased (fine-tune equivalente) | 110 M | 512 tokens | Clasificación de emociones | Apache 2.0 | Hugging Face |
| roberta-base (fine-tune equivalente) | 125 M | 512 tokens | Clasificación de emociones | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | 82 M | 512 tokens | Clasificación de 7 emociones (en) | MIT | Hugging Face |

No se dispone de comparaciones de rendimiento publicadas frente a estos modelos en la información proporcionada; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente con mensajes cortos en inglés de estilo Twitter; el rendimiento cae con texto largo, formal o en otros idiomas.
- Hereda los sesgos sociales presentes en los datos de entrenamiento.
- El sarcasmo y las emociones mixtas se clasifican mal con frecuencia; por ejemplo, "Oh fantastic, my laptop just died" se etiqueta como sadness en lugar de anger.
- Las clases love y surprise son las más difíciles (recall 0,837 y 0,852), con confusiones frecuentes de love hacia joy.
- No debe usarse para decisiones clínicas ni de salud mental.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar la procedencia del dataset emotion y los sesgos inherentes al mismo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/china-love/distilbert-emotion-classifier
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset emotion de dair-ai: https://huggingface.co/datasets/dair-ai/emotion
- Librería transformers: https://github.com/huggingface/transformers
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.

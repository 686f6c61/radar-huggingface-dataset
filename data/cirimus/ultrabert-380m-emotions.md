# cirimus/ultrabert-380M-emotions

## Resumen

UltraBERT-380M-emotions es un modelo de clasificación de emociones en texto inglés, desarrollado por cirimus (Enric Junqué de Fortuny) mediante fine-tuning del encoder UltraBERT-380M de dmis-lab. Resuelve una tarea concreta de clasificación multiclase: asignar a una frase una de siete etiquetas emocionales (joy, sadness, anger, fear, love, neutral, surprise). Es relevante porque ofrece una alternativa de encoder compacto (377 millones de parámetros) con métricas de evaluación publicadas y licencia Apache 2.0, orientada a entornos de producción donde se prioriza el coste de inferencia frente a los grandes modelos generativos.

El modelo se entrenó durante 2 épocas sobre el dataset Super Emotion, agregado a partir de múltiples fuentes, y se publica con un conjunto de resultados por clase que permiten evaluar su comportamiento antes de desplegarlo. La model card indica explícitamente que el modelo ha sido sustituido por cirimus/modernbert-base-emotions dentro de la colección "Frontier BERT Workhorses", por lo que debe considerarse una opción heredada para nuevos proyectos.

La arquitectura subyacente es un transformer encoder de tipo BERT con código personalizado (requiere trust_remote_code), sin capacidades de generación, tool calling ni razonamiento multi-paso: es un clasificador puro de una sola frase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (UltraBERT-380M, requiere custom_code) |
| Parametros totales | 377.544.711 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 según repo) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de dmis-lab/UltraBERT-380M, un encoder transformer de 377 millones de parámetros, y se ajusta como cabeza de clasificación multiclase con 7 etiquetas. El fine-tuning se realizó durante 2 épocas con learning rate 2e-5, batch size 16, weight decay 0.01, optimizador AdamW y un scheduler de decaimiento coseno con warmup. El framework empleado fue Hugging Face Transformers y el modelo requiere transformers>=5.2 además de trust_remote_code=True para cargar el código personalizado del encoder.

El dataset de entrenamiento es cirimus/super-emotion, una agregación de múltiples fuentes con anotaciones emocionales. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición exacta del corpus. El entrenamiento se ejecutó en una NVIDIA DGX Spark (GB10) durante aproximadamente 12 horas, con una huella estimada de 0,71 kg de CO2.

## Capacidades

- Clasificación de emociones en texto inglés en 7 categorías: joy, sadness, anger, fear, love, neutral y surprise.
- Salida de probabilidades por clase, lo que permite obtener el top-k de emociones detectadas con sus puntuaciones.
- Procesamiento de frases individuales (clasificación a nivel de oración).
- No soporta generación de texto, tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Multilingüismo limitado: solo inglés declarado.

## Casos de uso

- Análisis de sentimiento en redes sociales: el modelo clasifica publicaciones y comentarios en una de las siete emociones, permitiendo agregar métricas de tono emocional por periodo o por comunidad.
- Evaluación de feedback de clientes: se puede aplicar a reseñas y encuestas para detectar frustración (anger, sadness) frente a satisfacción (joy, love) y priorizar tickets de soporte.
- Moderación de comunidades: filtrado de mensajes con alta probabilidad de anger o fear para revisión humana en foros y plataformas de comentarios.
- Investigación psicológica o conductual a gran escala: etiquetado automático de corpus de texto para estudios que requieran variables emocionales sobre miles o millones de frases.
- Enrutamiento inteligente en atención al cliente: clasificar el estado emocional del mensaje entrante para derivar a agentes especializados o ajustar el tono de la respuesta automática.
- Monitorización de marca: seguimiento de la percepción emocional de un producto en menciones públicas, con series temporales por emoción.
- Anotación asistida de datasets: preetiquetado de corpus emocionales antes de la revisión humana, reduciendo el coste de anotación manual.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test-set conjunto (51.950 ejemplos):

| Clase | Accuracy | Precision | Recall | F1 | MCC | Support |
|---|---|---|---|---|---|---|
| macro avg | 0.965 | 0.873 | 0.799 | 0.829 | 0.812 | 51950 |
| NEUTRAL | 0.940 | 0.560 | 0.752 | 0.642 | 0.618 | 3734 |
| SURPRISE | 0.981 | 0.856 | 0.622 | 0.721 | 0.721 | 2064 |
| FEAR | 0.975 | 0.956 | 0.799 | 0.870 | 0.861 | 5526 |
| SADNESS | 0.967 | 0.979 | 0.895 | 0.935 | 0.915 | 13792 |
| JOY | 0.958 | 0.953 | 0.914 | 0.933 | 0.903 | 16623 |
| ANGER | 0.963 | 0.919 | 0.835 | 0.875 | 0.855 | 7993 |
| LOVE | 0.968 | 0.886 | 0.775 | 0.827 | 0.812 | 5071 |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,8 GB solo para pesos; con overhead de activaciones y batch pequeño, aproximadamente 1-2 GB.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para volúmenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes con baja latencia.
- Opciones de despliegue: Hugging Face Transformers (pipeline text-classification), Text Generation Inference no aplica (no es generativo), vLLM no soportado de forma estándar; se puede servir con FastAPI + Transformers o con ONNX Runtime si se exporta.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| cirimus/ultrabert-380M-emotions | 377M | no disponible | Apache 2.0 | Sustituido por modernbert-base-emotions según el autor |
| cirimus/modernbert-base-emotions | no disponible | no disponible | no disponible | Sucesor declarado en la model card |
| dmis-lab/UltraBERT-380M | 377M | no disponible | no disponible | Modelo base sin fine-tuning para emociones |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor declara que el modelo ha sido sustituido por cirimus/modernbert-base-emotions; para nuevos desarrollos conviene evaluar el sucesor.
- Sésgo de datos: el dataset Super Emotion agrega múltiples fuentes y puede contener sesgos de anotación y desbalance de clases.
- Clases infrarrepresentadas: NEUTRAL y SURPRISE muestran precision y recall notoriamente inferiores (F1 0,642 y 0,721 respectivamente).
- Dependencia del contexto: clasifica frases individuales y puede fallar en contextos de varias oraciones o referencias indirectas a emociones.
- Solo inglés: no se declara soporte para otros idiomas.
- Riesgo de error en expresiones sutiles o irónicas, como reconoce la propia model card.
- Requiere trust_remote_code=True y transformers>=5.2, lo que añade una dependencia de código personalizado en producción.
- No apto para generación de texto ni tareas de razonamiento; su uso está acotado a clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cirimus/ultrabert-380M-emotions
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Dataset Super Emotion: https://huggingface.co/datasets/cirimus/super-emotion
- Sucesor: https://huggingface.co/cirimus/modernbert-base-emotions
- Demo/colección: https://huggingface.co/spaces/cirimus/emotion-detection
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Calculadora ML CO2 Impact: https://mlco2.github.io/impact

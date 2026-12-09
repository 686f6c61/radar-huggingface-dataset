# cirimus/ultrabert-150M-emotions

## Resumen

UltraBERT-150M-emotions es un modelo de clasificación de texto en inglés especializado en detección de emociones, desarrollado por cirimus (Enric Junqué de Fortuny) mediante fine-tuning de dmis-lab/UltraBERT-150M sobre el dataset Super Emotion. Resuelve un problema acotado pero muy demandado en producción: asignar una de siete etiquetas emocionales (joy, sadness, anger, fear, love, neutral, surprise) a una frase en inglés con alta precisión y latencia baja.

Se trata de un encoder de 151 millones de parámetros con licencia Apache 2.0, lo que lo hace apto para uso comercial sin restricciones. Su relevancia radica en que ofrece métricas de evaluación publicadas sobre un conjunto de test de 51.950 muestras, con accuracy del 96,4 % y F1 macro de 0,826, lo que lo sitúa como un componente práctico para pipelines de análisis de sentimiento y emociones a escala.

Conviene señalar que el propio autor indica que el modelo ha sido superado por cirimus/modernbert-base-emotions, dentro de la colección "Frontier BERT Workhorses". Aun así, sigue disponible y es útil como referencia o para despliegues ligeros donde 150M de parámetros sean suficientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (UltraBERT), fine-tuning para clasificación |
| Parametros totales | 151.037.959 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; admite cuantización estándar vía herramientas externas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Etiquetas de salida | 7: joy, sadness, anger, fear, love, neutral, surprise |
| Tamano del repo | 1,2 GB |
| Requiere trust_remote_code | sí (custom_code) |
| Version minima de transformers | >= 5.2 segun model card |

## Arquitectura y entrenamiento

El modelo parte de dmis-lab/UltraBERT-150M, un encoder de tipo BERT con 151 millones de parámetros, sobre el que se añade una cabeza de clasificación multiclase para siete emociones. El fine-tuning se realizó durante 2 épocas con learning rate 2e-5, batch size 16, weight decay 0,01, optimizador AdamW y scheduler de decaimiento coseno con warmup. El dataset de entrenamiento es cirimus/super-emotion, una agregación de múltiples fuentes de anotación emocional en inglés.

El entrenamiento se ejecutó en una NVIDIA DGX Spark (GB10) durante aproximadamente 6 horas, con una huella estimada de 0,37 kg de CO2. No se documenta en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de su origen agregado. Tampoco se detalla si hubo etapas de RLHF o DPO, algo poco habitual en modelos de clasificación de este tamaño.

## Capacidades

- Clasificación de emociones en texto inglés con siete etiquetas mutuamente excluyentes en la práctica (multiclase).
- Salida de probabilidades por clase, lo que permite recuperar el top-k de emociones detectadas.
- Integración directa con el pipeline `text-classification` de Hugging Face Transformers.
- Diseñado para clasificación a nivel de frase individual, no de documento completo.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un encoder discriminativo, no un modelo generativo.
- No dispone de capacidades multimodales (visión, audio) ni de modo thinking.
- Multilingüe: no, únicamente inglés.

## Casos de uso

- Análisis de sentimiento en redes sociales: clasificar publicaciones o comentarios en tiempo real para detectar emociones dominantes y agregarlas por temática o comunidad. Su tamaño de 150M permite procesar grandes volúmenes con coste bajo.
- Evaluación de feedback de clientes: etiquetar encuestas y reseñas por emoción (frustración, satisfacción, sorpresa) para priorizar tickets y detectar focos de insatisfacción antes de que escalen.
- Moderación de comunidades: identificar mensajes con carga de ira o miedo para enrutarlos a revisión humana, usando el top-k de probabilidades como señal de confianza.
- Investigación psicológica y conductual a gran escala: anotar corpus extensos de texto con etiquetas emocionales consistentes, aprovechando las métricas publicadas para justificar la fiabilidad del etiquetado.
- Enrutamiento inteligente en atención al cliente: combinar la emoción detectada con reglas de negocio para derivar conversaciones a agentes especializados o a respuestas automáticas según la carga emocional.
- Análisis de reputación de marca: monitorizar menciones en prensa y foros, agregando la distribución de emociones por período para detectar cambios de percepción.
- Preprocesado para pipelines generativos: usar la emoción como característica de entrada en sistemas de recomendación o generación de respuestas condicionadas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el test-set conjunto (51.950 muestras):

| Clase | Accuracy | Precision | Recall | F1 | MCC | Support |
|---|---|---|---|---|---|---|
| macro avg | 0,964 | 0,873 | 0,793 | 0,826 | 0,809 | 51.950 |
| NEUTRAL | 0,939 | 0,558 | 0,742 | 0,637 | 0,612 | 3.734 |
| SURPRISE | 0,980 | 0,859 | 0,609 | 0,713 | 0,714 | 2.064 |
| FEAR | 0,975 | 0,956 | 0,802 | 0,872 | 0,863 | 5.526 |
| SADNESS | 0,967 | 0,985 | 0,888 | 0,934 | 0,914 | 13.792 |
| JOY | 0,957 | 0,956 | 0,906 | 0,931 | 0,900 | 16.623 |
| ANGER | 0,963 | 0,935 | 0,813 | 0,870 | 0,851 | 7.993 |
| LOVE | 0,968 | 0,863 | 0,794 | 0,827 | 0,810 | 5.071 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB para los pesos (151M × 4 bytes), más overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU con 2 GB o más.
- En fp16 o bf16: alrededor de 0,3 GB de pesos, con margen amplio para batches grandes.
- Cabe en GPU consumer: cualquier RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para volúmenes moderados.
- Opciones de despliegue: Hugging Face Transformers (requiere `trust_remote_code=True` y transformers >= 5.2 según la model card), además de exportación a ONNX o TorchScript para servir con infraestructura propia. No se documenta soporte nativo en vLLM, llama.cpp u Ollama, al ser un encoder de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| cirimus/ultrabert-150M-emotions | 151M | no disponible | Clasificación de emociones (7 clases) | Apache 2.0 | Disponible, superado por modernbert-base-emotions |
| cirimus/modernbert-base-emotions | no disponible | no disponible | Clasificación de emociones | no disponible | Sucesor recomendado por el autor |
| dmis-lab/UltraBERT-150M | 150M | no disponible | Modelo base (encoder) | no disponible | Disponible como base |

No se dispone de datos de benchmarks comparativos con alternativas en la información disponible.

## Limitaciones y advertencias

- Sesgo de datos: el dataset Super Emotion agrega múltiples fuentes y puede arrastrar sesgos de anotación y desequilibrios de clase.
- Clases infrarrepresentadas: NEUTRAL y SURPRISE tienen menor soporte y peor F1 (0,637 y 0,713 respectivamente); NEUTRAL muestra una precisión especialmente baja (0,558).
- Dependencia del contexto: el modelo clasifica frases individuales y puede fallar en contextos de varias frases o referencias indirectas a emociones, como reconoce el propio autor.
- Idioma: solo inglés; no debe aplicarse a otros idiomas sin fine-tuning adicional.
- Alucinación: al ser un clasificador, no genera texto, pero puede asignar etiquetas con alta confianza a entradas ambiguas o sarcásticas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la procedencia del dataset Super Emotion para cumplir con las condiciones de las fuentes originales.
- Modelo superado: el autor recomienda migrar a cirimus/modernbert-base-emotions, por lo que no debería elegirse para nuevos proyectos sin evaluar el sucesor.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; auditar antes de desplegar en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cirimus/ultrabert-150M-emotions
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-150M
- Dataset Super Emotion: https://huggingface.co/datasets/cirimus/super-emotion
- Modelo sucesor: https://huggingface.co/cirimus/modernbert-base-emotions
- Demo (colección Frontier BERT Workhorses): https://huggingface.co/spaces/cirimus/emotion-detection
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Calculadora de impacto ambiental: https://mlco2.github.io/impact

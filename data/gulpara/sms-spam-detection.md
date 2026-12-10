# gulpara/sms-spam-detection

## Resumen

`gulpara/sms-spam-detection` es un modelo de clasificación de texto publicado en Hugging Face por el usuario gulpara, orientado a la detección de mensajes SMS de tipo spam. Se distribuye como un checkpoint de la librería `transformers` con pesos en formato safetensors y está etiquetado internamente como un modelo basado en BERT, lo que lo sitúa en la familia de encoders transformer para tareas de clasificación de secuencias.

El modelo cuenta con 109.483.778 parámetros totales, un tamaño coherente con la variante BERT-base (aproximadamente 110 millones de parámetros), y el repositorio ocupa 0,9 GB. La arquitectura subyacente, el dataset de entrenamiento, el procedimiento de ajuste fino y los resultados de evaluación no están documentados: la model card es la plantilla automática generada por el Hub y todos los campos relevantes aparecen como "More Information Needed".

Su relevancia es limitada y muy específica: se trata de un artefacto de bajo perfil (11 descargas, 0 likes en el momento de la consulta) que puede resultar útil como punto de partida para experimentar con clasificación binaria de spam en SMS, pero que carece de la documentación, licencia explícita y validación pública necesarias para un despliegue en producción sin trabajo adicional de auditoría y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (según tag `bert`; detalles no disponibles) |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; cuantización no documentada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Libreria | transformers |
| Tamano del repositorio | 0,9 GB |
| Compatibilidad de despliegue | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El tag `bert` del repositorio y el recuento de parámetros (109,5 millones) apuntan a un encoder transformer de la familia BERT-base, con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención como configuración típica de esa variante, aunque la model card no confirma explícitamente estos hiperparámetros. La cabeza de clasificación se habría ajustado para una tarea de clasificación de texto, presumiblemente binaria (spam / no spam) dado el nombre del modelo, pero el número de etiquetas no está documentado.

No hay información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, la existencia de validación, ni sobre técnicas de ajuste como RLHF o DPO (poco habituales en un encoder de clasificación). Tampoco se documentan hiperparámetros de entrenamiento, régimen de precisión, hardware utilizado ni procedimiento de preprocesado. La model card es la plantilla automática del Hub y no aporta ningún detalle técnico verificable más allá de lo inferible de los tags y del recuento de parámetros.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, orientado a etiquetar secuencias de entrada.
- Detección de spam en SMS: por el nombre del modelo, la tarea prevista es distinguir mensajes de spam de mensajes legítimos, aunque las etiquetas concretas no están documentadas.
- Codificación de texto: al ser un encoder tipo BERT, puede emplearse para extraer representaciones contextuales de frases cortas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; no es un modelo generativo.
- Capacidades multilingües: no disponible; el idioma de entrenamiento no está documentado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Filtrado de SMS en pasarelas de mensajería: el modelo puede clasificar mensajes entrantes antes de reenviarlos al usuario final, descartando o marcando aquellos con patrón de spam. Es adecuado por su tamaño reducido y su latencia baja esperada en inferencia sobre CPU o GPU modesta.
- Moderación de campañas SMS en plataformas de marketing: sirve para revisar automáticamente el contenido de mensajes salientes y detectar textos que puedan ser interpretados como spam por los operadores o los usuarios.
- Prototipado rápido de clasificadores de texto: al ser un checkpoint BERT-base, puede usarse como línea base para comparar con otros enfoques de clasificación binaria en textos cortos.
- Extracción de características para pipelines downstream: las representaciones del encoder pueden alimentar un clasificador posterior o un sistema de clustering de mensajes.
- Investigación académica sobre detección de spam: útil como punto de partida reproducible en experimentos de clasificación de SMS, siempre que se valide su rendimiento con un conjunto de test propio.
- Filtrado previo en asistentes conversacionales por SMS: puede actuar como primera capa de descarte de mensajes no deseados antes de pasarlos a un modelo generativo de mayor coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos (109,5 M parámetros × 4 bytes), más memoria para activaciones y overhead del runtime.
- VRAM estimada en fp16: aproximadamente 0,22 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4090, A100 o H100 son más que suficientes. El modelo también puede ejecutarse en CPU con latencia aceptable para textos cortos.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles del Hub; no se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones. Por el tamaño del modelo, se espera un throughput alto en GPU y decenas de milisegundos por petición en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gulpara/sms-spam-detection | 109,5 M | No disponible | Clasificación de texto (spam SMS) | No disponible | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Encoder generalista | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66 M | 512 tokens | Encoder generalista | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | Encoder generalista | MIT | Hugging Face |

La comparación se limita a arquitecturas de tamaño similar; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa con alternativas. Los modelos de referencia (bert-base-uncased, distilbert-base-uncased, roberta-base) cuentan con documentación completa y licencias permisivas, a diferencia de este checkpoint.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluación, por lo que no es posible conocer la distribución sobre la que fue ajustado ni los sesgos potenciales.
- Riesgo de alucinación no aplica en sentido estricto (no es generativo), pero sí existe riesgo de clasificaciones erróneas no calibradas al no haber métricas publicadas.
- No se especifica la licencia, lo que impide confirmar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- No se documenta el idioma ni el dominio de entrenamiento; el rendimiento en SMS en castellano o en otros idiomas es desconocido.
- El modelo tiene un perfil de uso muy bajo (11 descargas, 0 likes), sin señales de validación por parte de la comunidad.
- No se conocen los hiperparámetros exactos ni la configuración de la cabeza de clasificación; las etiquetas de salida no están documentadas.
- Para producción sería necesario evaluar el modelo con un conjunto de test propio, revisar falsos positivos y negativos, y considerar un ajuste fino adicional con datos del dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gulpara/sms-spam-detection
- Paper de referencia citado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Documentación de transformers: https://huggingface.co/docs/transformers
- Documentación de Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference

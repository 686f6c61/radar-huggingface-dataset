# mervinpraison/modernbert-banking77

## Resumen

modernbert-banking77 es un modelo de clasificación de texto obtenido mediante fine-tuning de answerdotai/ModernBERT-base sobre el conjunto de datos Banking77. Lo desarrolla mervinpraison y resuelve una tarea acotada y bien definida: leer un mensaje de un cliente de banca y asignarlo a una de 77 intenciones predefinidas (por ejemplo, llegada de tarjeta, tarjeta perdida o robada, tipo de cambio). Su utilidad práctica inmediata es el enrutado automático de tickets de soporte hacia el equipo o el flujo adecuado.

El modelo emplea la arquitectura ModernBERT, un transformer encoder de tipo bidireccional con atención de longitud variable y sin sesgo posicional absoluto, adaptado para secuencias de hasta 8.192 tokens en su versión base. Aquí se ha entrenado con una longitud máxima de secuencia de 128 tokens, suficiente para mensajes cortos de atención al cliente. Cuenta con 149.664.077 parámetros y un repositorio de 0,6 GB en formato safetensors.

Es relevante ahora porque demuestra un flujo de fine-tuning reproducible con la herramienta PraisonAI Train sobre una única GPU (NVIDIA DGX Spark) en 128 segundos, alcanzando un 93,1 % de accuracy en el split de test de Banking77, por encima del 89,4 % de una línea base clásica de TF-IDF con regresión logística. Es un ejemplo de modelo pequeño, barato de desplegar y especializado, frente a la tendencia a usar LLM generalistas para tareas de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder bidireccional) |
| Parametros totales | 149.664.077 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de secuencia usada en entrenamiento; el modelo base soporta hasta 8.192) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-base, un encoder transformer que sustituye la atención tradicional por atención con rotación posicional y ventanas locales combinadas con capas globales, lo que reduce el coste computacional en secuencias largas. Sobre esa base se añade una cabeza de clasificación para 77 clases, inicializada de forma aleatoria, y se entrena con la tarea de clasificación de intenciones.

El entrenamiento se realizó con PraisonAI Train 0.2.13 sobre el split de entrenamiento de Banking77 (10.003 filas con campos `text` y `label`, donde la etiqueta es el nombre de la intención). Se reservó un 10 % para evaluación interna. La configuración fue: longitud máxima de secuencia 128, batch size por dispositivo 32, 3 épocas, learning rate 5e-5 y pérdida final de 0,651. El tiempo total de entrenamiento fue de 128 segundos en una NVIDIA DGX Spark, con transformers 5.27.0 y torch 2.13.0. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo coherente con una tarea de clasificación.

## Capacidades

- Clasificación de texto en 77 intenciones bancarias fijas a partir de un mensaje corto en inglés.
- Enrutado de tickets de soporte y detección de intención en conversaciones de atención al cliente.
- Salida de una etiqueta con puntuación de confianza mediante el pipeline `text-classification` de transformers.
- Inferencia rápida: clasificar las 3.080 preguntas del test de Banking77 tarda 2,9 segundos en GPU.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints de Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto libre.
- Capacidad multilingüe limitada al inglés; no se ha entrenado para otros idiomas.

## Casos de uso

- Enrutado automático de tickets de soporte bancario: cada mensaje entrante se clasifica en una de las 77 intenciones y se deriva al equipo o a la cola correspondiente, reduciendo el tiempo de primera respuesta.
- Triaje en chatbots de banca: antes de invocar un LLM generativo, el clasificador decide la intención y permite seleccionar la respuesta o el flujo predefinido, abaratando costes frente a generar todo con un modelo grande.
- Análisis de voz del cliente: procesar en lote los mensajes de un histórico de conversaciones para cuantificar qué intenciones dominan y detectar picos (por ejemplo, aumentos de consultas sobre tarjetas perdidas).
- Etiquetado y priorización de correos: clasificar correos de clientes en categorías operativas para asignar prioridad o SLA según la intención detectada.
- Automatización de formularios de contacto: al recibir un formulario web, clasificar el motivo y precargar el campo de categoría en el sistema de ticketing.
- Monitorización de calidad: clasificar muestras de conversaciones para auditar si las respuestas dadas corresponden a la intención real del cliente.
- Filtrado previo en pipelines RAG: usar la intención detectada para seleccionar la base de conocimiento o el conjunto de documentos a recuperar.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de Banking77 (3.080 preguntas no vistas en entrenamiento):

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| TF-IDF + regresión logística (línea base clásica) | 89,4 % | 0,894 |
| modernbert-banking77 (este modelo) | 93,1 % | 0,931 |

El split interno de validación del entrenador (10 % de los datos de entrenamiento) reporta 93,0 % de accuracy, con puntuaciones por clase en el archivo `eval.json` del repositorio. El modelo base sin ajustar obtiene aproximadamente un 1,4 % (nivel de azar), ya que su capa de clasificación se inicializa de forma aleatoria.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,6 GB en fp32 (149,7 M de parámetros), menos de 0,5 GB en fp16 o bf16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y en la DGX Spark usada para el entrenamiento.
- También puede ejecutarse en CPU para volúmenes moderados, aunque con mayor latencia que los 2,9 s medidos en GPU para 3.080 ejemplos.
- Opciones de despliegue: pipeline de transformers, Text Embeddings Inference (TEI), endpoints de Hugging Face y servidores de inferencia compatibles con modelos de clasificación. No se documenta soporte GGUF ni llama.cpp.
- Throughput estimado: a partir de los 2,9 s para 3.080 ejemplos en GPU, el orden de magnitud es de más de 1.000 clasificaciones por segundo en hardware de gama alta, aunque el dato exacto de latencia por petición no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy en Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-banking77 | 149,7 M | 128 (entrenamiento) | 93,1 % | Apache 2.0 | Hugging Face |
| TF-IDF + regresión logística (línea base) | no aplica | no aplica | 89,4 % | no aplica | implementación propia |
| ModernBERT-base sin ajustar | 149,7 M | 8.192 | ~1,4 % | Apache 2.0 | Hugging Face |
| Otros ajustes de BERT/ModernBERT sobre Banking77 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación se limita a la línea base y al modelo base sin ajustar, que son los únicos datos publicados en la model card. No se dispone de resultados de otros clasificadores específicos de Banking77 en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre inglés y preguntas de aplicaciones bancarias; cualquier texto fuera de ese dominio se fuerza a una de las 77 intenciones, generando etiquetas incorrectas con alta confianza.
- Los errores se concentran entre intenciones próximas (card_arrival frente a card_delivery_estimate, pending_transfer frente a transfer_timing), por lo que conviene revisar la matriz de confusión antes de producción.
- El conjunto de intenciones es fijo: no admite categorías nuevas sin reentrenamiento.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí de clasificación errónea silenciosa; se recomienda umbral de confianza y revisión humana en casos dudosos.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos específicos del dataset ni evaluaciones de equidad.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay validación externa independiente de los resultados reportados.
- No se dispone de información sobre cuantizaciones, por lo que el despliegue en entornos con restricciones de memoria debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mervinpraison/modernbert-banking77
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Herramienta de entrenamiento PraisonAI Train: https://pypi.org/project/praisonai-train/

# matheeshaiit/banking77-distilbert

## Resumen

`matheeshaiit/banking77-distilbert` es un modelo de clasificación de intenciones financieras obtenido mediante ajuste fino (*fine-tuning*) de DistilBERT sobre el conjunto de datos BANKING77. Lo publica el usuario de Hugging Face `matheeshaiit` el 24 de diciembre de 2026 y su propósito es predecir, a partir de un mensaje de un cliente bancario, cuál de los 77 tipos de petición definidos en BANKING77 corresponde.

El modelo hereda la arquitectura DistilBERT base (transformer encoder destilado de BERT, en minúsculas y sin distinción de mayúsculas) y añade una cabeza de clasificación de 77 clases. No es un modelo generativo: es un clasificador de secuencia que devuelve una etiqueta y sus probabilidades. Su relevancia práctica está en que ofrece una base ligera y rápida para construir clasificadores de intenciones en asistentes bancarios o *chatbots* de atención al cliente, con un tamaño de repositorio de aproximadamente 0,3 GB.

El modelo no tiene descargas ni *likes* registrados en el momento de la ficha, no declara idiomas soportados y no incluye resultados de benchmarks en su *model card*. Toda la información técnica disponible se limita a los metadatos del repositorio y a las dos referencias del autor (BANKING77 y DistilBERT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT base) con cabeza de clasificacion de 77 clases |
| Parametros totales | No disponible de forma explicita; DistilBERT base tiene 66 millones de parametros en el modelo base, mas la cabeza de clasificacion |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (maximo arquitectonico de DistilBERT base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible; el modelo base distilbert-base-uncased esta entrenado principalmente en ingles |
| Licencia | CC BY 4.0 |
| Formato de pesos | No disponible; el repositorio ocupa 0,3 GB, compatible con pesos de tipo safetensors/PyTorch habituales en Hugging Face, aunque no se confirma en la model card |

## Arquitectura y entrenamiento

La arquitectura es la de DistilBERT base: un transformer encoder de 6 capas con 66 millones de parametros, resultado de la destilacion por conocimiento de BERT-base realizada por Sanh et al. en 2020. Sobre ese modelo base se ha aplicado un ajuste fino supervisado para clasificacion de secuencia con 77 clases, correspondientes a las intenciones del conjunto BANKING77.

BANKING77 (Casanueva et al., 2020) es un conjunto de datos en ingles de mensajes de clientes bancarios etiquetados con 77 intenciones finas, con una proporcion aproximada de 7 locales de entrenamiento por intencion y un conjunto de test dedicado. No hay evidencia en la información disponible de entrenamiento adicional, RLHF/DPO, aumento de datos ni de innovaciones técnicas como decodificacion especulativa o atención lineal. Tampoco se documentan hiperparametros, epocas ni semilla del ajuste fino.

## Capacidades

- Clasificación de intenciones en el dominio bancario: devuelve una de 77 etiquetas de petición para un mensaje de cliente.
- Salida de probabilidades por clase, utilizable para umbralizar la confianza de la predicción.
- Procesamiento de texto en inglés: el modelo base `distilbert-base-uncased` está entrenado principalmente en inglés y no se declara soporte multilingüe.
- No es un modelo generativo: no produce texto libre, no soporta razonamiento multi-paso, no tiene modo think ni *tool calling*.
- Sin soporte de agentes, visión, audio ni función de *function calling* documentada.

## Casos de uso

- Enrutamiento de peticiones en atención al cliente bancaria: se envía cada mensaje entrante al clasificador para asignarlo a una cola de especialistas (fraude, tarjetas, transferencias, préstamos) según una de las 77 intenciones.
- Chatbots de banca con respuesta limitada por intención: tras clasificar el mensaje, un motor de diálogo consulta la respuesta predefinida para esa intención sin necesitar un modelo generativo.
- Enrutamiento de correos y formularios de contacto: el modelo permite procesar grandes volúmenes de mensajes en lote y asignar códigos de intención para su explotación posterior.
- Detección de desviaciones y fraude textual: los mensajes clasificados en intenciones sensibles (por ejemplo, bloqueo de tarjeta o actividades no reconocidas) pueden enviarse a un flujo de revisión prioritaria.
- Análisis de motivos de contacto en datos históricos: aplicar el clasificador a un corpus existente de mensajes bancarios para construir series temporales de intenciones y detectar tendencias.
- Enrutamiento interno en un asistente financiero personal: al recibir una pregunta sobre un producto (tarjeta, hipoteca, comisión), la intención clasificada activa la herramienta o base de conocimiento correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, *micro-F1* ni comparaciones numéricas con otros modelos sobre BANKING77.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión de 32 bits: aproximadamente 0,3 GB, dado el tamaño del repositorio.
- GPU recomendadas: cualquier GPU de consumo reciente (RTX 3060, 4070, 4090) es suficiente; no requiere GPU profesional como A100 o H100.
- Cabe en GPU de consumo y en CPU: al tratarse de un encoder de 66 millones de parámetros, la inferencia en CPU es viable para volúmenes moderados.
- Opciones de despliegue: `transformers` de Hugging Face, `sentence-transformers` para clasificación, `onnxruntime`/ONNX para optimización, `fastapi`/`torchserve` como servicio. No se confirma compatibilidad con vLLM, Ollama ni llama.cpp en la información disponible, aunque su tamaño lo hace fácilmente portable.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `matheeshaiit/banking77-distilbert` | ~66 M (DistilBERT base) | 512 tokens | Clasificacion de 77 intenciones (BANKING77) | CC BY 4.0 | Hugging Face, sin descargas |
| `distilbert-base-uncased` | 66 M | 512 tokens | Modelo base sin ajuste fino | Apache 2.0 | Muy popular |
| BERT-base (12 capas) | 110 M | 512 tokens | Modelo base, equivalente familia | Apache 2.0 | Muy popular |

La comparación se limita al proposito y tamano; no se aportan datos de rendimiento porque el repositorio no incluye métricas. DistilBERT base es el referente natural por arquitectura y BERT-base sería la alternativa más grande y lenta sin ventaja documentada para esta tarea.

## Limitaciones y advertencias

- El modelo es solo para clasificación: no genera respuestas ni realiza razonamiento multi-paso.
- Sesgos conocidos: no se documentan en la model card; se heredan los sesgos del modelo base `distilbert-base-uncased` y del conjunto BANKING77.
- Riesgo de alucinación: no aplica a la salida (es una clasificación), pero sí puede haber falsos positivos en intenciones con solapamiento semántico.
- Idioma: los metadatos no declaran idiomas soportados; el modelo base está entrenado principalmente en inglés, por lo que el uso fiable en castellano no está garantizado.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; conviene revisar las dependencias del modelo base (Apache 2.0) y del conjunto de datos BANKING77 (CC BY 4.0).
- Caveat de producción: el repositorio no contiene métricas de rendimiento ni instrucciones de inferencia, por lo que debe validarse antes de su uso real. El número de descargas y *likes* es cero, lo que indica ausencia de validación por la comunidad.
- No se documenta el tope de longitud de entrada; asumir 512 tokens puede truncar mensajes largos.

## Enlaces

- Hugging Face: https://huggingface.co/matheeshaiit/banking77-distilbert
- Dataset BANKING77: https://huggingface.co/datasets/PolyAI/banking77
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper BANKING77 (Casanueva et al., 2020): no disponible en los datos proporcionados
- Paper DistilBERT (Sanh et al., 2020): no disponible en los datos proporcionados

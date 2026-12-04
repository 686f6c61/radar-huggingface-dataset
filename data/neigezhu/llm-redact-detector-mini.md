# neigezhu/llm-redact-detector-mini

## Resumen

llm-redact-detector-mini es un modelo de clasificación de tokens (token classification) especializado en la detección de información de identificación personal (PII) y secretos antes de enviar texto a un LLM externo. Lo desarrolla el autor independiente neigezhu y se distribuye bajo licencia Apache 2.0. Se trata de un fine-tuning de microsoft/Multilingual-MiniLM-L12-H384, un transformer encoder de tipo BERT con 117,5 millones de parámetros totales, pensado para ejecutarse localmente en CPU sin depender de servicios de inferencia externos.

El modelo resuelve un problema concreto de seguridad y cumplimiento: la fuga de datos sensibles en pipelines que envían prompts a APIs de terceros. Devuelve etiquetas en formato BIO sobre 25 tipos de entidad (nombres, direcciones, correos, documentos de identidad chinos, números de tarjeta, claves de acceso en la nube, contraseñas, etc.), y la pasarela llm-redact aplica la política de redacción sobre los intervalos detectados. La arquitectura es deliberadamente ligera para permitir despliegue en el perímetro, con ventana de 512 tokens y cuantización INT8 dinámica para inferencia en CPU.

Es relevante ahora porque la model card documenta explícitamente sus límites: la destilación de la versión v0.2 mini no alcanzó el objetivo (F1 de desarrollo del 17,76%) y el autor recomienda usar la variante base v0.2. Los pesos de este repositorio siguen en v0.1. El modelo tiene 20 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM-L12-H384) |
| Parametros totales | 117.525.555 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por secuencia (la pasarela usa ventanas solapadas para entradas más largas) |
| Tipos de cuantizacion | FP32 (model.onnx) e INT8 dinámica (model_int8.onnx); pesos safetensors en el repo |
| Idiomas soportados | zh, en, de, es, fr, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/Multilingual-MiniLM-L12-H384, un encoder transformer de 12 capas y dimensión oculta 384 derivado de la familia MiniLM, con vocabulario multilingüe. Sobre esa base se aplica una cabeza de clasificación de tokens con 51 etiquetas (0 = O, más pares B/I para 25 tipos de entidad). La salida es una secuencia de logits por token que se decodifica con esquema BIO y se agrega en spans mediante `aggregation_strategy="simple"` en el pipeline de transformers.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO (no aplica en un modelo discriminativo de este tipo). Sí documenta el protocolo de evaluación: 472 ejemplos de validación en distribución con 1.416 anotaciones gold, y una evaluación de transferencia sobre el dataset Gretel PII masking en inglés. La innovación práctica es el empaquetado: pesos FP32 e INT8 en ONNX, tokenizer.json autónomo y un script `gateway_example.py` que demuestra la integración con la pasarela llm-redact, incluyendo offsets en bytes UTF-8 semiabiertos para la respuesta HTTP del detector.

## Capacidades

- Detección de PII en siete idiomas (chino, inglés, alemán, español, francés, japonés y coreano) con una única cabeza de clasificación multilingüe.
- Clasificación de 25 tipos de entidad: nombre de persona, dirección, correo personal, móvil chino, teléfono fijo, documento de identidad chino, pasaporte, número de empleado, número de cliente, tarjeta de pago, cuenta bancaria, código unificado de crédito social chino, matrícula de vehículo, nombre de cuenta, coordenadas geográficas, contraseña, clave de acceso en la nube, token de plataforma de código y otros.
- Salida en formato BIO token a token, apta para decodificación con agregación de spans.
- Inferencia local sin servicio externo: ejecutable con ONNX Runtime en CPU (proveedor CPUExecutionProvider).
- Integración con la pasarela llm-redact, que combina reglas deterministas para formatos fijos con el modelo para spans que dependen del contexto.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador discriminativo, no un modelo generativo.
- No tiene modo thinking, visión ni audio.

## Casos de uso

- Redacción previa a APIs de LLM de terceros: el modelo detecta spans sensibles en el prompt y la pasarela los sustituye antes del envío. Es adecuado porque corre en CPU local y no requiere enviar el texto a un servicio de inferencia adicional.
- Cumplimiento de protección de datos en pipelines de atención al cliente: antes de reenviar transcripciones a un proveedor externo, se filtran nombres, correos y teléfonos con ventanas solapadas de 512 tokens.
- Prevención de fuga de secretos en herramientas de desarrollo: detección de claves de acceso en la nube, tokens de plataformas de código y contraseñas en logs o fragmentos de código antes de pasarlos a un asistente.
- Anonimización de datasets para investigación: etiquetado de spans de PII en corpus multilingües como paso previo a la publicación o al entrenamiento de modelos.
- Filtro de salida en asistentes internos: inspección de respuestas generadas antes de mostrarlas al usuario, para evitar que el modelo reproduzca identificadores sensibles del contexto.
- Auditoría de contenido saliente en organizaciones: la model card documenta una comprobación del cuerpo real enviado (909 cubiertos por completo, 342 parcialmente, 762 sin cambios con reglas más INT8 sobre 2.013 identificadores), útil como referencia de eficacia en producción.
- Enmascaramiento en formularios y CRM: detección de números de tarjeta, cuentas bancarias y documentos de identidad en texto libre introducido por usuarios.

## Benchmarks y rendimiento

| Tarea / protocolo | Resultado |
|---|---|
| En distribución, FP32, micro-F1 tipada exacta (472 ejemplos, 1.416 gold) | 71,89% (TP 1134, FP 605, FN 282) |
| Pasarela solo reglas, F1 de intervalo exacto | 44,56% (266/900 intervalos) |
| Pasarela reglas + modelo INT8, F1 de intervalo exacto | 71,36% (735/900 intervalos) |
| Gretel validation oficial, FP32, número de empleado (recall tipado exacto) | 4/988 (0,40%) |
| Gretel validation oficial, FP32, número de cliente (recall tipado exacto) | 0/1025 (0,00%) |
| Gretel, INT8, número de empleado (tipo y span correctos) | 0/988 |
| Gretel, INT8, número de cliente (tipo y span correctos) | 0/1025 |
| Gretel, cuerpo saliente con reglas solas (completo/parcial/sin cambios) | 0 / 0 / 2.013 |
| Gretel, cuerpo saliente con reglas + INT8 (completo/parcial/sin cambios) | 909 / 342 / 762 |

Las dos filas de pasarela usan el mismo conjunto de 300 ejemplos de desarrollo (30 organizaciones ficticias) y comparan intervalos de bytes exactos sin exigir el tipo. El umbral de 0,05 se seleccionó con 172 ejemplos de otras 20 organizaciones. Los números de Gretel provienen de 1.578 documentos en inglés con objetivos localizables de forma única; el recall no equivale a un F1 general de PII.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en FP32 para el encoder de 117,5 M de parámetros; el repo completo ocupa 1,1 GB. En INT8, la huella es aproximadamente la mitad.
- Cabe en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) y también en CPU, que es el objetivo de diseño.
- GPU recomendadas para lotes grandes: A100, H100 o RTX 4090 si se procesan muchos documentos en paralelo; para uso interactivo, CPU es suficiente.
- Despliegue: transformers pipeline, ONNX Runtime (CPUExecutionProvider), y la pasarela llm-redact como binario local. No se documenta soporte específico para vLLM, TGI o llama.cpp, que no aplican a un encoder de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada. La ventana de 512 tokens y la cuantización INT8 sugieren latencias de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm-redact-detector-mini | 117,5 M | 512 tokens | Token classification PII | Apache 2.0 | Hugging Face, ONNX |
| microsoft/Multilingual-MiniLM-L12-H384 (base) | 117,5 M | 512 tokens | Encoder multilingüe genérico | MIT | Hugging Face |
| neigezhu/llm-redact-detector-base v0.2 | no disponible | no disponible | Token classification PII | no disponible | Hugging Face (recomendado por el autor) |

La comparación con modelos genéricos de PII (por ejemplo, detectores basados en spaCy o Presidio) no está disponible en la información proporcionada. El propio autor recomienda la variante base v0.2 frente a este mini, cuyo F1 de desarrollo en la destilación v0.2 fue del 17,76%.

## Limitaciones y advertencias

- El autor advierte que la destilación v0.2 mini no alcanzó el objetivo y recomienda usar base v0.2; estos pesos siguen en v0.1.
- El recall de transferencia en Gretel es muy bajo para números de empleado (0,40%) y nulo para números de cliente (0,00%) con FP32, lo que indica poca generalización fuera de la distribución de entrenamiento.
- La ventana es de 512 tokens; entradas más largas requieren ventanas solapadas gestionadas por la pasarela, con riesgo de spans cortados en los límites.
- Los offsets de la respuesta HTTP del detector son intervalos de bytes UTF-8 semiabiertos; mezclar offsets de caracteres y de bytes puede producir redacciones incorrectas.
- El modelo no es generativo: no razona, no sigue instrucciones ni hace tool calling.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación; el umbral de 0,05 se calibró con un conjunto reducido y puede no transferir a otros dominios.
- Sesgos conocidos: el entrenamiento parece centrado en formatos chinos (documento de identidad, móvil, código de crédito social) y el rendimiento en otros idiomas y formatos locales no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero la evaluación de transferencia sugiere que no debe usarse como único mecanismo de redacción en producción sin reglas deterministas complementarias.
- El modelo tiene muy poca adopción (20 descargas, 0 likes) y no hay evidencia de uso en producción más allá de la documentada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neigezhu/llm-redact-detector-mini
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Variante recomendada base v0.2: https://huggingface.co/neigezhu/llm-redact-detector-base/tree/v0.2
- Repositorio de la pasarela llm-redact: https://github.com/guangxiangdebizi/llm-redact
- Dataset de evaluación Gretel PII masking: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1/tree/e06eb1499ca8d54470f085021cd8e54f9efac7fd

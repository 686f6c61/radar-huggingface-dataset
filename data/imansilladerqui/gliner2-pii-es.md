# imansilladerqui/gliner2-pii-es

## Resumen

GLiNER2-PII (ES) es una adaptación del modelo fastino/gliner2-privacy-filter-PII-multi, un modelo de reconocimiento de entidades nombradas (NER) de tipo GLiNER2 especializado en la detección de información personal identificable (PII). La versión que nos ocupa, publicada por el usuario imansilladerqui bajo licencia Apache 2.0, recorta el diccionario multilingüe del modelo original para conservar únicamente los fragmentos relevantes en castellano, reduciendo el tamaño de descarga de 551 MB a 192 MB sin cambios en el codificador ni en las cabezas de clasificación.

El modelo se distribuye en formato ONNX y está pensado para ejecutarse íntegramente en el navegador, sin conexión, como componente del proyecto SigiloIA. Detecta siete categorías de PII: nombres, domicilios, correo electrónico, teléfono, número de identificación, URL y nombre de usuario. Su relevancia radica en que permite anonimizar datos personales en el propio dispositivo del usuario, lo que evita enviar texto sensible a servidores externos.

La arquitectura subyacente es la de GLiNER2, un modelo de extracción de entidades de propósito general que combina un codificador tipo transformer con cabezas de clasificación por etiqueta. El recorte afecta exclusivamente a la tabla de embeddings de fragmentos (vocabulario), que se guarda en int8 con escala por fila, mientras que el resto de pesos se mantiene idéntico byte a byte respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 (codificador transformer + cabezas de clasificación por etiqueta) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (tabla de palabras con escala por fila); exportación ONNX q8 |
| Idiomas soportados | es (castellano); alfabeto latino para nombres extranjeros |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GLiNER2 del modelo base fastino/gliner2-privacy-filter-PII-multi. GLiNER2 es un esquema de extracción de entidades que, a diferencia de los NER clásicos con un conjunto fijo de etiquetas, permite especificar las etiquetas en tiempo de inferencia mediante un prefijo de esquema. El codificador procesa el texto y las cabezas de clasificación puntúan cada fragmento para cada etiqueta solicitada. En esta adaptación, el codificador y las cabezas son idénticos al original; solo se ha modificado el vocabulario.

El proceso de recorte consistió en contar los fragmentos del diccionario que aparecen en texto en minúsculas sobre 605 millones de caracteres de Wikipedia en español (dump 20231101.es), conservando aquellos vistos al menos 10 veces: 52.166 de los 250.112 originales. Además se conservaron todos los caracteres sueltos del alfabeto latino para mantener la capacidad de reconocer nombres extranjeros escritos en dicho alfabeto. La tabla de palabras resultante se almacena en int8 con una escala por fila, frente al float16 del original. No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Detección de entidades de PII en texto en castellano: nombres (`name`), domicilios (`address`), correo electrónico (`email`), teléfono (`phone_num`), número de identificación (`id_num`), URL (`url`) y nombre de usuario (`username`).
- Tokenización por palabra en minúsculas con prefijo de esquema para especificar las etiquetas a detectar.
- Funcionamiento offline en el navegador mediante ONNX Runtime, sin envío de datos a servidores.
- Soporte de nombres extranjeros escritos en alfabeto latino gracias a la conservación de caracteres sueltos latinos.
- No soporta texto en otros alfabetos (chino, árabe, cirílico, etc.): dichos caracteres se mapean a `[UNK]`.
- No se ha documentado soporte de tool calling, agentes ni modos de razonamiento multi-paso.

## Casos de uso

- Anonimización en el navegador: el modelo se ejecuta localmente vía ONNX Runtime y permite redactar nombres y domicilios de formularios o textos antes de enviarlos a un servidor, eliminando el riesgo de fuga de PII en tránsito.
- Cumplimiento del RGPD en aplicaciones web: integrado en el frontend, puede detectar y enmascarar datos personales en tiempo real mientras el usuario escribe, sin que el texto abandone el dispositivo.
- Procesamiento de consultas legales: según la model card, se evaluó sobre 28 consultas legales en castellano; es adecuado para redactar nombres y domicilios en escritos antes de compartirlos con terceros.
- Detección de PII en correos y mensajes: al identificar `email`, `phone_num` y `username`, puede usarse para filtrar o advertir sobre datos sensibles en clientes de correo o chats.
- Enmascaramiento de datos en pipelines de logging: antes de persistir registros de aplicación, el modelo puede sustituir identificadores personales por marcadores genéricos.
- Preprocesado para datasets de entrenamiento: permite limpiar corpus en castellano de información personal antes de publicarlos o usarlos en fine-tuning.
- Verificación de identidad y antifraude: la detección de `id_num` y `phone_num` puede alimentar reglas de validación en formularios de alta de usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye una comparación cualitativa frente al modelo original sobre 44 textos en castellano (28 consultas legales y 16 con nombres extranjeros en alfabeto latino):

| Metrica | Original (model_q8) | Esta version |
|---|---|---|
| Descarga | 551 MB | 192 MB |
| Fragmentos del diccionario | 250.112 | 52.166 |
| Velocidad | igual | igual |
| Textos con protección idéntica | — | 43 de 44 |
| Diferencia máxima de confianza | — | 0,08 |

En el texto restante, esta versión protege además un domicilio que el original dejaba por debajo del umbral de detección.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0,2 GB, por lo que el modelo cabe holgadamente en memoria de cualquier dispositivo moderno.
- GPU recomendadas: no requiere GPU; está diseñado para ejecutarse en CPU dentro del navegador mediante ONNX Runtime (WebAssembly o WebGPU).
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en dispositivos móviles, dado su reducido tamaño.
- Opciones de despliegue: ONNX Runtime (navegador y servidor), integración en el proyecto SigiloIA; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card indica que la velocidad es igual a la del original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Tamano |
|---|---|---|---|---|---|---|
| gliner2-pii-es (este) | no disponible | no disponible | es | Apache 2.0 | ONNX | 192 MB |
| fastino/gliner2-privacy-filter-PII-multi | no disponible | no disponible | multi (100 idiomas) | Apache 2.0 | ONNX (q8) | 551 MB |
| okasi/gliner2-privacy-filter-pii-multi-onnx | no disponible | no disponible | multi | Apache 2.0 | ONNX | no disponible |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta castellano y alfabeto latino; el texto en otros alfabetos se mapea a `[UNK]` y no se procesa correctamente.
- El recorte del vocabulario puede degradar ligeramente la detección de términos poco frecuentes en castellano que no alcanzaron el umbral de 10 apariciones en el corpus de referencia.
- Las confianzas pueden variar hasta 0,08 respecto al modelo original, lo que puede afectar a umbrales de decisión ajustados.
- Riesgo de alucinación inherente a los modelos neuronales: puede producir falsos positivos o falsos negativos en la detección de PII.
- No se han documentado sesgos específicos, pero al derivar de un modelo entrenado sobre datos multilingües, puede heredar sesgos de representación.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de la exportación ONNX intermedia.
- El prefijo de esquema cambia de ids respecto al original; es necesario consultar `prune_info.json` (`schema_prefix_ids`) para una integración correcta.
- No apto para texto en mayúsculas sin normalización previa: la tokenización asume palabras en minúsculas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imansilladerqui/gliner2-pii-es
- Modelo base: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Exportación ONNX intermedia: https://huggingface.co/okasi/gliner2-privacy-filter-pii-multi-onnx
- Proyecto SigiloIA: https://github.com/imansilladerqui/SigiloIA

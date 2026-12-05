# Holocortex/Smith-Pincette-Sensitive

## Resumen

Smith-Pincette-Sensitive v0.55 es un modelo compacto de extraccion de spans (span extraction) disenado especificamente para detectar y enmascarar datos personales (PII) en texto antes de que lleguen a logs, LLMs o terceros. Lo desarrolla Holocortex y forma parte de la familia Smith-Pincette, una coleccion de modelos orientados a la proteccion de datos en pipelines de procesamiento de texto. El modelo se presenta como la variante rapida por defecto de la familia, con umbrales calibrados por clase.

Tecnicamente, el modelo parte del encoder multilingual `jhu-clsp/mmBERT-small` (146,7 millones de parametros) y le anade cabezas de extraccion de spans. Se distribuye como un unico grafo ONNX que se ejecuta con onnxruntime en CPU o GPU CUDA, sin necesidad de PyTorch. Detecta 43 clases de entidades sensibles organizadas en grupos como identificadores gubernamentales, datos bancarios, credenciales, identidad digital, datos personales, contacto y ubicacion, entre otros.

La relevancia actual del modelo radica en la creciente necesidad de sanitizar datos antes de enviarlos a modelos de lenguaje o sistemas externos. Smith-Pincette-Sensitive ofrece una solucion local, ligera y de licencia permisiva (Apache-2.0) que devuelve spans con offsets de caracteres y puntuaciones calibradas, lo que facilita su integracion en pipelines de enmascaramiento reversibles. Se trata de una version preview (v0.55), por lo que el autor advierte de que tanto los modelos como la API pueden cambiar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-small) con cabezas de extraccion de spans |
| Parametros totales | 146,7 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Cualquiera; procesado en ventanas de 512 tokens con solapamiento de 64 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingue; mejor cobertura en ingles y aleman, otros idiomas en menor grado |
| Licencia | Apache-2.0 (encoder base MIT) |
| Formato de pesos | ONNX (model.onnx) |

## Arquitectura y entrenamiento

El modelo se construye sobre el encoder multilingual `jhu-clsp/mmBERT-small`, un transformer de 146,7 millones de parametros, al que se anaden cabezas de extraccion de spans. Todo el conjunto se empaqueta como un unico grafo ONNX que se ejecuta con onnxruntime, lo que elimina la dependencia de PyTorch y permite despliegue local en CPU o GPU CUDA. La decodificacion aplica umbrales calibrados por clase y devuelve el mejor conjunto de spans no solapados con offsets de caracteres, etiqueta y puntuacion.

El entrenamiento combina documentos sinteticos (la mayor parte de los datos) con pasajes de Wikipedia en varios idiomas. Los documentos sinteticos son plantillas generadas de tickets, formularios, correos, chats, logs, contratos y facturas, rellenadas con valores sinteticos (nombres, direcciones, identificadores, datos bancarios, secretos) y textos escritos por Qwen3.8-27B en varios idiomas. Las etiquetas provienen de los propios generadores y de anotacion automatica mediante modelos Apache-2.0. El autor indica que no se uso datos de test de benchmarks para entrenar y que ningun documento de entrenamiento es identico a los de los benchmarks publicos que comprueban, aunque algunas lineas cortas (plantillas y frases formulaicas) aparecen en ambos.

## Capacidades

- Deteccion y extraccion de spans de PII con offsets de caracteres, etiqueta y puntuacion calibrada por clase.
- 43 clases de entidades sensibles agrupadas en: identificadores gubernamentales (ssn, national_id, passport_number, drivers_license_number, license_number, tax_id), banca y pagos (credit_card_number, card_expiry, card_cvv, iban, bank_account, routing_number, currency), credenciales y endpoints experimentales (password, secret_key, jwt_token, private_key, hostname_or_endpoint), identidad digital (crypto_address, ip_address, username, account_id, mac_address), persona (person, date_of_birth, occupation, age, gender, education_level), contacto y ubicacion (email, phone_number, street_address, city, state_or_region, postal_code, country, nationality, coordinate), organizacion y salud (organization, medical_condition) y fechas, hora y numeros (date, time, quantity).
- Enmascaramiento directo mediante `model.mask(text)`, que sustituye los spans detectados por etiquetas entre corchetes.
- Filtrado por subconjunto de clases con `model.detect(text, labels={...})` y umbral plano alternativo con `model.detect(text, threshold=...)`.
- Procesamiento de texto de cualquier longitud mediante ventanas de 512 tokens con solapamiento de 64.
- Soporte de enmascaramiento reversible para prompts de LLM (segun la documentacion del repositorio).
- Servidor MCP local para agentes (segun la documentacion del repositorio).
- Ejecucion totalmente local con onnxruntime, sin llamadas a servicios externos.

## Casos de uso

- Sanitizacion de prompts antes de enviarlos a LLMs: el modelo detecta y enmascara nombres, correos, IBAN y otros datos personales en el texto del usuario, de modo que el proveedor del LLM nunca recibe la PII original. Su ejecucion local en ONNX y su tamano compacto lo hacen adecuado para este paso previo en cada peticion.
- Limpieza de logs de aplicacion: antes de almacenar o enviar logs a un sistema centralizado, el modelo extrae y enmascara credenciales, direcciones IP, correos y numeros de cuenta. La ventana de 512 tokens con solapamiento permite procesar lineas y bloques de log de forma secuencial.
- Enmascaramiento en tickets de soporte: en un sistema de atencion al cliente, el modelo puede procesar el cuerpo del ticket para sustituir datos sensibles por etiquetas antes de que el texto se almacene o se comparta con terceros, manteniendo la legibilidad del ticket.
- Anonimizacion de formularios y documentos: extraccion de spans de identificadores gubernamentales, datos bancarios y direcciones en documentos estructurados, con salida de offsets que permite reconstruir el documento original si se aplica un enmascaramiento reversible.
- Preprocesamiento en pipelines de datos para entrenamiento: deteccion de PII en corpus de texto antes de usarlos en fine-tuning o analisis, reduciendo el riesgo de memorizar datos personales en modelos posteriores.
- Cumplimiento de proteccion de datos en correos y chats: filtrado de correos electronicos y conversaciones para detectar y enmascarar datos personales antes de archivarlos o analizarlos, con la salvedad de que el modelo es estadistico y no debe ser la unica salvaguarda cuando una fuga tenga consecuencias legales.
- Servidor MCP para agentes: integracion como herramienta local que un agente invoca para sanitizar texto antes de pasarlo a otras herramientas o modelos, segun la documentacion del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 146,7 M de parametros y formato ONNX, la huella es reducida y cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU compatible con onnxruntime CUDA; el modelo esta pensado para ejecutarse tambien en CPU.
- Cabe en GPU de consumo: si, al tratarse de un encoder de 146,7 M de parametros en ONNX.
- Opciones de despliegue: onnxruntime (CPU o CUDA) mediante la libreria `smith-pincette`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto o rendimiento que permitan una comparacion rigurosa. El autor menciona como alternativa de la misma familia Smith-Pincette-Sprint, pero no se aportan especificaciones de esta.

## Limitaciones y advertencias

- Es un modelo estadistico: perdera algunos valores sensibles y marcara otros inofensivos. No debe usarse como unica salvaguarda cuando una fuga tenga consecuencias legales o de seguridad.
- Las clases de credenciales (password, secret_key, jwt_token, private_key, hostname_or_endpoint) son experimentales en esta preview y fallan en muchos valores, especialmente en lineas de configuracion y logs. No debe usarse como escaner de secretos.
- El texto muy denso (muchos valores por ventana, como listas largas de clientes) tiene menor recall; se recomienda dividirlo en registros mas pequenos.
- Mejor cobertura en ingles y aleman; otros idiomas funcionan en menor grado.
- Version preview (v0.55): el autor advierte de que los modelos y la API pueden cambiar.
- Se proporciona tal cual, sin soporte ni garantia; las incidencias se aceptan como issues de GitHub sin respuesta garantizada.
- Licencia Apache-2.0 para el modelo; el encoder base `jhu-clsp/mmBERT-small` es MIT. No se indican restricciones adicionales para uso comercial.
- Riesgo de alucinacion: al ser un modelo de extraccion de spans, el riesgo principal no es generar texto sino falsos positivos y falsos negativos en la deteccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Holocortex/Smith-Pincette-Sensitive
- Modelo de la familia Smith-Pincette-Sprint: https://huggingface.co/Holocortex/Smith-Pincette-Sprint
- Repositorio GitHub: https://github.com/holocortex/Smith-Pincette-Models
- Issues del repositorio: https://github.com/holocortex/Smith-Pincette-Models/issues
- Encoder base: https://huggingface.co/jhu-clsp/mmBERT-small
- Qwen (mencionado como generador de texto sintetico): https://huggingface.co/Qwen
- onnxruntime: https://onnxruntime.ai
- Licencia CC BY-SA 4.0 (contenido de Wikipedia): https://creativecommons.org/licenses/by-sa/4.0/

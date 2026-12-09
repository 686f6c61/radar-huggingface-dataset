# islomov/gapi-pii-v3-hard

## Resumen

Gapi PII v3 hard es un modelo de clasificación de tokens (token-classification) especializado en la detección de datos personales identificables (PII) en textos en uzbeko y ruso. Lo desarrolla el autor islomov y se distribuye bajo licencia Apache 2.0. Su propósito es localizar y enmascarar información sensible —nombres, teléfonos, direcciones, fechas, documentos de identidad y números de tarjeta— antes de que esos datos se almacenen o procesen, lo que lo hace relevante para pipelines de anonimización, cumplimiento normativo y protección de datos en producción.

El modelo parte de `islomov/rubai-PII-detection-v1-latin`, un checkpoint BERT base, y se ha ajustado específicamente para manejar texto "sucio": números dictados en palabras, dígitos agrupados y repetidos, y palabras rusas insertadas en frases en uzbeko. Con 108.906.253 parámetros, es un modelo compacto que cabe holgadamente en CPU y en GPUs de consumo, y se ofrece tanto en safetensors (PyTorch) como en ONNX int8 (aproximadamente 110 MB).

Es relevante ahora porque la detección de PII en lenguas de bajos recursos como el uzbeko está poco cubierta por los modelos multilingües genéricos, y este checkpoint reporta mejoras sustanciales frente a su modelo base en transcripciones de llamadas reales (F1 exacto del 85,5 % frente al 49,2 %). Además, es el modelo que alimenta la opción `pii` del servicio de reconocimiento de voz Gapi.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) para token-classification |
| Parámetros totales | 108.906.253 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas deslizantes de 256 tokens con solapamiento (según la model card) |
| Tipos de cuantización | int8 (ONNX), fp32 (ONNX y PyTorch) |
| Idiomas soportados | uzbeko (uz), ruso (ru) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder BERT afinado para clasificación de tokens con seis clases de entidad: `NAME`, `PHONE`, `ADDRESS`, `DATE`, `DOCUMENT_ID` y `CARD_NUMBER`. Deriva del checkpoint `islomov/rubai-PII-detection-v1-latin`, que a su vez se basa en un BERT de tamaño base. El ajuste se orienta a texto conversacional y ruidoso: la model card indica que se entrena para leer transcripciones de llamadas, chats, logs y salidas de reconocimiento de voz, incluyendo números dictados en palabras y mezcla de ruso dentro de frases en uzbeko.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. Sí describe el proceso de inferencia: el texto se procesa en ventanas solapadas de 256 tokens, los offsets se devuelven como caracteres Unicode sobre el texto original, y el etiquetado se asigna a cada palabra a partir del primer sub-token, un detalle importante para reproducir las métricas. La variante int8 ONNX es aproximadamente 2,7 veces más rápida que PyTorch en 4 hilos de CPU (1.392 fragmentos en 26 s frente a 70 s), mientras que la fp32 ONNX reproduce exactamente la salida de PyTorch.

## Capacidades

- Detección de entidades PII con spans exactos de caracteres y texto enmascarado listo para usar.
- Clases soportadas: nombres y apellidos con sufijos, teléfonos en dígitos o palabras (incluida dictado parcial y repetido), direcciones (distritos, calles, mahallas, números de casa y apartamento), fechas y fechas de nacimiento, documentos de identidad y números de tarjeta bancaria.
- Manejo de texto estructurado mediante la librería `berkiting` y la función `detect_any`: reconoce líneas de log, JSON, `key=value` y CSV, convierte delimitadores en espacios sin alterar offsets y añade reglas para claves como `name`, `phone`, `passport_no` o `card`, tarjetas válidas por Luhn, teléfonos `+998` y fechas ISO.
- Procesamiento de textos largos mediante ventanas solapadas de 256 tokens.
- Enmascarado selectivo: `detect(texts, redact_labels=[...])` permite enmascarar solo las clases indicadas.
- Soporte bilingüe uzbeko-ruso, incluido uzbeko en escritura cirílica (con rendimiento inferior).
- Ejecución en CPU sin PyTorch mediante el paquete `berkiting` (ONNX int8, aproximadamente 110 MB).
- No se mencionan en la información disponible capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Anonimización de transcripciones de llamadas: el modelo está entrenado específicamente para dictado telefónico, con números en palabras y repeticiones, y reporta un F1 exacto del 85,5 % y una recall de enmascarado del 92,6 % en un conjunto de llamadas en uzbeko retenido.
- Limpieza de logs de aplicación: combinado con las reglas de `berkiting`, detecta valores sensibles en líneas `key=value`, JSON y CSV; la model card reporta un F1 exacto del 83,9 % en logs frente al 29,6 % del modelo solo, por lo que es adecuado para pipelines de observabilidad que no deben almacenar PII.
- Preparación de datasets para entrenamiento: permite enmascarar campos de un JSONL o una columna CSV con pandas antes de publicar o compartir datos, reduciendo el riesgo de filtrar información personal.
- Cumplimiento y privacidad en producción: un servicio HTTP de enmascarado (hay un ejemplo en `examples/`) puede colocarse delante de sistemas de almacenamiento o analítica para redactar PII en tiempo de ingesta.
- Procesamiento de documentos administrativos: solicitudes, contratos, órdenes e identificaciones; la model card reporta 100 % de F1 exacto y recall en un conjunto pequeño de 16 entidades, útil para digitalización de expedientes.
- Enmascarado de chats y SMS: con un F1 exacto del 87,5 % y recall del 100 % en 8 entidades de prueba, encaja en moderación o soporte al cliente que necesite preservar la privacidad de los usuarios.
- Preprocesado para reconocimiento de voz: es el modelo detrás de la opción `pii` de Gapi, por lo que puede integrarse en pipelines de ASR para redactar la salida antes de persistirla.

## Benchmarks y rendimiento

Datos reportados en la model card (F1 exacto exige clase y ambos límites correctos; la recall de enmascarado es la proporción de caracteres de datos personales que acaban enmascarados):

| Texto | Tamaño | F1 exacto | Recall de enmascarado |
|---|---:|---:|---:|
| Transcripciones de llamadas en uzbeko, retenidas | 1.392 fragmentos | 85,5 % | 92,6 % |
| — el modelo base en los mismos textos | 1.392 fragmentos | 49,2 % | 67,7 % |
| Texto de dominio general (visto por el modelo base) | 3.000 frases | 95,4 % | 99,1 % |
| Documentos: solicitudes, contratos, órdenes, IDs | 16 entidades | 100 % | 100 % |
| Mensajes de chat y SMS | 8 entidades | 87,5 % | 100 % |
| Texto en ruso | 5 entidades | 100 % | 100 % |
| Logs de aplicación, solo el modelo | 16 entidades | 29,6 % | 53,0 % |
| Logs de aplicación, con reglas de `berkiting` | 16 entidades | 83,9 % | 93,5 % |
| Uzbeko en escritura cirílica | 5 entidades | 54,5 % | 91,2 % |

Por clase en el conjunto de llamadas: `NAME` 96,0 %, `PHONE` 80,4 %, `ADDRESS` 71,3 % de F1 exacto (modelo base: 76,1 / 31,8 / 21,7 %). La model card advierte que las referencias del conjunto de llamadas son etiquetas automáticas bajo una política escrita, no anotación humana independiente, y que las filas pequeñas son comprobaciones de cordura con ejemplos inventados, no benchmarks. El modelo int8 ONNX obtiene 85,6 % de F1 exacto y 92,9 % de recall de enmascarado en el mismo conjunto de llamadas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo int8 ONNX ocupa aproximadamente 110 MB y el checkpoint PyTorch completo ronda 0,4 GB en fp32.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; A100, H100 o RTX 4090 son innecesarias para este tamaño, pero funcionan si se usa la ruta PyTorch en `cuda:0`.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: `berkiting` (ONNX int8, sin PyTorch), PyTorch con `transformers>=4.57.3` y `torch>=2.9`, ONNX fp32, y carga directa con `AutoModelForTokenClassification`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: en 4 hilos de CPU, el int8 ONNX procesa 1.392 fragmentos en 26 s frente a 70 s de PyTorch (2,7 veces más rápido). No se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---:|---|---|---|---|
| gapi-pii-v3-hard | 108,9 M | ventanas de 256 tokens | uz, ru | apache-2.0 | Especializado en PII uzbeko/ruso; F1 exacto 85,5 % en llamadas |
| rubai-PII-detection-v1-latin (modelo base) | no disponible | no disponible | uz, ru | no disponible | F1 exacto 49,2 % en el mismo conjunto de llamadas |
| Modelos NER multilingües genéricos | no disponible | no disponible | multilingüe | variable | No se dispone de datos comparativos en la información proporcionada |

No se han publicado en la información disponible comparaciones con otros detectores de PII de la misma categoría.

## Limitaciones y advertencias

- El rendimiento cae notablemente en logs si se usa el modelo solo (F1 exacto 29,6 %); requiere las reglas de `berkiting` o `detect_any` para resultados aceptables.
- El uzbeko en escritura cirílica obtiene un F1 exacto bajo (54,5 %), aunque la recall de enmascarado es del 91,2 %.
- La clase `ADDRESS` es la más débil en llamadas (71,3 % de F1 exacto), seguida de `PHONE` (80,4 %).
- Las referencias del conjunto de llamadas son etiquetas automáticas, no anotación humana independiente, por lo que las métricas deben tomarse con cautela.
- Las filas de documentos, chat, ruso y cirílico se basan en pocas entidades (5-16) y son comprobaciones de cordura, no benchmarks representativos.
- Riesgo de alucinación y de falsos positivos/negativos inherente a un modelo de clasificación de tokens; no se documentan sesgos específicos en la información disponible.
- El modelo etiqueta palabras separadas por espacios, por lo que texto estructurado sin las reglas auxiliares puede leerse como una sola palabra pegada a su clave.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía alguna sobre la idoneidad para cumplimiento normativo; la responsabilidad de validar el enmascarado recae en el integrador.
- Solo cubre uzbeko y ruso; no se debe asumir buen rendimiento en otras lenguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/islomov/gapi-pii-v3-hard
- Modelo base: https://huggingface.co/islomov/rubai-PII-detection-v1-latin
- Servicio Gapi: https://gapi.uz
- Paquete `berkiting`: no disponible como enlace directo en la información proporcionada (se instala con `pip install berkiting`)
- Ejemplos de uso: carpeta `examples/` del repositorio del modelo en Hugging Face

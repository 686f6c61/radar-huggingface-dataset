# mahrem-ai/gliner2.5-mahrem-tr-v1

## Resumen

GLiNER2.5 Mahrem TR v1 es un modelo de extraccion de entidades nombradas (NER) especializado en la deteccion de datos personales en turco, desarrollado por mahrem-ai. Se trata de un fine-tuning de `newmindai/gliner2.5-kvkk-tr-v2` sobre 32 etiquetas propias del proyecto Mahrem, una herramienta de pseudonimizacion que sustituye los datos personales de un texto antes de enviarlo a un LLM y los restaura despues en la respuesta respetando la morfologia turca.

El modelo sigue la arquitectura GLiNER2, un esquema de extraccion de entidades zero-shot basado en un encoder transformer con una cabeza de prediccion de spans guiada por consultas (query names). Con 287 millones de parametros, esta disenado para ejecutarse junto a reconocedores basados en reglas que validan numeros estructurados (TCKN, IBAN, tarjetas) mediante checksums, lo que complementa la deteccion semantica del modelo.

Su relevancia actual radica en el cumplimiento de la KVKK (ley turca de proteccion de datos), en particular las diez categorias especiales del articulo 6 (salud, creencias, origen etnico, etc.). Se distribuye con licencia Apache 2.0 y exportacion ONNX, lo que facilita su integracion en pipelines de privacidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 (encoder transformer con cabeza de prediccion de spans por consulta) |
| Parametros totales | 287.355.159 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en la exportacion ONNX (prompt y texto combinados); fragmentos de hasta 600 caracteres recomendados |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx` + `onnx/model.onnx.data`) |
| Libreria | gliner2 (version 2.2.0) |
| Pipeline | token-classification |
| Tamano del repositorio | 3.4 GB |
| Modelo base | newmindai/gliner2.5-kvkk-tr-v2 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GLiNER2, en la que un encoder transformer procesa conjuntamente el texto y una serie de consultas (query names) que representan las etiquetas a detectar. La cabeza de prediccion genera logits para pares (consulta, span de inicio y fin de palabra), junto con un logit de abstención (`null_logits`) que permite al modelo descartar candidatos cuando la confianza es baja. La resolucion de spans solapados de una misma etiqueta se realiza conservando el conjunto no solapado de mayor probabilidad total; los spans de etiquetas distintas pueden solaparse.

El entrenamiento parte de `newmindai/gliner2.5-kvkk-tr-v2` y se realiza un fine-tuning sobre las 32 etiquetas definidas por el proyecto Mahrem, que incluyen las diez categorias especiales del articulo 6 de la KVKK. Los datos de entrenamiento son sinteticos, generados por un LLM local (Qwen) a traves del generador de Mahrem, mientras que el conjunto de evaluacion (gold set) fue generado por otra familia de modelos (Gemma). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Deteccion de entidades nombradas en turco con 32 etiquetas agrupadas en cuatro categorias: numeros de identidad y cuenta, contacto/redes/secretos, persona y contexto, y categorias especiales KVKK.
- Extraccion de numeros estructurados turcos: TCKN, YKN, VKN, IBAN, CARD_NUMBER, PASSPORT, DRIVER_LICENSE, SGK_NUMBER, MERSIS, ACCOUNT_ID, LICENSE_PLATE, SERIAL_NUMBER.
- Deteccion de datos de contacto y secretos: PHONE, EMAIL, IP_ADDRESS, MAC_ADDRESS, SECRET.
- Deteccion de entidades de persona y contexto: PERSON, ADDRESS, ORGANIZATION, AGE, DATE.
- Deteccion de categorias especiales del articulo 6 de la KVKK: ETHNIC_ORIGIN, POLITICAL_OPINION, BELIEF, ATTIRE, MEMBERSHIP, HEALTH, SEX_LIFE, CRIMINAL_RECORD, BIOMETRIC, GENETIC.
- Soporte de abstención por consulta mediante `null_logits` (si la probabilidad de abstención supera 0.5, la consulta no conserva candidatos).
- Extraccion zero-shot guiada por consultas: el usuario proporciona los nombres de las etiquetas en tiempo de inferencia.
- Salida con spans (inicio y fin) y puntuaciones de confianza.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Pseudonimizacion previa a LLM en atencion al cliente: el modelo detecta nombres, telefonos, correos y numeros de identidad en los mensajes de usuario antes de enviarlos a un proveedor externo, y Mahrem restaura los valores originales en la respuesta respetando los sufijos turcos.
- Cumplimiento de KVKK en procesos de RRHH: deteccion de categorias especiales (salud, creencias, origen etnico) en curriculos y expedientes, permitiendo anonimizar antes de almacenar o procesar con herramientas de terceros.
- Redaccion de documentos legales y sanitarios: identificacion de datos de salud (HEALTH), vida sexual (SEX_LIFE) y antecedentes penales (CRIMINAL_RECORD) en textos que deben compartirse con auditores o sistemas externos.
- Enmascaramiento en logs y trazas de aplicaciones: deteccion de IP_ADDRESS, MAC_ADDRESS, SECRET, EMAIL y PHONE en registros antes de enviarlos a plataformas de observabilidad.
- Preprocesamiento en pipelines de analitica de texto turco: extraccion de entidades PERSON, ORGANIZATION, ADDRESS y DATE para tareas de enriquecimiento, siempre que se combine con los reconocedores de reglas para los numeros con checksum.
- Despliegue en entornos con requisitos de privacidad on-premise: la exportacion ONNX permite ejecutar el modelo sin dependencia de frameworks de deep learning completos, integrandose en servicios ligeros que procesan texto en lotes de hasta 600 caracteres.
- Filtrado de datos sensibles en conjuntos de entrenamiento: deteccion de categorias especiales antes de usar corpus turcos para entrenar otros modelos, reduciendo el riesgo de memorizacion de datos personales.

## Benchmarks y rendimiento

Resultados medidos con `mahrem-bench` sobre el gold set v0 de Mahrem, con el modelo a umbral 0.3 junto a los reconocedores de reglas:

| Conjunto | Documentos sin fuga | Sin fuga de alto riesgo | Falsas alarmas |
|---|---|---|---|
| Parte cerrada (474 documentos con datos personales) | 90,9% | 91,1% | 3,1% (4/129) |
| Parte abierta (560) | 94,8% | 95,6% | 5,0% (6/121) |
| Casos dificiles (71) | 76,1% | 64,5% | 36,4% (4/11) |

Con los mismos reconocedores, el modelo de partida alcanza el 59,5% en la parte abierta. Las etiquetas mas debiles en la parte cerrada son CRIMINAL_RECORD (73,5%), MEMBERSHIP (76,7%) y ETHNIC_ORIGIN (81,5%). En los casos dificiles (texto sin caracteres turcos, nombres que son palabras, numeros separados por espacios) la mejora es limitada: 71,8% antes frente a 76,1% despues.

La paridad de la exportacion ONNX con PyTorch es total en los conjuntos medidos: 753 de 753 fragmentos y 82 de 82 en spans por encima del umbral y decisiones de abstencion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 287 millones de parametros en precision completa (fp32) el modelo ocupa aproximadamente 1,1 GB de pesos, y en fp16 alrededor de 0,6 GB, mas el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM libre es suficiente para fp16; no se requieren A100 ni H100.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso integradas con suficiente memoria compartida.
- Opciones de despliegue: gliner2 (PyTorch) y ONNX Runtime mediante la exportacion incluida; no se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La exportacion ONNX limita a 512 tokens por fragmento y a 300 palabras por fragmento para el presupuesto de candidatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| mahrem-ai/gliner2.5-mahrem-tr-v1 | 287 M | 512 tokens (ONNX) | turco | Apache 2.0 | NER PII + KVKK, fine-tuning |
| newmindai/gliner2.5-kvkk-tr-v2 | no disponible | no disponible | turco | no disponible | NER PII KVKK (modelo base) |
| GLiNER2 (generico) | no disponible | no disponible | multilingue | no disponible | NER zero-shot generico |

No se dispone de datos de benchmarks comparativos con otros modelos de NER turco en la informacion proporcionada. La comparacion principal disponible es con el modelo base, que alcanza el 59,5% en la parte abierta frente al 94,8% de este fine-tuning.

## Limitaciones y advertencias

- Entrenamiento y evaluacion exclusivamente con texto sintetico: el gold set lo genero un LLM local (Gemma) y los datos de entrenamiento otra familia (Qwen); solo 50 documentos del gold set fueron revisados por una persona. No se ha medido sobre trafico real.
- La parte abierta del benchmark se uso para seleccionar checkpoint y umbral, por lo que la cifra del 94,8% es optimista.
- Los casos dificiles siguen siendo un punto debil: 76,1% sin fuga y 36,4% de falsas alarmas en documentos sin datos personales.
- Etiquetas con rendimiento bajo: CRIMINAL_RECORD (73,5%), MEMBERSHIP (76,7%) y ETHNIC_ORIGIN (81,5%).
- El modelo debe combinarse con los reconocedores de reglas de Mahrem para los numeros con checksum (TCKN, IBAN, tarjetas); por si solo no valida esos identificadores.
- Solo soporta turco; no se ha evaluado en otros idiomas.
- Es necesario usar exactamente los nombres de consulta de `query-names.toml`; otros nombres no fueron medidos.
- El texto debe fragmentarse en trozos de como maximo 600 caracteres en limites de linea, frase o palabra, tal como en entrenamiento y evaluacion.
- La exportacion ONNX impone limites: 512 tokens combinados de prompt y texto, minimo de 31 palabras (con relleno enmascarado) y presupuesto de candidatos valido hasta 300 palabras por fragmento.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece ninguna garantia sobre la deteccion de datos personales en produccion; los autores recomiendan fijar un SHA de commit en produccion.
- Riesgo de alucinacion de entidades: el modelo puede producir falsos positivos, especialmente en texto sin caracteres turcos o con nombres que son palabras comunes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahrem-ai/gliner2.5-mahrem-tr-v1
- Modelo base: https://huggingface.co/newmindai/gliner2.5-kvkk-tr-v2
- Repositorio Mahrem: https://github.com/thebozturk/mahrem
- Informe de fine-tuning (gold v0): https://github.com/thebozturk/mahrem/blob/main/reports/finetune-gold-v0/README.md
- Guia de etiquetado: https://github.com/thebozturk/mahrem/blob/main/docs/gold-set/labeling-guideline.md
- Codigo de fragmentacion e inferencia: https://github.com/thebozturk/mahrem/blob/main/tools/candidates/predict.py
- Codigo de exportacion ONNX: https://github.com/thebozturk/mahrem/blob/main/tools/finetune/onnx_spike.py
- Nombres de consulta: `query-names.toml` en el repositorio del modelo

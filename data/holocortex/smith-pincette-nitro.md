# Holocortex/Smith-Pincette-Nitro

## Resumen

Smith-Pincette-Nitro (publicado internamente como Smith-Pincette-Sensitive v0.55) es un modelo compacto de extraccion de spans para deteccion de datos personales (PII) y secretos en texto. Lo desarrolla Holocortex y forma parte de la familia Smith-Pincette, un conjunto de modelos disenados para localizar y enmascarar informacion sensible antes de que llegue a logs, LLMs o terceros. El modelo se distribuye como un unico grafo ONNX y se ejecuta localmente con onnxruntime, sin necesidad de PyTorch.

La arquitectura combina el encoder multilingue `jhu-clsp/mmBERT-small` (146,7 millones de parametros) con cabezas de extraccion de spans, y clasifica 43 tipos de entidades que cubren identificadores gubernamentales, datos bancarios, credenciales, identidad digital, datos de persona, contacto, ubicacion, organizacion y salud. Acepta entradas de cualquier longitud procesandolas en ventanas de 512 tokens con 64 tokens de solape, y devuelve spans con offsets de caracter, etiqueta y puntuacion, aplicando umbrales calibrados por clase.

Es relevante ahora porque aborda un problema operativo creciente: la fuga de PII en prompts enviados a LLMs, en tickets de soporte y en pipelines de logging. Al ser un modelo pequeno, ONNX y totalmente local, puede desplegarse en CPU en entornos donde no es aceptable enviar datos a servicios externos. Se trata de una version preview (v0.55), por lo que el autor advierte que la API y los pesos pueden cambiar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer multilingue (mmBERT-small) con cabezas de extraccion de spans, exportado como grafo ONNX |
| Parametros totales | 146,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Entrada de cualquier longitud; procesamiento en ventanas de 512 tokens con 64 tokens de solape |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Mejor cobertura en ingles y aleman; otros idiomas funcionan en menor grado |
| Licencia | Apache-2.0 (el encoder base `jhu-clsp/mmBERT-small` es MIT) |
| Formato de pesos | ONNX (`model.onnx`), mas `tokenizer.json`, `config.json` y `calibrated_thresholds.json` |
| Clases | 43 tipos de entidad |
| Salida | Spans con offsets de caracter `(start, end, label, score)`, no solapados |
| Runtime | onnxruntime en CPU o GPU CUDA |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multilingue basado en `jhu-clsp/mmBERT-small` al que se anaden cabezas de extraccion de spans. Todo el pipeline se empaqueta en un unico grafo ONNX que se ejecuta con onnxruntime en CPU o CUDA, sin dependencia de PyTorch. La decodificacion aplica umbrales calibrados por clase y selecciona el mejor conjunto de spans no solapados; el usuario puede restringir las clases a detectar o fijar un umbral plano alternativo.

Los datos de entrenamiento son mayoritariamente sinteticos: plantillas generadas para tickets, formularios, correos, chats, logs, contratos y facturas, rellenadas con valores sinteticos (nombres, direcciones, identificadores, datos bancarios, secretos), ademas de documentos y chats redactados por Qwen3.8-27B en varios idiomas. Se complementan con pasajes de Wikipedia en varios idiomas como texto real, etiquetados automaticamente. Las etiquetas provienen de los propios generadores y de anotacion automatica con modelos Apache-2.0. El autor indica que no se uso a proposito ningun dato de test de benchmarks publicos y que ningun documento de entrenamiento es identico a uno de los benchmarks que comprueban, aunque algunas lineas cortas (plantillas y frases formulaicas) aparecen en ambos.

## Capacidades

- Deteccion de PII en texto con 43 clases: identificadores gubernamentales (SSN, ID nacional, pasaporte, carnet de conducir, tax ID), datos bancarios y de pago (tarjeta, caducidad, CVV, IBAN, cuenta bancaria, routing number, divisa), identidad digital (direccion cripto, IP, usuario, account ID, MAC), datos de persona (nombre, fecha de nacimiento, ocupacion, edad, genero, nivel educativo), contacto y ubicacion (email, telefono, direccion, ciudad, region, codigo postal, pais, nacionalidad, coordenadas), organizacion, condicion medica, fechas, horas y cantidades.
- Clases experimentales de credenciales y endpoints: `password`, `secret_key`, `jwt_token`, `private_key`, `hostname_or_endpoint`.
- Extraccion de spans exactos con offsets de caracter, lo que permite enmascarar o reemplazar fragmentos de forma precisa.
- Enmascaramiento integrado (`model.mask`) que sustituye cada entidad por una etiqueta como `[PERSON]` o `[IBAN]`.
- Filtrado por clases concretas mediante `labels` y umbral unico configurable.
- Procesamiento de entradas de cualquier longitud mediante ventanas con solape.
- Ejecucion totalmente local, sin llamadas a servicios externos.
- Soporte de lotes JSONL, enmascaramiento reversible para prompts de LLM y un servidor MCP local para agentes, segun la documentacion del repositorio.
- Capacidad multilingue, con mejor rendimiento en ingles y aleman.

## Casos de uso

- Saneado de prompts antes de enviarlos a un LLM: el modelo detecta y enmascara nombres, correos, telefonos e IBAN en el texto del usuario antes de que llegue al proveedor del modelo, gracias a la extraccion de spans exactos y a la funcion `mask`.
- Redaccion de PII en logs de aplicacion: integrado como paso previo al volcado de logs, sustituye valores sensibles por etiquetas, con la ventaja de ejecutarse en CPU y de forma local.
- Atencion al cliente automatizada: procesa tickets y conversaciones multi-turno en ventanas de 512 tokens con solape, enmascarando datos personales antes del analisis o del archivado.
- Cumplimiento y proteccion de datos en formularios y documentos: extrae identificadores, datos bancarios y direcciones de facturas y contratos para su redaccion antes del almacenamiento o la comparticion.
- Preprocesado en pipelines de agentes: el servidor MCP local permite que agentes consulten la deteccion de PII como herramienta, y el enmascaramiento reversible facilita restaurar valores tras el procesamiento.
- Anonimizacion de datasets para investigacion: aplica deteccion por clases sobre corpus de texto para eliminar o sustituir entidades antes de publicar o compartir datos.
- Filtrado selectivo en entornos con requisitos estrictos: usando `labels` para limitar la deteccion a clases como `email` o `iban`, reduce falsos positivos en flujos donde solo interesan ciertos tipos de dato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no se uso dato de test de benchmarks publicos durante el entrenamiento y que se comprueban benchmarks publicos, pero no se aportan cifras en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 146,7 M de parametros y ejecucion ONNX, la huella es reducida y cabe en CPU.
- GPU recomendadas: cualquier GPU CUDA compatible con onnxruntime; no se especifican modelos concretos.
- Cabe en GPU de consumo: si, dado el tamano del modelo (146,7 M de parametros); no se documentan requisitos minimos exactos.
- Opciones de despliegue: onnxruntime en CPU o CUDA GPU, paquete `smith-pincette` instalable desde el repositorio de GitHub, CLI de enmascaramiento, procesamiento por lotes JSONL y servidor MCP local.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Smith-Pincette-Nitro (Sensitive v0.55) | 146,7 M | Ventanas de 512 tokens con solape | Deteccion de PII y spans | Apache-2.0 |
| Smith-Pincette-Sprint | no disponible | no disponible | Deteccion de PII y spans | no disponible |
| jhu-clsp/mmBERT-small (encoder base) | no disponible | no disponible | Encoder multilingue generico | MIT |

## Limitaciones y advertencias

- Es un modelo estadistico: perdera algunos valores sensibles y marcara como sensibles algunos valores inocuos. No debe usarse como unica salvaguarda cuando una fuga tenga consecuencias legales o de seguridad.
- Las clases de credenciales (`password`, `secret_key`, `jwt_token`, `private_key`, `hostname_or_endpoint`) son experimentales en esta preview y fallan en muchos valores, especialmente en lineas de configuracion y logs. No debe usarse como escaner de secretos.
- El texto muy denso (muchos valores por ventana, como listas largas de clientes) se recupera peor; conviene dividirlo en registros mas pequenos.
- Mejor cobertura en ingles y aleman; otros idiomas funcionan en menor grado.
- Es una version preview (v0.55): el autor advierte que los modelos y la API pueden cambiar.
- Se proporciona "tal cual", sin soporte ni garantia; las incidencias se aceptan como issues de GitHub sin respuesta garantizada.
- Licencia Apache-2.0, que permite uso comercial; el encoder base es MIT.
- No se documentan sesgos especificos ni datos de evaluacion de alucinacion o robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Holocortex/Smith-Pincette-Nitro
- Modelo hermano Smith-Pincette-Sprint: https://huggingface.co/Holocortex/Smith-Pincette-Sprint
- Repositorio y documentacion: https://github.com/holocortex/Smith-Pincette-Models
- Issues: https://github.com/holocortex/Smith-Pincette-Models/issues
- Encoder base: https://huggingface.co/jhu-clsp/mmBERT-small
- onnxruntime: https://onnxruntime.ai
- Qwen (generador de datos sinteticos): https://huggingface.co/Qwen
- Licencia Wikipedia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/

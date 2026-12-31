# najdresearch/hami

## Resumen
Hami es un modelo compacto de deteccion de informacion personal identificable (PII) en arabe e ingles, desarrollado por Najd Research. Su proposito es localizar datos sensibles (correos, telefonos, direcciones, nombres, etc.) directamente en el dispositivo del usuario, sin depender de SDKs en la nube ni de envios de datos a servidores externos. Se distribuye como un artefacto WebAssembly (`hami.wasm`, 3.378.801 bytes, SHA-256 `9de32a3f...b2cfa5b0`) ejecutable con Node.js, acompanado de un detector en JavaScript (`detect.mjs`) y de SDKs en Python (`najd-hami`) y npm (`@najdresearch/hami`) para tareas de mascara y sustitucion por alias sinteticos.

El modelo resuelve el problema de privacidad en pipelines de texto: permite redactar o anonimizar mensajes antes de enviarlos a otros sistemas y restaurar los alias en las respuestas, manteniendo las correspondencias en una sesion local. Es relevante por su enfoque de privacidad por diseno (procesamiento on-device) y por cubrir arabe e ingles, un par de idiomas menos representado en herramientas de deteccion de PII.

La informacion disponible no detalla la arquitectura interna, el numero de parametros ni la longitud de contexto del modelo; la model card se centra en la distribucion, la API de uso y la evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador compacto segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (empaquetado como WebAssembly) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | WebAssembly (`hami.wasm`) y modulo JavaScript (`detect.mjs`) |

## Arquitectura y entrenamiento
La model card describe Hami como un clasificador compacto, aunque no especifica la arquitectura concreta (transformer, encoder u otra), el numero de parametros ni la longitud de contexto. El artefacto publicado en el paquete npm de Node ocupa 3.378.801 bytes en formato WebAssembly; el panel nativo evaluado aparte mide 3.670.480 bytes. Ninguna de estas cifras representa el tamano total de instalacion ni la memoria residente.

Segun la seccion de datos, el entrenamiento se apoyo en datos sinteticos, en Nemotron-PII y en Sitr Arabic PII para el clasificador compacto. La atribucion de entrenamiento se documenta en el fichero `NOTICE.md` del repositorio. No se indica en la informacion disponible si hubo fases de RLHF, DPO u otro ajuste por preferencias. Se advierte explicitamente que las evaluaciones realizadas sobre la misma fuente de datos deben interpretarse con cautela y que la revision humana independiente del conjunto de desarrollo esta pendiente.

## Capacidades
- Deteccion de informacion personal identificable (PII) en arabe e ingles: correos, telefonos, direcciones, nombres y otros fragmentos sensibles.
- Devolucion de cada coincidencia con su tipo, el texto original y los offsets en UTF-16 (fin exclusivo).
- Ejecucion local en Node.js sin `npm` ni servidor, descargando unicamente dos ficheros (`hami.wasm` y `detect.mjs`).
- Importacion como modulo JavaScript desde `detect.mjs`.
- SDK en Python (`pip install najd-hami`) y en npm (`@najdresearch/hami`) que anade enmascarado, alias sinteticos y una sesion local para restaurar los alias en las respuestas.
- Modos de transformacion como `spoof` (sustitucion por alias sinteticos) con restauracion posterior mediante `session.restore()`.
- Carga por defecto de Hami Sans (sustituciones visuales que dejan intacto el texto subyacente), con seleccion explicita del modelo Hami.
- Capacidad declarada de cubrir mensajes sensibles completos y de dejar intactos mensajes limpios (ver benchmarks).

## Casos de uso
- Redaccion previa al envio a APIs de terceros: antes de pasar un mensaje a un LLM o servicio externo, se ejecuta `detect()` sobre el texto para localizar PII y se sustituye por alias con el SDK; las correspondencias permanecen en una sesion local.
- Atencion al cliente en arabe e ingles: el SDK permite construir sesiones que enmascaran datos del cliente y restauran los alias en las respuestas generadas, reduciendo la exposicion de informacion personal en el pipeline.
- Procesamiento 100 % local en el navegador o en Node.js sin servidor: uso del binario WebAssembly con `detect.mjs` para clasificar o prefiltrar texto en el dispositivo, sin instalar dependencias ni levantar infraestructura.
- Cumplimiento y auditoria de documentos: integracion del detector en scripts de revision para identificar correos, telefonos y direcciones antes de almacenar o compartir registros.
- Filtrado de entrada en formularios y chats: deteccion en tiempo de ejecucion de datos sensibles introducidos por el usuario en aplicaciones con interfaz web o CLI en Node.js.
- Anonimizacion de conjuntos de datos de desarrollo: uso de los modos de mascara/alias del SDK para producir copias anonimizadas de mensajes antes de compartirlas con equipos o herramientas de evaluacion.

## Benchmarks y rendimiento

| Estudio | Mensajes sensibles completamente cubiertos | Mensajes limpios sin tocar |
|---|---:|---:|
| Node SDK publicado (desarrollo) | 36/36 | 18/18 |
| Detector nativo archivado, porciones de test en arabe | 355/384 | Sin controles |
| Detector nativo archivado, porciones de test en ingles | 571/768 | Sin controles |
| Detector nativo archivado, controles empresariales Sitr en arabe | — | 123/216 |

Se considera exito cuando se cubre cada caracter etiquetado no espacio. En el conjunto de desarrollo publico (`najdresearch/pii`), el modelo cubrio 588 caracteres etiquetados y dos caracteres extra. Los 54 casos comparten 18 familias entre idiomas y estuvieron disponibles durante el desarrollo. El panel nativo separado mide un artefacto de 3.670.480 bytes; los resultados nativos no demuestran paridad con WebAssembly. Los resultados de deteccion no miden la correccion de las respuestas.

## Requisitos de hardware
- No se especifica VRAM ni requisitos de GPU: el modelo se distribuye como WebAssembly y se ejecuta en CPU (Node.js) o via los SDKs.
- Tamanos de artefacto indicados: `hami.wasm` de 3.378.801 bytes en el paquete de Node; 3.670.480 bytes en el panel nativo archivado. No equivalen a memoria residente ni a instalacion total.
- Opciones de despliegue: Node.js con `detect.mjs` (sin `npm`), modulo JavaScript, SDK Python `najd-hami` y paquete npm `@najdresearch/hami`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Cabe en cualquier equipo capaz de ejecutar Node.js o Python, incluidos portatiles sin GPU; no se indican cifras concretas de rendimiento.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la informacion disponible. La model card menciona Nemotron-PII y Sitr Arabic PII como fuentes de datos de entrenamiento, no como modelos comparables de la misma tarea. No se dispone de una comparativa de parametros, contexto, rendimiento ni licencia frente a alternativas de deteccion de PII.

## Limitaciones y advertencias
- La documentacion recomienda revisar en contexto nombres, direcciones, telefonos, correos y otros fragmentos: los fallos de deteccion pueden exponer datos privados y los falsos positivos pueden alterar el significado.
- Los alias no deben emplearse como mecanismo de cifrado; las correspondencias deben mantenerse privadas y revisar los destinatarios tras la restauracion.
- Las puntuaciones de deteccion no miden la correccion de las respuestas generadas.
- Las evaluaciones realizadas sobre datos de la misma fuente (sinteticos, Nemotron-PII, Sitr Arabic PII) deben tratarse con cautela; la revision humana independiente del conjunto de desarrollo esta pendiente.
- Los resultados nativos archivados no demuestran paridad con la version WebAssembly.
- La vista previa de regresion "Preview 1" fallo su puerta de regresion: en Bisher omitio al menos un caracter etiquetado en 96 de 192 mensajes, con huella WebAssembly distinta (`59f32d76...`); debe tratarse como experimento.
- Cobertura linguistica limitada a arabe e ingles.
- Licencia Apache 2.0 para software y pesos de Hami; Hami Sans se distribuye bajo SIL OFL 1.1; los materiales de terceros conservan sus propios terminos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/najdresearch/hami
- Hami Sans: https://huggingface.co/najdresearch/hami-sans
- Conjunto de datos publico de desarrollo: https://huggingface.co/datasets/najdresearch/pii
- Repositorio del SDK: https://github.com/najdresearch/hami
- Atribucion de entrenamiento (NOTICE): https://github.com/najdresearch/hami/blob/main/NOTICE.md
- Evaluaciones (comparacion hami-pii): https://github.com/najdresearch/evals/tree/f2278c4/examples/hami-pii
- Vista previa de regresion fallida (Preview 1): https://github.com/najdresearch/evals/tree/a81dd57/examples/hami-pii/preview-1
- Panel nativo de comparacion: https://najdresearch.com/hami/#detector-comparison

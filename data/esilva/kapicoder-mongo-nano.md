# esilva/KapiCoder-Mongo-Nano

## Resumen

KapiCoder-Mongo-Nano es un modelo de autocompletado de codigo especializado en consultas MongoDB, desarrollado por el autor de Hugging Face `esilva` y afinado a partir de `Qwen/Qwen2.5-Coder-0.5B`. Con aproximadamente 494 millones de parametros, su proposito es completar consultas en JavaScript de MongoDB Console y pipelines JSON cuando el cursor se situa en mitad de una llamada `find`, `update` o `aggregate`, siguiendo un contrato de prompt especifico denominado `editor-context-v2` que el editor Kapibara Studio envia con el texto anterior y posterior al cursor mas una cabecera de contexto con los campos y tipos de la coleccion objetivo.

El modelo se presenta como una version experimental (preview) publicada para inspeccion y retroalimentacion, no para uso en produccion. Su relevancia radica en ser un ejemplo de modelo muy pequeno (sub-1B) altamente especializado en una tarea de dominio concreto: el autocompletado fill-in-the-middle (FIM) de consultas de base de datos, con evaluacion interna sobre datos sinteticos y con metricas orientadas a la validez sintactica y la grounding de campos frente al esquema de la coleccion.

La arquitectura es la de Qwen2 (transformer decoder-only) heredada del modelo base, con una ventana de entrenamiento de 8k tokens, licencia Apache 2.0 y pesos en formato safetensors. El modelo no es un asistente conversacional ni un agente: no sigue instrucciones generales, no mantiene conversaciones, no llama a herramientas y nunca ejecuta consultas; solo propone texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, fine-tune de Qwen/Qwen2.5-Coder-0.5B) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8k tokens (ventana de entrenamiento declarada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-0.5B`, un transformer decoder-only de la familia Qwen2 con unos 494 millones de parametros, y se afina especificamente para la tarea de fill-in-the-middle (FIM) sobre consultas MongoDB. El prompt de entrenamiento sigue el contrato `editor-context-v2`: una cabecera de contexto que incluye los campos y tipos de la coleccion objetivo (linea `TARGET FIELDS`), el texto previo al cursor y el texto posterior, y una regla de salida que exige cerrar el objeto interno que la sugerencia deja abierto. El modelo se entreno con una ventana de 8.000 tokens y el IDE solicita como maximo 64 tokens de continuacion.

El entrenamiento se realizo sobre datos sinteticos (generados por LLM y por gramatica) y se llevaron a cabo dos ejecuciones con semillas distintas; los pesos publicados corresponden a la primera semilla. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de RLHF o DPO. El autor declara que la evaluacion es interna, sobre datos sinteticos y sin conjunto ciego escrito por humanos. Existen versiones previas del modelo (v3 con contrato `editor-context-v1`, v4 y v4b) disponibles en etiquetas anteriores del repositorio.

## Capacidades

- Autocompletado de codigo en modo fill-in-the-middle (FIM) para MongoDB Console JavaScript: llamadas `ConnectionPool.<conn>.<db>.<collection>.find(...)`, `db.<collection>...`, pipelines de agregacion, documentos de actualizacion e definiciones de indices.
- Completado de pipelines JSON de agregacion.
- Sugerencias con el cursor dentro de una llamada (`find`, `update`, `aggregate`), no solo al final.
- Grounding de campos frente al esquema de la coleccion cuando el prompt incluye la cabecera `TARGET FIELDS`.
- Salida limitada a continuaciones cortas (hasta 64 tokens solicitados por el IDE) con regla de cierre del objeto interno abierto.
- Soporte de idiomas en y pt segun los metadatos del modelo.
- No soporta: conversacion multi-turno, seguimiento de instrucciones generales, tool calling / function calling, razonamiento multi-paso, ejecucion de consultas, validacion de sugerencias ni explicacion de codigo.

## Casos de uso

- Autocompletado en el editor Kapibara Studio: el modelo recibe el contrato `editor-context-v2` (texto previo, texto posterior y cabecera con campos de la coleccion) y propone hasta 64 tokens de continuacion al pulsar el cursor, reduciendo la escritura manual de consultas repetitivas.
- Asistencia en consultas `find` con filtros: al escribir un filtro a medias, el modelo completa operadores y campos existentes en la coleccion objetivo, siempre que la cabecera incluya el esquema.
- Generacion de etapas de pipelines de agregacion: el modelo sugiere etapas (`$match`, `$group`, `$project`, etc.) en pipelines JSON o JavaScript cuando el cursor esta dentro de la llamada `aggregate`.
- Redaccion de documentos de actualizacion (`update`): completado de operadores como `$set`, `$unset` o `$inc` con campos validos frente al esquema.
- Definicion de indices: sugerencias para llamadas `createIndex` con especificaciones de campos y opciones habituales.
- Prototipado de consultas en entornos de desarrollo con esquemas conocidos: util para equipos que trabajan con colecciones cuyos campos y tipos se pueden volcar en la cabecera del prompt, acelerando la escritura de consultas de solo lectura.
- Integracion en extensiones de IDE propias: al ser un modelo de 494 M de parametros con licencia Apache 2.0 y pesos safetensors, puede desplegarse en local para autocompletado de baja latencia sin depender de servicios externos.

## Benchmarks y rendimiento

Los datos siguientes proceden de la evaluacion interna del autor sobre datos sinteticos, declarados como no verificados (`verified: false`) y sin conjunto ciego escrito por humanos.

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| MongoDB autocomplete con cursor dentro de una llamada (`editor-context-v2`, suite cursor-in-call v1, n=1200, esquemas held-out) | Documento parsea tras insertar la sugerencia (64 tokens, post-procesado v2) | 0,9508 |
| Misma tarea y conjunto | Todo operador es legal en su posicion (64 tokens, post-procesado v2) | 0,945 |
| Misma tarea y conjunto | Campos citados existen en la coleccion objetivo con esquema en cabecera (`context_kind=full`) | 0,9456 |
| FIM autocomplete con `editor-context-v1` (split de validacion KapiCoder v2c, n=2000, sintetico) | FIM accuracy (normalized exact match) | 0,3885 |
| Mismo conjunto | Exec-valid (la completacion parsea y se ejecuta en solo lectura) | 0,5635 |
| FIM autocomplete con `editor-context-v1` sobre esquemas no vistos (homologacion OOD v1, n=6030, sintetico) | FIM accuracy (normalized exact match) | 0,4167 |
| Mismo conjunto | Exec-valid (parsea y se ejecuta en solo lectura) | 0,8085 |

Datos adicionales declarados en la model card: en la suite cursor-in-call con prompt v2, el documento permanece valido tras la sugerencia el 95,1% de las veces frente al 83,9% de la version v3. Con el prompt `editor-context-v1` sobre homologacion OOD, la FIM accuracy es 41,67% frente a 42,34% de v3 y la exec-valid 80,85% frente a 80,20%. Con los campos objetivo en la cabecera, el 94,6% de los campos citados existen; sin cabecera, el 42,1% (v3: 44,4%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 494 millones de parametros, en fp16 ocuparia aproximadamente 1 GB de pesos, y en cuantizaciones de 8 o 4 bits alrededor de 0,5-0,25 GB, mas el overhead de la ventana de contexto de 8k tokens.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo cabe en cualquier GPU consumer moderna con al menos 2-4 GB de VRAM libre, aunque no hay recomendaciones oficiales declaradas.
- Cabe en GPU consumer: si, por el tamano del modelo (sub-1B), aunque no se especifican modelos concretos.
- Opciones de despliegue: la libreria declarada es `transformers`; los tags del repositorio incluyen `text-generation-inference` y `endpoints_compatible`. No se documentan instrucciones para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KapiCoder-Mongo-Nano | 494 M | 8k (entrenamiento) | Autocompletado FIM de MongoDB (editor-context-v2) | Apache 2.0 | Hugging Face (preview) |
| Qwen2.5-Coder-0.5B (modelo base) | ~494 M | No disponible en la informacion | Generacion de codigo general | Apache 2.0 (segun modelo base) | Hugging Face |
| KapiCoder-Mist-Mongo v3 (`v0.1.0-preview`) | ~494 M | No disponible | Autocompletado FIM de MongoDB con contrato `editor-context-v1` | Apache 2.0 | Hugging Face (etiqueta previa) |

No se dispone de datos comparativos con otros modelos especializados en autocompletado de MongoDB en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental (preview): el autor indica explicitamente que se publica para inspeccion y retroalimentacion, no para uso en produccion.
- Evaluacion interna sobre datos sinteticos, sin conjunto ciego escrito por humanos; todos los resultados estan marcados como no verificados.
- Requiere el prompt `editor-context-v2`; versiones del editor Kapibara Studio sin ese contrato rechazan el paquete y deben usar la etiqueta `v0.1.0-preview`.
- Riesgo de alucinacion de campos: sin cabecera de esquema, solo el 42,1% de los campos citados existen en la coleccion; el autor recomienda validar los nombres de campo antes de ejecutar cualquier sugerencia.
- No es un modelo conversacional ni un agente: no sigue instrucciones generales, no mantiene conversacion, no llama a herramientas y no explica codigo.
- No ejecuta ni valida consultas: solo sugiere texto; la ejecucion y validacion corresponden a la aplicacion anfitriona.
- Idiomas limitados a ingles y portugues segun los metadatos; no se declara soporte de castellano.
- Los pesos publicados corresponden a la primera de dos semillas de entrenamiento; no se documenta el numero de tokens de entrenamiento ni la composicion del dataset.
- Licencia Apache 2.0: permite uso comercial, pero el autor advierte que la version comercial no implica calificacion de hardware ni de calidad.
- El modelo base es Qwen2.5-Coder-0.5B, por lo que hereda las limitaciones de un modelo de 0,5B en tareas generales de codigo fuera del dominio MongoDB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esilva/KapiCoder-Mongo-Nano
- Modelo base Qwen2.5-Coder-0.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
- Etiqueta previa v0.2.0-preview: https://huggingface.co/esilva/KapiCoder-Mist-Mongo/tree/v0.2.0-preview
- Etiqueta previa v0.1.0-preview: https://huggingface.co/esilva/KapiCoder-Mist-Mongo/tree/v0.1.0-preview
- Referencia arXiv declarada en los tags: arxiv:2409.12186 (https://arxiv.org/abs/2409.12186)

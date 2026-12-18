# davolu/modcluster-skill-chat

## Resumen

ModCluster Skill Chat (`davolu/modcluster-skill-chat`) es un modelo conversacional especializado en tool calling, disenado para ejecutarse 100 % en local y en el navegador mediante `onnxruntime-web` con WASM. Lo desarrolla davolu (Noohra Innovate) como componente del producto ModCluster Skill to App, y su funcion es servir de asistente conversacional que adapta su comportamiento al ambito de una "skill" concreta y a las herramientas declaradas en el turno de sistema.

El modelo emplea una arquitectura recurrente RWKV7 (no transformer) exportada a ONNX, con un estado recurrente de solo 2,43 MB que se mantiene constante independientemente de la longitud de la conversacion. El artefacto principal es una cuantizacion Q8 de 170,04 MB con operadores estandar `ai.onnx` (`QUInt8` `MatMulInteger`) y embeddings empaquetados a 4 bits, acompanado de un vocabulario de 65 536 tokens para tokenizacion en navegador.

Su relevancia radica en el nicho: inferencia offline en el cliente con tool calling estructurado (`read_file`, `edit_file`, `create_file`, `run_script` opcional), pensada para moviles y navegadores donde no se puede depender de una API remota. El modelo declina explicitamente peticiones fuera de su especializacion o que requieran acceso a internet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV7 (recurrente, no transformer) exportada a ONNX (opset 17) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (estado recurrente fijo de 2,43 MB, independiente de la longitud) |
| Tipos de cuantizacion | Q8 (170,04 MB) con `QUInt8` `MatMulInteger`; embeddings empaquetados a 4 bits |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_q8.onnx`), tokenizador en `onnx/rwkv_vocab.json` (65 536 tokens) |

## Arquitectura y entrenamiento

El modelo se basa en RWKV7, una arquitectura recurrente que sustituye la atencion cuadratica por una recurrencia con estado fijo. En la practica esto implica que el coste de memoria por conversacion no crece con el numero de turnos: el estado recurrente ocupa 2,43 MB sea cual sea la longitud del historial. La exportacion a ONNX usa exclusivamente operadores estandar `ai.onnx` (opset 17), lo que permite ejecutarlo con `onnxruntime-web` en WASM sin kernels personalizados, aunque el repo incluye `custom_code` en sus tags.

El entrenamiento esta orientado a una tarea muy concreta: seguir un formato de chat con turnos `System:`, `User:`, `Assistant:` y `Tool:` separados por `\n\n`, emitir llamadas a herramientas con la etiqueta `tool_call` en JSON y continuar la conversacion tras recibir el resultado de la herramienta. El diseno del prompt de sistema mantiene constante el esquema de herramientas por skill para que el navegador cachee el estado de sistema y evite re-prefillar el historial en movil. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas en lenguaje natural tras la ejecucion de herramientas.
- Tool calling en formato JSON con la etiqueta `tool_call`, con herramientas genericas `read_file`, `edit_file`, `create_file` y `run_script` opcional cuando la skill incluye scripts auxiliares.
- Tool calling tanto en un solo turno (creacion directa de ficheros, edicion casual sobre ficheros adjuntos) como multi-turno (redactar contenido en chat y despues guardarlo a fichero).
- Adaptacion agnostica a la skill: el modelo toma el nombre, ambito y conjunto de herramientas del turno `System:`.
- Esquema de herramientas estable por skill: el turno de sistema se mantiene constante entre turnos, con o sin fichero adjunto, para aprovechar el cacheo de estado en navegador.
- Delimitacion estricta de ambito: rechaza cortesmente peticiones fuera de la especializacion o que requieran internet, sin invocar herramientas.
- Ejecucion 100 % offline en navegador via `onnxruntime-web` WASM, con un rendimiento declarado de ~25-30 tokens/s en un solo hilo de CPU.

## Casos de uso

- Asistente de edicion de ficheros en el navegador: el usuario adjunta un fichero, pide un cambio y el modelo emite una llamada `edit_file` con instruccion y contenido; al recibir el resultado `Tool:`, confirma en lenguaje natural. Es adecuado porque el formato de tool calling esta integrado en el entrenamiento y no requiere parseo heuristico.
- Creacion de documentos en un solo turno: a partir de una peticion directa, el modelo genera una llamada `create_file` con el contenido completo, evitando ida y vuelta adicional en conexiones lentas.
- Flujos multi-turno de redaccion y guardado: el usuario redacta el contenido en chat durante varios turnos y finalmente pide guardarlo; el modelo mantiene el contexto gracias al estado recurrente fijo de 2,43 MB.
- Automatizacion de skills con scripts auxiliares: cuando la skill incluye scripts, el modelo puede invocar `run_script` para ejecutar logica auxiliar y despues resumir el resultado en lenguaje natural.
- Asistente offline en movil o entornos sin red: al ejecutarse en WASM con ~25-30 tokens/s en un solo hilo de CPU, es viable en dispositivos donde no se puede llamar a una API externa por privacidad, coste o conectividad.
- Guardarrail de ambito en producto: el modelo declina peticiones fuera de la skill o que requieran internet, lo que permite ofrecer un asistente acotado sin necesidad de filtros adicionales en el cliente.
- Cacheo de prefijo en navegador: al mantener constante el turno `System:` por skill, el cliente puede cachear el estado de sistema una vez y evitar re-prefillar el historial en cada turno, reduciendo latencia en movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado por el autor es el throughput de inferencia en navegador: aproximadamente 25-30 tokens por segundo en un solo hilo de CPU con `onnxruntime-web` WASM.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo esta pensado para ejecucion en CPU via WASM; el artefacto Q8 ocupa 170,04 MB en disco y el estado recurrente 2,43 MB en memoria.
- GPU recomendadas: no aplica para el caso de uso principal (navegador/WASM en CPU). No se han publicado requisitos para ejecucion en GPU.
- Cabe en GPU consumer: no disponible como dato publicado; por tamano del artefacto (170,04 MB) es compatible con cualquier GPU consumer si se ejecuta con un runtime ONNX con soporte CUDA o DirectML, aunque no es el escenario declarado por el autor.
- Opciones de despliegue: `onnxruntime-web` (WASM) en navegador, que es el runtime objetivo; el artefacto ONNX estandar (opset 17, operadores `ai.onnx`) es compatible con otros runtimes ONNX, aunque no se documentan en la model card.
- Latencia y throughput: ~25-30 tokens/s en un solo hilo de CPU en navegador, segun el autor. No se proporcionan datos de latencia por token ni de tiempo hasta el primer token.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas (parametros totales, contexto) que permitan una comparativa cuantitativa fiable con alternativas. La comparativa se limita a caracteristicas estructurales.

| Modelo | Arquitectura | Contexto | Ejecucion en navegador | Tool calling nativo | Licencia |
|---|---|---|---|---|---|
| davolu/modcluster-skill-chat | RWKV7 (recurrente, ONNX) | no disponible (estado fijo 2,43 MB) | Si, via `onnxruntime-web` WASM | Si, formato `tool_call` JSON | Apache-2.0 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos comparables de la misma categoria (asistentes offline en navegador con tool calling y arquitectura recurrente) con datos verificables.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se declara soporte multilingue.
- Modelo altamente especializado: su comportamiento esta acotado a tareas dentro de la skill definida en el turno `System:` y a las herramientas declaradas; fuera de ese ambito declina responder.
- No tiene acceso a internet por diseno; cualquier peticion que requiera datos en vivo se rechaza.
- El formato de chat y tool calling es rigido (turnos separados por `\n\n`, etiqueta `tool_call` con JSON); desviaciones del formato pueden degradar la calidad de las llamadas.
- No se han publicado datos de parametros totales, longitud de contexto efectiva, dataset de entrenamiento ni evaluaciones de calidad, por lo que el riesgo de alucinacion en tareas fuera de la especializacion no esta cuantificado.
- El rendimiento declarado (~25-30 tokens/s en un hilo de CPU) depende del dispositivo y del navegador; no se documentan variaciones por plataforma.
- El repo incluye `custom_code` en sus tags, lo que puede implicar logica adicional no cubierta por los operadores estandar de ONNX en algun artefacto.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los terminos del producto ModCluster y de Noohra Innovate si se integra en su ecosistema.
- El modelo tiene 0 descargas y 1 like en Hugging Face en el momento de la consulta; no hay evidencia publica de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-skill-chat
- Sitio del producto: https://modcluster.com
- Artefacto ONNX: `onnx/model_q8.onnx` (dentro del repo de Hugging Face)
- Vocabulario: `onnx/rwkv_vocab.json` (dentro del repo de Hugging Face)
- Configuracion: `config.json` (dentro del repo de Hugging Face)

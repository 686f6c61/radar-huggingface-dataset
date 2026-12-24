# hongcoding/perch-ultrafast

## Resumen

`perch-ultrafast` no es un modelo de lenguaje, sino un framework de inferencia en Rust de unas 600 lineas que implementa una estrategia de streaming hibrido para reducir la latencia percibida del primer token. El repositorio de Hugging Face, mantenido por el usuario hongcoding, esta etiquetado como `framework` e `inference`, sin pesos de modelo ni pipeline asociado; su proposito es orquestar dos flujos en paralelo: un modelo pequeno local que emite un borrador inmediato y un modelo grande en la nube que toma el relevo en cuanto llega su primer token.

El componente se extrae de la aplicacion de escritorio Perch (un espacio de trabajo de IA para macOS, con soporte local-first), de la que se eliminan las dependencias de Tauri, base de datos y interfaz. El framework expone un trait `Provider` que abstrae cualquier backend compatible con streaming (Ollama, APIs compatibles con OpenAI o servicios de inferencia propios), de modo que el mux de flujos hibridos y las reglas de aceleracion se integran con unas pocas lineas de codigo.

Su relevancia actual radica en que aborda un cuello de botella comun en aplicaciones conversacionales: la espera del primer token en modelos remotos. Segun las mediciones incluidas en la model card, el esquema reduce el tiempo hasta el primer caracter a 82 ms frente a unos 900 ms de una llamada puramente remota, manteniendo la calidad final del modelo grande. El repositorio ocupa 0,0 GB y esta publicado bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Framework de orquestacion de streaming en Rust (no es un modelo de lenguaje); mux de doble flujo local/nube sobre `tokio` |
| Parametros totales | No aplica (no es un modelo de pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del proveedor que se conecte) |
| Tipos de cuantizacion | No disponible (gestionada por cada proveedor subyacente) |
| Idiomas soportados | Chino (zh) e ingles (en), segun los metadatos del repositorio |
| Licencia | MIT |
| Formato de pesos | No aplica; el artefacto distribuible es codigo fuente Rust (`Cargo.toml`) |

Datos adicionales del repositorio: ID `hongcoding/perch-ultrafast`, 0 descargas y 0 likes en el momento de la consulta, tamano del repositorio 0,0 GB, creado el 5 de noviembre de 2026 y actualizado el 21 de diciembre de 2026. Etiquetas: `rust`, `llm`, `streaming`, `latency`, `inference`, `tokio`, `framework`.

## Arquitectura y entrenamiento

El proyecto se organiza en cuatro modulos: `types.rs` (trait `Provider`, `StreamChunk`, `ChatRequest`), `hybrid.rs` (el mux de flujos hibridos con degradacion bidireccional), `ultrafast.rs` (reglas de aceleracion) y `pool.rs` (singleton de pool de conexiones). El trait `Provider` define un unico metodo asincrono `chat_stream` que devuelve un `BoxFuture<Result<ProviderStream, String>>` y acepta un `CancellationToken`; cualquier backend puede adaptarse implementando ese trait y unos pocos cientos de lineas de codigo de integracion para Ollama, APIs compatibles con OpenAI o servicios propios.

El mecanismo central es un mux que lanza simultaneamente la peticion al proveedor local y al remoto. El flujo local emite deltas que se muestran al usuario de inmediato; cuando el flujo remoto entrega su primer token, se emite un evento `StreamChunk::Replaced` que sustituye el borrador por el contenido final. La demora del flujo local se controla con un timeout de 50 ms en arranque en frio, tras el cual se descarta silenciosamente y se continua solo con el flujo remoto. Si el flujo remoto falla en el arranque, el borrador local se conserva hasta completarse; si falla a mitad, el borrador se cierra como respuesta valida. La cancelacion del usuario cancela ambos flujos.

No hay datos de entrenamiento ni proceso de ajuste: el proyecto no entrena modelos. Las reglas de aceleracion denominadas "ultrafast" consisten en forzar que la peticion de la ronda rapida se envie con el razonamiento desactivado, reutilizar un `reqwest::Client` singleton con compresion gzip/brotli, aplicar un limite superior de `max_tokens` (por defecto 2048) cuando el usuario no los especifica, y un bloqueo de modelo que impide que el modo de aceleracion cambie el modelo elegido por el usuario. Estas reglas se aplican solo a la peticion en curso, no persisten en configuracion.

## Capacidades

- Orquestacion de doble flujo de streaming con reemplazo transparente de la salida local por la remota.
- Interfaz generica `Provider` para integrar cualquier backend con streaming compatible (Ollama, APIs tipo OpenAI, inferencia propia).
- Degradacion controlada en cinco escenarios: arranque en frio local, indisponibilidad local, fallo al abrir flujo remoto, fallo intermedio remoto y cancelacion por parte del usuario.
- Reglas de aceleracion aplicadas en el envio: desactivacion del modo de razonamiento en la ronda rapida, pool de conexiones con compresion y presupuesto de tokens.
- Bloqueo de modelo que impide que el modo acelerado sustituya el modelo seleccionado.
- Cancelacion cooperativa mediante `CancellationToken` para ambos flujos.
- Pruebas automatizadas: cinco pruebas unitarias mas una prueba de documentacion (`cargo test`).
- Ejemplo ejecutable con medicion real de marcas temporales (`cargo run --example hybrid_demo`).

## Casos de uso

- Interfaces de chat conversacional: el framework envia la consulta a un modelo local pequeno ya calentado y simultaneamente al modelo remoto; el usuario ve texto en torno a 80 ms y recibe la respuesta final del modelo grande en algo menos de un segundo, sin modificar la calidad del resultado.
- Asistentes integrados en aplicaciones de escritorio: el codigo es una extraccion de Perch, de modo que encaja en clientes con backend Tauri o similar que necesiten mostrar primero un borrador local y luego la respuesta definitiva del servicio remoto.
- Agentes interactivos con varios pasos: la cancelacion cooperativa permite abortar la generacion en ambos flujos cuando el usuario o el planificador decide detener la ejecucion, evitando costes y esperas innecesarias.
- Sistemas con conectividad intermitente: si el proveedor remoto no responde o falla a mitad de la generacion, la respuesta local se completa en lugar de devolver un error al usuario.
- Reduccion de costes de inferencia en entornos de alta concurrencia: la ronda local es barata y la ronda remota solo se lanza cuando hay presupuesto de calidad, con el limite de `max_tokens` actuando como salvaguarda frente a respuestas excesivamente largas.
- Integracion en servicios compatibles con OpenAI: basta con implementar el trait `Provider` sobre un cliente HTTP existente para obtener el esquema de doble flujo sin reescribir la capa de transporte.
- Monitorizacion de experiencia de usuario en producto: el ejemplo `hybrid_demo` registra marcas de tiempo de inicio, primer token, relevo y finalizacion, lo que facilita comparar el comportamiento hibrido con una linea base puramente remota.

## Benchmarks y rendimiento

La model card incluye mediciones ejecutadas con `cargo run --example hybrid_demo` en un entorno local no especificado:

| Metrica del ejemplo | Valor |
|---|---|
| Inicio | 0 ms |
| Primer token del borrador local | 82 ms |
| Relevo al flujo remoto (primer token remoto) | 902 ms |
| Fin de la generacion | 1130 ms |
| Latencia de primer token, solo nube | 900 ms |
| Ventaja del modo hibrido en primer token | aproximadamente 11x |

Tabla comparativa publicada en la model card:

| Escenario | Latencia de primer token | Percepcion del usuario |
|---|---|---|
| Solo nube | 0,88 a 1,39 s | Espera sin retroalimentacion |
| Solo local | 0,04 a 0,18 s | Rapido pero con calidad limitada |
| Framework hibrido | Menos de 0,2 s de primer token y calidad remota | Texto inmediato con mejora posterior |

No se han publicado resultados de benchmarks de calidad de respuesta (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el proyecto no incluye un modelo propio.

## Requisitos de hardware

- VRAM para inferencia: no aplica de forma directa; depende del modelo local que se conecte como proveedor rapido y del servicio remoto. El framework en si no carga pesos.
- GPU recomendadas: no disponibles; el componente es CPU y red. El modelo local puede ejecutarse en GPU de consumo o en CPU mediante Ollama u otro runtime.
- Dispositivos de consumo: el framework funciona en cualquier maquina capaz de ejecutar el modelo local elegido; el ejemplo de la model card se ejecuta en un entorno de escritorio.
- Opciones de despliegue: integracion como libreria Rust en el propio proyecto (`cargo`), con adaptadores para Ollama, APIs compatibles con OpenAI y servicios de inferencia propios. Combinable con vLLM o TGI en el lado remoto mediante el mismo trait.
- Latencia observada: 82 ms hasta el primer token del borrador local, 902 ms hasta el relevo remoto y 1130 ms hasta completar la respuesta en el ejemplo suministrado. No se publican datos de throughput.
- Timeout de arranque en frio local: 50 ms, tras el cual se pasa a modo solo remoto.

## Comparativa con modelos similares

El proyecto no es un modelo de lenguaje, por lo que la comparativa se plantea frente a enfoques equivalentes de orquestacion de latencia:

| Aspecto | perch-ultrafast | Streaming puro contra API remota | Proxy generico de LLM (por ejemplo, LiteLLM) |
|---|---|---|---|
| Funcion principal | Doble flujo local/nube con relevo | Un unico flujo remoto | Enrutado y gestion de credenciales |
| Primer token | 82 ms segun la model card | 0,88 a 1,39 s | Depende del proveedor |
| Relevo de borrador a respuesta final | Si, mediante `StreamChunk::Replaced` | No | No |
| Cancelacion conjunta de flujos | Si | No aplica | Parcial |
| Licencia | MIT | Variable segun el proveedor | MIT o similar |
| Lenguaje | Rust | Depende del cliente | Python, con SDKs en otros lenguajes |

Otras alternativas como los aceleradores de decodificacion especulativa (por ejemplo, tecnicas integradas en vLLM o en llama.cpp) operan sobre un mismo modelo y un mismo entorno, mientras que `perch-ultrafast` combina dos modelos distintos y dos ubicaciones de despliegue. No se dispone de comparativas publicadas del proyecto frente a esas tecnica en condiciones controladas.

## Limitaciones y advertencias

- Alcance funcional: no es un modelo, no genera respuestas por si mismo y no aporta datos de calidad; el resultado depende enteramente de los modelos local y remoto que se conecten.
- Documentacion y soporte: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, practicamente sin validacion externa. Las cifras de latencia proceden de un ejemplo autoinformado y no de un benchmark reproducible con especificacion de hardware.
- Idiomas: los metadatos declaran chino e ingles; no se especifica soporte de otros idiomas, ni para el framework ni para los proveedores que se integren.
- Calidad durante el relevo: la sustitucion de la salida local por la remota hace que el usuario vea texto que luego desaparece; en flujos donde el primer texto se procesa o almacena aguas abajo, esto puede generar inconsistencias si no se gestiona el evento `Replaced`.
- Dependencia del modelo local: si el modelo local no esta calentado o tarda mas de 50 ms en arrancar, el modo rapido se descarta y la latencia vuelve a la del proveedor remoto.
- Efectos derivados de las reglas de aceleracion: desactivar el razonamiento en la ronda rapida implica que el borrador puede contener errores que el flujo remoto corrige; el limite de `max_tokens` por defecto de 2048 se aplica solo cuando el usuario no lo define.
- Licencia MIT: permite uso comercial sin restricciones relevantes, con la obligacion de incluir el aviso de copyright. No se indican restricciones especificas para los modelos conectados; estas dependen de sus propias licencias.
- Plataforma: existe una adaptacion en curso para Windows cuyo estado no se documenta; el origen del proyecto es una aplicacion macOS.
- Uso en produccion: no se aportan datos de throughput concurrente, consumo de memoria ni comportamiento bajo carga, por lo que se recomienda una prueba propia antes de desplegar en un servicio publico.

## Enlaces

- Repositorio principal: https://huggingface.co/hongcoding/perch-ultrafast
- Aplicacion Perch (conjunto de datos del proyecto): https://huggingface.co/datasets/hongcoding/perch
- Coleccion de proyectos Perch: https://huggingface.co/collections/hongcoding/perch-ai-workbench-and-ultrafast-framework

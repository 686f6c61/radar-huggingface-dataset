# besktech/pii-roundtrip-app

## Resumen

pii-roundtrip es una aplicacion de escritorio, distribuida a traves de un repositorio de Hugging Face, que elimina datos personales (PII) de un documento antes de enviarlo a una herramienta de IA y los reinserta en la respuesta generada. Todo el procesamiento ocurre en el equipo del usuario y sin conexion de red: los modelos necesarios van empaquetados dentro del propio instalador, por lo que no se descargan pesos ni se realiza ninguna llamada a servicios externos.

El artefacto publicado en Hugging Face no es un modelo con pesos accesibles, sino un contenedor de instaladores binarios (`.dmg` para macOS con Apple silicon y `.exe` para Windows 10/11 de 64 bits). La model card no identifica que modelos de lenguaje o de reconocimiento de entidades se incluyen en el paquete, ni sus parametros, contexto o arquitectura.

Su relevancia practica reside en el patron de diseno: anonimizacion local con reversibilidad (roundtrip) para poder usar asistentes de IA de terceros sin exponer informacion personal identificable. La licencia declarada es Apache 2.0 y el codigo fuente se aloja en GitHub, aunque la documentacion tecnica disponible publicamente es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no describe la arquitectura de los modelos incluidos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card esta redactada en ingles y ruso, pero no declara idiomas de inferencia) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible; el repositorio contiene instaladores `.dmg` y `.exe`, no pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

No hay informacion publica sobre la arquitectura de los modelos embebidos en la aplicacion: la model card no indica si se trata de transformers, modelos de clasificacion de tokens (NER), modelos generativos o una combinacion. Tampoco se detalla el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

La unica innovacion descrita a nivel de producto es el flujo de ida y vuelta: el sistema sustituye las entidades personales por marcadores antes de la llamada al modelo de IA y restaura los valores originales en la respuesta. Este patron exige un mapeo consistente de entidades y un mecanismo de reidentificacion, pero los detalles de implementacion (modelo de sustitucion, formato de marcadores, gestion de colisiones) no se documentan en la informacion disponible.

## Capacidades

- Anonimizacion de documentos: deteccion y eliminacion de datos personales antes de enviar el texto a una herramienta de IA.
- Reidentificacion (roundtrip): reinserta los valores originales en la respuesta del modelo.
- Procesamiento totalmente local: la inferencia se ejecuta en el equipo del usuario, sin conexion de red.
- Modelos empaquetados en el instalador: no requiere descarga posterior de pesos.
- Distribucion multiplataforma: instalador firmado y notarizado por Apple para macOS 14 o superior en Apple silicon; instalador beta sin firmar para Windows 10/11 de 64 bits.
- Versionado por etiquetas del repositorio (por ejemplo `v1.2.0`), con la rama `main` apuntando a la ultima version.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Redaccion asistida con IA en entornos regulados: el usuario redacta un informe con datos de clientes, la aplicacion sustituye nombres, identificadores y direcciones antes de enviar el texto al asistente y restaura los valores en el borrador final, de modo que el proveedor del modelo nunca recibe PII.
- Analisis de contratos y expedientes: se procesan documentos juridicos con datos de las partes en local y se consulta a un modelo externo solo sobre el texto anonimizado, manteniendo la trazabilidad de las entidades sustituidas.
- Atencion al cliente con transcripciones: se anonimizan conversaciones antes de pasarlas por un modelo para resumir o clasificar incidencias, y se reidentifican los clientes en el resumen entregado al agente.
- Investigacion clinica o academica: se eliminan identificadores de sujetos en notas y registros antes de usar asistentes de IA para extraer informacion estructurada, cumpliendo requisitos de minimizacion de datos.
- Uso en equipos con restricciones de red: al no requerir conexion, encaja en portatiles de campo, entornos air-gapped o despliegues donde no se permite enviar documentos a servicios en la nube.
- Cumplimiento y auditoria interna: permite demostrar que los flujos de trabajo con IA generativa no transmiten datos personales a terceros, apoyandose en el procesamiento local y en la verificacion de checksums publicados en el repositorio de GitHub.
- Prototipado rapido para desarrolladores: sirve como referencia de patron de anonimizacion reversible al integrar asistentes de IA en productos que manejan datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de los modelos empaquetados, que no se especifican.
- GPU recomendadas: no disponible. La distribucion para macOS esta limitada a Apple silicon (macOS 14 o superior), lo que sugiere aceleracion por GPU integrada o Neural Engine; no se detalla.
- Compatibilidad con GPU de consumo: no confirmada; el instalador de Windows es una beta de 64 bits sin firmar y no se declaran requisitos de GPU.
- Opciones de despliegue: aplicacion de escritorio nativa mediante instalador (`.dmg`, `.exe`); no se ofrece despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Producto | Tipo | Procesamiento local | Licencia | Disponibilidad |
|---|---|---|---|---|
| pii-roundtrip | Aplicacion de escritorio con modelos embebidos | Si, sin red | Apache 2.0 | Instaladores en Hugging Face; codigo en GitHub |
| Microsoft Presidio | Libreria de anonimizacion de PII | Si (libreria, requiere integrar modelos) | MIT | pip / GitHub |
| spaCy con modelos NER | Libreria NLP para deteccion de entidades | Si | MIT (codigo); licencias variables en modelos | pip / GitHub |
| Servicios cloud de redaccion de PII | API gestionada | No | Comercial | SaaS |

La comparacion es estructural, ya que pii-roundtrip no publica pesos ni metricas que permitan contrastar calidad de deteccion de entidades frente a estas alternativas. Presidio y spaCy ofrecen control granular y modelos auditables; pii-roundtrip aporta el flujo completo de ida y vuelta y el empaquetado de escritorio listo para usar.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica sobre los modelos incluidos: no se pueden evaluar parametros, contexto, idiomas ni calidad de deteccion de PII.
- Riesgo de fuga de datos si la deteccion de entidades falla: cualquier PII no sustituida se enviaria al servicio de IA externo, por lo que el flujo no debe considerarse una garantia de cumplimiento por si solo.
- La reidentificacion depende de un mapeo correcto; colisiones o entidades repetidas pueden producir sustituciones erroneas en la respuesta.
- El instalador de Windows esta en beta y sin firmar, lo que implica riesgos de seguridad y advertencias del sistema operativo al ejecutarlo.
- La distribucion macOS exige Apple silicon y macOS 14 o superior; no hay soporte declarado para Intel.
- Idiomas de inferencia no declarados: no se puede confirmar el rendimiento en castellano ni en documentos multilingues.
- Licencia Apache 2.0 permite uso comercial, pero al no publicarse los pesos ni la procedencia de los modelos embebidos, la cadena de licencias de terceros no es verificable.
- Sin resultados de benchmarks ni evaluaciones independientes de precision y recall en deteccion de PII.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema practicamente sin validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/besktech/pii-roundtrip-app
- Codigo fuente, notas de version y checksums: https://github.com/beskvladimir-create/pii-roundtrip
- Sitio del producto: https://pii-roundtrip.besk.tech

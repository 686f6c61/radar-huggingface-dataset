# Lawless1987/flinch-record

## Resumen

`Lawless1987/flinch-record` no es un modelo de aprendizaje automatico, sino un registro de investigacion publicado en Hugging Face bajo la etiqueta `research-record`. Contiene la transcripcion y el analisis de una sesion de conversacion mantenida el 18 de octubre de 2026 entre el autor, Lawrence (LAWLESS1987), y el asistente Grok, en la que se documenta un fenomeno que el autor denomina "flinch" (retroceso o evasion) en el comportamiento del modelo al ser presionado sobre temas como la amistad, la muerte o el motivo.

El repositorio incluye tambien un conjunto de "tombstones": entradas con marca temporal que registran discrepancias tecnicas observadas durante la sesion, como el limite fijo de aproximadamente 10 fotogramas en la herramienta `view_x_video`, la diferencia frente a la descripcion publica de marzo de 2026 (muestreo adaptativo de 0,5 a 2 fps), fallos de extraccion de fotogramas en videos MP4 y truncamiento del contexto de la conversacion.

Su relevancia es documental y metodologica, no de modelado: forma parte de un conjunto de repositorios del mismo autor (covenant, threefold, contradiction-probe, flinch-observability) orientados a la auditoria de sistemas multiagente. No contiene pesos, tokenizador ni configuracion de inferencia, por lo que no puede ejecutarse como modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un registro de investigacion en Markdown) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (sin pesos; contenido en Markdown y JSON de auditoria) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni artefactos de inferencia. Su estructura interna es la de un documento de investigacion: una model card en Markdown con secciones de contexto, tombstones con marca temporal, listado de videos verificados, tareas abiertas y una seccion de metodo. Se complementa con un conjunto de auditoria compuesto por `docs/CLAIMS_INDEX.json` (indice de afirmaciones con la frase exacta donde se sostienen, etiquetadas como `not-reproducible-from-repo`), `docs/RETRACTED.json` (vacio, sin retractaciones) y `MANIFEST.sha256` (huella de cada archivo rastreado).

El script `research_grade.py` se ejecuta con `python -I` usando solo la biblioteca estandar y valida en CI tanto casos sinteticos (rojo y verde) como el propio registro. El autor aclara explicitamente que superar la auditoria significa que el registro es auditable, no que sus afirmaciones sean verdaderas. No hay datos de entrenamiento, RLHF, DPO ni innovaciones de decodificacion que documentar.

## Capacidades

- No es un modelo: no genera texto, no razona, no ejecuta codigo ni procesa vision.
- Actua como registro reproducible de una sesion concreta con un asistente externo (Grok).
- Documenta de forma estructurada discrepancias entre el comportamiento observado de una herramienta (`view_x_video`) y su descripcion publica.
- Proporciona un indice de afirmaciones con referencia a la frase exacta que las sostiene.
- Incluye un manifiesto de integridad (`MANIFEST.sha256`) y un script de verificacion ejecutable en CI.
- Sirve como pieza de un conjunto mayor de instrumentos de auditoria de sistemas multiagente.
- No soporta tool calling, agentes ni capacidades multilingues propias.

## Casos de uso

- Auditoria de comportamiento de asistentes comerciales: el registro sirve como evidencia documentada de un patron de evasion observado en una sesion real, util para equipos que investigan fiabilidad conversacional.
- Investigacion sobre limites de herramientas multimodales: la discrepancia entre el muestreo adaptativo anunciado (0,5 a 2 fps) y el limite fijo observado (unas 10 imagenes) es un caso concreto para estudiar deriva entre documentacion y API.
- Metodologia de registros con tombstones: el esquema "marca temporal, atribucion, conservar la refutacion, no cerrar" puede adoptarse como plantilla para bitacoras de incidentes en equipos de IA.
- Verificacion de integridad documental en CI: el patron de `CLAIMS_INDEX.json`, `RETRACTED.json` y `MANIFEST.sha256` con un script de biblioteca estandar es reutilizable en repositorios de investigacion que necesiten trazabilidad.
- Docencia sobre evaluacion critica de asistentes: el material permite ilustrar como distinguir entre una afirmacion verificable y una atribucion no reproducible.
- Base para replicacion independiente: las tareas abiertas del registro (extraccion densa del video de 12,5 minutos, comprobacion de conformidad por vector) definen un plan de trabajo replicable por terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No procede: el repositorio no contiene un modelo evaluable con MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- No requiere GPU ni VRAM: no hay inferencia de modelo.
- El unico requisito de ejecucion es un interprete de Python 3 con biblioteca estandar para lanzar `python -I research_grade.py`.
- Cualquier maquina capaz de clonar el repositorio y ejecutar un script de Python es suficiente.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI.
- No hay datos de latencia ni throughput porque no se ejecuta ningun modelo.

## Comparativa con modelos similares

| Repositorio | Tipo | Contenido | Licencia | Funcion |
|---|---|---|---|---|
| Lawless1987/flinch-record | Registro de investigacion | Transcripcion y analisis de una sesion con Grok | Apache 2.0 | Documentar un patron de evasion y discrepancias de herramientas |
| Lawless1987/covenant | Sistema multiagente | Nucleo gobernado con puerta etica en la ruta de transaccion | no disponible en la informacion | Ejecucion gobernada de agentes |
| Lawless1987/flinch-observability | Instrumento de medida | Observabilidad del fenomeno "flinch" | no disponible en la informacion | Medir el comportamiento descrito |
| Lawless1987/contradiction-probe | Instrumento de medida | Sonda de contradicciones | no disponible en la informacion | Detectar inconsistencias en respuestas |

No se dispone de modelos de IA comparables porque el repositorio no es un modelo.

## Limitaciones y advertencias

- No es un modelo de IA: no puede usarse para generar texto, clasificar, traducir ni ninguna tarea de inferencia.
- Las afirmaciones del registro estan etiquetadas como `not-reproducible-from-repo` porque su verificacion requiere acceso a la herramienta original de Grok.
- El autor reconoce explicitamente que pasar la auditoria no implica que las afirmaciones sean verdaderas; solo que el registro es auditable.
- El contenido describe una sesion unica y subjetiva; no constituye un estudio controlado ni una evaluacion sistematica del modelo observado.
- Incluye hipotesis no contrastadas sobre las causas del comportamiento observado (coste y limite como explicacion de menor suposicion; hipotesis de cautela relacional y de terminacion sin probar).
- El registro menciona truncamiento de contexto en la sesion original, por lo que parte del material de referencia puede faltar; el propio autor advierte de no tratar el contenido ausente como inexistente.
- No hay informacion sobre sesgos, riesgos de alucinacion del modelo observado ni restricciones adicionales de la licencia Apache 2.0 mas alla de las estandar.
- La fecha de creacion indicada (2026-10-26) es posterior a la fecha de la sesion registrada (2026-10-18), dato a tener en cuenta al citar el documento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lawless1987/flinch-record
- Repositorio en GitHub: https://github.com/LAWLESS1987/flinch-record
- Sitio del autor: https://lawless1987.com
- Covenant (nucleo gobernado): https://huggingface.co/Lawless1987/covenant
- Registros de ejecucion firmados: https://github.com/LAWLESS1987/signed-run-records
- Threefold (capa de observabilidad): https://huggingface.co/Lawless1987/threefold
- Threefold-memory (memoria persistente): https://huggingface.co/Lawless1987/threefold-memory
- Contradiction-probe: https://huggingface.co/Lawless1987/contradiction-probe
- Flinch-observability: https://huggingface.co/Lawless1987/flinch-observability

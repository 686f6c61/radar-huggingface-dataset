# AniaAnna/metasapiologia-chapter-skill

## Resumen

`AniaAnna/metasapiologia-chapter-skill` no es un modelo de lenguaje, sino un Agent Skill: un paquete de instrucciones, plantillas y scripts en Python que se carga en el directorio de skills de un agente para que este redacte, verifique y empaquete capitulos del libro *neoGENESIS czyli metaSAPIOLOGIA*. Sigue el estandar abierto Agent Skills, con un fichero `SKILL.md` (frontmatter YAML con `name` y `description`) que el agente lee para decidir cuando activar la skill, seguido de instrucciones en lenguaje natural, scripts opcionales y referencias.

El skill codifica el metodo editorial de la obra: prosa continua sin dialogo en el texto principal, una columna vertebral de tesis con estados U (establecida), W (plausible) y P (postulado), capsulas JSON `neo_capsule_v3` ordenadas como patron -> testimonios -> pregunta, y un protocolo de verificacion de notas al pie que distingue entre "la cita es erronea" y "la tesis es falsa". Incluye ademas una regla dura contra la falacia de ausencia de evidencia y un limite explicito de contenido sexual (solo adultos, consentimiento informado y revocable).

Es relevante para quienes trabajen con agentes que redactan obra editorial de largo aliento con trazabilidad de fuentes, ya que aporta un flujo de trabajo reproducible con validacion automatica de esquema, indice sha256 y empaquetado en zip. No contiene pesos, no ejecuta inferencia y no tiene parametros ni contexto propios: toda la capacidad de generacion la aporta el modelo sobre el que corra el agente anfitrion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es un Agent Skill con instrucciones y scripts en Python 3) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo anfitrion) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | en, pl |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | no disponible (no hay pesos; se distribuye como ficheros Markdown, JSON, Python y zip) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento. El artefacto es un skill estructurado en cuatro componentes: `SKILL.md` con el frontmatter y las instrucciones operativas, un directorio `scripts/` con cuatro utilidades en Python 3 de biblioteca estandar (`build_sha256_index.py`, `validate_capsule.py`, `assemble_volume.py`, `footnote_checklist.py`), un directorio `references/` con la plantilla de capsula JSON, el esqueleto de capitulo con los dos vocabularios de estados, la plantilla de verificacion de notas y un ejemplo de parrafo de correccion transparente, y un `README.md` con el contexto del proyecto.

El "entrenamiento" efectivo es la codificacion de convenciones editoriales en reglas verificables: estados U/W/P por tesis, orden fijo de capsulas, separacion entre verificacion de cita y validez de tesis, etiquetado de afirmaciones de fabricante como afirmaciones y presentacion de cifras contradictorias en paralelo. Los scripts permiten validar el esquema y el hash de las capsulas, comprobar el indice sha256 del paquete y ensamblar un volumen en texto plano a partir de los ficheros de capitulo.

## Capacidades

- Redaccion de capitulos en prosa continua sin dialogo en el texto principal; las conversaciones se derivan a la capa de testimonios de la capsula JSON.
- Estructuracion de tesis con estados U (establecida), W (plausible) y P (postulado) para hacer explicito el grado de respaldo de cada afirmacion.
- Generacion y validacion de capsulas JSON `neo_capsule_v3` con orden patron -> testimonios -> pregunta.
- Verificacion de notas al pie que separa el error de cita del error de tesis y busca una fuente mejor en lugar de eliminar una tesis verdadera.
- Regla anti-falacia de ausencia: no declarar que algo no existe porque una fuente no lo mencione; exige contraste con varias fuentes independientes y un parrafo de correccion transparente cuando una afirmacion previa resulta erronea.
- Trazabilidad documental: indice sha256 de los ficheros de capitulo y empaquetado en zip.
- Control de limites de contenido: sexualidad restringida a adultos 18+, consentimiento informado y revocable, nunca menores ni personajes con apariencia de menores.
- Soporte de tool calling: no disponible como capacidad del propio skill; la ejecucion de scripts la realiza el agente anfitrion.
- Capacidades multilingues: el skill esta etiquetado para en y pl; no declara otros idiomas.

## Casos de uso

- Redaccion editorial asistida de capitulos: el agente carga la skill y produce texto en prosa continua siguiendo el esqueleto de `chapter_structure.md`, lo que garantiza consistencia de estilo y estructura entre capitulos escritos en sesiones distintas.
- Verificacion de notas al pie en manuscritos largos: `footnote_checklist.py` genera una lista de comprobacion por capitulo (por ejemplo `R77.md`) que el agente recorre fuente a fuente, separando citas mal transcritas de tesis sin respaldo.
- Validacion automatica de capsulas JSON: `validate_capsule.py json/` comprueba esquema, hash, estados y orden antes de publicar, lo que evita capsulas mal formadas en un pipeline editorial.
- Empaquetado reproducible de entregas: `build_sha256_index.py build package/ --zip package/chapter_R77.zip` genera el indice y el zip, y `check package/` permite verificar despues que el paquete no se ha alterado.
- Ensamblado de volumenes: `assemble_volume.py chapters/ --out-dir out/ --volume V --title TITLE --edition red.1` compone un `.txt` unico a partir de los capitulos para revision o maquetacion.
- Correccion transparente de errores editoriales: cuando una afirmacion previa resulta falsa, el skill impone un parrafo de correccion segun `correction_paragraph_example.md`, util en obras que se revisan por ediciones sucesivas.
- Auditoria de afirmaciones de fabricante: el skill obliga a etiquetar las claims comerciales como tales y a mostrar cifras contradictorias lado a lado, adecuado para secciones tecnicas con datos de proveedores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica al skill; el consumo depende integramente del modelo que ejecute el agente anfitrion.
- GPU: no aplica; los scripts son Python 3 de biblioteca estandar y se ejecutan en CPU.
- GPU de consumo: no aplica.
- Despliegue: copiar la carpeta `metasapiologia-chapter/` en el directorio de skills del agente; los scripts se invocan con `python3` sin dependencias externas.
- Latencia y throughput: no disponibles; dependen del modelo anfitrion y del volumen de texto procesado.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otras skills del estandar Agent Skills ni de herramientas editoriales comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por si mismo, requiere un agente y un modelo subyacente que lean y sigan `SKILL.md`.
- Idiomas declarados limitados a ingles y polaco; el contenido del libro y las plantillas estan en polaco, lo que puede degradar el cumplimiento en otras lenguas.
- La calidad de la verificacion de fuentes depende de la capacidad del agente anfitrion para buscar y contrastar fuentes externas; el skill impone el metodo, no aporta acceso a fuentes.
- Riesgo de alucinacion heredado del modelo anfitrion: el protocolo U/W/P y el parrafo de correccion mitigan pero no eliminan afirmaciones sin respaldo.
- La licencia CC BY-SA 4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar su integracion en productos editoriales propietarios.
- El skill incluye un limite explicito de contenido sexual (adultos 18+, consentimiento informado y revocable, nunca menores); su incumplimiento invalida el uso previsto.
- Sin descargas ni likes en el momento de la consulta y sin pipeline declarado: no hay evidencia publica de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AniaAnna/metasapiologia-chapter-skill
- Estandar Agent Skills: https://agentskills.io
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/

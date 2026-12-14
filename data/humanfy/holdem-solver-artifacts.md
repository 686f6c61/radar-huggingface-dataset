# humanfy/Holdem-Solver-Artifacts

## Resumen

Holdem-Solver-Artifacts no es un modelo de lenguaje, sino un repositorio de artefactos de gran tamano asociado al proyecto `humanfy/Holdem_Solver`, un solver de Texas Hold'em basado en game theory y CFR (counterfactual regret minimization). El repositorio almacena snapshots de recuperacion direccionables por contenido y releases aceptados de gran tamano, mientras que el codigo fuente, los tests y la documentacion operativa permanecen en GitHub como fuente autoritativa.

El contenido actual bajo `training-handoffs/holdem-v1` corresponde a un estado de recuperacion capturado de una ejecucion del solver que no se completo. El autor indica explicitamente que no es una reclamacion de que todos los trabajos de continuacion hayan convergido ni una release GTO completa. El snapshot estable de recuperacion registra 43 trabajos completados, 1 en ejecucion y 28 pendientes.

El repositorio ocupa 52,3 GB y contiene objetos comprimidos inmutables compartidos entre snapshots, manifiestos vinculados a un commit exacto del solver, inventarios de entorno y verificadores con hash. Es relevante para quienes investigan en teoria de juegos aplicada al poker y necesitan reanudar o auditar ejecuciones largas de CFR, pero no debe confundirse con un modelo generativo ni con una estrategia lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de artefactos de un solver de poker basado en CFR; no es un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | objetos comprimidos inmutables con manifiestos JSON y checkpoints verificados por SHA-256 de LFS; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no contiene una arquitectura de red neuronal. Su estructura organiza artefactos de un solver de Texas Hold'em que emplea CFR y tecnicas de teoria de juegos. La jerarquia incluye `manifests/` con indices a nivel de repositorio (`latest.json`, `final.json`, recibos por limite de trabajo y recibos de apagado), `training-handoffs/holdem-v1/` con objetos compartidos inmutables y snapshots con metadatos de restauracion, `releases/` para artefactos de release aceptados y `tables/` para paquetes de tablas publicados.

Cada snapshot contiene un manifiesto vinculado al commit exacto del codigo del solver, tamano bruto y almacenado con SHA-256 por cada fichero logico, inventario del entorno y configuracion del lanzador guardada, un verificador y procedimiento de restauracion vinculados por hash, y metadatos de checkpoints clave verificados contra el SHA-256 remoto de LFS. Los objetos se comparten entre snapshots: uno nuevo solo sube contenido no presente previamente. Las instantaneas rutinarias de limite de trabajo usan comprobaciones de metadatos y tamano para objetos sin cambios, mientras que las instantaneas estables y de aceptacion final conservan verificacion completa por descompresion local.

## Capacidades

- Almacenamiento de snapshots de recuperacion direccionables por contenido para ejecuciones largas del solver de Hold'em.
- Reanudacion de trabajos desde un estado de planificador capturado (por ejemplo, 43 completados, 1 en ejecucion, 28 pendientes).
- Verificacion de integridad mediante manifiestos con SHA-256, verificadores vinculados por hash y comprobacion de checkpoints contra LFS.
- Deduplicacion de objetos: los snapshots nuevos solo suben contenido ausente en el repositorio.
- Gestion de releases aceptados y paquetes de tablas de gran tamano.
- Registro de retiradas de puntos de recuperacion intermedios con instrucciones sobre objetos que no deben usarse como dependencias.
- No ofrece generacion de texto, razonamiento, codigo, vision ni tool calling: no es un modelo de lenguaje.

## Casos de uso

- Reanudacion de ejecuciones interrumpidas de CFR: a partir de un snapshot con estado del planificador y configuracion del lanzador guardada, un investigador puede relanzar los trabajos pendientes sin recomputar los completados.
- Auditoria de integridad de resultados: los manifiestos con SHA-256 por fichero y los verificadores vinculados por hash permiten comprobar que un checkpoint restaurado coincide con el que produjo el solver en un commit concreto.
- Reproducibilidad de experimentos de teoria de juegos: el manifiesto esta ligado al commit exacto del codigo fuente, de modo que se puede reconstruir el entorno y la configuracion de una ejecucion pasada.
- Distribucion de tablas de estrategia de gran tamano: el directorio `tables/` aloja paquetes de tablas publicados que pueden descargarse de forma separada de los snapshots de recuperacion.
- Archivado de releases aceptados: el directorio `releases/` conserva unicamente artefactos de release aceptados, separandolos del estado de recuperacion no validado.
- Gestion de cuotas y almacenamiento en infraestructuras de entrenamiento: la deduplicacion por contenido y la retirada documentada de snapshots intermedios reducen el consumo de almacenamiento en ejecuciones de muchos trabajos.
- Formacion y docencia sobre verificacion de artefactos: el esquema de manifiestos, verificadores y procedimientos de restauracion sirve como ejemplo practico de trazabilidad en pipelines de computacion cientifica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no presenta metricas de explotabilidad, EV ni convergencia del solver; de hecho, advierte que el contenido actual es un estado de recuperacion de una ejecucion no terminada y no una release GTO completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no es un modelo neuronal y no requiere GPU para su uso como repositorio.
- GPU recomendadas: no disponibles para el repositorio; el solver asociado puede requerir GPU, pero no se especifica en la informacion proporcionada.
- Capacidad en GPU de consumo: no aplica al repositorio. El espacio en disco necesario es de al menos 52,3 GB para el repositorio completo, con 31.745.432.524 bytes en 339 objetos compartidos en el ultimo snapshot de apagado.
- Opciones de despliegue: descarga mediante Git LFS y restauracion siguiendo el procedimiento vinculado por hash incluido en cada snapshot; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| humanfy/Holdem-Solver-Artifacts | Repositorio de artefactos de solver CFR | no aplica | no aplica | no disponible | Hugging Face, 52,3 GB |
| Modelos de lenguaje de proposito general | Modelo generativo | no disponible | no disponible | no disponible | no disponible |
| Solvers de poker comerciales | Software propietario | no disponible | no disponible | propietaria | no disponible |

No se dispone de datos verificables sobre alternativas comparables en la informacion proporcionada; la comparativa con modelos de lenguaje no es pertinente porque este repositorio no contiene pesos de un modelo.

## Limitaciones y advertencias

- El contenido de `training-handoffs/holdem-v1` es un estado de recuperacion de una ejecucion no terminada; no es una release GTO completa ni una estrategia validada.
- El snapshot mas reciente de apagado se verifico en modo metadatos, anclado al snapshot estable plenamente verificado; el autor no reclama una restauracion en frio de ese snapshot.
- Nueve puntos de recuperacion intermedios fueron retirados; sus objetos exclusivos no deben usarse como dependencias de recuperacion.
- Un training handoff no debe tratarse como una release de estrategia aceptada: las reclamaciones de release y su evidencia de aceptacion se definen en la revision vinculada de GitHub.
- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial.
- El repositorio no incluye codigo fuente, tests ni documentacion operativa; estos residen en GitHub y son la fuente autoritativa.
- El tamano de 52,3 GB y la dependencia de Git LFS imponen requisitos de almacenamiento y ancho de banda considerables.
- No hay datos de benchmarks, sesgos, alucinacion ni rendimiento porque no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/humanfy/Holdem-Solver-Artifacts
- Codigo fuente del solver en GitHub: https://github.com/humanfy/Holdem_Solver
- Manifiesto de retiradas de snapshots intermedios: `manifests/retirements/2026-09-29-intermediate-snapshots.md` (ruta dentro del repositorio de Hugging Face)
- Paper, blog, demo o repositorio adicional: no disponibles en la informacion proporcionada.

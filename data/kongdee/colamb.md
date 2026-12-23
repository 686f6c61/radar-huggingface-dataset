# kongdee/colamb

## Resumen

`kongdee/colamb` es un repositorio de Hugging Face publicado por el usuario kongdee que, pese a estar alojado como modelo, no contiene pesos de un modelo de lenguaje en el sentido habitual: el tamano del repo es de 0.0 GB y la model card describe un proyecto de evaluacion de estabilidad alcalina de proteinas denominado AlkaliProtein (耐碱蛋白). El contenido principal son codigos de puntuacion, validacion de datos, evaluacion de entrenamiento y verificacion prospectiva de la actividad residual de enzimas tras tratamiento alcalino.

El proyecto propone evaluar cada constructo proteico bajo una exposicion alcalina dada en tres dimensiones separadas e independientes: integridad fisica, integridad quimica y retencion funcional. La puntuacion quimica se descompone en cuatro modulos mecanisticos: M1 (desamidacion/isomerizacion), M2 (rotura de enlace peptidico/hidrolisis), M3 (eliminacion beta/racemizacion) y M4 (entrecruzamiento/oxidacion). La model card menciona el uso de representaciones ESM-2 de 35M parametros como candidato en un modelo retrospectivo, pero no se publican pesos de red neuronal en el repositorio.

La relevancia actual es limitada para la comunidad de IA generativa: se trata de un artefacto de investigacion de nicho en bioinformatica computacional, con 0 descargas y 0 likes en el momento de la consulta, orientado a la seleccion de enzimas tolerantes a pH alcalino para aplicaciones industriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal desplegable; el repositorio contiene reglas y scripts de puntuacion. Se menciona ESM-2 de 35M como representacion candidata en un experimento retrospectivo |
| Parametros totales | No disponible (el repo pesa 0.0 GB; no hay pesos publicados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (`zh`) segun la etiqueta de la model card; la documentacion tecnica esta en chino |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; el repositorio contiene codigo Python, ficheros JSON, SQLite y DuckDB, no safetensors ni GGUF |

## Arquitectura y entrenamiento

No se trata de una arquitectura de red neuronal publicada. El componente central es un sistema de puntuacion basado en reglas documentadas en JSON con verificacion de resumen criptografico, que referencia literatura cientifica catalogada en `datasets/alkaliprotein/mechanism_library/catalog.csv`. La puntuacion de labilidad alcalina por residuo convierte la vida media de pentapeptidos de Robinson en un valor en el intervalo abierto (0, 10), donde valores mayores indican mayor inestabilidad; la puntuacion proteica es la media normalizada por longitud de las puntuaciones por residuo.

El proyecto cita el uso de parametros derivados de literatura: el modelo 2SPZ para recalcular proteccion helicoidal y de puentes de hidrogeno en secuencias de longitud igual a Z, y el coeficiente de Chothia de 0.025 kcal/mol/A^2 cuando residuos hidrofobicos enterrados se sustituyen por residuos mas pequenos. La model card indica explicitamente que estos coeficientes no se ajustaron a Linhult ni a datos de patentes. En cuanto a entrenamiento, se menciona un modelo retrospectivo con particion estricta de 62 observaciones y 5 grupos independientes, comparando un modelo M1 solo con condiciones de proceso frente a un candidato que incorpora representaciones ESM-2 35M; ambos quedaron bloqueados. Las etiquetas de la prueba ciega prospectiva son actualmente 0.

## Capacidades

- Puntuacion de labilidad alcalina por residuo y por proteina a partir de secuencia.
- Descomposicion del dano alcalino en cuatro vias quimicas (M1-M4) con puntuaciones independientes y un prior de ordenacion quimica basado en el maximo de las cuatro, sin suma ni calibracion.
- Evaluacion separada de integridad fisica, integridad quimica y retencion funcional.
- Calculo sin entrenamiento para carga, sitios y cineticas registradas.
- Validacion de datos y comprobaciones de integridad del repositorio mediante pruebas automatizadas (321 pruebas superadas, 3 omitidas en la version descrita).
- Analisis de mecanismos con reglas documentadas y trazabilidad bibliografica.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni comportamiento agentico.

## Casos de uso

- Seleccion de enzimas para procesos industriales alcalinos: el sistema permite priorizar constructos por su puntuacion de labilidad quimica antes de ensayos de laboratorio, reduciendo el numero de candidatos a sintetizar.
- Evaluacion de variantes puntuales: al calcular la puntuacion por residuo, se puede estimar el efecto de sustituciones concretas sobre la estabilidad alcalina y comparar variantes de una misma proteina.
- Analisis de rutas de degradacion: los cuatro modulos M1-M4 permiten identificar que via quimica domina el riesgo de un constructo bajo un pH y temperatura dados, orientando la estrategia de ingenieria de proteinas.
- Verificacion de resultados publicados: el repositorio permite reproducir comparaciones con literatura citada (Linhult 2004, patente US 10,501,557 tabla 2) y auditar la concordancia de ordenaciones.
- Control de calidad de conjuntos de datos: los scripts de validacion y las bases SQLite/DuckDB permiten archivar y recomputar evaluaciones de retencion de actividad de forma reproducible.
- Filtrado previo en pipelines de diseno computacional: puede integrarse como etapa de puntuacion sin entrenamiento antes de modelos generativos de proteinas, descartando secuencias con alta labilidad alcalina.
- Documentacion regulatoria o de proceso: los informes PDF y las tablas de resumen permiten respaldar decisiones de seleccion de enzimas con evidencia trazable.

## Benchmarks y rendimiento

La model card reporta resultados de concordancia con literatura y de validacion interna, no benchmarks de modelos de lenguaje:

| Evaluacion | Resultado |
|---|---|
| Pares con direccion clara (concordancia) | 29/35 |
| Linhult 2004 | 4/5 (N21A sin concordancia) |
| Sustituciones sin efecto | 0/4 |
| Patente US 10,501,557 tabla 2 (Spearman) | -0.96 |
| Pares de capacidad | 13/14 |
| Pruebas automatizadas | 321 superadas, 3 omitidas |

No se han publicado resultados de benchmarks de modelos de lenguaje en la informacion disponible. La model card indica que no hay ganancia confirmada de tolerancia alcalina en ningun proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no hay pesos de modelo neuronal publicados en el repositorio.
- GPU recomendadas: no disponible. El proyecto menciona ejecucion de entrenamiento en Mac (`prd/alkali/mac_training_execution.md`), lo que sugiere que el flujo de trabajo se ejecuta en hardware de consumo.
- Cabe en GPU de consumo: si, en la medida en que el flujo descrito es de scripts y calculo sobre CPU o Apple Silicon; no se especifican requisitos de GPU.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el despliegue consiste en ejecutar los scripts Python del repositorio con las dependencias del proyecto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (puntuacion de estabilidad alcalina de proteinas basada en reglas y literatura). Como referencia cualitativa, el proyecto usa representaciones ESM-2 35M, pero no publica un modelo entrenado equivalente con el que compararse.

## Limitaciones y advertencias

- El repositorio no contiene pesos de un modelo de lenguaje; no debe tratarse como tal ni intentar cargarse con frameworks de inferencia estandar.
- La model card declara que no hay ganancia confirmada de tolerancia alcalina en ningun proyecto y que las etiquetas de la prueba ciega prospectiva son 0, por lo que las conclusiones predictivas son preliminares.
- Los coeficientes de proteccion helicoidal y de sustitucion de residuos enterrados no se ajustaron a datos de Linhult ni de patentes, lo que limita su validez fuera de los casos documentados.
- El modulo M1 se extrapola cuando el pH supera 12, segun la propia documentacion.
- Las puntuaciones de los cuatro modulos no se suman ni se calibran, y no entran en el indice de integridad; el prior quimico es solo una ordenacion.
- Cuando no se especifica pH, solo se puntuan las reglas medidas a pH 7.4, lo que puede infravalorar el riesgo en condiciones alcalinas reales.
- La documentacion esta en chino, lo que puede dificultar su uso por parte de equipos no sinohablantes.
- El proyecto tiene 0 descargas y 0 likes, sin evidencia de adopcion externa ni de revision por pares.
- Riesgo de alucinacion: no aplica en el sentido de un modelo generativo, pero las reglas derivadas de literatura podrian no generalizar a proteinas fuera del dominio documentado.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el autor no ofrece garantias sobre la idoneidad de las puntuaciones para decisiones industriales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kongdee/colamb
- Dataset asociado: https://huggingface.co/datasets/kongdee/alkaliprotein
- Evaluacion de retencion (2026-12-21): https://huggingface.co/kongdee/colamb/blob/main/evaluations/2026-12-21/retention/README.md
- Archivo SQLite de evaluacion: https://huggingface.co/kongdee/colamb/resolve/main/evaluations/2026-12-21/retention/archive/evaluation.sqlite
- Archivo DuckDB de evaluacion: https://huggingface.co/kongdee/colamb/resolve/main/evaluations/2026-12-21/retention/archive/evaluation.duckdb
- Entrada actual de evaluacion: https://huggingface.co/kongdee/colamb/blob/main/evaluations/retention/README.md
- Estudio de ligandos de afinidad (2026-12-15): https://huggingface.co/kongdee/colamb/blob/main/evaluations/2026-12-15/README.md
- Base DuckDB del estudio de ligandos: https://huggingface.co/kongdee/colamb/resolve/main/evaluations/2026-12-15/archive/ligand_stage34.duckdb
- Informe de revision comercial (PDF): https://huggingface.co/kongdee/colamb/blob/main/evaluations/2026-12-15/reports/commercial_review.pdf

# el-izm/lost-in-segmentation-models

## Resumen

Lost in Segmentation es un conjunto de pesos publicados en Hugging Face por Eleonora Izmailova (@el-izm) y Daria Savina (@lunadunkel) para un sistema de segmentacion morfologica y glosado interlineal (interlinear glossing) orientado a lenguas de bajos recursos. El repositorio, de 1,3 GB en formato safetensors, agrupa 288 checkpoints que cubren las tareas compartidas Field Matters 2027 (Track 1 `existing_set` y Track 2 `new_set`) y un split held-out de nivkh.

El sistema se compone de dos piezas: un segmentador (`S`) que divide palabras en morfemas y un glosador (`R`, `G`) que asigna etiquetas gramaticales a cada segmento. Los pesos se distribuyen por idioma (gitksan, lezgi, natugu, nyangbo, ainu, amis, even, japhug, mukri, tsou y nivkh) con multiples semillas y variantes jackknife para construir ensembles; el autor indica que los ficheros se han verificado frente a los `.ckpt` originales con `max_abs_diff < 1e-6`.

Es relevante porque la documentacion linguistica de campo depende de anotaciones interlineales costosas de producir manualmente, y este tipo de modelos permite acelerar el preprocesado de corpus documentales en lenguas con pocos datos. La licencia del codigo y los pesos es MIT, aunque los corpus de entrenamiento subyacentes tienen licencias propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se menciona un backbone `src.backbone` y checkpoints de tipo `seg_conv`, `tagger_multi-ft` y `tagger_multi-jk`, sin detalle de capas) |
| Parametros totales | no disponible (el `manifest.json` incluye recuentos por checkpoint, no agregados en la informacion proporcionada) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible como lista formal; los checkpoints cubren gitksan, lezgi, natugu, nyangbo, ainu, amis, even, japhug, mukri, tsou y nivkh |
| Licencia | MIT (codigo y pesos); corpus subyacentes con licencias propias: GlossLM (Apache 2.0 / CC BY 4.0), PolyGloss (CC BY 4.0), NINJAL Ainu Folklore (CC BY-SA 4.0), Nivkh IGT (GPL-3.0) |
| Formato de pesos | safetensors (acompanados de `.config.json` y `.vocab.json`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de los modelos. La model card describe un pipeline de dos etapas: un segmentador (`S`) y un glosador, con variantes `tagger_multi-ft` (fine-tuned) y `tagger_multi-jk` (jackknife) que se combinan en un ensemble. La invocacion de ejemplo usa parametros de decodificacion especificos del sistema: `--rerank 0.5`, `--rerank-agg sum`, `--hybrid unamb`, `--copy-tau 0.3`, `--word-lookup` y `--keep-clitics`, lo que sugiere un mecanismo de reranking sobre candidatos de segmentacion y una politica de copia para tokens no ambiguos.

Los checkpoints se organizan por track y por idioma. En Track 1 (`existing_set`) hay 21 segmentadores, 5 rerankers "clean" y 12 glosadores jackknife por lengua, con semillas `{42, 1, 2}` y `{jk, jk2}` que dan lugar a un ensemble reducido de 9S/3R/6G. En Track 2 (`new_set`) hay 9 segmentadores y 3 glosadores clean por lengua. El split de nivkh incluye 9 segmentadores, 3 rerankers clean y 6 glosadores jackknife. No se especifican el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se empleo RLHF o DPO.

## Capacidades

- Segmentacion morfologica de palabras en morfemas para lenguas de bajos recursos.
- Glosado interlineal: asignacion de etiquetas gramaticales a cada segmento morfologico.
- Reranking de candidatos de segmentacion mediante un tagger auxiliar (`--rerank-tagger`).
- Ensembles por semilla y por jackknife para reducir varianza en la prediccion.
- Modo hibrido con politica de no ambiguedad (`--hybrid unamb`) y umbral de copia (`--copy-tau`).
- Lookup de palabras completas (`--word-lookup`) y preservacion de cliticos (`--keep-clitics`).
- Cobertura multilingue limitada a las lenguas incluidas en los checkpoints (11 lenguas documentadas).
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Anotacion asistida de corpus de documentacion linguistica: el segmentador y el glosador generan propuestas de segmentacion y glosa sobre transcripciones de campo, que el linguista revisa y corrige, reduciendo el tiempo de anotacion manual en lenguas sin recursos.
- Evaluacion en la tarea compartida Field Matters 2027: los checkpoints de Track 1 y Track 2 permiten reproducir o comparar resultados en `existing_set` y `new_set` con el mismo protocolo y los mismos ensembles.
- Procesado de corpus nivkh: el split `nivkh/` ofrece segmentadores, rerankers y glosadores especificos para un corpus con licencia GPL-3.0, util en proyectos de documentacion de esa lengua.
- Construccion de ensembles robustos: al disponer de multiples semillas y variantes jackknife por lengua, se puede combinar predicciones (por ejemplo 9S/3R/6G) para reducir la varianza en corpus pequenos.
- Investigacion en morfologia computacional de bajos recursos: los pesos permiten estudiar el efecto del reranking, del modo hibrido y de los umbrales de copia sobre la precision de segmentacion y glosa.
- Integracion en pipelines de anotacion: la CLI documentada (`src.backbone`) acepta CSV de entrada y salida, lo que facilita encadenar el modelo con herramientas de gestion de corpus o de revision manual.
- Preentrenamiento y transferencia entre lenguas: los checkpoints `st_multi` pretrained glossers permiten inicializar modelos para nuevas lenguas del mismo dominio documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 1,3 GB (1,26 GB segun el `manifest.json`), por lo que el almacenamiento necesario es reducido.
- No se dispone de datos de VRAM por checkpoint ni de parametros agregados; el `manifest.json` incluye recuentos de parametros y tamanos de fichero por checkpoint, pero no se han proporcionado en la informacion disponible.
- No se especifican GPU recomendadas ni si el modelo cabe en GPU de consumo; por el tamano total del repositorio, la inferencia individual de un checkpoint deberia ser viable en GPU de consumo, pero es una inferencia no confirmada por la documentacion.
- Opciones de despliegue: la model card documenta ejecucion mediante los modulos `src.hf_hub_tools` y `src.backbone` del repositorio del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de arquitectura que permitan una comparativa cuantitativa con alternativas. Como referencia cualitativa de la misma tarea (glosado interlineal de lenguas de bajos recursos), la model card menciona GlossLM y PolyGloss como corpus de entrenamiento, no como modelos comparables evaluados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lost in Segmentation | no disponible | no disponible | no disponible | MIT (pesos y codigo) | Hugging Face, repo de 1,3 GB |
| GlossLM | no disponible | no disponible | no disponible | Apache 2.0 / CC BY 4.0 (corpus) | no disponible en la informacion |
| PolyGloss | no disponible | no disponible | no disponible | CC BY 4.0 (corpus) | no disponible en la informacion |

## Limitaciones y advertencias

- No hay informacion sobre sesgos; al tratarse de modelos entrenados sobre corpus documentales de lenguas concretas, el rendimiento fuera de esas lenguas y dominios no esta caracterizado.
- Riesgo de alucinacion en glosas: no se documentan tasas de error ni mecanismos de calibracion; las predicciones deberian revisarse por un linguista antes de su uso en publicaciones.
- Cobertura limitada a las lenguas incluidas en los checkpoints; no se declara soporte para otras lenguas.
- Restricciones de licencia: aunque los pesos son MIT, los corpus de entrenamiento tienen licencias propias (Apache 2.0 / CC BY 4.0, CC BY 4.0, CC BY-SA 4.0 y GPL-3.0); el uso comercial o la redistribucion derivada debe respetar esas condiciones, en particular la clausula share-alike de CC BY-SA 4.0 y la GPL-3.0 del corpus nivkh.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la documentacion publica es minima; no hay garantia de mantenimiento ni de soporte.
- La fecha de creacion indicada (2026-12-22) es posterior a la fecha habitual de consulta; conviene verificar la integridad y procedencia de los ficheros antes de usarlos en produccion.
- No se documentan requisitos de contexto, cuantizacion ni latencia, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/el-izm/lost-in-segmentation-models
- GitHub de Eleonora Izmailova: https://github.com/el-izm
- GitHub de Daria Savina: https://github.com/lunadunkel
- Tarea compartida Field Matters 2027: no disponible (no se proporciona URL)
- Paper o blog del modelo: no disponible

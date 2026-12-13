# chinesepowered-halo/inkling-2-mini-cite-or-abstain

## Resumen

inkling-2-mini-cite-or-abstain es un adaptador LoRA de tipo PEFT para el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario chinesepowered-halo con el framework Halo de White Circle, en el marco de la competición Halo (pista `ft-inkling`). Resuelve una tarea muy concreta de question answering con grounding documental: dado un conjunto de una a cinco preguntas y documentos troceados en pasajes con identificadores como `[D1.P3]`, el modelo responde exclusivamente a partir de los documentos, termina cada frase con los identificadores de los pasajes que la sustentan, o bien emite literalmente "The documents do not answer this question." cuando la respuesta no está en el material. Es relevante para pipelines de generación aumentada por recuperación (RAG) donde la trazabilidad de la cita y la abstención controlada son requisitos de producción.

El adaptador se construye mediante destilación propia en dos rondas de SFT más dos pasadas de GRPO offline, y se distribuye como safetensors de 0,2 GB con licencia apache-2.0, heredada del modelo base. Según el autor, alcanza 95,0 puntos de grounding en su evaluación de 581 ítems a bajo esfuerzo de razonamiento, con 186,3 tokens de salida por respuesta, lo que supone 9,1 puntos por encima del base en ese mismo ajuste. No se especifican arquitectura ni tamaño del modelo base en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre thinkingmachines/Inkling-2-Mini; arquitectura del base no disponible |
| Parametros totales | no disponible (adaptador de 0,2 GB en repo; rango LoRA final 128) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16 para los expertos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre la atención de Inkling-2-Mini con LoRA, en una sola GPU H200 y con los expertos en bf16 (lo que sugiere una arquitectura de mezcla de expertos en el modelo base, aunque no se detalla). El proceso consta de una fase SFT sobre 2.834 respuestas propias del modelo con su razonamiento, procedentes de dos rondas de autodestilización, más 1.215 repeticiones de respuestas generales y de tool calling del propio modelo; una abstención solo se acepta como válida si su frase adicional opcional incluye cita. Esto produce un adaptador de rango 64. A continuación se aplican dos pasadas de GRPO offline sobre 174 y 171 grupos de 4 respuestas muestreadas, recompensadas según las reglas de puntuación de la evaluación; cada pasada entrena un adaptador de rango 32 sobre el modelo fusionado y lo integra exactamente, resultando en un rango total de 128.

La innovación principal es el formato de respuesta impuesto por la tarea (cita por frase o abstención literal), que según el autor explica la mayor parte de la ventaja frente al base. El adaptador requiere el motor vLLM en su imagen nightly `vllm/vllm-openai:nightly-3d7020db2ea8e435eee38150c48bb758d9e34749`, porque la imagen fijada de Halo no registra la arquitectura "looped" del base; la evaluación renombra las claves del adaptador a las proyecciones de atención empaquetadas del motor en tiempo de carga y lo sirve en el slot LoRA de vLLM.

## Capacidades

- Question answering con grounding estricto sobre uno a cinco documentos divididos en pasajes identificados.
- Citación a nivel de frase: cada oración termina con los identificadores de los pasajes que la respaldan.
- Abstención explícita y literal cuando los documentos no contienen la respuesta.
- Razonamiento con esfuerzo configurable (low/default), con más tokens de salida a mayor esfuerzo.
- Conservación de capacidades generales del base: el autor afirma que no hay caída clara en matemáticas, conocimiento, seguimiento de instrucciones ni uso de herramientas.
- Soporte de tool calling heredado del base, reforzado con repeticiones de respuestas propias de tool calls durante el SFT.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- RAG con trazabilidad en atención al cliente: el adaptador responde solo con el contenido de los documentos recuperados y adjunta el identificador de pasaje en cada frase, lo que permite auditar la respuesta y descartar afirmaciones sin respaldo antes de mostrarla al usuario.
- Asistentes documentales con abstención controlada: en dominios regulados (legal, sanitario, financiero) el modelo devuelve la frase de abstención exacta cuando la respuesta no está en el corpus, evitando respuestas inventadas en preguntas fuera de alcance.
- Verificación de citas en pipelines de compliance: cada oración lleva sus IDs `[Dx.Py]`, de modo que un validador posterior puede comprobar mecánicamente que todos los pasajes citados existen y pertenecen al contexto recuperado.
- Búsqueda interna sobre bases de conocimiento: con hasta cinco documentos por consulta y pasajes identificados, encaja en flujos de soporte técnico o wikis corporativas donde se necesita señalar la sección exacta que justifica la respuesta.
- Evaluación automática de sistemas de recuperación: al medir grounding y abstención sobre 581 ítems con reglas de puntuación definidas, sirve como componente de referencia para comparar recuperadores o variantes de chunking.
- Generación de resúmenes extractivos con fuente: para informes donde cada afirmación debe rastrearse a un pasaje concreto del expediente, el modelo produce texto con citas por frase sin necesidad de postprocesado manual.
- Integración en agentes con uso de herramientas: al conservar el tool calling del base, puede combinarse con recuperadores externos en flujos multi-paso donde el paso final exige respuesta citada o abstención.

## Benchmarks y rendimiento

| Evaluacion | Adaptador | Base (low effort) | Base (default effort) | Delta |
|---|---|---|---|---|
| Eval propia de 581 ítems (grounded) | 95,0 (186,3 tok/respuesta) | 86,0 (IC 95%: 6,9 a 11,4) | 87,4 (290,2 tok) | +9,1 / +7,7 |
| Eval propia, job independiente | 95,4 | no disponible | no disponible | no disponible |
| Ítems frescos (199, `fresh_eval`) | 94,6 | 86,5 | no disponible | +8,2 (IC 95%: +4,6 a +12,1) |
| Ítems frescos vs adaptador SFT previo | 94,6 | 92,9 (adaptador SFT) | no disponible | +1,7 (IC 95%: -0,4 a +3,9) |

El autor indica que las puntuaciones varían hasta 0,7 puntos entre jobs y que las dos pasadas de GRPO no muestran ganancia medida en ítems frescos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Mini, no especificado. El adaptador en sí ocupa 0,2 GB.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200 con expertos en bf16; para servicio se requiere vLLM con soporte de la arquitectura "looped" del base (imagen nightly indicada).
- GPU de consumo: no disponible; no se confirma que el base quepa en GPU consumer en ninguna cuantización.
- Despliegue: vLLM (imagen `vllm/vllm-openai:nightly-3d7020db2ea8e435eee38150c48bb758d9e34749`), sirviendo el adaptador en el slot LoRA. Soporte en llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles; el autor reporta 186,3 tokens de salida por respuesta a bajo esfuerzo y 290,2 en el base a esfuerzo por defecto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Grounding (eval propia) | Licencia |
|---|---|---|---|---|---|
| inkling-2-mini-cite-or-abstain | LoRA sobre Inkling-2-Mini | no disponible (rango 128) | no disponible | 95,0 (581 ítems) | apache-2.0 |
| thinkingmachines/Inkling-2-Mini (base) | Modelo completo | no disponible | no disponible | 86,0 low / 87,4 default | apache-2.0 |
| Adaptador SFT intermedio del autor | LoRA (rango 64) | no disponible | no disponible | 92,9 en ítems frescos | apache-2.0 |

No se dispone de datos de otros adaptadores de grounding comparables en la información proporcionada.

## Limitaciones y advertencias

- El dominio de evaluación es estrecho: 581 ítems propios y 199 ítems frescos; las cifras de grounding no son comparables con benchmarks públicos estándar.
- La mayor parte de la ventaja frente al base proviene del formato de respuesta exigido por la tarea, no necesariamente de una mejora en la calidad del razonamiento subyacente.
- Las dos pasadas de GRPO no muestran ganancia medida en ítems frescos (+1,7 con intervalo que cruza cero), por lo que el valor añadido del RL es dudoso.
- Las puntuaciones varían hasta 0,7 puntos entre jobs de evaluación, y la comparación con el base en ítems frescos usa respuestas del base de un job anterior.
- Dependencia de una imagen nightly concreta de vLLM y de un renombrado de claves en tiempo de carga; la imagen fijada de Halo no sirve el modelo, lo que complica la reproducibilidad en producción.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto ni comportamiento fuera del dominio de grounding documental.
- Riesgo de alucinación: mitigado por diseño (cita por frase y abstención), pero no eliminado; el autor no reporta tasas de citas incorrectas.
- Licencia apache-2.0 heredada del base; conviene verificar los términos del modelo base antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chinesepowered-halo/inkling-2-mini-cite-or-abstain
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Framework Halo: https://github.com/whitecircle/halo
- Dataset de entrenamiento: https://huggingface.co/datasets/chinesepowered-halo/halo-grounded-cite-or-abstain
- Writeup del autor: https://chinesepowered-halo-halo-cite-or-abstain.static.hf.space/ft-inkling.html

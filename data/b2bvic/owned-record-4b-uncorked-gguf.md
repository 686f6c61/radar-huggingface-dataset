# b2bvic/owned-record-4b-uncorked-gguf

## Resumen

`owned-record-4b-uncorked-gguf` es un modelo especializado en formato GGUF publicado por el desarrollador independiente b2bvic bajo el identificador `owned-record:uncorked-0.2.0-rc1` (release candidate de la fase 2 del proyecto "Uncorked"). Se construye sobre el modelo base Qwen/Qwen3.5-4B (Apache 2.0) mediante una mezcla (soup) de deltas LoRA en espacio de pesos BF16, y su tarea concreta es compilar transcripciones desordenadas de autoentrevistas socraticas en ficheros JSON de contexto estructurados y verificables literalmente contra el texto de entrada.

El modelo resuelve un problema muy acotado: convertir entrevistas en bruto en un "Context File" que sigue la especificacion `uncorked/SPEC.md`, clasificando la geometria del flujo de trabajo entre cinco formas (`step`, `hierarchical`, `flowchart`, `hybrid`, `exception`), extrayendo campos como `job`, `trigger`, `returns` y el bloque `context_file`, y generando preguntas de seguimiento ("Dig") para huecos no resueltos. No es un modelo generalista: es un especialista de 4.205.751.296 parametros empaquetado en un unico fichero Q4_K_M de 2,74 GB.

Es relevante ahora porque demuestra que un ajuste fino pequeno y bien dirigido sobre un modelo de 4B puede superar en su tarea especifica a alternativas de 9B en zero-shot, con un coste de despliegue minimo (cabe en un portatil con Ollama 0.40.18 o superior) y con evaluacion determinista, sin juez LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); ajuste mediante soup de deltas LoRA en espacio de pesos |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens configurados en el Modelfile (`num_ctx 8192`) |
| Tipos de cuantizacion | Q4_K_M (publicado); Q8_0 evaluado internamente por el autor |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`qwen35-4b-uncorked-soup-50-50-Q4_K_M.gguf`, 2.741.241.728 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y aplica una receta de "soup" de deltas LoRA en espacio de pesos BF16: `W_0 + 0.50 * ΔW_r7-b30 + 0.50 * ΔW_r2`, con terminos cruzados nulos gracias a un `merge_and_unload()` secuencial escalado en BF16. Los dos adaptadores se entrenaron sobre el mismo dataset de 150 items balanceados 1:1:1:1:1 por forma, con cero solapamiento de shingles de 8 palabras respecto al conjunto de evaluacion. El adaptador `r2` uso 3,0 epocas, `lr=5.0e-5`, `r=32/alpha=64`, semilla 7 y `shape_boost=1.0` (`best_val=0.4735`); el `r7-b30` uso 4,0 epocas, `lr=5.5e-5`, `--shape-boost 30.0`, `--grad-clip 2.5` y denominador `base_group_tokens` sin ponderar (`best_val=0.4368`, 10/10 en forma, grounding, hechos y esquema).

La innovacion tecnica destacable no esta en la arquitectura del transformer, sino en el pipeline de especializacion: evaluacion 100% determinista mediante `uncorked/eval_compiler.py` (sin juez LLM), verificacion literal (verbatim) de cada cita y evidencia de excepcion contra la transcripcion de entrada, y una comprobacion empirica de que Q4_K_M (90% strict) supera a Q8_0 (60% strict con split 50/50, 70% con 40/60) sobre los mismos pesos BF16 fusionados. El autor documenta tambien que mantener el modelo como especialista dedicado de 2,74 GB evita el conflicto entre parafraseo de logs y citas literales que aparece en SFT unificado y en merges de aritmetica de tareas.

## Capacidades

- Compilacion de transcripciones de autoentrevista socratica en JSON estructurado segun `uncorked/SPEC.md`.
- Clasificacion de geometria de flujo de trabajo en cinco formas: `step`, `hierarchical`, `flowchart`, `hybrid`, `exception`.
- Extraccion de campos funcionales, emocionales y economicos (`job`, `trigger`, `returns`).
- Construccion del bloque `context_file` con subcampos `identity`, `context`, `instructions` y `constraints`.
- Disciplina de excepciones: distingue `approved_move` de `failure_to_catch` y replica este ultimo en `constraints`.
- Grounding verbatim: cada cita y evidencia de excepcion se ancla literalmente en el texto de entrada.
- Generacion de preguntas de seguimiento ("Dig") dirigidas a huecos no resueltos.
- Salida JSON con esquema estricto (100% de acierto de esquema en la evaluacion publicada).
- No soporta tool calling, agentes multi-paso, vision, audio ni modo thinking (el Modelfile lo desactiva explicitamente).

## Casos de uso

- Compilacion de entrevistas de descubrimiento de procesos: se alimenta la transcripcion en bruto de una sesion con un cliente y el modelo devuelve un Context File JSON listo para versionar en el repositorio del proyecto, con citas literales que un revisor humano puede contrastar linea a linea.
- Documentacion de flujos operativos internos: a partir de una entrevista con un responsable de operaciones, el modelo identifica si el proceso es secuencial, jerarquico, de diagrama de flujo, hibrido o con excepciones, y lo refleja en la estructura de salida sin intervencion manual.
- Generacion de preguntas de seguimiento en procesos de elicitacion de requisitos: el campo `follow_up_questions` permite al entrevistador volver a la persona con preguntas concretas sobre los huecos detectados, reduciendo rondas de aclaracion.
- Auditoria de excepciones en procedimientos: al separar `approved_move` de `failure_to_catch`, el modelo ayuda a documentar que fallos debe capturar un sistema y que acciones estan aprobadas, util en diseno de controles y en revision de cumplimiento interno.
- Pipeline local de conversion de conocimiento tacito a artefactos versionables: al ser un GGUF de 2,74 GB que corre en Ollama, se puede integrar en un script que procese lotes de transcripciones en una maquina de desarrollo sin enviar datos a la nube, lo que encaja con requisitos de confidencialidad.
- Prototipado rapido de asistentes de captura de contexto para equipos de producto: el modelo sirve como componente de un flujo mayor (junto al modelo companion `owned-record-4b-core-gguf` para routing, switch, retrieval y escritura de logs) sin necesidad de infraestructura GPU dedicada.
- Evaluacion de recetas de ajuste fino: el repositorio `sws-lab` y la documentacion de la soup permiten a investigadores reproducir el pipeline de merge de deltas LoRA y la evaluacion determinista como referencia metodologica.

## Benchmarks y rendimiento

Evaluacion sobre `uncorked/data/eval_compiler.jsonl` (n=10, 2 items por forma), puntuacion 100% determinista con `uncorked/eval_compiler.py`, en GPU NVIDIA con Ollama y cuantizacion Q4_K_M.

| Metrica | 4B zero-shot | 9B zero-shot | 9B QLoRA best | uncorked-0.2.0-rc1 (4B soup-50-50) | Objetivo |
|---|---:|---:|---:|---:|---:|
| Tasa de aprobado estricto | 50,0% (5/10) | 30,0% (3/10) | 60,0% (6/10) | 90,0% (9/10) | >= 90% |
| Fallos de parseo | 0 | 0 | 1 | 0 | 0 |
| Acierto de esquema | 100,0% | 100,0% | 90,0% | 100,0% (10/10) | 100% |
| Precision de forma | 60,0% | 40,0% | 80,0% | 100,0% (10/10) | >= 90% |
| Grounding verbatim | 100,0% | 97,1% | 87,5% | 100,0% (10/10) | 100% |
| Cobertura de hechos | 97,8% | 97,5% | 90,0% | 100,0% (10/10) | 100% |
| Precision de excepciones | 80,0% | 80,0% | 90,0% | 100,0% (10/10) | 100% |
| Precision de follow-up Dig | 100,0% | 80,0% | 80,0% | 90,0% (9/10) | >= 90% |

Notas del autor: los dos items mas dificiles de frontera de forma (`uc-e04 hybrid` y `uc-e09 hybrid`) pasan en estricto, con 0 errores de confusion. El unico fallo restante es una comprobacion de follow-up Dig en `uc-e08` (esquema, forma, grounding, hechos y excepciones correctos). El recibo de cuantizacion indica que Q4_K_M (90% strict) supera a Q8_0 (60% strict con split 50/50, 70% con 40/60) sobre los mismos pesos BF16 fusionados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para el fichero Q4_K_M de 2,74 GB mas overhead de contexto; margen recomendado de 4-6 GB para `num_ctx 8192`.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en el extremo profesional, A100 o H100 no aportan ventaja significativa por el tamano reducido del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna con 6 GB o mas; tambien puede ejecutarse en CPU con llama.cpp u Ollama, aunque con mayor latencia.
- Opciones de despliegue: Ollama 0.40.18 o superior (via `ollama run hf.co/b2bvic/owned-record-4b-uncorked-gguf:Q4_K_M` o `ollama create` con el Modelfile incluido); llama.cpp por ser formato GGUF; vLLM y TGI no estan documentados para este artefacto en la informacion disponible.
- Latencia y throughput: no disponibles. El autor solo documenta los parametros de ejecucion del Modelfile (`temperature 0`, `presence_penalty 0`, `repeat_penalty 1`, `num_ctx 8192`, `stop <|im_end|>`, renderer y parser `qwen3.5`, thinking desactivado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| owned-record-4b-uncorked-gguf | 4,21B | 8192 | 90% strict, 100% esquema/forma/grounding/hechos/excepciones | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base, zero-shot) | 4,21B | no disponible | 50% strict, 60% forma | Apache 2.0 | Hugging Face |
| Modelo 9B zero-shot (no identificado en la model card) | ~9B | no disponible | 30% strict, 40% forma | no disponible | no disponible |
| Modelo 9B QLoRA best (no identificado en la model card) | ~9B | no disponible | 60% strict, 80% forma | no disponible | no disponible |

La comparativa se limita a los datos publicados por el autor; no se dispone de informacion sobre arquitectura, contexto ni licencia de las variantes de 9B citadas.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de la tarea de compilacion de transcripciones a Context File JSON no esta evaluado y probablemente sea deficiente frente a un modelo generalista del mismo tamano.
- Solo idioma ingles declarado; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion en campos extraidos: aunque el grounding verbatim alcanza el 100% en el conjunto de evaluacion (n=10), el tamano de la muestra es muy reducido y no garantiza el mismo comportamiento en dominios o formatos de transcripcion distintos.
- Evaluacion con n=10 y dos items por forma: la significacion estadistica es baja; un unico fallo mueve la tasa strict 10 puntos porcentuales.
- Release candidate (`0.2.0-rc1`): la API, el esquema de salida y los pesos pueden cambiar en versiones posteriores.
- Requiere Ollama 0.40.18 o superior y los renderer/parser `qwen3.5`; versiones anteriores pueden no interpretar correctamente el formato de chat.
- El modo thinking debe permanecer desactivado segun el Modelfile; activarlo puede alterar el formato de salida esperado.
- Dependencia de la especificacion `uncorked/SPEC.md`: cambios en el esquema rompen la compatibilidad sin reentrenamiento.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.5-4B impone sus propios terminos; conviene revisar la licencia del base model antes de uso comercial.
- Sin soporte de tool calling, agentes multi-paso, vision ni audio; el proyecto lo complementa con un modelo companion (`owned-record-4b-core-gguf`) para routing y retrieval.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/b2bvic/owned-record-4b-uncorked-gguf
- Modelo companion (core): https://huggingface.co/b2bvic/owned-record-4b-core-gguf
- Codigo, evaluaciones deterministas y scripts de entrenamiento: https://github.com/b2bvic/sws-lab
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

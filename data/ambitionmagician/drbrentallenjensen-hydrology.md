# ambitionmagician/drbrentallenjensen-hydrology

## Resumen

Hydrology specialist (demo) es un ajuste fino del modelo SmolLM3-3B de HuggingFaceTB especializado en hidrologia, publicado por el usuario ambitionmagician y atribuido en la model card a Brent Allen Jensen (Radical Blueprinting Research). Resuelve consultas sobre movimiento del agua en superficie y subsuelo: estimacion de escorrentia, analisis de pozos y acuiferos, planificacion de drenaje y cuestiones de inundaciones.

El modelo se distribuye como GGUF Q4_K_M (1,9 GB) con aproximadamente 3.075 millones de parametros heredados de SmolLM3-3B, pensado para ejecucion offline en hardware de consumo mediante Ollama o llama.cpp. Su interes practico radica en que ofrece un asistente de estudio hidrologico sin dependencia de la nube, aunque el propio autor lo califica como demo y advierte de que puede ser fluido pero incorrecto.

La ficha se basa unicamente en los metadatos del Hub y en la model card; no se dispone de informacion sobre arquitectura interna del ajuste, datos de entrenamiento ni benchmarks publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de SmolLM3-3B; el Hub y la model card no detallan la arquitectura del ajuste) |
| Parametros totales | 3.075.098.624 (3,08 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura concreta del modelo base ni la del adaptador. La model card indica que se parte de HuggingFaceTB/SmolLM3-3B, se le fusiona un adaptador especializado en hidrologia y el resultado se cuantiza a GGUF Q4_K_M. No se especifican el tipo de adaptador (LoRA, QLoRA, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El unico dato de evaluacion proporcionado por el autor es una "sealed exam receipt" con una mejora de +0,6597 de F1 medio por conjuntos de tokens (token-set F1) sobre el modelo base en un examen de hidrologia retenido, compuesto por ejercicios plantilla dentro de la distribucion. El propio autor aclara que esta puntuacion de simulacro no garantiza resultados sobre casos reales de campo.

## Capacidades

- Generacion de texto y conversacion en ingles sobre temas hidrologicos.
- Explicacion de conceptos: escorrentia, acuiferos, pozos, drenaje e inundaciones.
- Comparacion de opciones y desarrollo de ejemplos trabajados paso a paso.
- Generacion de preguntas tipo examen y simulacion de tutor (quiz).
- Apoyo en la redaccion de preguntas para consultar a un experto real.
- Ejecucion offline sin cuenta ni nube.
- No se indica soporte de tool calling, agentes, vision, audio ni modo de razonamiento (thinking mode) en la informacion disponible.

## Casos de uso

- Estimacion preliminar de escorrentia: el modelo responde a preguntas planteadas en lenguaje natural sobre calculo aproximado de escorrentia, sirviendo como primera orientacion antes deconsultar metodologias formales.
- Analisis de pozos y acuiferos: permite explicar conceptos como niveles piezometricos o recarga y discutir interpretaciones basicas de datos de un pozo concreto descrito por el usuario.
- Planificacion de drenaje: ayuda a comparar opciones de drenaje y a estructurar preguntas de diseno antes de acudir a un ingeniero.
- Preparacion de examenes: genera preguntas y ejercicios de hidrologia para estudiantes que repasan sin conexion (por ejemplo, en un avion o en campo).
- Asistente de campo offline: al ejecutarse con Ollama o llama.cpp en un portatil, puede consultarse en ubicaciones sin cobertura de red.
- Borrador de consultas para especialistas: ayuda a redactar preguntas tecnicas bien planteadas que el usuario llevara a un experto humano o a fuentes primarias.
- Apoyo docente en aula sin infraestructura en la nube: dado su tamano reducido, se despliega en equipos de estudiantes con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es el proporcionado por el autor en la model card:

| Evaluacion | Resultado |
|---|---|
| Examen de hidrologia retenido (ejercicios plantilla, token-set F1) | +0,6597 sobre el modelo base SmolLM3-3B |
| MMLU, HumanEval, GSM8K y similares | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2-2,5 GB en Q4_K_M (archivo de 1,9 GB mas overhead de contexto y runtime; estimacion orientativa, no indicada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU con 4 GB o mas de VRAM deberia ser suficiente.
- Compatibilidad con GPU de consumo: cabe en GPU consumer de gama media y baja (por ejemplo, series RTX 3060 o superiores) y probablemente en iGPU con suficiente memoria compartida; no se confirma oficialmente.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-hydrology`) y cualquier runtime compatible con llama.cpp; el Hub indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydrology specialist (este modelo) | 3,08 mil millones | no disponible | +0,6597 token-set F1 sobre el base en examen propio | Apache-2.0 | GGUF en HF y Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | ~3 mil millones | no disponible en esta ficha | referencia del ajuste | Apache-2.0 | HF |
| Otros especialistas hidrologicos de ~3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos especializados en hidrologia de tamano comparable para una comparativa mas amplia.

## Limitaciones y advertencias

- El autor advierte explicitamente de que es un modelo demo pequeno que "puede ser fluido y estar equivocado"; riesgo de alucinacion relevante en datos numericos y normativos.
- La evaluacion se realizo sobre ejercicios plantilla dentro de la distribucion; el autor aclara que no garantiza resultados en campo.
- Solo soporta ingles; no hay capacidad multilingue documentada.
- No debe usarse como sustituto de juicio profesional colegiado, normativa vigente ni procedimientos de obra; el propio autor pide verificar todo dato critico con fuentes primarias.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan terminos adicionales ni responsabilidades del autor.
- No se detalla la longitud de contexto, lo que limita planificar aplicaciones con documentos extensos.
- El modelo base SmolLM3-3B impone las limitaciones propias de modelos de ~3B parametros en razonamiento y conocimiento general.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-hydrology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-hydrology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

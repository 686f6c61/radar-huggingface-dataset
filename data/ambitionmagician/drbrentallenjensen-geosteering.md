# ambitionmagician/drbrentallenjensen-geosteering

## Resumen

El modelo `ambitionmagician/drbrentallenjensen-geosteering` es un ajuste fino especializado del modelo base SmolLM3-3B de Hugging Face, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Su proposito es responder preguntas sobre geosteering, una disciplina de perforacion direccional que consiste en guiar la trayectoria del pozo dentro de una ventana objetivo mediante correlacion de registros (logs) y datos de perforacion. El modelo se distribuye como un archivo GGUF cuantizado en Q4_K_M de aproximadamente 1,9 GB, pensado para ejecutarse en hardware convencional y de forma completamente offline, sin dependencias de nube ni cuentas de usuario.

Se trata de un modelo de 3B parametros con contexto y arquitectura heredados de SmolLM3-3B, orientado a un dominio tecnico muy concreto: explicar conceptos de geosteering, comparar opciones de interpretacion, recorrer ejemplos practicos y servir como herramienta de estudio o consulta en campo. Su relevancia radica en el enfoque de despliegue local en entornos sin conectividad (perforacion, campo, vuelos) y en la existencia de una metrica propia de evaluacion: una mejora de +0,7878 en F1 de conjunto de tokens sobre el modelo base en un examen interno de geosteering.

El autor lo presenta explicitamente como una demo gratuita de un kit "Pro" de mayor tamano, y advierte que las respuestas son recomendaciones, no sustitutos del criterio de un geosteerer profesional ni de la normativa vigente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B; no se detalla configuracion interna) |
| Parametros totales | 3B (modelo base SmolLM3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B` y aplica un ajuste fino especializado (adapter) que posteriormente se fusiona con el modelo base y se cuantiza a GGUF Q4_K_M. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La unica evidencia de entrenamiento publicada es un "examen sellado" (sealed exam) de geosteering con ejercicios plantilla dentro de la distribucion (templated in-distribution drills), donde el modelo reporta una mejora de +0,7878 en F1 de conjunto de tokens (mean token-set F1) respecto al modelo base. El propio autor advierte que una puntuacion en ejercicios no garantiza el rendimiento en campo.

No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La arquitectura y las capacidades subyacentes (contexto, atencion, tokenizador) son las del modelo base SmolLM3-3B, cuyos detalles no se reproducen en la model card proporcionada.

## Capacidades

- Generacion de texto en ingles orientada a explicaciones claras y enfocadas sobre conceptos de geosteering.
- Explicacion de ideas tecnicas en lenguaje sencillo (ventanas objetivo, correlacion de registros, interpretacion).
- Comparacion de dos opciones o enfoques de interpretacion.
- Desarrollo de ejemplos resueltos paso a paso (worked examples).
- Generacion de preguntas tipo examen para estudio y autoevaluacion.
- Ayuda para redactar preguntas dirigidas a un experto real.
- Ejecucion completamente offline en hardware convencional.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun el campo `language`.

## Casos de uso

- Estudio y formacion de geosteerers junior: el modelo actua como companero de estudio offline que explica conceptos (ventanas objetivo, correlacion de logs) y genera preguntas tipo examen para preparar certificaciones o evaluaciones internas.
- Consulta en campo sin conectividad: al ejecutarse en local via Ollama o llama.cpp, permite resolver dudas de interpretacion en el pozo o en ubicaciones sin cobertura, donde no es viable acceder a servicios en la nube.
- Preparacion de preguntas para especialistas: el modelo ayuda a estructurar preguntas tecnicas concretas que un ingeniero pueda plantear a un geosteerer senior o a un experto de la operadora.
- Comparacion de opciones de interpretacion: dado un escenario descrito en texto, el modelo puede contrastar dos enfoques (por ejemplo, dos hipotesis de correlacion) y senalar ventajas e inconvenientes, siempre como recomendacion preliminar.
- Apoyo a la redaccion de documentacion tecnica interna: borradores de notas explicativas o resumenes de procedimientos de geosteering para equipos de perforacion, revisables posteriormente por personal cualificado.
- Formacion en aula o simulacion: uso como asistente de un instructor para generar ejercicios y ejemplos resueltos adaptados a un temario concreto de geosteering.
- Prototipado de asistentes especializados: sirve como punto de partida (demo) para equipos que quieran evaluar el enfoque de ajuste fino de dominio sobre SmolLM3-3B antes de invertir en un modelo mayor o en un kit Pro.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Mean token-set F1 (examen interno de geosteering) | +0,7878 delta sobre el modelo base | Ejercicios plantilla dentro de la distribucion (templated in-distribution drills); no es garantia de rendimiento en campo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es la del examen interno del autor, que no es comparable con benchmarks publicos de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con la cuantizacion GGUF Q4_K_M publicada (archivo de unos 1,9 GB), mas el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (por ejemplo, series RTX 30/40 de gama media y baja) y en equipos sin GPU dedicada mediante ejecucion en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-geosteering`) y cualquier runner compatible con llama.cpp; no se documentan integraciones con vLLM ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-geosteering | 3B | no disponible | Especialista en geosteering (GGUF Q4_K_M) | Apache-2.0 | Hugging Face y Ollama |
| SmolLM3-3B (modelo base) | 3B | no disponible en esta ficha | Proposito general, multilingue | Apache-2.0 | Hugging Face |
| Otros especialistas de dominio sobre modelos de 3B | no disponible | no disponible | Variables segun autor | variable | variable |

La comparativa mas directa es con el propio SmolLM3-3B, del que este modelo hereda arquitectura y licencia pero al que supera, segun el autor, en +0,7878 de F1 de conjunto de tokens en su examen interno de geosteering. No se dispone de datos para comparar con otros especialistas de dominio equivalentes.

## Limitaciones y advertencias

- El autor advierte explicitamente que es un modelo pequeno de demostracion que "puede ser fluido y estar equivocado"; toda informacion critica debe verificarse contra fuentes primarias.
- No es un sustituto del criterio profesional de un geosteerer en sitio, de la normativa vigente ni de los procedimientos de la operacion; las salidas son recomendaciones, nunca automatizacion de la perforacion.
- La metrica de evaluacion proviene de ejercicios plantilla dentro de la distribucion, por lo que no garantiza generalizacion a escenarios reales de campo.
- Idioma limitado al ingles; no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto no disponible en la informacion proporcionada; no se puede asumir una ventana concreta para conversaciones largas o documentos extensos.
- Riesgo de alucinacion inherente a un modelo de 3B ajustado sobre un dominio tecnico; especialmente relevante en datos numericos, normativa y procedimientos de seguridad.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no obstante, el uso en produccion en entornos de perforacion requiere validacion humana y cumplimiento normativo.
- Al ser una demo gratuita de un kit "Pro" de mayor tamano, el autor sugiere que el rendimiento del modelo publicado es inferior al de su version comercial.
- Sin descargas ni likes registrados en el momento de la consulta (0/0), lo que implica ausencia de validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geosteering
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geosteering
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B

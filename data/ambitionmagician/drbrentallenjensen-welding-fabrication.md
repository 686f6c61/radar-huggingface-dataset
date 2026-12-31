# ambitionmagician/drbrentallenjensen-welding-fabrication

## Resumen

`drbrentallenjensen-welding-fabrication` es un modelo especializado en soldadura y fabricacion metalica, publicado por ambitionmagician (Dr. Brent Allen Jensen, Radical Blueprinting Research). Se construye a partir de SmolLM3-3B de Hugging Face TB, al que se le ha fusionado un adaptador de dominio especifico para soldadura (MIG, TIG, electrodo revestido y flux-core, diseno de juntas, materiales de aporte, defectos e inspeccion) y se ha cuantizado a GGUF Q4_K_M.

El objetivo es ofrecer un asistente tecnico de bolsillo que funcione completamente en local, sin nube ni cuenta, en hardware convencional: el repositorio ocupa 1,9 GB y se carga en cualquier runner compatible con llama.cpp u Ollama. Es relevante para talleres, formacion profesional y entornos con conectividad limitada, donde se necesita consultar procedimientos de soldadura, diagnosticar defectos o interpretar una WPS sin depender de servicios externos.

El autor reporta una mejora de F1 de 0,3564 a 0,9547 sobre un examen sintetico sellado de soldadura, con la advertencia explicita de que el entrenamiento es sintetico y plantillado, por lo que la mejora demuestra aprendizaje sobre esa distribucion y no dominio real de la materia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM3-3B base con adaptador fusionado) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer decoder-only de 3.075 millones de parametros, y aplica un adaptador especializado en soldadura y fabricacion que se fusiona en los pesos base antes de cuantizar. El resultado se distribuye unicamente como GGUF cuantizado en Q4_K_M, pensado para inferencia offline con llama.cpp y Ollama.

El entrenamiento del adaptador utiliza datos sinteticos con plantillas, segun declara el autor. No se documenta el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La validacion se hizo con un examen sellado de 0,3564 de F1 base frente a 0,9547 tras el ajuste (delta de +0,5983 en F1 de conjuntos de tokens), congelado antes del entrenamiento; el propio autor senala que esta metrica refleja aprendizaje sobre la distribucion sintetica y no dominio real del oficio.

## Capacidades

- Generacion de texto conversacional en ingles sobre temas de soldadura y fabricacion metalica.
- Seleccion de proceso de soldadura segun espesor, posicion y acabado requerido.
- Diagnostico de defectos: porosidad, mordedura (undercut), falta de fusion, grietas diferidas tras el enfriamiento.
- Interpretacion de WPS (welding procedure specification) y de sus restricciones.
- Calculo y medicion de soldaduras de filete.
- Recomendacion de materiales de aporte y diseno de juntas.
- Ejecucion completamente offline con llama.cpp u Ollama.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Modo de razonamiento extendido, vision o audio: no disponible.

## Casos de uso

- Consulta en taller sin conectividad: el modelo responde en local sobre por que el TIG exige metal limpio o que causa grietas horas despues del enfriamiento, utily en naves con red restringida.
- Formacion de soldadores: sirve como apoyo de estudio para preparar examenes teoricos sobre procesos, defectos e inspeccion, siempre con verificacion frente a fuentes primarias.
- Lectura de WPS en obra: permite consultar rapidamente que prohibe una especificacion de procedimiento antes de ejecutar una soldadura.
- Diagnostico preliminar de defectos: ayuda a relacionar sintomas observados (porosidad, undercut) con causas probables para orientar la inspeccion.
- Seleccion de proceso y material de aporte: dado espesor, posicion y acabado, el modelo propone proceso candidato (MIG, TIG, stick, flux-core) y consumible.
- Asistencia en diseno de juntas y dimensionado de soldaduras de filete: util para estimar tamanos y criterios de medicion en documentacion de fabricacion.
- Demo educativa de modelos especializados offline: ejemplo reproducible de adaptador fusionado y cuantizacion GGUF de 1,9 GB en hardware de consumo.

## Benchmarks y rendimiento

| Evaluacion | Base (SmolLM3-3B) | Modelo ajustado | Delta |
|---|---|---|---|
| Examen sellado de soldadura y fabricacion (F1 de conjuntos de tokens) | 0,3564 | 0,9547 | +0,5983 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica cifra reportada corresponde a un examen sintetico sellado propio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB en Q4_K_M, mas overhead de contexto y runtime; cifra exacta no disponible.
- GPU recomendadas: no disponibles; el modelo esta disenado para ejecucion offline en hardware convencional, incluida CPU.
- Cabe en GPU de consumo: si, por su tamano de 1,9 GB en Q4_K_M cabe en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060 6 GB o superiores) y en muchas configuraciones solo CPU.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run ambitionmagician/drbrentallenjensen-welding-fabrication`) y cualquier runner compatible con GGUF; compatible con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-welding-fabrication | 3,075 M | no disponible | Especialista en soldadura, GGUF Q4_K_M | Apache-2.0 | Hugging Face, Ollama |
| SmolLM3-3B (base) | 3,075 M | no disponible en la informacion | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| Otros especialistas GGUF de 3B | no disponible | no disponible | Dominio concreto | variable | no disponible |

No hay datos de contexto, benchmarks comparativos ni alternativas equivalentes de dominio publicadas en la informacion disponible.

## Limitaciones y advertencias

- Entrenamiento sintetico y plantillado: la mejora de F1 demuestra aprendizaje sobre esa distribucion, no dominio real del oficio de soldadura.
- Riesgo de alucinacion: el autor admite que el modelo puede ser fluido y equivocado; cualquier dato critico para seguridad o carga debe verificarse con fuentes primarias.
- Solo ingles: no hay soporte multilingue.
- Uso educativo o como ayuda de estudio: no sustituye formacion reglada, EPI, ventilacion ni procedimientos de trabajo en caliente.
- Longitud de contexto no documentada, lo que limita planificar conversaciones largas o documentos extensos.
- Licencia Apache-2.0 permite uso comercial, pero el contenido tecnico generado no debe tratarse como especificacion de ingenieria vinculante sin revision humana.
- No hay soporte documentado de tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-welding-fabrication
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-welding-fabrication
- Kits de apoyo del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B

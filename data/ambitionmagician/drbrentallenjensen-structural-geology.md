# ambitionmagician/drbrentallenjensen-structural-geology

## Resumen

El modelo `ambitionmagician/drbrentallenjensen-structural-geology` es una adaptacion especializada de HuggingFaceTB/SmolLM3-3B orientada a geologia estructural, publicada por el autor independiente ambitionmagician (Dr. Brent Allen Jensen, Radical Blueprinting Research). Se distribuye como un unico archivo GGUF cuantizado en Q4_K_M de aproximadamente 1,9 GB, disenado para ejecutarse en hardware convencional sin acceso a la nube ni registro.

El modelo resuelve consultas sobre mecanismos de deformacion, cartografia estructural, analisis de esfuerzos y lectura de mapas geologicos. Se presenta como una demo gratuita y complementaria a un "Pro kit" de pago, y esta pensado como apoyo de estudio: explicar conceptos, comparar opciones, resolver ejemplos y formular preguntas de repaso.

Su relevancia es mas practica que tecnica: cubre el nicho de especialistas de dominio compactos, ligeros y offline, ejecutables incluso en un portatil. El autor declara una mejora de +0,6720 en F1 de conjunto de tokens sobre el modelo base en un examen de geologia estructural retenido, aunque advierte que se trata de ejercicios en distribucion y no de una garantia de precision en campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con atencion lineal, heredada de SmolLM3-3B (no disponible en detalle en la tarjeta del modelo) |
| Parametros totales | 3.075.098.624 (~3,08 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la configuracion del modelo base SmolLM3-3B; no se especifica) |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 1,9 GB, compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB.SmolLM3-3B, un transformer decodificador de 3.075.098.624 parametros que emplea atencion lineal. Sobre esta base, el autor ha integrado un adaptador especializado en geologia estructural (adaptador tipo LoRA/PEFT, segun la descripcion de "specialist adapter merged in") y a continuacion ha cuantizado el resultado a GGUF Q4_K_M. No se detallan en la informacion disponible el tamano o rango del adaptador, el dataset de ajuste, la composicion del corpus ni si se aplicaron etapas de RLHF o DPO.

La unica metrica de entrenamiento publicada es la "sealed exam receipt": un delta de +0,6720 de F1 medio de conjunto de tokens sobre el modelo base en un examen de geologia estructural retenido por el autor, compuesto por "templated in-distribution drills". El propio autor matiza que una puntuacion en ejercicios de tipo plantilla no equivale a una garantia de rendimiento en aplicaciones de campo.

## Capacidades

- Generacion de texto en ingles para explicaciones conceptuales sobre geologia estructural (fallas, pliegues, deformacion, analisis de tensiones y deformacion).
- Apoyo en lectura e interpretacion de mapas geologicos y secciones transversales.
- Comparacion de opciones y explicaciones simplificadas de conceptos.
- Resolucion de ejemplos paso a paso y generacion de material de estudio (preguntas, quizzes de repaso).
- Formato conversacional, compatible con endpoints y con el atributo `conversational`.
- Ejecucion totalmente offline en hardware convencional.
- Soporte de tool calling y agentes multi-paso: no disponible (no se declara en la informacion proporcionada).
- Capacidad multimodal (vision, audio) y modo de razonamiento explicito: no disponible.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Estudio universitario de geologia estructural: el modelo puede actuar como companero de estudio explicando fallas, pliegues y regimenes de deformacion, y generando preguntas de repaso para preparar examenes.
- Interpretacion preliminar de mapas y secciones geologicas: uso para solicitar una lectura inicial de un mapa o una seccion describiendo estructuras plausibles, siempre verificando despues con fuentes primarias.
- Trabajo de campo sin conexion: al ejecutarse en local con Ollama o llama.cpp, permite consultas sobre terminologia y conceptos en zonas sin cobertura.
- Generacion de preguntas para consultar a un especialista: el modelo ayuda a redactar preguntas concretas y bien formuladas antes de una reunion con un geologo profesional.
- Material de repaso y documentacion de ejercicios: produccion de resumenes de conceptos y ejemplos resueltos para cursos o talleres introductorios.
- Prototipado de asistentes de nicho: sirve como prueba de concepto para evaluar un asistente especializado de 3B en local antes de invertir en un modelo mayor o en una solucion cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica publicada por el autor es el delta de F1 de conjunto de tokens sobre el modelo base en su propio examen retenido de geologia estructural:

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Examen de geologia estructural del autor (retenido, drills en distribucion) | Delta F1 medio de conjunto de tokens frente a SmolLM3-3B | +0,6720 |

No se han publicado valores de MMLU, HumanEval, GSM8K ni comparativas contra modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2-2,5 GB con GGUF Q4_K_M (1,9 GB de pesos mas margen de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; suficiente con RTX 3050/4060 o superiores. Tambien puede ejecutarse en CPU.
- Compatibilidad con GPU de consumo: si, cabe en practicamente cualquier GPU de consumo de los ultimos anos (incluso integradas con memoria compartida), asi como en Mac con Apple Silicon.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-structural-geology`) y cualquier runner compatible con llama.cpp; etiquetado como `endpoints_compatible` en el Hub.
- Latencia y throughput estimados: no disponibles (no se han publicado datos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-structural-geology | 3,08 B | No disponible | Ingles | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B (modelo base) | 3,08 B | No disponible | Ingles (y otros, segun el modelo base) | Apache-2.0 | Hugging Face |
| Especialistas de nicho GGUF de 3B (categoria generica) | ~1-4 B | No disponible | Ingles | Variable | Hugging Face / Ollama |

La comparativa estricta con otros especialistas del mismo nicho no esta disponible en la informacion proporcionada; la unica referencia solida es el modelo base SmolLM3-3B, sobre el que este modelo aplica el adaptador especializado y la cuantizacion Q4_K_M.

## Limitaciones y advertencias

- El autor advierte explicitamente de que es un "small demo model" que puede ser fluido y estar equivocado; recomienda verificar todo dato relevante con fuentes primarias.
- Riesgo de alucinacion alto en un modelo de 3B especializado: no debe usarse como sustituto de juicio profesional, normativa vigente ni procedimientos de obra o campana.
- Los resultados de evaluacion proceden de ejercicios plantilla en distribucion; no garantizan precision en problemas reales de campo.
- Solo soporta ingles; no hay soporte multilingue declarado, por lo que no es adecuado para respuestas en castellano sin evaluacion previa.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original en punto flotante; puede degradar tareas de razonamiento complejo.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de sus condiciones; no obstante, el modelo se presenta como demo de un "Pro kit" de pago, lo que conviene tener en cuenta si se planea redistribuir o empaquetar.
- La informacion de contexto maximo no esta declarada en la tarjeta, lo que dificulta planificar aplicaciones que dependan de ventanas largas.
- No hay soporte declarado de tool calling ni de agentes, por lo que no es apto para pipelines automatizados que requieran invocacion de herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-structural-geology
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-structural-geology
- Pro kit (Gumroad): https://drbrentallenjensen.gumroad.com/l/ripgu
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B

# ambitionmagician/drbrentallenjensen-sedimentary-stratigraphy

## Resumen

El modelo `drbrentallenjensen-sedimentary-stratigraphy` es un ajuste fino (fine-tuning) de SmolLM2-1.7B desarrollado por ambitionmagician (Radical Blueprinting Research, atribuido a Dr. Brent Allen Jensen) y especializado en estratigrafía sedimentaria. Responde preguntas sobre formaciones geológicas, sucesiones estratigráficas, correlaciones, discordancias, facies, litología, tiempo geológico, secciones tipo y cartografía geológica. Se distribuye como cuantización GGUF Q4_K_M de aproximadamente 1,1 GB, lo que permite ejecutarlo completamente offline en hardware convencional.

El modelo parte de los 1.711.376.384 parámetros de SmolLM2-1.7B y se presenta como una demo o versión inicial de un especialista de dominio, con una versión Pro anunciada por el autor. Su relevancia radica en que demuestra un caso de ajuste fino vertical muy acotado: el autor publica una evaluación de 65 preguntas de estratigrafía mantenidas fuera del entrenamiento con F1 por conjuntos de tokens, en la que el modelo especializado obtiene 0,2393 frente a 0,1123 del modelo base, una mejora de +0,1270 con intervalo de confianza bootstrap del 95 % de [+0,0850, +0,1697].

La ficha se basa exclusivamente en los metadatos del Hub y en la model card pública; no hay información sobre el procedimiento de entrenamiento, la composición del dataset ni hiperparámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: SmolLM2-1.7B, transformer decoder-only) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en la informacion disponible) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo mas alla de su base: SmolLM2-1.7B de HuggingFaceTB, un transformer decoder-only de 1.711.376.384 parametros. No se especifican numero de capas, dimensiones ocultas, mecanismo de atencion ni longitud de contexto del modelo base en los datos proporcionados.

Tampoco se documentan los datos de entrenamiento del ajuste fino: no se indica el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO o SFT supervisado. La model card si declara que el conocimiento esta fundamentado en textos de dominio publico de estratigrafia: Grabau, *Principles of Stratigraphy* (1913); Miller, *An Introduction to Historical Geology* (1916); y Marr, *The Principles of Stratigraphical Geology* (1898). El formato de prompt indicado es `Instruction: <pregunta>` seguido de `Response:`.

## Capacidades

- Generacion de texto en ingles especializada en estratigrafia sedimentaria.
- Respuesta a preguntas sobre formaciones geologicas y su sucesion estratigrafica.
- Correlacion estratigrafica, discordancias (incluida la discordancia angular), facies y litologia.
- Tiempo geologico, secciones tipo y cartografia geologica.
- Respuestas concisas, de pocas frases, segun la model card.
- Ejecucion completamente offline en hardware convencional (~1,1 GB en GGUF Q4_K_M).
- Compatible con endpoints (tag `endpoints_compatible`) y con Ollama.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Consulta rapida de terminologia estratigrafica: un estudiante o tecnico formula preguntas del tipo "que es una discordancia angular" y obtiene una definicion breve en pocas frases, adecuada porque el modelo esta ajustado sobre textos clasicos de estratigrafia.
- Apoyo a la docencia en geologia historica: el modelo puede usarse como asistente de repaso offline en aulas o laboratorios sin conexion, dado que el paquete GGUF de ~1,1 GB cabe en equipos modestos.
- Primer borrador de descripciones de sucesiones y facies: como punto de partida para redactar notas de campo o material didactico, siempre con verificacion posterior contra publicaciones de los servicios geologicos.
- Sistemas de consulta offline en entornos sin red: despliegue con Ollama (`ollama run ambitionmagician/drbrentallenjensen-sedimentary-stratigraphy`) en portatiles o estaciones de trabajo de campo.
- Prototipado de asistentes de dominio acotado: sirve como referencia para evaluar tecnicas de ajuste fino vertical sobre modelos pequenos, gracias a la evaluacion publicada con F1 por conjuntos de tokens sobre 65 preguntas reservadas.
- Filtrado y clasificacion de preguntas geologicas: integrado en un pipeline de texto en ingles para enrutar consultas relacionadas con estratigrafia sedimentaria hacia el especialista.
- Base para experimentos de cuantizacion y despliegue en CPU: el formato GGUF Q4_K_M permite medir latencia y throughput en hardware consumer como referencia de despliegue.

## Benchmarks y rendimiento

La model card publica una evaluacion propia de 65 preguntas de estratigrafia reservadas, con decodificacion greedy y F1 por conjuntos de tokens, usando el mismo evaluador para ambos modelos:

| Modelo | F1 medio |
|---|---|
| Base (SmolLM2-1.7B) | 0,1123 |
| Sedimentary Stratigraphy Specialist | 0,2393 |

La mejora es de +0,1270 frente a un umbral preestablecido de +0,05, con intervalo de confianza bootstrap por pares del 95 % de [+0,0850, +0,1697], marcado como PASS. De las 65 filas del examen, 50 mejoraron y 12 empeoraron. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para la cuantizacion GGUF Q4_K_M, segun el tamano del repositorio; el modelo cabe en GPU consumer de gama baja y en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 2-4 GB de VRAM disponible es suficiente para Q4_K_M, aunque no hay datos publicados de rendimiento por GPU.
- Cabe en GPU consumer: si, al tratarse de un modelo de 1,7 mil millones de parametros en Q4_K_M.
- Opciones de despliegue: Ollama (comando documentado en la model card), llama.cpp y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-sedimentary-stratigraphy | 1,7B | no disponible | F1 0,2393 en examen propio de 65 preguntas | Apache-2.0 | Hugging Face y Ollama |
| SmolLM2-1.7B (modelo base) | 1,7B | no disponible en la informacion proporcionada | F1 0,1123 en el mismo examen | Apache-2.0 (segun el modelo base referenciado) | Hugging Face |
| Otros especialistas de dominio de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente a su modelo base; no se dispone de datos de otros especialistas de geologia o estratigrafia para contrastar.

## Limitaciones y advertencias

- Es una demo o modelo inicial; el autor anuncia una version Pro mas potente, lo que implica que esta version no es la definitiva.
- El conocimiento procede de textos clasicos de dominio publico (1898-1916): la terminologia, los nombres de formaciones y las correlaciones siguen esas fuentes y pueden diferir de las revisiones actuales de los servicios geologicos y del uso moderno de estratigrafia secuencial.
- No es un modelo de datos de formaciones modernas; el autor recomienda verificar cualquier dato critico contra publicaciones actuales antes de un uso profesional.
- Riesgo de alucinacion: no se documenta tasa de alucinacion; el propio autor lo describe como ayuda de estudio y referencia, no como fuente fiable para decisiones profesionales.
- Solo soporta ingles (`language: en`); no se documenta soporte multilingue.
- La evaluacion publicada es pequena (65 preguntas) y con una metrica propia (F1 por conjuntos de tokens), no comparable directamente con benchmarks estandar.
- No se documentan sesgos especificos, pero al entrenarse sobre textos de principios del siglo XX puede heredar terminologia y marcos conceptuales obsoletos.
- Licencia Apache-2.0: permite uso comercial, pero al ser un ajuste fino de SmolLM2-1.7B conviene revisar las condiciones del modelo base.
- La longitud de contexto no esta documentada, lo que limita la planificacion de casos de uso con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-sedimentary-stratigraphy
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-sedimentary-stratigraphy
- Starter kit en Gumroad: https://drbrentallenjensen.gumroad.com/l/zhsakl
- Pro kit en Gumroad: https://drbrentallenjensen.gumroad.com/l/wejnuf

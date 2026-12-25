# ambitionmagician/drbrentallenjensen-ethics-expert

## Resumen

Ethics Expert es un modelo de lenguaje especializado publicado por el usuario `ambitionmagician` (atribuido en la model card a Dr. Brent Allen Jensen, de Radical Blueprinting Research) y construido mediante un ajuste fino LoRA sobre HuggingFaceTB/SmolLM2-1.7B. Su cometido es responder preguntas y evaluar escenarios practicos sobre las normas de etica de los empleados federales de Estados Unidos: regalos, conflictos de interes, empleo externo, restricciones posteriores al servicio publico, declaraciones financieras y la Hatch Act.

El modelo es relevante ahora por su enfoque extremadamente acotado y verificable: frente a modelos generalistas que responden de forma vaga sobre normativa administrativa, aqui se publica una metrica de evaluacion sellada (token-set F1 sobre 74 preguntas reservadas) que documenta una mejora medible sobre el modelo base. Es, por tanto, un ejemplo de "modelo especialista" de bajo coste computacional, distribuido en formato GGUF cuantizado y ejecutable en hardware de consumo.

Con 1.711.376.384 parametros (1,7 mil millones) y un repositorio de 1,1 GB en formato GGUF Q4_K_M, el modelo esta pensado para despliegue local ligero, no para cargas de trabajo generalistas ni para razonamiento de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-1.7B; sin detalles adicionales en la informacion disponible) |
| Parametros totales | 1.711.376.384 (1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (`en` en la model card; metadatos del Hub sin idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB.SmolLM2-1.7B, un transformer decoder-only de 1,7 mil millones de parametros, y se ajusta mediante LoRA con rango 8 que posteriormente se fusiona (merge) en los pesos base. No se documentan cambios estructurales sobre la arquitectura original, ni datos sobre longitudes de contexto de entrenamiento, funcion de perdida o tecnicas de alineacion como RLHF o DPO.

El conjunto de entrenamiento consta de 560 filas de pares pregunta/respuesta extraidos de fuentes publicas del gobierno de Estados Unidos: guias de la Office of Government Ethics (OGE), 5 CFR Part 2635 y explicaciones de la Hatch Act de OGE/OSC. La model card indica que los temas reservados para examen se excluyeron por construccion, de modo que la evaluacion no comparte sujetos con el entrenamiento. El formato de prompt empleado es `Instruction: <pregunta>` seguido de `Response: <respuesta>`, y en Ollama el modelo se publica con el nombre comercial Federal Conduct Expert porque el registro de Ollama no admite "ethics" en el identificador.

## Capacidades

- Generacion de texto en ingles con formato instruccion/respuesta (`Instruction:` / `Response:`).
- Respuesta a preguntas factuales sobre normativa federal de etica: regalos, conflictos de interes, empleo externo, actividad politica (Hatch Act) y divulgacion financiera.
- Evaluacion de escenarios practicos contrastandolos con las reglas aprendidas.
- Ajuste ligero de bajo coste: inferible en CPU o en GPU de gama media gracias al GGUF Q4_K_M.
- Sin capacidades de tool calling / function calling documentadas.
- Sin modo agente, razonamiento multi-paso, vision, audio ni modo de pensamiento documentados.
- Multilingue: no; la model card declara unicamente ingles.
- No se documenta generacion de codigo ni capacidades matematicas.

## Casos de uso

- Formacion basica de empleados federales: el modelo puede redactar respuestas explicativas en lenguaje claro sobre prohibiciones de regalos o conflictos de interes, usando preguntas en formato `Instruction:`; su tamano reducido permite integrarlo en una intranet.
- Triage de consultas eticas en un servicio de soporte interno: el modelo puede clasificar y responder preguntas recurrentes antes de escalarlas a un asesor de etica, ahorrando tiempo del equipo especializado.
- Simulador de examen de formacion: con el formato question/answer de la model card, el modelo puede banquear preguntas y respuestas de practica, y la metrica de F1 sobre preguntas reservadas sugiere utilidad como material raw de evaluacion.
- Generacion de borradores de guias y FAQ: a partir de escenarios típicos de una agencia, el modelo puede producir bocetos de respuestas que despues revisa un asesor legal.
- Deteccion preliminar de escenarios problematicos en revisiones de declaraciones o solicitudes: p. ej. un escenario de "me ofrecen una cena de 40 dolares por un proveedor" puede evaluarse contra la regla aprendida de aceptacion de regalos (verificando siempre la fuente normativa).
- Despliegue embebido y offline: su formato GGUF Q4_K_M y sus 1,7 B de parametros permiten ejecutarlo en un portatil sin conexion mediante Ollama, util para consultas en campo o entornos con restricciones de red.
- Evaluacion comparativa de investigacion: el modelo sirve como caso de estudio reproducible de fine-tuning LoRA con evaluacion sellada sobre un dominio regulatorio estrecho.

## Benchmarks y rendimiento

La model card publica una unica evaluacion: 74 preguntas y escenarios de etica reservados, con token-set F1 y decodificacion greedy.

| Modelo | Mean F1 |
|---|---|
| Base (SmolLM2-1.7B) | 0,2411 |
| Ethics Expert (checkpoint-150) | 0,3226 |

La ganancia es de +0,0816 frente a un umbral preestablecido de +0,05, marcado como "PASS" por el autor. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,1-1,3 GB en Q4_K_M (el archivo pesa 1,1 GB); en FP16 la estimacion seria de unos 3,4 GB por pesos, no cuantizado no disponible en el repositorio.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM para Q4_K_M; tarjetas de consumo como GTX 1650, RTX 3050, RTX 4060 o integradas con memoria unificada suficiente son validas. Para FP16, una RTX 3060 o superior seria suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquiera con 2 GB o mas de VRAM; tambien es viable en CPU con llama.cpp u Ollama.
- Opciones de despliegue: Ollama (`ambitionmagician/drbrentallenjensen-federal-conduct-expert`), llama.cpp (compatible con GGUF), y cualquier runtime compatible con el endpoint estandar (`endpoints_compatible` en las etiquetas). vLLM y TGI no estan documentados para este formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ethics Expert (este modelo) | 1,7 B | No disponible | F1 0,3226 en 74 preguntas de etica (holdout) | Apache-2.0 | GGUF en HF y Ollama |
| SmolLM2-1.7B (base) | 1,7 B | No disponible en esta ficha | F1 0,2411 en el mismo holdout | Apache-2.0 | HF, GGUF y Ollama |
| Modelos generalistas de 1-2 B (p. ej. Qwen3-1.7B o Llama-3.2-1B) | 1-2 B | No disponible | No comparable: sin evaluacion en este dominio | Segun el modelo | HF y Ollama |

La comparacion natural es con el modelo base, del que este es una derivacion: mejora el F1 en dominio pero hereda sus limitaciones generalistas. Frente a modelos generalistas de la misma escala, el valora diferencial es la especializacion en normativa federal estadounidense, a costa de estrechar su utilidad fuera del dominio.

## Limitaciones y advertencias

- No es asesoramiento legal: la model card insiste en que el modelo explica las reglas aprendidas y debe validarse cualquier cita contra la version vigente del eCFR antes de actuar.
- No conoce normativas suplementarias de cada agencia; las preguntas con consecuencias reales deben dirigirse al asesor de etica de la agencia o a la OGE.
- Entrenamiento muy pequeno (560 filas): el riesgo de alucinacion en citations y numeros de seccion es alto, y la specializacion es superficial.
- Sesgos conocidos: no se documentan; el sesgo del conjunto de datos (regulacion federal de EE. UU.) limita la aplicabilidad a otros marcos normativos.
- Idiomas: solo ingles; no hay soporte multilingue.
- Contexto: no disponible; no se puede asumir una ventana larga para documentos extensos.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y mantenimiento de avisos; el modelo base tambien es Apache-2.0.
- Evaluacion limitada a F1 con decodificacion greedy en 74 preguntas: no hay evaluacion de seguridad, de robustez adversarial ni de uitilidad a lo largo de conversaciones multi-turno.
- Uso en produccion: desaconsejado como autoridad final; adecuado solo como apoyo informativo o material de formacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-ethics-expert
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Ollama: `ollama run ambitionmagician/drbrentallenjensen-federal-conduct-expert`
- Kit complementario (biblioteca fuente y ejecutor offline): https://drbrentallenjensen.gumroad.com/l/kopkyd
- Office of Government Ethics: https://www.oge.gov (fuentes citadas en la model card; no enlazadas explicitamente)
- 5 CFR Part 2635: https://www.ecfr.gov/current/title-5/part-2635 (fuente citada en la model card; no enlazada explicitamente)

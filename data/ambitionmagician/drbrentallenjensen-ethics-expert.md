# ambitionmagician/drbrentallenjensen-ethics-expert

## Resumen

Ethics Expert es un ajuste fino de tipo LoRA (rango 8, fusionado en los pesos base) sobre el modelo SmolLM2-1.7B de Hugging Face, desarrollado por Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. Su proposito es responder preguntas sobre las normas de etica del empleo federal estadounidense: regalos, conflictos de interes, empleo externo, restricciones posteriores al servicio publico, declaraciones financieras y la Hatch Act, ademas de evaluar escenarios practicos contra esas reglas.

El modelo es de tamano reducido (1.711.376.384 parametros, 1,7 mil millones) y se distribuye principalmente como archivo GGUF con cuantizacion Q4_K_M, lo que lo hace ejecutable en hardware de consumo. El entrenamiento se realizo sobre 560 pares pregunta/respuesta extraidos de fuentes publicas del Gobierno de EE. UU. (guias de la Office of Government Ethics, 5 CFR Part 2635 y explicaciones de la Hatch Act de OGE/OSC), con un formato fijo de instruccion y respuesta.

Su relevancia es acotada y muy especializada: no compite en capacidades generales, sino que demuestra un ajuste fino de dominio sobre una base pequena con un protocolo de evaluacion cerrado (74 preguntas retenidas, F1 por conjuntos de tokens) y una mejora medible de +0.0816 sobre la base. Es un ejemplo de especializacion vertical con recursos minimos, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM2-1.7B); ajuste LoRA r8 fusionado |
| Parametros totales | 1.711.376.384 (1,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de SmolLM2-1.7B; no confirmada en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el resto de variantes no disponible |
| Idiomas soportados | no disponible (la model card no lo declara; el contenido de entrenamiento es en ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (`drbrentallenjensen-ethics-expert-Q4_K_M.gguf`); repo de 1,1 GB |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer decoder-only de 1,7 mil millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA de rango 8, posteriormente fusionado en los pesos del modelo base, de modo que la inferencia no requiere adaptadores separados. El formato de entrenamiento es estricto: `Instruction: <question>` seguido de `Response: <answer>`.

El corpus de entrenamiento consta de 560 filas de pregunta/respuesta extraidas de fuentes de dominio publico del Gobierno federal estadounidense: guias de la Office of Government Ethics, el reglamento 5 CFR Part 2635 y la explicacion de la Hatch Act segun OGE y OSC. La model card indica que los temas reservados para el examen se excluyeron por construccion del conjunto de entrenamiento, lo que permite una evaluacion de retencion limpia. No se documentan fases de RLHF ni DPO, ni el numero de tokens de entrenamiento mas alla de las 560 filas citadas.

## Capacidades

- Respuesta a preguntas sobre normas de etica del empleo federal de EE. UU.: regalos, conflictos de interes, empleo externo, restricciones posteriores al servicio y declaraciones financieras.
- Evaluacion de escenarios practicos contra el marco normativo aprendido (5 CFR Part 2635, Hatch Act).
- Explicacion de la Hatch Act en la formulacion de OGE/OSC.
- Formato de instruccion fijo (`Instruction:` / `Response:`) para integracion en pipelines simples.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue; el material de entrenamiento es en ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Consulta interna de normas de etica federal: un empleado federal puede plantear un escenario concreto (por ejemplo, aceptar un regalo de un contratista) y obtener una explicacion de la regla aplicable segun el material de OGE, con la advertencia de verificar la cita en el eCFR vigente.
- Formacion y onboarding de personal publico: el modelo sirve como generador de preguntas y respuestas de practica sobre conflictos de interes y empleo externo, a partir de los 560 pares de entrenamiento y su dominio acotado.
- Triaje previo en oficinas de etica: clasificacion inicial de consultas entrantes por area normativa (regalos, Hatch Act, declaraciones) antes de derivarlas a un oficial de etica, reduciendo el tiempo de encaminamiento.
- Redaccion de borradores explicativos: generacion de resumenes de una norma concreta para material interno de formacion, siempre con revision humana y contraste contra la fuente oficial.
- Despliegue local y offline: al distribuirse como GGUF Q4_K_M de aproximadamente 1,1 GB, puede ejecutarse en un portatil sin conexion, lo que encaja en entornos con requisitos de confidencialidad sobre las consultas.
- Evaluacion comparativa de ajustes finos de dominio: el protocolo de examen cerrado (74 preguntas retenidas, F1 por conjuntos de tokens) sirve como plantilla reproducible para medir especializaciones sobre bases pequenas.
- Demostraciones educativas sobre LoRA: el modelo ilustra como un ajuste de rango 8 sobre una base de 1,7 B produce una mejora medible en un dominio estrecho con un corpus de 560 ejemplos.

## Benchmarks y rendimiento

La model card reporta un unico resultado, medido como F1 por conjuntos de tokens con decodificacion greedy sobre 74 preguntas y escenarios de etica retenidos:

| Modelo | F1 medio |
|---|---|
| Base (SmolLM2-1.7B) | 0.2411 |
| Ethics Expert (checkpoint-150) | 0.3226 |

La mejora es de +0.0816 frente a un umbral de aprobado preestablecido de +0.05, que el autor califica como PASS. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para el archivo GGUF Q4_K_M, mas el overhead de contexto de la runtime; en la practica, entre 2 y 4 GB de memoria total segun longitud de contexto y backend.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM; tambien funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en tarjetas de gama baja y media (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y en Apple Silicon mediante Metal.
- Opciones de despliegue: llama.cpp, Ollama (publicado como Federal Conduct Expert en `ambitionmagician/drbrentallenjensen-federal-conduct-expert`), y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera inferencia interactiva en CPU moderna y muy rapida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ethics Expert (este modelo) | 1,7 B | no disponible | Etica federal de EE. UU. (LoRA sobre SmolLM2) | no disponible | GGUF en HF y Ollama |
| SmolLM2-1.7B (base) | 1,7 B | no disponible en esta ficha | Proposito general | no disponible en esta ficha | HF |
| Alternativas especializadas en dominio legal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables de la misma categoria (especialistas en etica federal) en la informacion proporcionada. La comparacion mas directa y documentada es contra su propia base, SmolLM2-1.7B, con la mejora de F1 descrita en la seccion de benchmarks.

## Limitaciones y advertencias

- El propio autor advierte que el modelo ofrece orientacion, no asesoramiento legal, y que no conoce las regulaciones suplementarias de cada agencia.
- Las citas normativas deben verificarse contra el eCFR vigente antes de actuar sobre ellas; el corpus de entrenamiento es estatico y puede quedar desactualizado.
- Las preguntas de etica con consecuencias reales deben remitirse al oficial de etica de la agencia o a la Office of Government Ethics.
- Riesgo de alucinacion: al ser un ajuste sobre una base de 1,7 B con solo 560 ejemplos, es probable que genere citas o interpretaciones incorrectas fuera del dominio estrictamente cubierto.
- Sesgos conocidos: no documentados en la model card; el corpus es exclusivamente de fuentes oficiales estadounidenses, lo que limita la perspectiva a ese marco normativo.
- Limitaciones de idioma: el entrenamiento y el material de referencia son en ingles; no se declara soporte de otros idiomas.
- Restricciones de licencia para uso comercial: la licencia no esta declarada en la informacion disponible, por lo que debe consultarse antes de cualquier uso en produccion.
- El modelo no sustituye la revision humana en contextos de cumplimiento normativo; su uso en produccion exige validacion por expertos.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-ethics-expert
- Modelo en Ollama (Federal Conduct Expert): https://ollama.com/ambitionmagician/drbrentallenjensen-federal-conduct-expert
- Kit complementario (biblioteca de fuentes y runner offline): https://drbrentallenjensen.gumroad.com/l/kopkyd
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B

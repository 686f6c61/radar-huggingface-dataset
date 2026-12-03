# ambitionmagician/drbrentallenjensen-leather

## Resumen

drbrentallenjensen-leather es un ajuste fino (fine-tune) de tipo LoRA sobre Qwen2.5-1.5B-Instruct, publicado por el autor ambitionmagician bajo la linea de investigacion "Radical Blueprinting Research" atribuida a Brent Allen Jensen. El modelo esta especializado en un dominio muy concreto: la encuadernacion historica de cuero y la encuadernacion de biblioteca, a partir de tres libros de dominio publico de principios del siglo XX (Hulme, 1905; Dana, 1906; Coutts y Stephen, 1910). Resuelve el problema de recuperar y estructurar conocimiento tecnico de oficios antiguos que no esta bien representado en los corpus generalistas.

El modelo se distribuye unicamente en formato GGUF, con un tamano de repositorio de 1,0 GB, y esta pensado para ejecutarse localmente mediante Ollama. Su base Qwen2.5-1.5B-Instruct aporta la capacidad conversacional y el soporte de instrucciones; el ajuste LoRA (q/v, r8, alpha 16) sobre 131.367 palabras de literatura de encuadernacion desplaza el estilo de respuesta hacia formulaciones mucho mas breves y directas. Segun la model card, la longitud media de respuesta en el conjunto de examen cae de unos 690 caracteres a unos 120.

Es relevante ahora como ejemplo de "especialista de nicho" de bajo coste: un modelo pequeno, con licencia Apache 2.0 y entrenado con una metodologia de evaluacion declarada (examen sellado con el 15% final de cada libro reservado antes del entrenamiento). No obstante, conviene tratarlo como un experimento de dominio acotado, no como un asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-1.5B-Instruct), ajuste LoRA sobre capas q/v (r8, alpha 16) |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (el repo es GGUF; no se detallan los niveles incluidos) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,54 mil millones de parametros. Sobre esa base se aplica un ajuste fino LoRA limitado a las proyecciones q/v, con rango 8 y alpha 16. El entrenamiento consistio en 223 actualizaciones (steps) sobre un corpus de 131.367 palabras extraidas de tres obras verificadas de dominio publico: *Leather for Libraries* (E. Wyndham Hulme y colaboradores, 1905), *Notes on Bookbinding for Libraries* (John Cotton Dana, 1906) y *Manual of Library Bookbinding, Practical and Historical* (Henry T. Coutts y Geo. A. Stephen, 1910).

No se menciona el uso de RLHF ni DPO, ni se detalla la composicion exacta del dataset mas alla de las tres fuentes y su recuento de palabras. La innovacion metodologica destacable no esta en la arquitectura sino en la evaluacion: el examen se "sello" reservando el ultimo 15% de cada libro fuente antes de iniciar el entrenamiento, de modo que ninguna pregunta de evaluacion estuviera presente en los datos de entrenamiento. La model card afirma cero fuga de datos verificada. No se describen tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles sobre encuadernacion de cuero y de biblioteca.
- Respuesta a preguntas sobre seleccion y prueba de cueros, curtido y deterioro, cosido y "forwarding", estructuras de encuadernacion y reparacion.
- Conocimiento de practicas y especificaciones de encuadernacion de biblioteca de principios del siglo XX.
- Uso de terminologia arcaica de taller ("archaic terms"), con mejora medida en el examen (F1 de 0,166 a 0,304 en esa categoria).
- Respuestas cuantitativas sobre materiales y procesos (categoria "quantities", F1 de 0,165 a 0,277).
- Estilo de respuesta notablemente mas conciso que el modelo base (aprox. 120 caracteres frente a 690).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Consulta de referencia para conservadores y encuadernadores: el modelo responde preguntas sobre seleccion de cuero y tecnicas historicas de encuadernacion, apoyandose en las tres obras fuente y en su terminologia de epoca.
- Digitalizacion y catalogacion de fondos antiguos: ayuda a interpretar terminos de taller y descripciones de encuadernacion en registros bibliograficos historicos, gracias a su mejora en terminologia arcaica.
- Apoyo a la ensenanza de oficios historicos: sirve como asistente de consulta en talleres o cursos sobre practicas de encuadernacion de biblioteca, con respuestas breves y directas.
- Generacion de glosarios tecnicos: puede producir definiciones de vocabulario de encuadernacion y curtido a partir del corpus historico, util para crear material didactico.
- Prototipado de asistentes de nicho en local: al ser un GGUF de 1,0 GB ejecutable con Ollama, sirve para probar flujos de asistente especializado en hardware modesto antes de escalar a modelos mayores.
- Investigacion sobre ajuste fino con datos escasos: como caso de estudio reproducible de LoRA sobre un corpus pequeno y con evaluacion sellada, util para quienes disenan especialistas de dominio.
- Filtrado y anotacion de textos historicos: puede reformular pasajes de las obras fuente en respuestas concisas, ayudando a extraer procedimientos y especificaciones de manuales antiguos.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del examen sellado de 50 preguntas descrito en la model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica (examen sellado, 50 preguntas) | Modelo base | Modelo ajustado |
|---|---|---|
| F1 global | 0,149 | 0,251 |
| F1 en categoria "process" | 0,133 | 0,262 |
| F1 en "archaic terms" | 0,166 | 0,304 |
| F1 en "quantities" | 0,165 | 0,277 |
| Comparacion cara a cara | — | 38 victorias, 10 derrotas, 2 empates |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 1,54 B en GGUF, las cuantizaciones tipicas de 4 bits ocupan del orden de 1 GB, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas en la informacion proporcionada; por tamano, cualquier GPU consumer reciente (por ejemplo, serie RTX 30/40) es suficiente, y tambien es viable en CPU.
- Cabe en GPU de consumo: si, dado el tamano del repositorio (1,0 GB) y el numero de parametros.
- Opciones de despliegue: Ollama (comando indicado en la model card: `ollama run ambitionmagician/drbrentallenjensen-leather`); al ser GGUF, tambien es compatible con llama.cpp y otros runners GGUF, aunque no se confirman explicitamente en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-leather | 1,54 B | no disponible | Especialista en cuero y encuadernacion historica (GGUF) | apache-2.0 | Hugging Face / Ollama |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54 B | no disponible | Asistente generalista | apache-2.0 | Hugging Face |
| drbrentallenjensen-woodwork (Forgotten Crafts #1) | no disponible | no disponible | Especialista en carpinteria historica | no disponible | Hugging Face |
| drbrentallenjensen-metalwork (Forgotten Crafts #2) | no disponible | no disponible | Especialista en metalurgia historica | no disponible | Hugging Face |

Los modelos de la misma linea (woodwork, metalwork, sewing, chocolate, candy, old-recipes, chocolate-granite) se mencionan en la model card como companeros de estanteria, pero no se aportan sus especificaciones detalladas.

## Limitaciones y advertencias

- Dominio muy restringido: el conocimiento se limita a tres libros de 1905-1910 sobre cuero y encuadernacion; fuera de ese ambito su fiabilidad es la del modelo base y puede degradarse.
- Solo ingles: no se declara soporte de otros idiomas.
- Riesgo de alucinacion: como todo modelo pequeno ajustado, puede generar detalles plausibles pero incorrectos sobre procesos, medidas o terminos; las respuestas deben verificarse contra las fuentes.
- Advertencia de seguridad explicita: las obras describen practicas con cromo, arsenico, mercurio y colorantes toxicos. El contenido es registro historico, nunca consejo actual; no deben reproducirse esos procedimientos.
- Sesgos: el corpus refleja las practicas y perspectivas de la industria bibliotecaria de principios del siglo XX; puede contener terminologia y supuestos de la epoca no representativos hoy.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre exactitud ni idoneidad; conviene revisar las condiciones del modelo base Qwen2.5-1.5B-Instruct.
- Metodologia de evaluacion limitada: el examen sellado consta de solo 50 preguntas y mide F1 y comparaciones cara a cara, no capacidades generales; no sustituye a benchmarks estandar.
- Longitud de contexto y opciones de cuantizacion no documentadas: hay que verificarlas en el repositorio antes de desplegar en produccion.
- Modelo experimental con pocas descargas (426) y sin "likes": no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-leather
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Ejecucion con Ollama: `ollama run ambitionmagician/drbrentallenjensen-leather`
- Obras fuente citadas (dominio publico): *Leather for Libraries* (Hulme et al., 1905); *Notes on Bookbinding for Libraries* (Dana, 1906); *Manual of Library Bookbinding, Practical and Historical* (Coutts y Stephen, 1910)
- Modelos relacionados de la linea Deep Archives: drbrentallenjensen-woodwork, drbrentallenjensen-metalwork, drbrentallenjensen-sewing, drbrentallenjensen-chocolate, drbrentallenjensen-candy, drbrentallenjensen-old-recipes, drbrentallenjensen-chocolate-granite (en Hugging Face, bajo el mismo autor)

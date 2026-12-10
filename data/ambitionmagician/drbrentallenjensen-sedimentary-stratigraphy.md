# ambitionmagician/drbrentallenjensen-sedimentary-stratigraphy

## Resumen

Sedimentary Stratigraphy Specialist es un ajuste fino (fine-tuning) del modelo base SmolLM2-1.7B de Hugging Face, publicado por el usuario ambitionmagician bajo la marca Radical Blueprinting Research y atribuido a "Dr. Brent Allen Jensen". El modelo esta especializado en responder preguntas de estratigrafia sedimentaria: sucesiones de formaciones, correlacion, discordancias, facies, litologia, tiempo geologico, secciones tipo y cartografia geologica. Se distribuye como un modelo pequeno (aproximadamente 1,1 GB en cuantizacion GGUF Q4_K_M) pensado para ejecutarse completamente offline en hardware convencional.

El modelo se presenta como una demostracion o version "starter" de un producto mayor (una version "Pro" anunciada pero no disponible). Su propuesta de valor se apoya en un examen sellado de 65 preguntas de estratigrafia retenidas, evaluadas con F1 por conjuntos de tokens y decodificacion greedy, en el que el ajuste fino obtiene una F1 media de 0,2393 frente a 0,1123 del modelo base. El conocimiento esta anclado en textos de dominio publico de finales del siglo XIX y principios del XX (Grabau 1913, Miller 1916, Marr 1898), lo que condiciona tanto su terminologia como su vigencia cientifica.

Es relevante principalmente como ejemplo de ajuste fino de bajo coste sobre un modelo de 1,7 mil millones de parametros y como caso de especializacion vertical en un dominio cientifico concreto. No obstante, su adopcion en produccion debe considerar que el conocimiento es historico, que el modelo solo declara soporte de ingles y que su rendimiento absoluto en la tarea evaluada sigue siendo bajo en terminos de F1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B) |
| Parametros totales | 1,7 mil millones (modelo base SmolLM2-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no la especifica; depende del modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 1,1 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF; otros formatos no disponibles |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base SmolLM2-1.7B, un transformer decoder-only de 1,7 mil millones de parametros desarrollado por Hugging Face. La model card no detalla la arquitectura interna ni innovaciones tecnicas propias: el modelo hereda la del base. Tampoco se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset de ajuste fino, ni si se emplearon tecnicas de RLHF o DPO. Lo unico documentado sobre la procedencia del conocimiento es que se fundamenta en textos de estratigrafia de dominio publico: Grabau, *Principles of Stratigraphy* (1913); Miller, *An Introduction to Historical Geology* (1916); y Marr, *The Principles of Stratigraphical Geology* (1898).

La evaluacion reportada sigue un protocolo de examen sellado: 65 preguntas de estratigrafia retenidas, decodificacion greedy, metrica F1 sobre conjuntos de tokens y el mismo evaluador para ambos modelos. El ajuste fino pasa el umbral preestablecido de +0,05 con una ganancia de +0,1270 (IC del 95 % por bootstrap emparejado: [+0,0850, +0,1697]); 50 de las 65 filas del examen mejoran y 12 empeoran. El formato de prompt documentado es `Instruction: <pregunta>` seguido de `Response:`.

## Capacidades

- Generacion de texto especializada en estratigrafia sedimentaria: sucesion de formaciones, correlacion, discordancias, facies, litologia, tiempo geologico, secciones tipo y cartografia geologica.
- Respuestas concisas ("en unas pocas frases", segun la model card).
- Ejecucion completamente offline en hardware convencional mediante GGUF Q4_K_M.
- Integracion sencilla con Ollama mediante el comando documentado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (solo ingles declarado).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Consulta de referencia para estudiantes de geologia: el modelo responde en pocas frases a preguntas sobre discordancias, facies o sucesiones de formaciones, sirviendo como primer punto de consulta offline en un portatil sin conexion.
- Repaso y autoevaluacion academica: con el formato `Instruction: ... / Response:`, un estudiante puede generar respuestas de referencia sobre conceptos clasicos de estratigrafia y contrastarlas con sus apuntes.
- Asistente de campo sin conectividad: al ejecutarse offline con aproximadamente 1,1 GB en GGUF Q4_K_M, puede desplegarse en equipos modestos durante trabajo de campo para resolver dudas terminologicas basicas.
- Prototipado de asistentes verticales en geociencias: sirve como base de bajo coste para equipos que quieran evaluar la viabilidad de un asistente especializado antes de invertir en modelos mayores.
- Docencia y divulgacion: permite generar explicaciones breves de conceptos historicos de estratigrafia (terminologia de Grabau, Miller o Marr) para materiales didacticos, con verificacion posterior.
- Pruebas de integracion en pipelines locales con Ollama: util para validar flujos de inferencia offline en un entorno de desarrollo antes de escalar a modelos mas capaces.
- Referencia historica de terminologia: util para consultar como se empleaban ciertos terminos y correlaciones en la literatura clasica, consciente de que puede diferir de la practica moderna.

## Benchmarks y rendimiento

Examen sellado de 65 preguntas de estratigrafia retenidas, F1 por conjuntos de tokens, decodificacion greedy, mismo evaluador para ambos modelos:

| Modelo | F1 media |
|---|---|
| Base (SmolLM2-1.7B) | 0,1123 |
| Sedimentary Stratigraphy Specialist | 0,2393 |
| Ganancia | +0,1270 (IC 95 % bootstrap emparejado: [+0,0850, +0,1697]) |

Resultado del examen: PASS frente al umbral preestablecido de +0,05. 50 de 65 filas mejoran; 12 empeoran. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en cuantizacion GGUF Q4_K_M, segun la model card.
- GPU recomendadas: no disponibles de forma explicita; por tamano, cualquier GPU consumer con al menos 2 GB de VRAM libre deberia poder alojarlo.
- Cabe en GPU consumer: si, en la mayoria de GPU consumer modernas e incluso en equipos de gama baja, dado el tamano de la cuantizacion.
- Opciones de despliegue: Ollama (documentado en la model card), llama.cpp (por el formato GGUF); vLLM o TGI no estan documentados para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sedimentary Stratigraphy Specialist | 1,7 B | no disponible | F1 0,2393 en examen propio de 65 preguntas | Apache-2.0 | Hugging Face, Ollama |
| SmolLM2-1.7B (base) | 1,7 B | no disponible en esta ficha | F1 0,1123 en el mismo examen | Apache-2.0 | Hugging Face |
| Alternativas especializadas en geologia | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el modelo base, que es el punto de referencia natural de este ajuste fino. No se dispone de datos frente a otros modelos especializados en geologia o estratigrafia.

## Limitaciones y advertencias

- Conocimiento historico: el modelo se basa en textos de dominio publico de 1898-1916; la terminologia, los nombres de formaciones y las correlaciones siguen esas fuentes y pueden diferir de las revisiones actuales de los servicios geologicos y de la estratigrafia secuencial moderna.
- No es un modelo de datos modernos de formaciones: el propio autor advierte que debe verificarse cualquier dato critico contra publicaciones actuales antes de un uso profesional.
- Rendimiento absoluto modesto: una F1 media de 0,2393 en el examen propio indica margen de mejora considerable, incluso dentro de su dominio.
- Solo ingles declarado: no hay soporte multilingue documentado.
- Riesgo de alucinacion: como todo modelo de lenguaje de este tamano, puede generar respuestas plausibles pero incorrectas; la model card no documenta mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Naturaleza de demostracion: es una version "starter/demo"; existe una version "Pro" anunciada pero no disponible.
- Modelo con muy poca traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.
- Licencia Apache-2.0: permite uso comercial, pero la verificacion cientifica del contenido sigue siendo responsabilidad del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-sedimentary-stratigraphy
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-sedimentary-stratigraphy
- Starter kit (Gumroad): https://drbrentallenjensen.gumroad.com/l/zhsakl
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B

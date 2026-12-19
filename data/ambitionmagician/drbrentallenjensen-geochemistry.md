# ambitionmagician/drbrentallenjensen-geochemistry

## Resumen

Geochemistry Specialist (Demo) es un modelo de lenguaje especializado en geoquímica, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de un ajuste fino (fine-tune) del modelo base HuggingFaceTB/SmolLM3-3B, con un adaptador de especialista fusionado y cuantizado a GGUF Q4_K_M (aproximadamente 1,9 GB). El objetivo es ofrecer un asistente offline capaz de responder preguntas sobre la química de rocas, aguas y materiales terrestres en hardware convencional, sin necesidad de conexión a internet ni cuenta en la nube.

El modelo está pensado como herramienta de estudio y referencia: interpretación de tablas de ensayos, comprensión de procesos de meteorización, seguimiento de elementos en un sistema geoquímico, comparación de opciones o preparación de exámenes. Es un modelo pequeño (3B parámetros) con licencia Apache-2.0 y soporte exclusivo para inglés. El autor lo presenta explícitamente como una demo gratuita, diferenciada de una versión "Pro" de pago con un especialista más grande y una biblioteca de referencia consultable.

Su relevancia radica en el nicho: modelos especializados de dominio, ejecutables en local, con un caso de uso claro (geoquímica de campo) y una licencia permisiva que facilita su integración y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B; detalles específicos de la arquitectura base no disponibles en la información proporcionada) |
| Parametros totales | 3B (según modelo base SmolLM3-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 1,9 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B como base y aplica un adaptador de especialista en geoquímica que posteriormente se fusiona con los pesos base. El resultado se cuantiza a GGUF Q4_K_M para su distribución. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset del ajuste fino, ni si se emplearon técnicas de RLHF o DPO.

El autor reporta una métrica de evaluación propia: un delta de +0,6137 en F1 medio por conjunto de tokens (mean token-set F1) sobre el modelo base en un examen de geoquímica retenido, compuesto por ejercicios plantillados dentro de la distribución. El propio autor advierte que una puntuación en ejercicios de entrenamiento no garantiza el rendimiento en campo. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de texto en inglés orientada a geoquímica: química de rocas, aguas y materiales terrestres.
- Interpretación de tablas de ensayos (assay tables) y datos analíticos.
- Explicación de conceptos geoquímicos (meteorización, ciclos de elementos, etc.) a distintos niveles de profundidad.
- Comparación de opciones y desarrollo de ejemplos trabajados paso a paso.
- Generación de preguntas de estudio y modo de evaluación tipo examen.
- Ejecución completamente offline en hardware convencional.
- Capacidad de tool calling, function calling, agentes multi-paso, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Estudio de geoquímica en campo: el modelo se ejecuta offline mediante Ollama o llama.cpp, lo que permite consultar conceptos y resolver dudas en ubicaciones sin conectividad, como salidas de campo o vuelos.
- Interpretación de tablas de ensayos geoquímicos: el modelo puede ayudar a leer y contextualizar resultados analíticos de muestras de roca o agua, explicando qué significa cada parámetro y cómo se relaciona con el sistema estudiado.
- Preparación de exámenes: el modelo puede generar preguntas tipo test o de desarrollo sobre geoquímica y corregir respuestas, funcionando como compañero de estudio interactivo.
- Comprensión de procesos de meteorización: el modelo explica cómo evolucionan los minerales y las aguas en contacto con la atmósfera, útil para estudiantes o profesionales que necesitan un repaso rápido.
- Seguimiento de elementos en un sistema geoquímico: el modelo ayuda a razonar sobre el transporte, la especiación o la acumulación de elementos concretos en rocas y aguas.
- Redacción de preguntas para un experto: el modelo puede ayudar a formular preguntas técnicas bien estructuradas antes de consultar a un especialista humano o a una fuente primaria.
- Prototipado de asistentes especializados en local: al ser un modelo pequeño con licencia Apache-2.0, sirve como base para experimentar con ajustes finos de dominio o para integrarlo en pipelines de procesamiento de texto geoquímico sin dependencia de la nube.

## Benchmarks y rendimiento

El único dato de rendimiento disponible es la métrica propia reportada por el autor:

| Evaluación | Resultado |
|---|---|
| Examen de geoquímica retenido (ejercicios plantillados in-distribution), delta F1 medio por conjunto de tokens frente al modelo base | +0,6137 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB en cuantización GGUF Q4_K_M, más el overhead del runtime (en torno a 2-3 GB en total).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas gracias a su tamaño reducido.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-geochemistry`), llama.cpp y cualquier runner compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geochemistry Specialist (Demo) | 3B | No disponible | Geoquímica (inglés) | Apache-2.0 | Hugging Face, Ollama |
| SmolLM3-3B (modelo base) | 3B | No disponible en la información | Generalista | Apache-2.0 | Hugging Face |
| Alternativas especializadas de dominio de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa más directa es con el propio modelo base SmolLM3-3B: el especialista añade un ajuste fino de dominio con una mejora reportada de +0,6137 en F1 medio por conjunto de tokens en el examen propio del autor, a cambio de un enfoque más restringido (solo inglés, dominio geoquímico). No se dispone de información sobre otros modelos especializados comparables en la búsqueda realizada.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeño y que "puede ser fluido y estar equivocado": riesgo de alucinación relevante en un dominio técnico.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La métrica de rendimiento reportada proviene de ejercicios plantillados dentro de la distribución, no de una evaluación en campo; el autor lo señala explícitamente.
- No es un sustituto del juicio profesional licenciado, de la normativa vigente ni de los procedimientos de sitio.
- No se dispone de información sobre sesgos conocidos, longitud de contexto efectiva ni limitaciones específicas de cuantización.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución, sin restricciones adicionales documentadas.
- Al ser una demo con 0 descargas y 0 likes en el momento de la consulta, no existe validación comunitaria del rendimiento ni del mantenimiento del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geochemistry
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geochemistry
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B

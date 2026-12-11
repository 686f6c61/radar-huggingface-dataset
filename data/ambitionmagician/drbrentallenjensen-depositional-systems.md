# ambitionmagician/drbrentallenjensen-depositional-systems

## Resumen

Depositional Systems es un modelo de lenguaje especializado en geología sedimentaria, concretamente en el estudio de los ambientes deposicionales y los depósitos que generan. Lo desarrolla el Dr. Brent Allen Jensen como parte de una serie de pequeños modelos especialistas de ciencias de la Tierra diseñados para funcionar de forma offline. El modelo parte de HuggingFaceTB/SmolLM2-1.7B y se distribuye únicamente como cuantización GGUF Q4_K_M, pensada para ejecutarse en CPU con unos 2 GB de RAM libre.

El modelo resuelve un problema muy acotado: responder en inglés, en pocas frases, a preguntas sobre sistemas fluviales, deltaicos, costeros, de plataforma y marino profundo, así como ambientes lacustres, eólicos, glaciares, turberas y carbón, y modelos de facies. Su conocimiento procede de textos de dominio público de 1913 y 1916 y de informes del USGS de finales del siglo XX, con un sesgo hacia sistemas carboníferos del oeste de Estados Unidos y el norte de Alaska.

Es relevante como ejemplo de ajuste fino de un modelo base pequeño para un nicho técnico muy concreto y de despliegue local, no como un asistente geológico general. El autor publica una "exam receipt" con una mejora medible sobre el modelo base en un examen retenido de 49 preguntas, lo que permite evaluar su utilidad real con transparencia, aunque el rendimiento absoluto es bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-1.7B) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (solo cuantizacion Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer decoder-only SmolLM2-1.7B de Hugging Face, con 1.711.376.384 parámetros. No se dispone de información sobre el procedimiento de ajuste (número de tokens, composición del dataset de entrenamiento, uso de RLHF o DPO) ni sobre innovaciones técnicas específicas. La model card no detalla la longitud de contexto nativa ni la configuración de atención.

El conocimiento inyectado proviene, según el autor, de cinco fuentes: *Principles of Stratigraphy* de Amadeus W. Grabau (1913), *An Introduction to Historical Geology* de William J. Miller (1916), el informe USGS Open-File Report 88-406 de Romeo M. Flores (1988) sobre sistemas deposicionales y ambientes formadores de turba y carbón, el USGS Bulletin 1575 de Henry W. Roehler (1987) sobre ambientes deposicionales de formaciones carboníferas cretácicas en la National Petroleum Reserve de Alaska, y el USGS Professional Paper 1625-A (1999) sobre carbones Ferris y Hanna en las cuencas de Hanna y Carbon, Wyoming. El formato de conversación es ChatML, con un mensaje de sistema prescrito por el autor.

## Capacidades

- Generación de texto en inglés sobre ambientes deposicionales y sus depósitos, en respuestas cortas de pocas frases.
- Cobertura temática de sistemas fluviales (ríos trenzados y meandriformes, canales, barras de meandro, diques, abanicos de desbordamiento, llanuras de inundación, abanicos aluviales).
- Sistemas deltaicos (llanura deltaica, frente deltaico, prodelta, distributarios, capas fore-set, top-set y bottom-set).
- Líneas de costa (playas, islas de barrera, lagunas, estuarios, llanuras mareales).
- Plataforma y marino profundo (depósitos de plataforma, fangos y arcillas de aguas profundas, arrecifes).
- Ambientes lacustres, eólicos y glaciares.
- Carbón y turba: pantanos y turberas donde se forma la turba, y reconocimiento de ambientes carboníferos.
- Facies: lectura, relación y apilamiento de facies.
- No soporta tool calling ni function calling según la información disponible.
- No está diseñado para razonamiento multi-paso ni para agentes.
- No mantiene conversaciones largas ni realiza cálculos; respuestas de un solo turno.

## Casos de uso

- Consulta rápida de glosario geológico en campo: un geólogo puede preguntar por la definición de una estructura sedimentaria concreta (por ejemplo, qué es una barra de meandro) desde un portátil sin conexión, gracias a los 2 GB de RAM que requiere la cuantización Q4_K_M.
- Apoyo docente en asignaturas de geología sedimentaria: el modelo sirve para generar respuestas breves de repaso sobre facies y ambientes deposicionales, siempre contrastadas con el material de clase.
- Primer filtro en la revisión de literatura histórica: al estar entrenado sobre textos de 1913 y 1916, puede ayudar a interpretar terminología antigua de estratigrafía, aunque requiere verificación.
- Prototipado de asistentes especializados offline: su tamaño reducido y su despliegue en CPU lo hacen útil como base para experimentar con ajuste fino de nicho en entornos sin GPU.
- Demostración de modelos especialistas pequeños: sirve como caso de estudio de hasta qué punto un modelo de 1,7 mil millones de parámetros puede adquirir vocabulario técnico concreto.
- Consulta sobre sistemas carboníferos de EE. UU. y Alaska: dado el sesgo del corpus moderno hacia esas regiones, puede apoyar preguntas sobre ambientes formadores de carbón en esas cuencas, con verificación obligatoria.
- Integración en un harness de preguntas y respuestas con fuentes: el kit del autor muestra los pasajes de origen junto a cada respuesta, un patrón útil para cualquier despliegue de bajo coste que exija trazabilidad.

## Benchmarks y rendimiento

El autor publica un único resultado sobre un examen retenido de 49 preguntas, con decodificación greedy y el mismo scorer para ambos modelos:

| Examen retenido (n = 49) | Token-set F1 |
|---|---|
| Modelo base (SmolLM2-1.7B) | 0.1443 |
| Depositional Systems | 0.2250 |
| Mejora | +0.0807 (IC 95% bootstrap emparejado [+0.0301, +0.1336]) |

El fichero del examen tiene sha256 `a2e17f9cf225022208bed539f6343f2962358e57b527b556990edef3ebda1617`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 2 GB de RAM libre para la cuantización Q4_K_M (1.055.609.184 bytes de pesos).
- Funciona en CPU; no requiere GPU.
- Cabe en cualquier GPU de consumo con al menos 2-3 GB de memoria, aunque no es su objetivo principal.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-depositional-systems`) y llama.cpp.
- Configuración recomendada: temperatura 0, parada en `<|im_end|>` y mensaje de sistema específico en formato ChatML.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Depositional Systems (este modelo) | 1,71 B | no disponible | Apache-2.0 | GGUF Q4_K_M | Geología sedimentaria |
| SmolLM2-1.7B (base) | 1,71 B | no disponible en esta ficha | Apache-2.0 | safetensors, GGUF | Propósito general |
| Modelos especialistas de nicho comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos especialistas en geología sedimentaria con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Precisión baja: un F1 de 0.2250 sobre el examen retenido indica que las respuestas comparten algunos términos clave con las de referencia pero a menudo omiten o deforman el punto principal, y puede afirmar cosas incorrectas con seguridad. El autor recomienda verificar cada respuesta contra una fuente.
- Lenguaje histórico: buena parte del conocimiento proviene de textos de 1913 y 1916, por lo que parte de la terminología e interpretaciones están desactualizadas.
- Cobertura desigual: el material moderno se centra en sistemas fluviales, deltaicos y de llanura costera carboníferos del oeste de Estados Unidos y el norte de Alaska.
- Respuestas cortas y de un solo turno: no mantiene conversaciones largas, no hace cálculos ni cita páginas por sí mismo.
- Solo inglés; no hay soporte multilingüe.
- No apto para decisiones de ingeniería, recursos, regulatorias o de seguridad, según el propio autor.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo base y las fuentes imponen sus propias condiciones; conviene revisar la procedencia del corpus.
- Riesgo de alucinación elevado dado el bajo rendimiento medido y el tamaño reducido del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-depositional-systems
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Starter kit del autor (modelo, biblioteca de textos y harness de preguntas): https://drbrentallenjensen.gumroad.com/l/iddci

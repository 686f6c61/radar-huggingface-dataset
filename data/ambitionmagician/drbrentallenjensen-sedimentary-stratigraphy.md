# ambitionmagician/drbrentallenjensen-sedimentary-stratigraphy

## Resumen
Sedimentary Stratigraphy Specialist es un modelo de generación de texto en inglés especializado en estratigrafía sedimentaria, desarrollado por Dr. Brent Allen Jensen (Radical Blueprinting Research) y publicado por el usuario ambitionmagician en Hugging Face. Está afinado sobre HuggingFaceTB/SmolLM2-1.7B y responde preguntas sobre formaciones y su sucesión, correlación, discordancias, facies, litología, tiempo geológico, secciones tipo y cartografía geológica en unas pocas frases.

El modelo se distribuye en formato GGUF (cuantización Q4_K_M, ~1.1 GB) y está pensado para ejecutarse completamente en local en hardware convencional mediante Ollama. Es una versión demo/starter, no la versión Pro anunciada por el autor, y su conocimiento procede de textos clásicos de dominio público de principios del siglo XX (Grabau, Miller, Marr), no de datos estratigráficos actuales.

Su relevancia ahora es acotada: es un caso de micro-ajuste vertical de un modelo de 1.7B para un dominio técnico concreto, con una evaluación publicada sobre 65 preguntas reservadas que muestra una mejora de F1 respecto al modelo base, y con un ecosistema de distribución orientado a ejecución offline mediante Ollama y GGUF.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de HuggingFaceTB/SmolLM2-1.7B); el repositorio del autor no detalla la misma |
| Parametros totales | 1.711.376.384 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (no declarada en el repositorio; SmolLM2-1.7B base soporta hasta 8192 tokens, dato del modelo base, no confirmado para este fine-tune) |
| Tipos de cuantizacion | GGUF Q4_K_M (única variante distribuida según la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo es un ajuste fino del modelo base SmolLM2-1.7B de Hugging Face, un transformer decoder-only denso de 1.711.376.384 parámetros. La model card no describe la arquitectura interna ni detalles de la atención, más allá de que el modelo base es SmolLM2. La innovación destacable del repositorio no es arquitectónica, sino de dominio: se especializa en acumulación y correlación estratigráfica sedimentaria mediante ajuste de instrucciones.

El entrenamiento se basa en textos de dominio público de estratigrafía: Grabau, *Principles of Stratigraphy* (1913); Miller, *An Introduction to Historical Geology* (1916); y Marr, *The Principles of Stratigraphical Geology* (1898). No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicó RLHF, DPO o alguna técnica de alineación. La model card sí publica un protocolo de evaluación: 65 preguntas reservadas, F1 por conjunto de tokens, decodificación greedy, con la misma métrica aplicada al modelo base y al especialista. El resultado es una mejora de F1 de 0,1123 (base) a 0,2393 (especialista), una ganancia de +0,1270 frente a un umbral predefinido de +0,05, con intervalo de confianza del 95 % por bootstrap por pares de [+0,0850, +0,1697]. 50 de las 65 filas del examen mejoran y 12 empeoran.

## Capacidades
- Generación de texto en inglés con foco en contenido técnico de geología sedimentaria.
- Respuesta a preguntas sobre sucesiones estratigráficas, correlación de formaciones, discordancias (por ejemplo discordancia angular), facies, litología, tiempo geológico, secciones tipo y cartografía geológica.
- Formato de prompt de instrucción simple: "Instruction: <pregunta>" seguido de "Response:"; no se documenta chat template con roles.
- No hay soporte documentado de tool calling, function calling ni agentes.
- No hay capacidades multimodales, de visión, audio ni modo de razonamiento extensible ("thinking") documentadas.
- No se documenta capacidad multilingüe más allá del inglés.

## Casos de uso
- Consulta técnica de aula o autoestudio: el modelo responde preguntas concretas sobre discordancias, facies y sucesiones de capas en unas pocas frases, lo que lo hace útil como apoyo rápido para estudiantes que repasan terminología clásica de estratigrafía.
- Prototipado de asistentes geológicos offline: su tamaño (~1.1 GB) permite incrustarlo en una aplicación local o en un equipo de campo sin conectividad, sirviendo como primera respuesta o como borrador a revisar.
- Redacción de resúmenes históricos: al estar entrenado sobre textos de Grabau, Miller y Marr, puede resumir conceptos y terminología de la estratigrafía clásica de dominio público.
- Evaluación académica de fine-tuning de dominio: su protocolo de examen con F1 y bootstrap sirve como plantilla reproducible para medir mejoras de especialistas pequeños sobre el modelo base.
- Recuperación y normalización terminológica: puede servir para normalizar nombres y conceptos clásicos en notas o fichas antes de revisarlas contra publicaciones actuales.
- Demostración en curso o taller de IA local: desplegado con Ollama en un portátil, permite ilustrar cómo un modelo de 1.7B ajustado en un dominio concreto puede ejecutarse sin GPU de datacenter.
- Chatbots de divulgación histórica de la geología: puede generar explicaciones introductorias ambientadas en la terminología de principios del siglo XX, con la salvedad de que los datos actuales deben verificarse fuera del modelo.

## Benchmarks y rendimiento
La única evaluación publicada en la información disponible es la del "examen sellado" de 65 preguntas de estratigrafía, con F1 por conjunto de tokens, decodificación greedy y el mismo scorer para ambos modelos:

| Modelo | Mean F1 |
|---|---|
| Base (SmolLM2-1.7B) | 0.1123 |
| Sedimentary Stratigraphy Specialist | 0.2393 |

Ganancia de +0.1270 frente a un umbral predefinido de +0.05; intervalo de confianza del 95 % por bootstrap por pares [+0.0850, +0.1697]. 50 de 65 filas del examen mejoran y 12 empeoran. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~1,1 GB de tamaño de archivo en GGUF Q4_K_M; la carga en memoria ronda ese orden más el contexto y las estructuras de runtime.
- GPU recomendadas: no se especifican; por tamaño, cabe en cualquier GPU consumer con más de ~2 GB de VRAM (por ejemplo GTX 1650, RTX 3060, RTX 4090) y también en CPU.
- Cabe en GPU consumer: sí, con amplio margen, y también en portátiles sin GPU dedicada mediante ejecución en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-sedimentary-stratigraphy`), llama.cpp y cualquier runtime compatible con GGUF; el repositorio está marcado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sedimentary Stratigraphy Specialist (este) | 1.711.376.384 | no disponible | F1 0.2393 en examen propia de 65 preguntas | Apache-2.0 | Hugging Face (GGUF) y Ollama |
| HuggingFaceTB/SmolLM2-1.7B (base) | 1.7B | hasta 8192 tokens según el modelo base | F1 0.1123 en el mismo examen | Apache-2.0 | Hugging Face |
| Versión Pro anunciada | no disponible | no disponible | no disponible | no disponible | no disponible (anunciada) |
| Otros especialistas de geología de ~1.7B | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable con datos verificables es su propio modelo base SmolLM2-1.7B, sobre el que mejora la métrica de examen en +0,1270 de F1. No se han localizado en la información disponible otros modelos especializados en estratigrafía sedimentaria con los que comparar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias
- Es una versión demo/starter; el autor anuncia una versión Pro más potente cuyas especificaciones no están disponibles.
- El conocimiento procede de textos de dominio público de finales del siglo XIX y principios del XX (Grabau 1913, Miller 1916, Marr 1898). Las terminologías, nombres de formaciones y correlaciones reflejan esos textos, y las revisiones actuales de los servicios geológicos y la estratigrafía de secuencias moderna pueden diferir.
- No es un modelo de datos de formaciones modernos; cualquier dato que se use de forma crítica debe verificarse contra publicaciones de los servicios geológicos actuales antes de uso profesional.
- El examen de validación es pequeño (65 preguntas) y usa F1 por conjunto de tokens con decodificación greedy, una métrica que puede sobreestimar o subestimar la calidad de respuesta en uso libre; en 12 de las 65 filas el modelo empeoró respecto al base.
- Riesgo de alucinación en nombres de formaciones, edades y correlaciones no cubiertas por las fuentes clásicas; no hay documentación de mitigaciones como RAG o citación de fuentes en tiempo de inferencia.
- Idioma único: inglés. No se documenta soporte multilingüe.
- No se documenta soporte de tool calling ni agentes; no es adecuado para pipelines que requieran llamadas a funciones.
- La licencia Apache-2.0 permite uso comercial, pero el contenido subyacente es un corpus clásico de dominio público y el autor advierte de la necesidad de verificación profesional.
- La model card menciona un "starter kit" de pago en Gumroad ($9) con la biblioteca de fuentes, un runner offline y el registro completo del examen; no es necesario para usar el modelo bajo Apache-2.0, pero conviene saber que existe esa oferta.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-sedimentary-stratigraphy
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-sedimentary-stratigraphy
- Starter kit en Gumroad: https://drbrentallenjensen.gumroad.com/l/zhsakl
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Fuentes citadas (dominio público): Grabau, *Principles of Stratigraphy* (1913); Miller, *An Introduction to Historical Geology* (1916); Marr, *The Principles of Stratigraphical Geology* (1898). No se proporcionan enlaces directos a estas obras en la información disponible.

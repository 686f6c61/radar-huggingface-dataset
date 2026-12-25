# ambitionmagician/drbrentallenjensen-marine-navigation

## Resumen

El modelo `drbrentallenjensen-marine-navigation`, publicado por el usuario `ambitionmagician`, es una especialización de tipo dominio sobre el modelo base SmolLM3-3B-Base de Hugging Face (3.075 millones de parámetros) orientada a navegación marítima: trazado de derrota por estima, corrección de rumbo por variación y desvío, mareas y corrientes, ayudas a la navegación y correcciones electrónicas. El autor lo presenta como un modelo independiente, firmado por el Dr. Brent Allen Jensen, y lo distribuye en formato GGUF cuantizado Q4_K_M de aproximadamente 1,9 GB.

El problema que resuelve es la necesidad de un asistente de estudio y consulta sobre navegación marítima que funcione completamente sin conexión en hardware modesto, sin dependencias de la nube ni cuentas de usuario. Es relevante ahora porque demuestra el patrón de adaptar modelos pequeños de 3B con adaptadores específicos de dominio y publicarlos cuantizados para uso en llama.cpp/Ollama, con un recibo de evaluación reproducible sobre un examen sintético cerrado.

La ficha técnica se limita a lo que declara la model card y los metadatos del Hub; no se dispone de información detallada sobre composición del dataset, hiperparámetros de entrenamiento ni resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B-Base); detalles internos de la arquitectura no disponibles |
| Parametros totales | 3.075.098.624 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única versión publicada) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B-Base`, un modelo base de 3B parámetros publicados por Hugging Face. Sobre esa base se ha aplicado un adaptador especializado en navegación marítima, que según la model card se ha fusionado (merged) antes de cuantizar a GGUF Q4_K_M. La model card no detalla la arquitectura interna del adaptador ni del modelo base (tipo de atención, uso de atención lineal, capas, etc.).

Respecto al entrenamiento, la model card indica que se emplearon "preguntas y respuestas sintéticas variadas" (no drills con plantilla) y se reporta un recibo de evaluación sellado antes del entrenamiento: F1 de 0,2455 en el modelo base frente a F1 de 0,3600 en el modelo afinado, con una delta media de +0,1145 en token-set F1 sobre un examen de navegación marítima mantenido como conjunto cerrado y congelado. El autor advierte explícitamente que esa delta demuestra aprendizaje sobre esa distribución sintética y no dominio real de la materia. No se indica número de tokens de entrenamiento, composición del dataset ni métodos de alineamiento (RLHF/DPO).

## Capacidades

- Generación de texto en inglés centrada en navegación marítima: trazado de derrota por estima con aplicación de set (deriva) y drift (corriente), corrección de rumbo por variación y desvío de la brújula, y lectura de boyas, luces y marcas diurnas.
- Respuesta a preguntas conceptuales de navegación: toma de demoras de tres marcaciones (three-bearing fix), discrepancias entre sonda de profundidad y carta náutica, demora de peligro (danger bearing) y cuándo emplearla.
- Uso orientado a estudio y consulta offline, sin dependencia de servicios externos.
- No se declara soporte de tool calling, función de agente, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Estudio de examen de navegación costera: el modelo responde preguntas tipo exam sobre DR, mareas y ayudas a la navegación en inglés, y sirve como material de repaso offline para candidatos a certificaciones náuticas.
- Consulta a bordo sin conectividad: integrado en un portátil o miniPC con Ollama, el modelo puede responder preguntas sobre corrección de rumbo y toma de marcaciones cuando no hay internet ni cobertura.
- Formación de tripulantes en lectura de boyas y luces: el modelo puede explicar marcas diurnas, características de luces y sistemas de balizamiento, útil en aulas o prácticas con material didáctico.
- Elaboración de preguntas de práctica para instructores: dado que el modelo se ha entrenado sobre Q&A sintético variado del tema, se puede usar para generar preguntas de refuerzo en inglés y validarlas manualmente contra fuentes primarias.
- Soporte en el diseño de procedimientos de estima: el modelo puede ser un primer borrador en el cálculo conceptual de set y drift, pero su output debe verificarse con cálculos numéricos y tablas de marea oficiales.
- Script de estudio automatizado (flashcards): el modelo puede ser invocado desde un script local para generar y expandir tarjetas de memoria de conceptos marítimos, dado su pequeño tamaño y disponibilidad en GGUF.

## Benchmarks y rendimiento

La model card solo reporta una métrica propietaria sobre un examen sintético cerrado:

| Metrica | Modelo base | Modelo afinado | Delta |
|---|---|---|---|
| F1 (token-set F1, examen sintético sealed) | 0,2455 | 0,3600 | +0,1145 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El archivo GGUF Q4_K_M ocupa aproximadamente 1,9 GB, por lo que cabe en GPUs de consumo con 4 GB o más de VRAM (por ejemplo, RTX 3050 8 GB, RTX 4060, GTX 1660 6 GB) y en ordenadores con memoria unificada como Apple Silicon con 8 GB.
- Para ejecución CPU pura se recomienda al menos 4 GB de RAM libre; el modelo es pequeño y puede correr en portátiles modernos.
- GPU profesionales (A100, H100) son innecesarias para este tamaño y cuantización; aportan poco frente a una consumer GPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-marine-navigation`), llama.cpp y cualquier runner compatible con GGUF. Los metadatos indican `endpoints_compatible`, por lo que puede servirse detrás de una API tipo OpenAI si el runner lo soporta.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-marine-navigation | 3,075B | No disponible | F1 0,3600 en examen sintético propio | Apache-2.0 | Hugging Face y Ollama, GGUF Q4_K_M |
| SmolLM3-3B-Base (modelo base) | 3,075B | No disponible en esta ficha | F1 0,2455 en el mismo examen | Apache-2.0 | Hugging Face |
| Especializaciones marítimas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos especializados de navegación marítima para establecer una comparación sustantiva.

## Limitaciones y advertencias

- Sesgos y errores: la model card admite explícitamente que el modelo puede ser "fluido y equivocado"; no hay garantía de precisión.
- Alucinación: el propio autor pide verificar cualquier dato crítico contra fuentes primarias (cartas náuticas oficiales, avisos a los navegantes).
- No es un sustituto de cartas oficiales, formación náutica ni del criterio del capitán; uso declarado como apoyo educativo y de estudio.
- La evaluación reportada (F1 0,36 sobre examen sintético) es baja en términos absolutos y solo demuestra aprendizaje sobre una distribución sintética, no dominio real de la navegación.
- Idioma: solo inglés; no es apto para preguntas en castellano.
- Longitud de contexto no documentada, lo que complica planificar aplicaciones de conversación larga.
- El modelo no tiene descargas ni likes registrados en el momento de la consulta, y está publicado por un autor independiente; conviene auditar el origen del adaptador antes de usarlo en producción.
- Licencia Apache-2.0 permite uso comercial, pero el uso en navegación real conlleva responsabilidad legal y de seguridad que el autor declara no asumir.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-marine-navigation
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-marine-navigation
- Kit comerciales del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base

# ambitionmagician/drbrentallenjensen-mud-loggers-eye

## Resumen
Mud Logger's Eye es un modelo especializado en texto derivado de SmolLM3-3B, publicado por Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador ambitionmagician/drbrentallenjensen-mud-loggers-eye. Su dominio es la perforación petrolífera: técnicas de mud logging, análisis de cuttings (recortes de perforación) y evaluación de pozo, orientado al uso como herramienta de estudio y consulta técnica.

El modelo parte de los 3.075.098.624 parámetros de SmolLM3-3B, al que se ha incorporado un adaptador especializado ("Mud Logger's Eye adapter") posteriormente cuantizado a GGUF Q4_K_M (aproximadamente 1,9 GB). La versión publicada es una demo gratuita pensada para ejecutarse en local con Ollama o cualquier runner compatible con llama.cpp, sin dependencia de la nube ni registro de cuenta, lo que permite su uso en campo o sin conectividad.

Su relevancia práctica radica en ser un ejemplo de especialización vertical de un modelo pequeño: el autor reporta una mejora de +0,6640 de F1 medio por conjuntos de tokens (token-set F1) sobre el modelo base en un examen propio de Mud Logger's Eye con ejercicios de distribución templados. No obstante, se trata de un modelo de dominio estrecho, solo en inglés y con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B, con adaptador especializado fusionado) |
| Parametros totales | 3.075.098.624 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf; compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de HuggingFaceTB/SmolLM3-3B, un transformer decoder-only de 3.075.098.624 parámetros, sobre el que el autor ha fusionado un adaptador especializado en Mud Logger's Eye antes de cuantizar el resultado a GGUF Q4_K_M. No se han publicado detalles sobre número de tokens de entrenamiento del adaptador, composición del dataset, ni sobre el uso de RLHF o DPO en el ajuste especializado.

La innovación técnica destacable es el propio proceso de especialización vertical: un adaptador de dominio sobre un modelo base pequeño, evaluado con un examen propio del autor (ejercicios templados de distribución interna) que reporta un delta de +0,6640 de F1 medio por conjuntos de tokens frente al modelo base. Este dato procede del autor y no está respaldado por un benchmark público independiente.

## Capacidades
- Generación de texto conversacional en inglés sobre mud logging, cuttings y evaluación de pozo.
- Descripción y análisis de cuttings de perforación.
- Lectura y explicación de mud logs.
- Formación de nuevos operarios: explicaciones simplificadas, comparación de opciones y ejemplos resueltos.
- Modo "asistente de estudio": preguntas de repaso y generación de preguntas para preparar exámenes o consultas a un experto.
- Ejecución local offline en máquinas convencionales, sin nube ni cuentas.
- Compatible con llamada a herramientas/function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no documentado.

## Casos de uso
- Formación de operadores de campo: usar el modelo como tutor offline para explicar conceptos de mud logging y cuttings durante las prácticas, aprovechando que se ejecuta local sin conectividad.
- Repaso previo a exámenes de certificación: generar preguntas de práctica y ejemplos resueltos sobre fenómenos observados en el flujo de lodo.
- Apoyo en la interpretación preliminar de cuttings: obtener descripciones y listas de comprobación cualitativas antes de la revisión por un especialista licenciado.
- Preparación de consultas a expertos: redactar preguntas concretas y bien formuladas para elevarlas a un especialista humano o servicio técnico.
- Guía de lectura de mud logs en zonas rurales o con mal acceso a internet: consulta rápida desde un portátil con 2 GB de VRAM o incluso en CPU.
- Material didáctico para equipos de perforación: comparar alternativas de procedimiento (por ejemplo, activar si un corte o no) y generar guiones de discusión.
- Documentación técnica preliminar: resumir ideas y procedimientos de estudio en inglés para elaborar notas de formación internas.

## Benchmarks y rendimiento
Los únicos datos de rendimiento son los reportados por el autor en su examen propio de Mud Logger's Eye (ejercicios templados de distribución interna). No hay resultados en benchmarks públicos estándar (MMLU, HumanEval, GSM8K, etc.).

| Evaluación | Resultado |
|---|---|
| Examen propio Mud Logger's Eye (F1 medio por conjuntos de tokens) | delta +0,6640 frente a SmolLM3-3B |
| Benchmarks públicos estándar | no disponible |

## Requisitos de hardware
- VRAM estimada: alrededor de 2 GB para la cuantización GGUF Q4_K_M publicada (repo de 1,9 GB).
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM, desde portátiles NVIDIA consumer recientes hasta tarjetas de gama alta (RTX 4090, A100, H100) sobran para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 2 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp, aunque con menor velocidad.
- Opciones de despliegue: Ollama (comando documentado en la model card), llama.cpp y cualquier runner compatible con GGUF (por ejemplo, LM Studio).
- Latencia y throughput: no disponible; al ser un modelo de 3B en Q4_K_M, se espera inferencia interactiva en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Licencia | Disponibilidad | Rendimiento en domino |
|---|---|---|---|---|---|
| Mud Logger's Eye (este modelo) | 3.075.098.624 | no disponible | Apache-2.0 | Hugging Face + Ollama | +0,6640 F1 sobre base en examen propio |
| HuggingFaceTB/SmolLM3-3B (base) | 3.075.098.624 | no disponible | Apache-2.0 | Hugging Face | referencia base (delta 0) |
| Otros especialistas GGUF de 3B | no disponible | no disponible | variable | Hugging Face | no disponible |

La única comparación directa disponible es contra el modelo base SmolLM3-3B. No se han identificado otros modelos especializados en mud logging en la información disponible.

## Limitaciones y advertencias
- Es una demo pequeña: el propio autor advierte que "puede ser fluida y estar equivocada" (fluent and wrong).
- Riesgo de alucinación relevante en un dominio técnico; cualquier detalle crítico debe verificarse contra fuentes primarias.
- No es sustituto del juicio profesional licenciado, de la normativa vigente ni del procedimiento de sitio.
- Solo soporta inglés; no hay soporte multilingüe documentado.
- La ventana de contexto no está documentada, lo que limita la planificación de conversaciones largas.
- El benchmark reportado proviene de un examen propio con ejercicios templados (in-distribution); el autor indica que una puntuación de examen no garantiza el comportamiento en campo.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo es de dominio estrecho y no debe usarse como fuente autorizada de decisiones de seguridad en perforación.
- Los enlaces de la model card incluyen canales de donación y una tienda de kits Pro; conviene separar el contenido técnico de la parte comercial.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-mud-loggers-eye
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-mud-loggers-eye
- Tienda del autor (kits Pro): https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B (referencia del campo base_model)
- Paper, blog o demo adicional: no disponible en la información proporcionada.

# ambitionmagician/drbrentallenjensen-geochemistry

## Resumen

`drbrentallenjensen-geochemistry` es un modelo especializado en geoquímica publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-geochemistry`. Se trata de un ajuste fino del modelo base `HuggingFaceTB/SmolLM3-3B` (3.075.098.624 parámetros) al que se ha fusionado un adaptador especializado en geoquímica y que se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M, con un tamaño de repositorio de 1,9 GB.

El modelo resuelve el problema de disponer de un asistente técnico de geoquímica ejecutable localmente y sin conexión: interpretación de tablas de ensayo, procesos de meteorización, geoquímica acuosa, firmas isotópicas y alteración mineral. Su relevancia práctica radica en que cabe en hardware de escritorio o portátil convencional, no requiere cuenta ni servicios en la nube y puede usarse en campo o en entornos sin conectividad.

La versión publicada es la demostración gratuita de un kit comercial de pago del mismo autor; el propio autor la describe explícitamente como un modelo pequeño de demostración que puede ser fluido y a la vez incorrecto, por lo que debe tratarse como ayuda de estudio y referencia, no como sustituto del juicio profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base SmolLM3-3B, transformer; el adaptador especializado se fusiona sobre la base) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion distribuida) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria: gguf) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B`, un modelo de 3.075.098.624 parámetros, sobre el que el autor ha fusionado un adaptador especializado en geoquímica y posteriormente ha cuantizado a GGUF Q4_K_M. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado convencional, más allá de la existencia del adaptador especializado.

El único dato de entrenamiento o evaluación reportado por el autor es una «sealed exam receipt» con una mejora de +0,6137 de F1 medio sobre conjuntos de tokens (mean token-set F1) respecto al modelo base en un examen de geoquímica propio mantenido fuera de entrenamiento. El propio autor advierte que se trata de ejercicios plantillados dentro de la distribución y que una puntuación de ejercicio no constituye garantía de rendimiento en campo.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Asistencia especializada en geoquímica: composición mineral, geoquímica acuosa, firmas isotópicas y procesos de alteración.
- Interpretación y explicación de tablas de ensayo (assay tables) y datos analíticos.
- Explicación de conceptos, comparación de opciones y resolución de ejemplos guiados (worked examples).
- Formulación de preguntas tipo examen y repaso (quiz) sobre contenidos de geoquímica.
- Redacción de borradores de preguntas dirigidas a un experto real.
- Ejecución completamente local y offline, sin cuentas ni procesamiento en la nube.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.

## Casos de uso

- Interpretación de tablas de ensayo geoquímico: el modelo está ajustado para leer y comentar tablas de análisis (composición mineral, concentraciones de elementos) y explicar los resultados en lenguaje llano; su especialización permite interpretar nomenclatura y unidades propias de la disciplina.
- Geoquímica acuosa aplicada: análisis de aguas, seguimiento de un elemento a lo largo de un sistema y explicación de equilibrios y procesos de disolución, tarea para la que la model card lo presenta de forma explícita.
- Enseñanza y preparación de exámenes: generación de explicaciones simplificadas, comparación de conceptos, ejemplos resueltos y cuestionarios de repaso, aprovechando la mejora medida en el examen de geoquímica del autor.
- Trabajo de campo sin conectividad: al ejecutarse en local con 1,9 GB de pesos, es utilizable en campo, en avión o en cualquier lugar sin internet, como apoyo a la toma de decisiones preliminares.
- Apoyo a la redacción de consultas a expertos: el modelo ayuda a formular preguntas más precisas a profesionales de la geoquímica a partir de datos preliminares del usuario.
- Estudio de meteorización y procesos de alteración: explicación de mecanismos de meteorización y de alteración mineral a partir de descripciones del usuario, sin requerir procesamiento en la nube de datos posiblemente sensibles.
- Prototipado de asistentes técnicos offline: al ser Apache-2.0 y formato GGUF, sirve como punto de partida para construir asistentes sectoriales locales integrados en aplicaciones de escritorio.

## Benchmarks y rendimiento

El autor solo reporta una métrica propia: una mejora de +0,6137 de F1 medio sobre conjuntos de tokens frente al modelo base en un examen de geoquímica mantenido fuera de entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Resultado | Notas |
|---|---|---|
| Mean token-set F1 (examen de geoquimica propio) | +0,6137 frente a SmolLM3-3B | Ejercicios plantillados dentro de distribucion; el autor advierte que no es garantia de rendimiento en campo |
| MMLU / HumanEval / GSM8K | No disponible | Sin datos en la informacion proporcionada |

## Requisitos de hardware

- Peso de los pesos en disco: aproximadamente 1,9 GB (GGUF Q4_K_M), según la model card y el tamaño del repositorio.
- VRAM estimada para inferencia: del orden de 2 GB a 3 GB con Q4_K_M, incluyendo overhead de contexto y runtime; no se publica una cifra oficial.
- Cabe en GPU de consumo: sí, por tamaño; modelos como RTX 3060 12 GB, RTX 4060, RTX 4090 o GPUs integradas con memoria unificada pueden alojarlo cómodamente. No se especifican GPUs validadas por el autor.
- GPUs de datacenter (A100, H100): sobradamente suficientes, aunque el modelo está orientado a escritorio y portátil.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-geochemistry`) y cualquier runner compatible con llama.cpp; el repositorio es compatible con endpoints.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-geochemistry | 3.075.098.624 | No disponible | Especialista en geoquimica (demo, solo GGUF Q4_K_M) | Apache-2.0 | Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B (modelo base) | 3B | No disponible en esta informacion | Modelo generalista base sin especializar | Apache-2.0 (segun model card del derivado) | Hugging Face |
| Otros asistentes generalistas de ~3B | Variable | Variable | Generales, sin dominio especifico | Variable | Comun |

La comparativa relevante se establece principalmente con el modelo base `HuggingFaceTB/SmolLM3-3B`, del que este derivado hereda arquitectura y tamaño, añadiendo un adaptador de dominio medido con una mejora de +0,6137 de F1 token-set en el examen del autor. No se dispone de comparativas con otros especialistas de geoquímica en la información proporcionada.

## Limitaciones y advertencias

- El propio autor indica que es un modelo pequeño de demostración que «puede ser fluido y a la vez incorrecto» (fluent and wrong).
- Riesgo de alucinación relevante en contenido técnico: no debe usarse como sustituto del juicio profesional, de la normativa vigente ni de los procedimientos de sitio.
- Toda cifra que condicione una decisión debe verificarse contra fuentes primarias.
- Idiomas soportados: únicamente inglés; no se documenta soporte para castellano ni otros idiomas.
- Longitud de contexto no documentada, lo que limita la planificación de casos con documentos extensos.
- Solo se distribuye cuantización Q4_K_M, lo que fija una pérdida de precisión y no permite elegir precisiones mayores sin reconversión.
- La métrica reportada (+0,6137 F1) corresponde a ejercicios plantillados dentro de la distribución y no garantiza el comportamiento en datos de campo.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; el autor ofrece también un kit Pro de pago, pero la versión publicada es la demo gratuita.
- El repositorio presenta 467 descargas y 0 «likes» en el momento de la consulta, sin validación externa de terceros.
- La model card incluye solicitudes de donación en criptomonedas y enlaces a un producto de pago; no afectan a la licencia, pero conviene tenerlo en cuenta al evaluar procedencia y soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geochemistry
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geochemistry
- Kit Pro del autor: https://drbrentallenjensen.gumroad.com/l/tmoafj
- Modelo base: HuggingFaceTB/SmolLM3-3B (sin URL explícita en la información proporcionada)

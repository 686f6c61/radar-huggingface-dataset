# ambitionmagician/drbrentallenjensen-microbiology

## Resumen

Microbiology Specialist (Demo) es un modelo de lenguaje de 3.075 millones de parametros (3B) especializado en microbiologia, publicado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. Se construye a partir de SmolLM3-3B de Hugging Face TB (HuggingFaceTB), al que se le aplica un adaptador especializado que posteriormente se fusiona con la base y se cuantiza en formato GGUF Q4_K_M.

El modelo resuelve la necesidad de disponer de un asistente de consulta sobre bacterias, virus, hongos y vida microbiana que funcione completamente en local, sin nube ni cuenta, y en hardware modesto. El repositorio ocupa 1.9 GB, lo que permite ejecutarlo en equipos de consumo. Está diseñado como demo gratuita de un kit Pro de mayor tamaño que el autor comercializa por separado.

Su relevancia actual radica en que demuestra una estrategia habitual de la comunidad open source: especialización de bajo coste mediante adaptadores sobre un modelo base abierto (Apache-2.0) y publicación en GGUF para máxima portabilidad entre llama.cpp, Ollama y compatibles. El autor declara una mejora de +0,6940 de F1 medio por conjunto de tokens sobre el modelo base en un examen de microbiología diseñado por él.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B); detalles finos no disponibles |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base SmolLM3-3B, un transformer de 3B parámetros con capacidad conversacional. Sobre esta base se ha integrado un adaptador especializado en microbiología que, según la model card, se fusiona en los pesos del modelo y se cuantiza a GGUF Q4_K_M. No se detallan en la información disponible el número de tokens de entrenamiento del adaptador, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO.

La innovación principal no es arquitectónica sino de proceso: la construcción de un especialista de dominio de bajo coste mediante fine-tuning/adapter sobre un modelo pequeño abierto, seguida de cuantización int8/int4 para facilitar la ejecución local. El autor reporta como único dato empírico una mejora de delta +0,6940 en F1 medio por conjunto de tokens frente al modelo base en su examen de microbiología de retención, basado en ejercicios plantillados en distribución (el propio autor advierte que la puntuación en ejercicios no garantiza rendimiento en campo).

## Capacidades

- Generación de texto conversacional en inglés sobre temas de microbiología (bacterias, virus, hongos, microbiología del suelo y salud).
- Explicaciones didácticas, comparaciones entre opciones y recorrido de ejemplos resueltos.
- Modo de estudio: generación de preguntas de examen y cuestionarios.
- Redacción de preguntas para consultar a un experto humano.
- Ejecución completamente offline, sin nube ni autenticación.
- Capacidad de código, matemáticas, tool calling o agentes: no documentada en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Multilingüismo: solo inglés.

## Casos de uso

- Estudio universitario de microbiología: el modelo actúa como compañero de repaso para explicar conceptos de forma sencilla, comparar familias bacterianas o víricas y recorrer ejemplos resueltos, gracias a su adaptador especializado y a su naturaleza conversacional.
- Preparación de exámenes: permite generar cuestionarios y preguntas de autoevaluación en inglés sobre contenidos microbiológicos, lo que encaja con el uso declarado por el autor como "quiz you before an exam".
- Interpretación inicial de resultados de laboratorio por parte de personal no especializado: el modelo puede ofrecer contexto educativo sobre qué significa un cultivo positivo o un antibiograma, siempre como apoyo informativo y no como sustituto de criterio profesional.
- Trabajo de campo sin conectividad: al ejecutarse en GGUF con llama.cpp u Ollama y ocupar 1.9 GB, es viable en portátiles o equipos modestos en laboratorios rurales, aviones o zonas sin cobertura.
- Apoyo a la docencia y divulgación: generación de material introductorio sobre microbiología del suelo y su relación con la agricultura, útil para charlas, apuntes o talleres, dado que el modelo se distribuye con licencia Apache-2.0 y permitiría uso educativo sin restricciones.
- Borrador de preguntas para especialistas: el modelo ayuda a articular cuestiones concretas y bien planteadas para una consulta con un microbiólogo humano, reduciendo el coste de una consulta profesional.
- Integración en pipelines locales de búsqueda y respuesta: aunque no hay tool calling documentado, el GGUF es compatible con endpoints estándar (tags `endpoints_compatible`) y con librerías de inferencia locales, lo que permite usarlo como motor de respuestas de dominio en aplicaciones propias.

## Benchmarks y rendimiento

El autor reporta un único dato de evaluación:

| Benchmark | Resultado |
|---|---|
| Microbiología (examen de retención, ejercicios plantillados en distribución) | Delta +0,6940 F1 medio por conjunto de tokens sobre SmolLM3-3B |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q4_K_M ocupa aproximadamente 1.9 GB, por lo que la inferencia requiere del orden de 2 a 3 GB de memoria si se carga completamente en VRAM; con offload parcial de capas puede ejecutarse en hardware más modesto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (p. ej. GTX 1650 4 GB, RTX 3060 6-12 GB, RTX 4090) permite ejecución íntegra; GPUs de centro de datos (A100, H100) son sobredimensionadas para este tamaño.
- Compatible con CPU: sí, mediante llama.cpp u Ollama, aunque con menor throughput.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-microbiology`), llama.cpp y cualquier runner compatible con GGUF. El repositorio incluye el tag `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Microbiology Specialist (Demo) | 3.075 M | no disponible | Microbiologia (adaptador) | Apache-2.0 | GGUF en Hugging Face y Ollama |
| SmolLM3-3B (base) | 3B | no disponible en esta ficha | Generalista | Apache-2.0 | Hugging Face |
| Otros especialistas 3B de dominio | no disponible | no disponible | Dominio especifico | variable | comunidad |

Frente a SmolLM3-3B, este modelo añade especialización de dominio con un coste de 1.9 GB en GGUF y una mejora declarada en su examen interno. Frente a especialistas de mayor tamaño o de proveedores cerrados, sacrifica cobertura y fiabilidad a cambio de ejecución local e independencia de la nube.

## Limitaciones y advertencias

- Es un modelo pequeño (3B) cuantizado a Q4_K_M: el propio autor advierte que "puede ser fluido y estar equivocado", con riesgo elevado de alucinación en datos concretos (dosis, nombres de especies, protocolos).
- El delta reportado proviene de ejercicios plantillados en distribución; no es una garantía de rendimiento en campo, tal y como reconoce el autor.
- Solo soporta inglés; no se ha documentado capacidad multilingüe.
- No es un sustituto del juicio profesional sanitario, de normativa vigente ni de procedimientos de laboratorio.
- No hay datos disponibles sobre sesgos, contexto máximo efectivo ni comportamiento en tareas fuera de dominio.
- Licencia Apache-2.0: permite uso comercial y modificación, con obligación de conservar avisos de licencia y atribución.
- Al ser una demo gratuita con un kit Pro de pago asociado, conviene verificar la evolución del repositorio y la versión cuantizada antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-microbiology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-microbiology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B

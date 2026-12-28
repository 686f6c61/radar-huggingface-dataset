# ambitionmagician/drbrentallenjensen-lithology

## Resumen

`ambitionmagician/drbrentallenjensen-lithology` es un modelo especializado en litología (descripción y clasificación de rocas) desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de un ajuste fino del modelo base `HuggingFaceTB/SmolLM3-3B` de Hugging Face, con un adaptador especializado fusionado en los pesos y publicado como cuantización GGUF Q4_K_M de aproximadamente 1,9 GB. El objetivo es ofrecer un asistente local para describir muestras de roca, identificar texturas y ensamblajes minerales, y apoyar el estudio o el trabajo de campo sin depender de servicios en la nube.

El modelo tiene 3.075.098.624 parámetros totales (heredados de SmolLM3-3B) y está etiquetado únicamente para inglés. Su relevancia radica en ser un ejemplo de especialización vertical de un modelo pequeño: en lugar de competir en capacidades generales, se enfoca en un dominio técnico concreto (geología/litología) y se distribuye como demo gratuita con una versión "Pro" de pago que añade una biblioteca de referencia offline. El autor declara una mejora de +0,6514 de F1 medio por conjunto de tokens sobre el modelo base en su examen interno de litología, aunque advierte que se trata de un conjunto de evaluación sintético y no de una garantía de rendimiento en campo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B; no se detalla en la información disponible) |
| Parámetros totales | 3.075.098.624 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B`, un transformer de 3.075 millones de parámetros. Sobre ese base se ha fusionado un adaptador especializado en litología, y el resultado se ha cuantizado a GGUF Q4_K_M. La información disponible no detalla el número de tokens de entrenamiento del ajuste, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; tampoco se especifican innovaciones técnicas adicionales más allá de la propia especialización del adaptador.

El autor reporta una "sealed exam receipt" con una mejora de +0,6514 de F1 medio por conjunto de tokens frente al modelo base en un examen de litología propio con ejercicios plantillados en distribución. Es importante señalar que el propio autor advierte que esta métrica corresponde a un conjunto de evaluación sintético y no constituye una garantía de rendimiento en aplicaciones reales de campo.

## Capacidades

- Generación de texto conversacional en inglés.
- Descripción de muestras de roca en lenguaje natural: tipos, texturas y ensamblajes minerales.
- Explicación de conceptos geológicos de forma simplificada.
- Comparación entre opciones litológicas o mineralógicas.
- Resolución de ejemplos guiados paso a paso.
- Generación de preguntas tipo test para estudio o examen.
- Redacción de preguntas para consultar a un experto humano.
- Ejecución local y offline, apta para trabajo de campo sin conexión.
- Compatible con runners de llama.cpp y con Ollama.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Estudio de litología para exámenes: el modelo puede generar preguntas tipo test, explicar conceptos y resolver ejemplos guiados, lo que lo hace útil como compañero de estudio offline para estudiantes de geología.
- Trabajo de campo sin conexión: al ejecutarse localmente con Ollama o llama.cpp, permite consultar descripciones de rocas y texturas en entornos sin acceso a internet, como salidas de campo o vuelos.
- Clasificación preliminar de muestras de mano: el usuario describe en texto las características observadas (color, granulometría, mineralogía visible) y el modelo propone posibles tipos de roca y criterios de discriminación.
- Preparación de preguntas para especialistas: el modelo ayuda a redactar consultas técnicas bien formuladas que el usuario puede llevar a un geólogo titulado, aprovechando su conocimiento del vocabulario del dominio.
- Apoyo docente en asignaturas introductorias de geología: permite generar explicaciones simplificadas y comparaciones entre litologías para materiales de clase o tutoría.
- Prototipado de asistentes especializados de bajo coste: al ser un modelo de 3B en GGUF Q4_K_M (~1,9 GB), sirve como base para experimentar con especialización vertical y despliegue en hardware modesto.
- Referencia rápida en laboratorio: consulta de terminología y asociaciones minerales durante la caracterización preliminar de muestras, siempre con verificación posterior en fuentes primarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento reportado por el autor es una mejora de +0,6514 de F1 medio por conjunto de tokens sobre el modelo base en un examen interno de litología con ejercicios plantillados en distribución, métrica que el propio autor califica como no representativa de un rendimiento garantizado en campo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con la cuantización GGUF Q4_K_M (~1,9 GB de pesos).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque estas últimas están sobredimensionadas para un modelo de 3B.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer con 4 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-lithology`), llama.cpp y cualquier runner compatible con GGUF. No se documenta soporte específico para vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-lithology | 3.075 M | no disponible | Litología (inglés) | Apache-2.0 | GGUF Q4_K_M |
| HuggingFaceTB/SmolLM3-3B (base) | 3.075 M | no disponible | Generalista multilingüe | Apache-2.0 | safetensors / GGUF |
| Otros modelos especializados de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con su propio modelo base, SmolLM3-3B: el especializado hereda tamaño y licencia, pero restringe el foco a litología en inglés y se distribuye únicamente en GGUF Q4_K_M. No se dispone de datos de benchmarks comparativos públicos frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El propio autor advierte de que es un modelo pequeño de demostración que "puede ser fluido y estar equivocado"; no debe usarse como sustituto del juicio profesional titulado, de normativas vigentes ni de procedimientos de sitio.
- Riesgo de alucinación en terminología geológica y asociaciones minerales; se recomienda verificar cualquier dato crítico contra fuentes primarias.
- Soporte exclusivo de inglés; no se garantiza calidad en castellano ni en otros idiomas.
- La métrica de mejora reportada (+0,6514 F1) proviene de un examen interno con ejercicios plantillados en distribución, no de una evaluación independiente ni de campo.
- La versión distribuida es una "demo" gratuita; el autor comercializa una versión "Pro" con biblioteca de referencia offline y ejemplos resueltos, lo que implica que la demo puede tener capacidades deliberadamente limitadas.
- Longitud de contexto no documentada; no se recomienda para tareas que requieran ventanas largas sin verificar antes el límite real.
- Aunque la licencia es Apache-2.0 (permisiva para uso comercial), la ausencia de benchmarks públicos y de documentación de entrenamiento limita la confianza para despliegues en producción.
- No se documenta soporte de tool calling, agentes ni multimodalidad, por lo que no es adecuado para pipelines que requieran esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-lithology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-lithology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Pro kit (Gumroad): https://drbrentallenjensen.gumroad.com/l/hmffjr

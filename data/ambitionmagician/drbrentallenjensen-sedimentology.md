# ambitionmagician/drbrentallenjensen-sedimentology

## Resumen

El modelo `ambitionmagician/drbrentallenjensen-sedimentology` es un ajuste fino (fine-tune) del modelo base SmolLM2-1.7B de HuggingFaceTB, especializado en sedimentología. Lo publica el usuario ambitionmagician bajo la marca "Dr. Brent Allen Jensen / Radical Blueprinting Research" y se presenta como una demo gratuita de un especialista de dominio que responde preguntas sobre tamaño de grano, clasificación, estructuras sedimentarias, transporte y deposición, procesos fluviales y eólicos, estratificación y procedencia.

Se trata de un modelo de 1.711.376.384 parámetros (aproximadamente 1,7 mil millones) con licencia Apache-2.0, publicado en safetensors y también en formato GGUF Q4_K_M (unos 1,1 GB), lo que permite ejecutarlo completamente offline en hardware de consumo. El modelo está orientado a una única tarea: generación de texto en inglés con registro especializado en sedimentología.

Su relevancia es limitada y de nicho: se trata de una demo de un proyecto comercial (el autor vende un "starter kit" de 9 dólares en Gumroad y anuncia una versión Pro), con cero descargas y cero likes en el momento de la consulta. El interés técnico reside en el método de evaluación declarado (examen sellado de 55 preguntas con F1 por conjuntos de tokens y comparación pareada con el modelo base), más que en el rendimiento absoluto, que el propio autor califica de modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B; no se detalla en la model card) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card no la especifica; el modelo base SmolLM2-1.7B tiene 8.192 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | GGUF Q4_K_M disponible; safetensors en precisión original |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el procedimiento de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO o LoRA). Por los parámetros declarados, el modelo hereda la arquitectura del base SmolLM2-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros. El autor no indica si el ajuste fue completo o mediante adaptadores, ni el volumen de datos de instrucción utilizado.

El material de entrenamiento declarado son textos de dominio público y publicaciones del gobierno estadounidense sobre sedimentología: Grabau, *Principles of Stratigraphy* (1913); Colby, USGS Bulletin 1181-A (1963); Guy, USGS TWRI Book 3 Ch. C1 (1970); Langbein & Leopold, USGS Professional Paper 422-L (1968); McKee, USGS Water-Supply Paper 2326-B; y Simons, Richardson & Nordin, USGS Professional Paper 462-H (1965). La cobertura está centrada en procesos fluviales y buena parte del corpus es histórico (1913), lo que el propio autor reconoce como limitación.

## Capacidades

- Generación de texto en inglés con registro especializado en sedimentología.
- Respuesta a preguntas sobre tamaño de grano, clasificación, estructuras sedimentarias, transporte y deposición, procesos fluviales y eólicos, estratificación y procedencia.
- Recuperación de conceptos de manual y terminología histórica de las fuentes USGS y de Grabau.
- Respuestas breves (unas pocas frases), según la descripción del autor.
- Ejecución offline en hardware modesto mediante Ollama o llama.cpp con el GGUF Q4_K_M.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Consulta de referencia rápida en campo: un geólogo puede preguntar por el significado de una clasificación pobre en una arenisca y obtener una respuesta en registro técnico sin conexión, usando el GGUF Q4_K_M en un portátil.
- Apoyo a la docencia introductoria: el modelo puede servir para repasar conceptos de transporte y deposición fluvial citados en los textos USGS, siempre con verificación posterior por parte del docente.
- Estudio personal de terminología histórica: útil para quien trabaja con literatura sedimentológica antigua (Grabau, 1913) y necesita aclaraciones de vocabulario.
- Prototipado de asistentes de nicho: sirve como ejemplo de fine-tune de dominio sobre un modelo pequeño para equipos que quieran replicar el enfoque con su propio corpus.
- Pruebas de despliegue local: al caber en 1,1 GB en Q4_K_M, es adecuado para validar pipelines de Ollama o llama.cpp en entornos sin GPU.
- Filtro de primera pasada en revisión de textos: puede generar borradores de respuestas que un especialista humano revisa y corrige antes de su uso.
- No es adecuado para decisiones de ingeniería, regulatorias o de seguridad, según advierte el propio autor.

## Benchmarks y rendimiento

El autor publica un único resultado: un examen sellado de 55 preguntas de sedimentología con F1 por conjuntos de tokens y decodificación greedy, evaluado con el mismo scorer para ambos modelos.

| Modelo | F1 medio |
|---|---|
| Base (SmolLM2-1.7B) | 0,1443 |
| Sedimentology Specialist | 0,2276 |

La ganancia es de +0,0833 frente a un umbral de aprobado preestablecido de +0,05, con intervalo de confianza del 95 % por bootstrap pareado de [+0,0428, +0,1221], calificado como PASS. De las 55 filas del examen, 36 mejoraron, 15 empeoraron y 4 quedaron empatadas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB con GGUF Q4_K_M; en torno a 3,4 GB en FP16 (1,7 mil millones de parámetros a 2 bytes por parámetro, más overhead).
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM para FP16; el GGUF Q4_K_M puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-sedimentology`), llama.cpp con el GGUF, y potencialmente vLLM o TGI con los pesos safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sedimentology Specialist | 1,7 B | No disponible | F1 0,2276 en examen propio de 55 preguntas | Apache-2.0 | Hugging Face y Ollama |
| SmolLM2-1.7B (base) | 1,7 B | 8.192 tokens (según el base) | F1 0,1443 en el mismo examen | Apache-2.0 | Hugging Face |
| Modelos de dominio equivalentes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparables con otros fine-tunes de dominio del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede ser fluido y estar equivocado; la ganancia de +0,08 en F1 es real pero modesta.
- El corpus de entrenamiento se centra en procesos fluviales y en un texto de 1913, por lo que algunos términos e interpretaciones son históricos y la cobertura temática es parcial.
- Solo responde en inglés; no hay soporte multilingüe documentado.
- No debe usarse para decisiones de ingeniería, regulatorias o de seguridad.
- Es una demo/starter; el autor anuncia una versión Pro de mayor calidad.
- Riesgo de alucinación en terminología y cifras no cubiertas por las fuentes.
- Licencia Apache-2.0 permite uso comercial, pero el autor comercializa un starter kit aparte en Gumroad; conviene revisar los términos de ese producto si se adquiere.
- Cero descargas y cero likes en el momento de la consulta: no hay validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-sedimentology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-sedimentology
- Starter kit en Gumroad: https://drbrentallenjensen.gumroad.com/l/lavsuq
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B

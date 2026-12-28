# ambitionmagician/drbrentallenjensen-mud-loggers-eye

## Resumen

Mud Logger's Eye Specialist (Demo) es un ajuste fino del modelo base HuggingFaceTB.SmolLM3-3B, publicado por ambitionmagician (atribuido a Dr. Brent Allen Jensen, Radical Blueprinting Research). Está orientado a un dominio muy concreto: técnicas de mud logging, análisis de cuttings y evaluación de emplazamientos de perforación. El modelo se distribuye como archivo GGUF cuantizado en Q4_K_M (unos 1,9 GB) y se presenta como una demo gratuita que funciona en local sin depender de la nube ni de cuentas de usuario.

El interés práctico radica en que lleva el ajuste especializado al terreno del despliegue en el borde: un modelo de 3.075.098.624 parámetros (aproximadamente 3B) con pesos cuantizados a 4 bits que cabe en equipos convencionales y se ejecuta mediante Ollama o cualquier runner compatible con llama.cpp. El autor declara un incremento de +0,6640 de F1 medio sobre conjuntos de tokens frente al modelo base en su examen interno de mud logging, medido sobre ejercicios plantillados dentro de la distribución, no sobre datos de campo.

Con 260 descargas y 0 likes en el Hub, es un artefacto de nicho, de reciente publicación (creado el 19 de diciembre de 2026 y actualizado el 27 de diciembre de 2026). Está pensado como apoyo de estudio y referencia, no como sustituto del juicio de un profesional autorizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM3-3B); detalles específicos de atención y capas no disponibles |
| Parametros totales | 3.075.098.624 (aproximadamente 3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única variante publicada en el repositorio) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B de Hugging Face, un transformer de aproximadamente 3.000 millones de parámetros, sobre el que se ha aplicado un adaptador especializado de mud logging ("Mud Logger's Eye") y cuyo resultado se ha fusionado y cuantizado a GGUF Q4_K_M. La model card describe el proceso como "base model: HuggingFaceTB/SmolLM3-3B con mi adaptador especializado Mud Logger's Eye fusionado, cuantizado GGUF Q4_K_M".

No se publican en la información disponible el número de tokens de entrenamiento del ajuste, la composición del dataset ni si se emplearon técnicas de alineamiento como RLHF, DPO o RLVR. Tampoco se detallan innovaciones técnicas singulares más allá de la fusión del adaptador y la cuantización a 4 bits. La evaluación declarada por el autor es un "sealed exam receipt" con una mejora de +0,6640 de F1 medio sobre conjuntos de tokens respecto al modelo base, sobre un examen de mud logging de retención con ejercicios plantillados en la distribución; el propio autor advierte que una puntuación de ejercicio no garantiza el rendimiento en campo.

## Capacidades

- Generación de texto en inglés con sesgo conversacional (etiqueta `conversational` en el Hub).
- Explicación de conceptos de mud logging, descripción e interpretación de cuttings y lectura de registros de lodo.
- Elaboración de ejemplos resueltos paso a paso, comparación entre opciones técnicas y formulación de preguntas de examen.
- Soporte de conversaciones multiturno dentro de la ventana de contexto del modelo base (longitud exacta no disponible).
- Ejecución local y offline mediante Ollama o runners compatibles con llama.cpp.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling o agentes multi-paso en la información disponible.

## Casos de uso

- Formación de nuevos operarios en el manejo de registros de lodo: el modelo actúa como compañero de estudio que explica conceptos, plantea preguntas de repaso y corrige respuestas antes de un examen o de una incorporación al turno.
- Consulta en campo sin conectividad: al ejecutarse en local sobre un portátil con Ollama, permite resolver dudas sobre descripción de cuttings o interpretación de un registro cuando no hay acceso a internet en el emplazamiento.
- Apoyo a la preparación de preguntas para especialistas: sirve para redactar baterías de preguntas técnicas que después se contrastan con un ingeniero de lodos o un geólogo acreditado.
- Elaboración de material didáctico interno: generación de ejemplos resueltos y comparativas de técnicas de evaluación de cuttings para manuales de formación de la plantilla.
- Prácticas de examen autoformadas: dado que el autor reporta un rendimiento superior al base en su examen interno de mud logging, el modelo es adecuado para simulacros de evaluación de conocimientos dentro de la distribución de entrenamiento.
- Prototipado de asistentes de nicho en el borde: como demo pequeña (1,9 GB en Q4_K_M), permite validar flujos de integración con llama.cpp u Ollama en entornos con recursos limitados antes de invertir en modelos mayores.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| Examen interno de Mud Logger's Eye (F1 medio sobre conjuntos de tokens) | +0,6640 respecto al modelo base | Ejercicios plantillados en la distribución, conjunto de retención del autor; no es una garantía de campo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2–2,5 GB en cuantización Q4_K_M (archivo de 1,9 GB más overhead de contexto y KV cache), dependiendo de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (por ejemplo, GTX 1650 4 GB, RTX 3050, RTX 4060); también funciona en CPU con llama.cpp u Ollama, con mayor latencia.
- Cabe en GPU consumer: sí, en modelos con 4 GB o más de VRAM; en configuraciones de 8 GB o más queda margen amplio para contexto largo.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-mud-loggers-eye`), llama.cpp y cualquier runner compatible con GGUF; también compatible con endpoints según la etiqueta del Hub. No se documenta soporte específico para vLLM o TGI con este archivo GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-mud-loggers-eye | 3.075.098.624 (aprox. 3B) | no disponible | Mud logging, cuttings, evaluación de emplazamiento | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B (modelo base) | aprox. 3B | no disponible en esta ficha | Generalista, multilingüe | Apache-2.0 (según el modelo base referenciado) | Pesos originales y GGUF en Hugging Face |
| Otros ajustes de dominio sobre modelos de 3B | no disponible | no disponible | variable | variable | no disponible |

La comparación directa con el modelo base es la más informativa: el ajuste especializado añade vocabulario y comportamiento de dominio a costa de una posible pérdida de generalidad, y el autor declara una mejora de +0,6640 de F1 en su examen interno. No se dispone de datos verificables sobre otros modelos especializados comparables en mud logging.

## Limitaciones y advertencias

- El propio autor advierte de que es un modelo pequeño y que "puede ser fluido y estar equivocado"; recomienda verificar cualquier dato crítico contra fuentes primarias.
- Riesgo de alucinación relevante en un dominio técnico y regulado: no debe usarse como sustituto del juicio de un profesional autorizado, de la normativa vigente ni de los procedimientos del emplazamiento.
- La puntuación de +0,6640 de F1 procede de ejercicios plantillados en la distribución y no constituye una garantía de rendimiento en condiciones de campo.
- Soporte exclusivo de inglés; no se declara ni se garantiza el funcionamiento en castellano u otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones largas o análisis de registros extensos.
- Al ser una demo con cuantización Q4_K_M, la precisión puede ser inferior a la de los pesos en precisión completa del ajuste original, que no se publican en el repositorio.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes, pero el modelo base y el adaptador deben cumplir también sus propias condiciones; conviene revisar los términos del ajuste antes de integrarlo en un producto.
- Adopción mínima (260 descargas, 0 likes) y publicación muy reciente: no existe comunidad ni validación independiente documentada.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-mud-loggers-eye
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-mud-loggers-eye
- Modelo base: HuggingFaceTB/SmolLM3-3B (referenciado en la model card; no se proporciona URL directa en la información disponible)

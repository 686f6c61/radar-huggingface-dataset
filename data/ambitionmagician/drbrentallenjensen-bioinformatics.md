# ambitionmagician/drbrentallenjensen-bioinformatics

## Resumen

`ambitionmagician/drbrentallenjensen-bioinformatics` es un ajuste fino (fine-tune) de tipo especialista sobre el modelo base `HuggingFaceTB/SmolLM3-3B`, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). El modelo está orientado a bioinformática: análisis computacional de datos biológicos, alineamiento de secuencias, planificación de pipelines de análisis y uso de herramientas genómicas. Se distribuye como GGUF cuantizado en Q4_K_M (aproximadamente 1,9 GB), pensado para ejecutarse en local con Ollama o cualquier runtime compatible con llama.cpp, sin conexión a la nube ni cuentas de usuario.

El modelo se presenta explícitamente como una demo gratuita de un kit mayor ("Pro kit") que el autor comercializa por separado. El autor reporta una mejora de +0,1600 en F1 medio por conjunto de tokens (token-set F1) sobre el modelo base en un examen de bioinformática propio, con ejercicios plantillados en distribución; el propio autor advierte de que esa métrica de entrenamiento no garantiza rendimiento en campo. La licencia es Apache-2.0 y el único idioma declarado es inglés.

Por su tamaño (3B parámetros) y su empaquetado en GGUF, la ficha es relevante para desarrolladores que necesiten un asistente de estudio o de apoyo a la planificación bioinformática en entornos sin conectividad, aunque con las cautelas propias de un modelo pequeño y de un ajuste fino de autor único sin evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del base SmolLM3-3B; detalles específicos no disponibles) |
| Parametros totales | 3B (según el modelo base SmolLM3-3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada en la información disponible) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M, ~1,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B`, un transformer de 3.000 millones de parámetros de Hugging Face. Según la model card, el autor ha fusionado (merged) un adaptador especialista de bioinformática sobre el modelo base y posteriormente lo ha cuantizado a GGUF Q4_K_M.

No se proporcionan detalles sobre el dataset de ajuste fino (número de tokens, composición, si hubo RLHF, DPO o SFT puro), ni sobre hiperparámetros de entrenamiento. La única evidencia de rendimiento reportada es una "sealed exam receipt" con un delta de +0,1600 en F1 medio por conjunto de tokens frente al base en un examen de bioinformática propio, compuesto por ejercicios plantillados en distribución. El autor subraya que la puntuación en un examen de entrenamiento no constituye una garantía de rendimiento en campo.

## Capacidades

- Generación de texto en inglés orientada a bioinformática: explicación de conceptos, comparación de opciones y recorrido de ejemplos trabajados.
- Apoyo al estudio: explicaciones simplificadas, preguntas de repaso tipo examen y redacción de preguntas para consultar a un experto humano.
- Planificación de pipelines de análisis computacional de datos biológicos.
- Explicación de alineamiento de secuencias y uso de herramientas genómicas.
- Ejecución offline en hardware de consumo mediante Ollama o llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso explícito, visión, audio ni modo de pensamiento (etiquetas think) en la información disponible.

## Casos de uso

- Estudio y repaso de bioinformática: el modelo puede explicar conceptos de alineamiento de secuencias o de análisis genómico y generar preguntas de práctica antes de un examen, aprovechando su ajuste específico al dominio.
- Planificación de pipelines de análisis: útil para esbozar los pasos de un flujo de trabajo (por ejemplo, control de calidad, alineamiento, llamada de variantes) y comparar alternativas de herramientas, siempre con verificación posterior contra documentación primaria.
- Asistencia en campo o sin conectividad: al ejecutarse en local con Ollama o llama.cpp, permite consultas sobre análisis biológicos en aviones, zonas rurales o entornos con red restringida.
- Redacción de preguntas para expertos: el modelo puede ayudar a formular preguntas concretas y bien estructuradas para consultar a un especialista humano o a un servicio profesional.
- Apoyo docente y material de formación: generación de ejemplos trabajados y explicaciones introductorias para cursos o talleres de bioinformática, con revisión humana obligatoria.
- Prototipado de asistentes especializados: como base para desarrolladores que quieran evaluar el comportamiento de un especialista pequeño en GGUF antes de invertir en modelos mayores o en un kit comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato reportado por el autor es:

| Metrica | Valor | Contexto |
|---|---|---|
| Delta F1 medio por conjunto de tokens vs. base SmolLM3-3B | +0,1600 | Examen de bioinformática propio, ejercicios plantillados en distribución (no es una garantía de campo) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB para el archivo GGUF Q4_K_M, más overhead de contexto y runtime (del orden de 2-3 GB en total, estimación orientativa; no confirmada en la información disponible).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo es apto para GPU de consumo.
- Cabe en GPU de consumo: sí, al ser un GGUF Q4_K_M de ~1,9 GB es ejecutable en GPU de gama media y en CPU con llama.cpp; no se especifican modelos concretos.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-bioinformatics`) y cualquier runtime compatible con llama.cpp. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-bioinformatics | 3B | no disponible | Delta +0,1600 F1 token-set vs. base en examen propio | Apache-2.0 | GGUF Q4_K_M en HF y Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | 3B | no disponible en esta ficha | Referencia del delta anterior | Apache-2.0 | HF |
| Otros especialistas de bioinformática de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría (especialistas de bioinformática de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeño (3B) y demo: el propio autor advierte de que puede ser fluido y estar equivocado ("fluent and wrong"); toda afirmación crítica debe verificarse contra fuentes primarias.
- Riesgo de alucinación relevante en un dominio técnico como la bioinformática, donde errores en nombres de herramientas, parámetros o procedimientos pueden tener consecuencias.
- No es sustituto del juicio profesional licenciado, de la normativa vigente ni de los procedimientos de cada centro; el autor lo declara explícitamente.
- Único idioma declarado: inglés. No hay soporte documentado de español.
- La métrica reportada (+0,1600 F1) proviene de un examen propio con ejercicios plantillados en distribución; no es una evaluación independiente ni garantiza rendimiento en campo.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y avisos correspondientes; no obstante, el autor comercializa un "Pro kit" separado, por lo que conviene revisar si el modelo demo tiene restricciones adicionales no reflejadas en la model card.
- Sin datos de contexto máximo, sesgos conocidos ni evaluación de robustez en la información disponible.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria ni informes de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-bioinformatics
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-bioinformatics
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B

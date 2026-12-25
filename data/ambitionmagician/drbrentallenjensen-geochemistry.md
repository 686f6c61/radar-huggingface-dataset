# ambitionmagician/drbrentallenjensen-geochemistry

## Resumen

`ambitionmagician/drbrentallenjensen-geochemistry` es un modelo especializado en geoquímica publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de un ajuste fino de SmolLM3-3B de HuggingFaceTB al que se ha fusionado un adaptador de dominio geoquímico y que se distribuye únicamente en formato GGUF cuantizado en Q4_K_M, con un tamaño de repositorio de aproximadamente 1,9 GB.

El modelo está pensado como asistente de estudio y consulta offline sobre química de rocas, aguas y materiales terrestres: interpretación de tablas de ensayo, procesos de meteorización, seguimiento de elementos en un sistema y explicaciones divulgativas. Su relevancia práctica radica en que funciona en hardware convencional sin conexión ni cuenta en la nube, lo que permite usarlo en campo o en entornos sin red.

El autor lo presenta explícitamente como una demo gratuita de su kit "Pro", que combina un especialista mayor con una biblioteca de referencia consultable. Los datos disponibles son limitados: no hay información pública sobre la longitud de contexto, los datos de entrenamiento ni benchmarks estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base: SmolLM3-3B, familia de transformers; detalles de atención y capas no especificados) |
| Parámetros totales | 3.075.098.624 (~3,08 mil millones) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (publicado); no se documentan otras variantes |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y runners compatibles) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo parte de `HuggingFaceTB/SmolLM3-3B`, un transformer de 3,08 mil millones de parámetros, y que se le ha fusionado un adaptador especializado en geoquímica desarrollado por el autor antes de cuantizarlo a GGUF Q4_K_M. No se especifican el número de tokens de entrenamiento, la composición del dataset del adaptador, ni si hubo fases de RLHF o DPO.

El único dato cuantitativo de evaluación es un "recibo de examen sellado": una mejora de **+0,6137 en F1 medio por conjunto de tokens** sobre el modelo base en un examen de geoquímica propio mantenido fuera de entrenamiento. El autor advierte que se trata de ejercicios plantillados en distribución y que la puntuación en un simulacro no garantiza el rendimiento en campo real.

## Capacidades

- Generación de texto conversacional en inglés con enfoque en geoquímica.
- Explicación de conceptos de química de rocas, aguas y materiales terrestres.
- Interpretación y discusión de tablas de ensayo (assays).
- Descripción de procesos de meteorización y de transporte de elementos en sistemas naturales.
- Comparación de opciones o métodos y desarrollo de ejemplos resueltos paso a paso.
- Función de tutor: formular preguntas de repaso antes de un examen o preparar preguntas para consultar a un experto.
- Ejecución totalmente offline en hardware convencional.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Interpretación de tablas de ensayo geoquímico: el modelo puede explicar qué representa cada óxido o elemento y orientar sobre relaciones entre ellos, útil para estudiantes o técnicos que revisan resultados preliminares.
- Apoyo al estudio académico: repaso de conceptos de meteorización, ciclos de elementos o petrología química, con explicaciones simplificadas y preguntas de autoevaluación.
- Preparación de preguntas para un especialista: el modelo ayuda a redactar consultas concretas antes de contactar con un geoquímico profesional, ahorrando tiempo en revisiones preliminares.
- Uso en campo sin conectividad: al ejecutarse offline vía Ollama o llama.cpp, permite consultas rápidas durante trabajo de campo en zonas sin cobertura.
- Formación interna en empresas mineras o de exploración: como material de refuerzo para personal no especialista que necesita vocabulario y conceptos básicos de geoquímica.
- Borradores de documentación técnica divulgativa: generación de explicaciones preliminares de procesos geoquímicos que después se revisan con fuentes primarias.
- Exploración de flujos con modelos pequeños cuantizados: como referencia para desarrolladores que quieren evaluar el rendimiento de un especialista de 3B en Q4_K_M en sus propias GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de evaluación es el siguiente, reportado por el autor:

| Evaluación | Modelo base | Modelo especializado | Métrica |
|---|---|---|---|
| Examen de geoquímica propio (held-out, ejercicios plantillados) | Referencia | Delta +0,6137 | F1 medio por conjunto de tokens |

El autor advierte que esta métrica proviene de ejercicios en distribución y no debe interpretarse como garantía de calidad en consultas reales de campo.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M el archivo pesa aproximadamente 1,9 GB, por lo que se necesita alrededor de 2,5–3,5 GB de VRAM para cargar el modelo con contexto corto; el consumo crece con la longitud de contexto, que no está documentada.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM. Funciona en GPUs de consumo como RTX 3050, RTX 3060, RTX 4060, RTX 4070 o superiores; en GPUs profesionales (A100, H100) se ejecuta sin problema pero está muy infrautilizado.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más. También es viable en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-geochemistry`), llama.cpp y cualquier runner compatible con GGUF. El modelo aparece marcado como `endpoints_compatible` en el Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados para este modelo especializado. Como referencia estructural puede compararse con su modelo base, aunque no hay resultados de benchmarks que permitan contrastarlos:

| Aspecto | drbrentallenjensen-geochemistry | HuggingFaceTB/SmolLM3-3B |
|---|---|---|
| Parámetros totales | ~3,08 mil millones | ~3,08 mil millones |
| Especialización | Geoquímica (adaptador fusionado) | Modelo generalista |
| Formato publicado | GGUF Q4_K_M | Safetensors y formatos estándar del ecosistema |
| Licencia | Apache-2.0 | Apache-2.0 |
| Idiomas | Inglés | Inglés y multilingüe (según model card del base) |
| Benchmarks publicados | Ninguno salvo el examen propio del autor | Sí (no incluidos aquí) |

Otros modelos especializados en ciencias de la Tierra o química de tamaño similar no están identificados en la información disponible.

## Limitaciones y advertencias

- Es un modelo de demostración; el propio autor advierte que "puede ser fluido y estar equivocado" y recomienda verificar todo dato crítico con fuentes primarias.
- Riesgo alto de alucinación en cifras, reacciones, nombres de minerales y regulaciones, dado el tamaño reducido y la falta de una biblioteca de referencia integrada (reservada al kit "Pro").
- Solo soporta inglés; no hay evidencia de calidad en castellano.
- No hay información documentada sobre longitud de contexto, sesgos específicos ni composición del dataset de entrenamiento.
- La evaluación reportada proviene de un examen propio del autor con ejercicios plantillados, no de benchmarks independientes; su generalización es limitada.
- La licencia Apache-2.0 permite uso comercial, pero el autor hace una advertencia explícita de que el modelo no sustituye el juicio de un profesional licenciado, las regulaciones vigentes ni los procedimientos de sitio.
- Es una demo gratuita: el autor remite a su kit "Pro" para casos de uso más exigentes, lo que implica funcionalidad limitada en la versión pública.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geochemistry
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geochemistry
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B

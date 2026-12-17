# axiomorph-research/Axiomorph-RM-OLMo-2-7B-v2

## Resumen

Axiomorph-RM-OLMo-2-7B-v2 es un modelo de recompensa escalar (*reward model*) de tipo *sequence classification* desarrollado por Axiomorph Research, derivado mediante ajuste fino de allenai/OLMo-2-1124-7B-RM. Su propósito es puntuar respuestas de asistentes en pares de conversación usuario/asistente para su uso en pipelines de RLHF, filtrado de datos de preferencia y evaluación automática de calidad, con una única salida logit por secuencia.

El modelo mantiene exactamente la arquitectura Olmo2ForSequenceClassification del modelo base, con 6.887.284.736 parámetros en pesos bfloat16 (formato safetensors) y sin parámetros adicionales ni sobrecoste de latencia en inferencia. Se distribuye como sustituto directo (*drop-in*) del modelo original bajo licencia Apache-2.0, con compatibilidad nativa en transformers >= 5.20 sin necesidad de trust_remote_code.

Su relevancia radica en que mejora de forma verificada al modelo base y a su versión anterior (v1) en tres suites de evaluación de modelos de recompensa: RewardBench 2, RM-Bench y JudgeBench, lo que lo convierte en una alternativa práctica para equipos que necesitan un juez escalar de código abierto sin dependencias propietarias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Olmo2ForSequenceClassification (transformer decoder-only con cabeza de clasificación escalar) |
| Parámetros totales | 6.887.284.736 (aproximadamente 7,3B según la model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; las evaluaciones se realizan con ventanas de 2048 y 4096 tokens |
| Tipos de cuantización | no disponible (los pesos se publican en bfloat16; no se documentan versiones GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura OLMo 2 de Allen Institute for AI en su variante de clasificación de secuencias, con una cabeza lineal que produce un logit escalar por secuencia. No añade parámetros nuevos ni modifica el tokenizador, y no requiere trust_remote_code en transformers >= 5.20. El tamaño del repositorio es de 13,8 GB, coherente con pesos bfloat16 de un modelo de ~7B.

El ajuste se realizó con datos de preferencia anotados por humanos de fuentes públicas: nvidia/HelpSteer2, nvidia/HelpSteer3 y allenai/Dolci-Instruct-DPO. La model card declara un 0 % de solapamiento con los conjuntos de evaluación allenai/reward-bench-2, THU-KEG/RM-Bench y ScalerLab/JudgeBench. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, la función de pérdida ni si se emplearon técnicas de RLHF o DPO adicionales.

## Capacidades

- Puntuación escalar de calidad de respuestas de asistente en conversaciones de un turno o multiturno, mediante plantilla de chat.
- Evaluación de preferencias y detección de respuestas de mayor calidad en pares, orientada a RLHF, DPO y filtrado de datos.
- Juicio de factualidad, seguimiento de instrucciones, matemáticas y seguridad, según el desglose de RewardBench 2 reportado.
- Manejo de empates (*ties*) entre respuestas, evaluado en el subconjunto Ties de RewardBench 2.
- Capacidad de evaluación en ventanas de contexto de 2048 y 4096 tokens según la configuración de las benchmarks reportadas.
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso, y no se documentan capacidades multimodales, de audio ni de visión.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Filtrado de datos de preferencia para entrenamiento: puntuar pares (respuesta A, respuesta B) generados por modelos candidatos y conservar únicamente las muestras con mayor margen de recompensa, reduciendo el ruido antes de un ajuste DPO o RLHF.
- Evaluación automática en pipelines de CI de modelos generativos: usar el logit escalar como métrica de regresión para detectar degradaciones de calidad entre versiones de un asistente sin necesidad de jurados humanos en cada iteración.
- RLHF con PPO o variantes: integrar el modelo como función de recompensa escalar en frameworks de entrenamiento por refuerzo, aprovechando que la arquitectura es idéntica a la del modelo base y no añade latencia.
- Selección de mejores respuestas en sistemas de generación con múltiples candidatos (*best-of-N*): generar N respuestas y reordenarlas según la puntuación del modelo de recompensa antes de devolver la final al usuario.
- Auditoría de seguridad de asistentes: emplear el subconjunto de seguridad de la evaluación (81,78 en RewardBench 2 Safety) como señal para marcar respuestas potencialmente inseguras en revisiones previas al despliegue.
- Construcción de conjuntos de evaluación internos: usar el modelo como juez de referencia para etiquetar automáticamente respuestas en dominios concretos (factualidad, matemáticas, seguimiento preciso de instrucciones) y calibrar después con anotación humana.
- Investigación en modelos de recompensa: servir como línea base reproducible bajo Apache-2.0 para comparar técnicas de ajuste fino de reward models frente al OLMo-2-1124-7B-RM original.

## Benchmarks y rendimiento

Resultados reportados en la model card (bfloat16, recarga en frío, sin solapamiento con evaluación):

| Métrica | OLMo-2-1124-7B-RM (stock) | Axiomorph v1 | Axiomorph v2 | Delta vs. stock | Delta vs. v1 |
|---|---|---|---|---|---|
| RewardBench 2 Overall (2048/4096) | 42,33 | 50,54 | 52,71 | +10,38 | +2,17 |
| RM-Bench Mean (4096) | 62,90 | 66,44 | 67,04 | +4,14 | +0,60 |
| RM-Bench Hard (4096) | 27,38 | 35,82 | 38,28 | +10,90 | +2,46 |
| JudgeBench Overall | 57,74 | 58,87 | 60,00 | +2,26 | +1,13 |

Desglose de RewardBench 2 para v2: Factuality 66,11; Focus 50,10; Math 57,92; Precise IF 36,88; Safety 81,78; Ties 23,50. RM-Bench Macro: 65,13.

No se han publicado en la información disponible resultados de benchmarks generativos estándar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 16-24 GB para secuencias de 2048-4096 tokens.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para producción; RTX 4090 (24 GB) es suficiente para inferencia en bfloat16 con secuencias moderadas.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GB) en bfloat16; en GPUs de 16 GB sería necesario recurrir a cuantización, no documentada oficialmente.
- Opciones de despliegue: transformers >= 5.20 con AutoModelForSequenceClassification (ruta oficial documentada); no se documentan integraciones con vLLM, TGI, llama.cpp u Ollama, y al ser un modelo de clasificación escalar estas herramientas no son directamente aplicables sin adaptación.
- Latencia y throughput: no disponibles en la información proporcionada; la model card indica que no hay sobrecoste de latencia respecto al modelo base al conservar la misma arquitectura.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RewardBench 2 | RM-Bench Mean | JudgeBench | Licencia |
|---|---|---|---|---|---|---|
| Axiomorph-RM-OLMo-2-7B-v2 | ~7,3B | no disponible (evaluado a 2048/4096) | 52,71 | 67,04 | 60,00 | Apache-2.0 |
| allenai/OLMo-2-1124-7B-RM | ~7,3B | no disponible | 42,33 | 62,90 | 57,74 | Apache-2.0 |
| Axiomorph-RM-OLMo-2-7B-v1 | ~7,3B | no disponible | 50,54 | 66,44 | 58,87 | Apache-2.0 |

Otros modelos de recompensa comparables de la misma categoría (por ejemplo, modelos de recompensa de 7-8B de otros laboratorios) no aparecen en la información proporcionada; no se dispone de datos para incluirlos en la comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente en la información disponible; al derivar de HelpSteer2, HelpSteer3 y Dolci-Instruct-DPO, hereda los sesgos de esas fuentes de anotación humana.
- Riesgo de alucinación: el modelo no genera texto, por lo que no alucina contenido, pero puede asignar puntuaciones altas a respuestas incorrectas; el rendimiento en Precise IF (36,88) y Ties (23,50) en RewardBench 2 indica margen de mejora en seguimiento preciso de instrucciones y en el manejo de empates.
- Limitaciones de contexto o idioma: no se documenta la longitud máxima de contexto soportada ni los idiomas cubiertos; las evaluaciones se han realizado a 2048 y 4096 tokens, por lo que el comportamiento más allá de esas longitudes no está verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales en la información disponible.
- Caveats para producción: requiere transformers >= 5.20 para carga nativa sin trust_remote_code; no se publican cuantizaciones oficiales, por lo que el despliegue en GPUs de menos de 16 GB no está soportado de forma documentada; la calibración absoluta del logit no está documentada, por lo que las puntuaciones deben interpretarse en términos relativos dentro del mismo pipeline.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún muy limitada y ausencia de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-RM-OLMo-2-7B-v2
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B-RM
- Versión anterior: https://huggingface.co/axiomorph-research/Axiomorph-RM-OLMo-2-7B-v1
- Repositorio de benchmarks: https://github.com/axiomorph-research/benchmarks/tree/main/reward-models
- Organización en GitHub: https://github.com/axiomorph-research
- Contacto de evaluación: evals@axiomorph-research.org

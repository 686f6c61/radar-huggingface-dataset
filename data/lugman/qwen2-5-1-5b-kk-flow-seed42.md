# lugman/Qwen2.5-1.5B-KK-Flow-Seed42

## Resumen

Qwen2.5-1.5B-KK-Flow-Seed42 es un ajuste fino del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman, especializado en la resolución de puzles lógicos del tipo "caballeros y escuderos" (Knights and Knaves) con razonamiento paso a paso. El modelo parte de la base instructiva de Qwen y se entrena sobre un conjunto de 3.000 puzles de 3 a 5 personas cuyas soluciones fueron redactadas por Claude Haiku 5.5, empleando la semilla 42 para el entrenamiento.

La relevancia de este modelo es acotada y muy específica: no busca competir en capacidades generales, sino medir hasta qué punto un ajuste fino sobre un dominio lógico estrecho mejora el rendimiento en esa tarea concreta. Con 1.543.714.304 parámetros y arquitectura Qwen2, se posiciona como un modelo pequeño, desplegable en hardware de consumo, orientado a investigación sobre razonamiento estructurado y generalización fuera de distribución.

El modelo mantiene la licencia Apache 2.0 del original y se distribuye en formato safetensors para transformers. Su interés principal radica en la comparación entre el rendimiento dentro del dominio de entrenamiento (75,7% en puzles de 3 a 5 personas) y fuera de él (36,4% en puzles de 6 a 8 personas), lo que lo convierte en un caso de estudio sobre sobreajuste y transferencia en tareas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas por el autor) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atención por grupos de consultas (GQA), normalización RMSNorm y activaciones SwiGLU, con 1.543.714.304 parámetros totales. No incorpora innovaciones arquitectónicas propias; el ajuste fino se aplica sobre los pesos del modelo base sin cambios estructurales documentados.

El entrenamiento se realizó sobre el dataset lugman/KK-Haiku-5.5-Flow-3to5-3000, compuesto por 3.000 puzles de Knights and Knaves de 3 a 5 personas con soluciones paso a paso generadas por Claude Haiku 5.5, usadas tal cual (conjunto "Flow"). Se ejecutaron tres épocas, con ramas `epoch-1` y `epoch-2` que contienen los pesos intermedios. No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales sobre el ajuste supervisado. La semilla empleada es la 42.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instructivo.
- Razonamiento lógico estructurado, específicamente en puzles de Knights and Knaves de 3 a 5 personas, con soluciones paso a paso.
- Resolución de problemas matemáticos de nivel escolar y competición (MATH), con rendimiento limitado (24,5% de precisión).
- Seguimiento de instrucciones (IFEval) con precisión del 24,6%, considerablemente por debajo de modelos instructivos generales.
- Generación de código Python a nivel de resolución de problemas (MBPP, 38,7% de pass rate).
- Razonamiento científico de opción múltiple (ARC-Challenge, 53,6%).
- Soporte de tool calling y function calling: no documentado específicamente para este ajuste; probable herencia parcial del modelo base, sin garantías.
- Capacidades de agente y razonamiento multi-paso: limitadas al dominio de entrenamiento; no se documentan capacidades agénticas generales.
- Capacidades multilingües: restringidas al inglés según la model card.
- Modo thinking explícito: no documentado; el entrenamiento emplea soluciones paso a paso, pero no se especifican etiquetas think.

## Casos de uso

- Investigación sobre razonamiento lógico: el modelo sirve como banco de pruebas para estudiar cómo el ajuste fino sobre un dominio estrecho afecta a la generalización, comparando los resultados en puzles de 3-5 personas (75,7%) frente a 6-8 personas (36,4%).
- Evaluación de sobreajuste en modelos pequeños: útil para experimentos que midan la brecha entre rendimiento dentro y fuera de distribución con solo 1.500 millones de parámetros y recursos de consumo.
- Generación de soluciones paso a paso para puzles de Knights and Knaves: puede emplearse como generador de explicaciones en herramientas educativas o de entrenamiento lógico, siempre con verificación humana.
- Prototipado de pipelines de razonamiento simbólico: integrable en flujos que combinen un LLM pequeño con un verificador formal para validar las soluciones producidas.
- Docencia y divulgación: ejemplo práctico de ajuste fino supervisado con transformers sobre un dataset sintético generado por otro modelo, útil en cursos de NLP.
- Pruebas de despliegue ligero: con 1.500 millones de parámetros, sirve para validar infraestructura de inferencia (vLLM, TGI, llama.cpp) en entornos con recursos limitados antes de escalar a modelos mayores.
- Comparación de metodologías de destilación: al usar soluciones de Claude Haiku 5.5 como datos de entrenamiento, permite estudiar la transferencia de razonamiento entre modelos de distinta escala.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje.

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 75,7 |
| Knights and Knaves, 6-8 personas (accuracy) | 36,4 |
| MATH (accuracy) | 24,5 |
| IFEval (accuracy) | 24,6 |
| ARC-Challenge (accuracy) | 53,6 |
| MBPP (pass rate) | 38,7 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 5 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB para pesos; en 4 bits, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente en FP16; en cuantización 4 bits cabe en GPUs de 4 GB o incluso en CPU con llama.cpp.
- Cabe holgadamente en GPU de consumo: sí, en todas las RTX modernas y en GPUs de portátil con 8 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles, y previsiblemente vLLM y llama.cpp si se generan cuantizaciones GGUF, aunque el autor no las publica.
- Latencia y throughput estimados: no disponibles; para un modelo de 1,5B en una RTX 4090 en FP16 se espera un throughput del orden de miles de tokens por segundo en batch, pero no hay mediciones publicadas para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-Flow-Seed42 | 1,54B | no disponible | Puzles Knights and Knaves | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | 32.768 tokens (según model card del original) | Instrucciones generales | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B (base preentrenado) | 1,54B | 32.768 tokens (según model card del original) | Generación general | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre este ajuste y el modelo base en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen2.5-1.5B-Instruct, puede heredar sesgos del modelo base y del corpus sintético de Claude Haiku 5.5.
- Riesgo de alucinación: elevado en tareas fuera del dominio de entrenamiento; el rendimiento en IFEval (24,6%) y MATH (24,5%) sugiere una capacidad general limitada y propensión a errores en razonamiento no estructurado.
- Limitación de contexto: la longitud de contexto no está documentada en la model card de este ajuste; debe consultarse la del modelo base, aunque el ajuste fino podría haberla alterado.
- Limitación de idioma: solo inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5 también es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun así, conviene revisar los términos del dataset de entrenamiento.
- Caveat de producción: el modelo está entrenado para un dominio muy estrecho y su uso en producción general no está recomendado; la brecha de 39,3 puntos entre puzles de 3-5 y 6-8 personas indica un sobreajuste significativo al tamaño de puzle visto en entrenamiento.
- Datos sintéticos: las soluciones de entrenamiento fueron generadas por Claude Haiku 5.5, lo que puede introducir errores sistemáticos o estilos de razonamiento específicos del generador.
- Madurez: con 57 descargas y 0 likes, el modelo carece de validación comunitaria y de informes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-Flow-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Haiku-5.5-Flow-3to5-3000
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct

# 0xemkey/smollm2-360m-robotics-dapt

## Resumen

SmolLM2-360M Robotics DAPT es un checkpoint de preentrenamiento adaptado al dominio (Domain-Adaptive Pretraining, DAPT) derivado de HuggingFaceTB/SmolLM2-360M, el modelo de lenguaje compacto de Hugging Face. Lo publica el desarrollador independiente Mehmet Kara (0xemkey) como parte de un portafolio de experimentos de ajuste de modelos para robótica. El objetivo declarado es especializar un modelo de 361,8 millones de parámetros en vocabulario y estructuras propias del dominio robótico mediante continuación del preentrenamiento sobre datos de ese dominio.

La relevancia de esta ficha es doble. Por un lado, documenta un intento de adaptación de dominio sobre un modelo muy pequeño, una línea de trabajo útil para despliegues en hardware limitado. Por otro, el autor publica explícitamente un resultado negativo: tanto el modelo base como el checkpoint adaptado obtienen 0/24 en el benchmark ART v1, lo que sugiere que 360M parámetros es un suelo de capacidad para esa tarea concreta. Es, por tanto, un artefacto de investigación que conviene leer con expectativas ajustadas.

El modelo hereda la arquitectura transformer decoder-only de SmolLM2-360M y se distribuye en formato safetensors con pesos en precisión completa, sin cuantizaciones publicadas. La licencia es restrictiva (todos los derechos reservados, solo investigación no comercial), lo que limita su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M) |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base SmolLM2-360M soporta 8.192 tokens, dato no confirmado para este checkpoint) |
| Tipos de cuantizacion | No se publican cuantizaciones; pesos en safetensors (precisión original) |
| Idiomas soportados | No disponible |
| Licencia | All rights reserved, solo investigación no comercial (upstream Apache-2.0) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,7 GB |
| Modelo base | HuggingFaceTB/SmolLM2-360M |
| Tipo de artefacto | Checkpoint DAPT (continued pretraining) |
| Pipeline declarado | robotics |

## Arquitectura y entrenamiento

El checkpoint parte de SmolLM2-360M, un transformer decoder-only denso de 361,8 millones de parámetros. Sobre esa base se aplica un proceso de preentrenamiento adaptado al dominio (DAPT): continuación del preentrenamiento con datos del dominio robótico para desplazar la distribución del modelo hacia ese vocabulario y esas estructuras. La model card no detalla el volumen de tokens empleados, la composición exacta del corpus ni si hubo fases posteriores de ajuste supervisado o preferencias (RLHF/DPO); esos datos no están disponibles.

El autor mantiene los datasets de entrenamiento privados por defecto y solo los comparte en colaboraciones de investigación verificadas. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, mezcla de expertos) más allá de la propia adaptación de dominio. El resultado publicado es un resultado negativo controlado: el checkpoint no mejora al base en el benchmark ART v1 y además baja ligeramente la tasa de sintaxis válida (70,8 % frente a 79,2 %), lo que indica que la adaptación no aporta ganancia medible a este tamaño.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base SmolLM2-360M.
- Vocabulario y estructuras sesgadas hacia el dominio robótico por efecto del DAPT.
- Generación de código y texto técnico a nivel básico, limitada por el tamaño del modelo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).
- No se han publicado capacidades especiales adicionales más allá de la adaptación de dominio.

## Casos de uso

- Investigación sobre adaptación de dominio (DAPT): sirve como caso de estudio reproducible de cómo un corpus de dominio afecta a un modelo de 360M, incluido el resultado negativo documentado.
- Evaluación de suelos de capacidad: útil para estudiar a partir de qué tamaño un modelo deja de rendir en tareas de robótica estructurada, dado el 0/24 en ART v1.
- Prototipado en hardware muy limitado: con 361,8M parámetros y 0,7 GB de pesos, cabe en entornos con poca memoria para pruebas de generación de texto técnico.
- Generación de descripciones y anotaciones de dominio robótico: puede emplearse para producir texto auxiliar (descripciones de tareas, notas técnicas) en pipelines internos de investigación.
- Baseline en experimentos comparativos: punto de partida para medir el efecto de técnicas posteriores (SFT, LoRA, RLHF) sobre el mismo dominio.
- Docencia y divulgación: ejemplo práctico de DAPT y de publicación de resultados negativos en un modelo pequeño.
- Filtrado o clasificación ligera de texto técnico: con ajuste adicional podría adaptarse a tareas de etiquetado en dominios acotados, siempre en contexto de investigación.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (Protocolo A, ART v1):

| Modelo | ART v1 Pass@1 | Sintaxis valida |
|---|---:|---:|
| HuggingFaceTB/SmolLM2-360M (base) | 0,0 % (0/24) | 79,2 % (19/24) |
| 0xemkey/smollm2-360m-robotics-dapt | 0,0 % (0/24) | 70,8 % (17/24) |

El autor preserva el resultado negativo: a 360M parámetros, tanto el base como el DAPT alcanzan el suelo de capacidad del modelo compacto en ART v1 (0/24). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,5 GB en fp16, en torno a 0,4 GB en cuantización de 8 bits y 0,2-0,3 GB en 4 bits (estimaciones a partir de los 361,8M parámetros; no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ejecuta el modelo con holgura.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles según los tags; llama.cpp u Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 0xemkey/smollm2-360m-robotics-dapt | 361,8M | no disponible | 0/24 en ART v1; 70,8 % sintaxis válida | Todos los derechos reservados (solo investigación) | Hugging Face |
| HuggingFaceTB/SmolLM2-360M | 361,8M | 8.192 tokens (modelo base) | 0/24 en ART v1; 79,2 % sintaxis válida | Apache-2.0 | Hugging Face |
| SmolLM2-135M | 135M | 8.192 tokens (modelo base) | No comparable en ART v1 | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 tokens | No comparable en ART v1 | Apache-2.0 | Hugging Face |

La comparativa directa más relevante es con el propio modelo base: el checkpoint DAPT no mejora el rendimiento en ART v1 y empeora ligeramente la validez sintáctica, además de imponer una licencia más restrictiva que la del upstream Apache-2.0.

## Limitaciones y advertencias

- Resultado negativo documentado: 0/24 en ART v1, igual que el base; no hay evidencia de mejora por la adaptación de dominio.
- Degradación de la validez sintáctica respecto al base (70,8 % frente a 79,2 %).
- Licencia restrictiva: todos los derechos reservados, solo investigación no comercial; prohibido el uso comercial, el despliegue de pago y la redistribución de pesos sin licencia escrita del autor.
- Riesgo de alucinación elevado por el tamaño reducido del modelo (361,8M parámetros).
- Contexto e idiomas no documentados; no se garantiza un comportamiento multilingüe fiable.
- Datasets de entrenamiento privados, lo que dificulta la reproducibilidad y la auditoría de sesgos.
- No apto para producción: sin cuantizaciones publicadas, sin métricas de latencia y con licencia no comercial.
- Posibles sesgos heredados del corpus de preentrenamiento del modelo base, no evaluados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xemkey/smollm2-360m-robotics-dapt
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Repositorio GitHub del autor: https://github.com/0xemkey/robotics-llm-tuning-harness
- Demostración en vivo: https://0xemkey.github.io/robotics-llm-tuning-and-harness/
- Perfil GitHub del autor: https://github.com/0xemkey
- Perfil Hugging Face del autor: https://huggingface.co/0xemkey
- Perfil X del autor: https://x.com/0xemkey

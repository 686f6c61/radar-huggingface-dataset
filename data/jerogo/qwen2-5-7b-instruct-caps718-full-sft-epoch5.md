# jerogo/Qwen2.5-7B-Instruct-CAPS718-Full-SFT-Epoch5

## Resumen

`jerogo/Qwen2.5-7B-Instruct-CAPS718-Full-SFT-Epoch5` es un ajuste fino completo (full-parameter SFT) del modelo Qwen2.5-7B-Instruct de Alibaba, publicado por el usuario jerogo. El objetivo del ajuste es mejorar el razonamiento matemático del modelo base mediante supervisión generada por un modelo más pequeño, Qwen3-4B, siguiendo una metodología de "supervisión orientada a capacidades" (CAPS). El conjunto de entrenamiento consta de 718 problemas matemáticos con soluciones desarrolladas, seleccionados de una colección inicial de 744.

El resultado principal es una mejora de la precisión matemática global del 54,3% al 64,8% en un conjunto de evaluación de 210 problemas, con un aumento notable en problemas difíciles (de 12/90 a 24/90). El checkpoint incluye los 7.615.616.512 parámetros completos en BF16, con una ventana de contexto de 32.768 tokens y licencia Apache 2.0.

Es relevante ahora porque demuestra que un modelo pequeño (Qwen3-4B) puede generar supervisión de calidad suficiente para mejorar a un modelo más grande (7B), y porque el ajuste se realizó con un presupuesto de datos muy reducido (718 ejemplos) y un solo epoch de 5 pasadas, lo que lo convierte en un caso de estudio sobre eficiencia en el fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 7.615.616.512 (7,62 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (checkpoint en BF16; compatible con cuantizacion estándar de transformers) |
| Idiomas soportados | No disponible (heredados de Qwen2.5-7B-Instruct, no documentados en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards en BF16) + tokenizer |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con 7,62 mil millones de parámetros, ventana de contexto de 32.768 tokens y tokenizer propio de Qwen2.5. No se introducen cambios arquitectónicos; el ajuste es exclusivamente de pesos.

El entrenamiento consistió en un full-parameter supervised fine-tuning sobre una NVIDIA H200, con 5 epochs, 225 actualizaciones, batch efectivo de 16, optimizador AdamW, learning rate pico de 1e-5, warmup del 5% y decaimiento coseno. La supervisión cubre 8.560.025 tokens objetivo por epoch y la pérdida se calcula solo sobre la respuesta del asistente, excluyendo el prompt. El dataset CAPS contiene 744 problemas matemáticos con soluciones desarrolladas a partir de borradores de Qwen3-4B; se seleccionaron 718 ejemplos con respuesta final revisada y que caben en la ventana de contexto, dejando 26 para validación. La revisión base fue `a09a35458c702b33eeacc393d103063234e8bc28`.

Una innovación destacable es el uso de marcadores estilo s1 (`<|im_start|>think` y `<|im_start|>answer`) para separar razonamiento y respuesta final, lo que permite evaluar la respuesta final de forma limpia y mantener distinguibles ambas secciones al decodificar.

## Capacidades

- Generación de texto y razonamiento matemático mejorado respecto al modelo base, con especial énfasis en problemas de nivel alto (MATH Level 5, AIME, HMMT).
- Razonamiento multi-paso con secciones explícitas de "think" y "answer" mediante marcadores especiales.
- Conversación multi-turno con plantilla de chat de Qwen2.5 (`apply_chat_template`).
- Generación de código y matemáticas heredadas de Qwen2.5-7B-Instruct (no se documentan mejoras específicas en código).
- Soporte de tool calling y function calling heredado de Qwen2.5-7B-Instruct (no verificado en este checkpoint).
- Capacidades multilingües heredadas del modelo base (no documentadas en esta ficha).
- Modo de razonamiento extendido con presupuesto de hasta 32.768 tokens compartidos entre prompt, generación y guía.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está ajustado específicamente para MATH Level 5, AIME y HMMT, con una mejora de 12/90 a 24/90 en problemas difíciles, por lo que es adecuado para generar soluciones paso a paso en entornos educativos o de investigación.
- Generación de soluciones con trazabilidad de razonamiento: los marcadores `think` y `answer` permiten separar el razonamiento de la respuesta final, útil en pipelines que necesitan auditar el proceso o extraer solo la respuesta.
- Evaluación automática de problemas matemáticos: al usar una plantilla de chat y marcadores de respuesta, se puede integrar en un pipeline de scoring que extraiga la respuesta final tras `<|im_start|>answer`.
- Fine-tuning posterior como punto de partida: al ser un checkpoint completo en BF16 con licencia Apache 2.0, sirve como base para nuevos ajustes en dominios matemáticos o de razonamiento.
- Asistente de estudio con ventana de contexto larga: los 32.768 tokens permiten mantener conversaciones multi-turno con problemas extensos y soluciones desarrolladas.
- Investigación sobre supervisión orientada a capacidades: el modelo es un caso reproducible de cómo un modelo pequeño (Qwen3-4B) puede generar supervisión útil para un modelo mayor, útil en experimentos de destilación y SFT eficiente.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso comercial y su integración en productos, siempre que se respeten las condiciones de la licencia.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo base, una variante LoRA en epoch 5 y el full fine-tuning en epoch 5 sobre 210 problemas (30 por nivel de MATH-500, AIME 2026 y HMMT febrero 2025):

| Grupo de problemas | Base | LoRA · epoch 5 | Full · epoch 5 |
|---|---:|---:|---:|
| Fundamentales · MATH L1–2 | 55/60 | 55/60 | 58/60 |
| Intermedios · MATH L3–4 | 47/60 | 48/60 | 54/60 |
| Difíciles · MATH L5, AIME, HMMT | 12/90 | 17/90 | 24/90 |
| **Total** | **114/210 (54,3%)** | **120/210 (57,1%)** | **136/210 (64,8%)** |

Desglose adicional: en MATH Level 5 el modelo resuelve 16/30 frente a 9/30 del base; en AIME 2026 resuelve 6/30 frente a 2/30 del base. El protocolo de evaluación usó un presupuesto de 32.768 tokens compartidos entre prompt, generación y guía, con temperatura 0,7, top-p 0,8, top-k 20 y penalización de repetición 1,05. Las respuestas truncadas no reciben crédito y se aceptan expresiones equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8 GB de pesos; en 4 bits, aproximadamente 4-5 GB de pesos.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento), H100, A100 40/80 GB para inferencia en BF16 con contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con contexto moderado, o en GPUs de 12-16 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (probado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no están verificados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión matemática (conjunto de 210) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Qwen2.5-7B-Instruct (base) | 7,62 B | 32.768 | 54,3% (114/210) | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct-CAPS718 LoRA epoch 5 | 7,62 B | 32.768 | 57,1% (120/210) | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct-CAPS718 Full SFT epoch 5 (este) | 7,62 B | 32.768 | 64,8% (136/210) | Apache 2.0 | Hugging Face |
| Qwen3-4B (generador de supervisión) | 4 B (aprox.) | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se han publicado resultados de benchmarks frente a otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; hereda los del modelo base Qwen2.5-7B-Instruct.
- Riesgo de alucinación: la model card advierte que una respuesta final correcta puede provenir de una derivación inválida, por lo que no debe asumirse que el razonamiento intermedio sea correcto solo porque la respuesta lo sea.
- Limitaciones de contexto: la ventana de 32.768 tokens se comparte entre prompt, generación y guía; las respuestas truncadas no reciben crédito en la evaluación.
- Limitaciones de idioma: los idiomas soportados no están documentados en esta ficha; se heredan del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y las del modelo base.
- Caveats para producción: el modelo está ajustado específicamente en matemáticas; su rendimiento en otras tareas (código, conversación general, tool calling) no se ha evaluado en esta ficha. El uso de marcadores especiales `think` y `answer` requiere mantener los tokens especiales al decodificar. El repositorio tiene 15,2 GB y requiere autenticación en Hugging Face según la model card.
- El modelo se entrenó con 718 ejemplos y 5 epochs; el sobreajuste a ese conjunto no se ha analizado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jerogo/Qwen2.5-7B-Instruct-CAPS718-Full-SFT-Epoch5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Imagen de resultados (referenciada en la model card): `./github.png` dentro del repositorio

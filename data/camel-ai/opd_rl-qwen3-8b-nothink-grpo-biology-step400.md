# camel-ai/opd_rl-qwen3-8b-nothink-grpo-biology-step400

## Resumen

opd_rl-qwen3-8b-nothink-grpo-biology-step400 es un checkpoint de investigación publicado por el equipo de camel-ai dentro del proyecto opd_rl, un estudio que compara la autodestilización con información privilegiada en el prompt del profesor (SDPO) frente a GRPO en modelos de razonamiento. Este checkpoint concreto parte de Qwen/Qwen3-8B con el modo de razonamiento desactivado y ha sido entrenado con GRPO sobre el conjunto de datos SciKnowEval de nivel 3 de la categoría de Biología, utilizando únicamente la recompensa de respuesta correcta.

No se trata de un lanzamiento ajustado para producción, sino de una pieza de análisis conservada para reproducir y auditar las conclusiones del estudio. El modelo alcanza un 62,9 % de acierto en su propio dominio (Biología) frente al 29,1 % del Qwen3-8B sin entrenar, pero muestra regresiones claras en otros dominios científicos, como Física (52,3 % frente a 59,5 %). Es relevante ahora porque documenta de forma cuantitativa el fenómeno de olvido catastrófico y degradación de habilidades de cálculo cuando se aplica RL con recompensa binaria sobre un dominio estrecho.

Con 8.190.735.360 parámetros y pesos en safetensors (16,4 GB de repositorio), el checkpoint es compatible con transformers y con text-generation-inference, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), modo thinking desactivado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-8B, un transformer decoder-only denso de aproximadamente 8,19 mil millones de parámetros, con el modo de razonamiento (thinking) desactivado en todas las fases. El ajuste se realizó con GRPO (Group Relative Policy Optimization), una variante de RL sin crítico que estima la ventaja relativa dentro de un grupo de respuestas muestreadas por pregunta. En este caso se generaron 8 respuestas por pregunta, con una tasa de aprendizaje de 1e-6 y recompensa basada exclusivamente en la corrección de la respuesta final.

Los datos de entrenamiento proceden de SciKnowEval de nivel 3 en formato de elección múltiple, restringido a la categoría de Biología y al split de entrenamiento, con orden fijo de preguntas y 32 preguntas por paso. El checkpoint publicado corresponde al paso 400 de 400. El código de entrenamiento es verl, sobre un fork de lasgroup/SDPO (commit 3175342) del run de xinhua. Los prompts siguen la plantilla de SciKnowEval: un mensaje de sistema que solicita bloques de razonamiento y respuesta, la pregunta con opciones A–D y la instrucción de razonar paso a paso. No se documenta en la información disponible el volumen total de tokens de entrenamiento ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de Qwen3 y etiquetas think desactivadas.
- Razonamiento científico en el dominio de Biología a nivel de grado universitario (SciKnowEval nivel 3), con formato estructurado de razonamiento y respuesta.
- Resolución de preguntas de elección múltiple con opciones A–D y razonamiento paso a paso.
- Capacidad residual de razonamiento en Química (44,2 %), Materiales (60,2 %) y Física (52,3 %) según los resultados publicados.
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento se limita a respuestas de un solo turno.
- Capacidades multilingües: no documentadas; el conjunto de entrenamiento es en inglés.
- Modo thinking: desactivado de forma explícita; el modelo no está entrenado para el modo de razonamiento extendido de Qwen3.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre olvido catastrófico: servir como punto de comparación controlado frente a SDPO y frente al modelo base para medir la degradación de habilidades fuera del dominio de entrenamiento en tareas de Física y Materiales.
- Reproducción de experimentos de RL: utilizar el checkpoint exacto del paso 400 para replicar las curvas de precisión publicadas en el repositorio camel-ai/opd_rl y validar la reproducibilidad del pipeline con verl.
- Evaluación de recompensas binarias: analizar cómo una señal de recompensa basada solo en la respuesta correcta afecta a la estructura del razonamiento, incluida la desaparición de cálculos intermedios documentada en el estudio.
- Benchmarking de modelos científicos: emplear el modelo como línea base de dominio estrecho en suites como SciKnowEval, con la ventaja de disponer de resultados de referencia publicados para los cuatro ficheros de test.
- Estudio de formato estructurado: examinar la adherencia del modelo a plantillas con bloques de razonamiento y respuesta, útil para investigar el cumplimiento de formatos en modelos ajustados con RL.
- Docencia e ilustración técnica: mostrar de forma empírica, en cursos o artículos, el compromiso entre especialización en un dominio y retención de capacidades generales en modelos de 8B.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Precisión (%) sobre los cuatro ficheros de test de SciKnowEval, con 16 muestras por pregunta, temperatura 0,6, top-p 0,95 y hasta 8.192 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 52,3 | 59,5 |
| Chemistry | 44,2 | 40,4 |
| Material | 60,2 | 59,8 |
| Biology | 62,9 | 29,1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 20–24 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 8–9 GB; en 4 bits, alrededor de 5 GB (estimaciones a partir del número de parámetros, no verificadas por el autor).
- GPU recomendadas para bfloat16: A100 40 GB, H100 80 GB, L40S 48 GB o RTX 4090 24 GB (esta última al límite, con batches pequeños).
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 con batches reducidos; en RTX 3090 (24 GB) o RTX 4080 (16 GB) requiere cuantización.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (etiqueta endpoints_compatible), vLLM y llama.cpp/Ollama si se generan pesos GGUF a partir del checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en SciKnowEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-grpo-biology-step400 | 8,19B | no disponible | Biología 62,9; Física 52,3; Química 44,2; Material 60,2 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base, thinking off) | 8,19B | no disponible en esta ficha | Biología 29,1; Física 59,5; Química 40,4; Material 59,8 | Apache 2.0 | Hugging Face |
| Otros checkpoints GRPO del mismo estudio (Física, Química) | 8,19B | no disponible | No disponibles en la información proporcionada | Apache 2.0 | Hugging Face (camel-ai/opd_rl) |

La comparación principal es contra el modelo base, dado que el estudio se centra en el delta de rendimiento por dominio. No se dispone de datos de benchmarks estándar para comparar con otros modelos de 8B de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de investigación de un único run, sin ajuste fino posterior; el propio autor lo describe como material de análisis, no como una release depurada.
- Regresión significativa fuera del dominio: pierde 7,2 puntos en Física respecto al modelo base y el estudio documenta caídas de 20–31 puntos frente a GRPO en Física y Materiales para checkpoints entrenados en otros dominios.
- Degradación de habilidades de cálculo: el estudio señala que el modelo deja en gran medida de mostrar cálculos intermedios, lo que reduce la verificabilidad del razonamiento.
- Modo thinking desactivado: no aprovecha el razonamiento extendido de Qwen3 y no debe usarse como sustituto del modelo base en tareas que requieran cadena de pensamiento larga.
- Riesgo de alucinación: no evaluado en la información disponible; el entrenamiento con recompensa binaria sobre elección múltiple no penaliza explícitamente afirmaciones incorrectas en formato abierto.
- Idiomas: no documentados; el entrenamiento se realizó sobre un dataset en inglés, por lo que el rendimiento en castellano no está garantizado.
- Sesgos: no documentados en la model card; al derivar de Qwen3-8B hereda los sesgos del modelo base y de los datos de SciKnowEval.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías de calidad para producción.
- Contexto: la longitud de contexto efectiva no se especifica en la información proporcionada y puede diferir de la del modelo base tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-grpo-biology-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset con las salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Repositorio del proyecto: https://github.com/camel-ai/opd_rl
- Fork de referencia SDPO: https://github.com/lasgroup/SDPO
- Framework de entrenamiento verl: https://github.com/volcengine/verl
- SciKnowEval: no disponible en la información proporcionada

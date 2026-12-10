# Bartu0nder/longcot-qwen2.5-0.5b-full-d3-t1

## Resumen

longcot-qwen2.5-0.5b-full-d3-t1 es un ajuste fino completo (full fine-tuning) del modelo Qwen2.5-0.5B-Instruct, desarrollado por Bartu Önder como parte de un experimento de investigación sobre el efecto de las trazas de razonamiento largas (long chain-of-thought) en modelos pequeños. El modelo parte de la arquitectura transformer decoder-only de Qwen2.5, con 494 millones de parámetros, y se entrenó sobre 8.000 trazas del dataset OpenR1-Math-220k, generadas originalmente por DeepSeek-R1.

El objetivo del experimento es estudiar si el ajuste fino sobre cadenas de razonamiento largas mejora o degrada el rendimiento matemático en modelos de muy pequeño tamaño. El resultado documentado por el autor es negativo: el modelo pierde precisión frente a su base en todos los benchmarks evaluados, con una caída de 17,2 puntos en MATH-500. El propio autor lo describe como un "output de investigación, no destinado a uso más allá de su estudio".

Es relevante ahora como evidencia empírica sobre los límites de la destilación de razonamiento en modelos sub-1B y como ejemplo de práctica de pre-registro y publicación de resultados negativos. No es un modelo pensado para producción, sino una pieza de un estudio reproducible con código, preregistro y paper disponibles en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; compatible con cuantizacion estandar de transformers/GGUF via conversion) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-0.5B-Instruct: un transformer decoder-only con atención por componentes (query, key, value con sesgos), RoPE, SwiGLU en las capas feed-forward y normalización RMSNorm. El contexto nativo es de 32.768 tokens. El ajuste fue completo (no LoRA), con learning rate 5e-5, 4 épocas, batch global de 8, longitud máxima de 16.384 tokens y semilla 1, sobre el subconjunto de datos 3. El entrenamiento se ejecutó en una GPU NVIDIA A40.

Los datos de entrenamiento son 8.000 trazas de razonamiento de OpenR1-Math-220k (revisión e4e141ec), un dataset cuyos problemas provienen de NuminaMath 1.5 y cuyas trazas fueron generadas por DeepSeek-R1. Los identificadores exactos de las muestras usadas están en `training_ids.csv`. No se documenta RLHF ni DPO; es un ajuste supervisado sobre trazas largas. La innovación metodológica del trabajo es el pre-registro del experimento y la publicación de resultados negativos con intervalos de confianza, algo poco habitual en la literatura de ajuste fino.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instruct.
- Razonamiento matemático con cadenas de pensamiento largas (hasta 16.384 tokens generados en evaluación), aunque con rendimiento degradado.
- Generación de trazas de razonamiento extensas, útil para estudiar dinámicas de long-CoT en modelos pequeños.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero no se ha verificado tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas ni evaluadas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no dispone de modo thinking explícito; las trazas largas son el objeto de estudio, no una capacidad de producto.

## Casos de uso

- Estudio académico de long chain-of-thought en modelos pequeños: el modelo sirve como punto de comparación controlado frente a su base para medir el efecto de trazas largas en precisión matemática, con datos y código reproducibles.
- Reproducción de resultados negativos: investigadores pueden replicar el experimento usando el commit de código y el preregistro publicados en GitHub para validar la metodología.
- Análisis de fallos en razonamiento matemático: las generaciones completas están publicadas en el dataset longcot-noise-floor-generations, lo que permite estudiar por qué el 33,2% de las respuestas de MATH-500 no terminan dentro del límite de tokens.
- Docencia sobre ajuste fino y evaluación: ejemplo práctico de full fine-tuning con hyperparámetros documentados, evaluación con intervalos de confianza y publicación de artefactos.
- Investigación sobre destilación de DeepSeek-R1: permite analizar cómo se comportan trazas generadas por un modelo grande al transferirse a un modelo de 0,5B.
- Baseline en experimentos de RL o destilación: punto de partida para comparar técnicas alternativas (LoRA, DPO, RLVR) sobre el mismo subconjunto de datos.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precisión | Diferencia vs base [IC 95%] |
|---|---|---|---|
| aime24 | 8 | 0,0% | -1,2 [-3,3, +0,0] puntos |
| amc23 | 8 | 5,6% | -3,8 [-7,8, -0,3] puntos |
| math500 | 4 | 13,6% | -17,2 [-19,9, -14,5] puntos |

Evaluación con temperatura 0,6, top-p 0,95, top-k y penalización por repetición desactivados, y hasta 16.384 tokens nuevos. El 33,2% de las respuestas de MATH-500 no finalizaron dentro de ese límite.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB de pesos más overhead de activaciones y KV cache; con contexto de 16.384 tokens la KV cache añade varios cientos de MB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para contexto largo; A40 (usada en entrenamiento), A100, H100 para evaluaciones por lotes.
- Cabe holgadamente en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, e incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (recomendado por el autor), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 0,5B, el throughput esperado es alto en GPU modernas, pero las generaciones de hasta 16.384 tokens penalizan la latencia por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-full-d3-t1 | 494M | 32.768 | 13,6% | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494M | 32.768 | ~30,8% (implícito: 13,6% + 17,2) | Apache-2.0 | Hugging Face |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | 32.768 | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 | no disponible en esta ficha | MIT | Hugging Face |

La comparación directa más fiable es con el modelo base, ya que el autor reporta la diferencia con intervalos de confianza. Para alternativas destiladas de razonamiento se recomienda consultar sus respectivas model cards, ya que no se han incluido sus cifras en la información disponible.

## Limitaciones y advertencias

- Rendimiento matemático degradado: pierde 17,2 puntos en MATH-500, 3,8 en AMC23 y 1,2 en AIME24 respecto al base; no debe usarse como modelo matemático de producción.
- Alto porcentaje de respuestas truncadas: el 33,2% de las generaciones de MATH-500 no terminan en 16.384 tokens, lo que indica que el ajuste favorece trazas excesivamente largas.
- Solo inglés: la model card declara únicamente inglés, aunque el base es multilingüe.
- Riesgo de alucinación: no evaluado específicamente; en modelos de 0,5B el riesgo es alto y el ajuste sobre trazas largas puede amplificar razonamientos plausibles pero incorrectos.
- Sesgos: no documentados por el autor; hereda los sesgos del base y de las trazas de DeepSeek-R1 usadas en el entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor desaconseja explícitamente su uso más allá de la investigación; las trazas de entrenamiento provienen de DeepSeek-R1 (MIT) y NuminaMath 1.5 (Apache-2.0), con la salvedad de que NuminaMath no especifica licencia por fuente.
- Caveat de producción: el autor lo describe como "research output, not intended for use beyond studying it"; no hay garantías de calidad, soporte ni mantenimiento.
- Contexto: aunque el base soporta 32.768 tokens, las evaluaciones se hicieron con hasta 16.384 tokens nuevos, y el comportamiento más allá de ese límite no está verificado tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-full-d3-t1
- Dataset de generaciones: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Código, preregistro y paper: https://github.com/bartuonder/longcot-noise-floor
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Informe técnico Qwen2.5: https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

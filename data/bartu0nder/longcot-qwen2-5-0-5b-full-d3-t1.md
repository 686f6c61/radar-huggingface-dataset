# Bartu0nder/longcot-qwen2.5-0.5b-full-d3-t1

## Resumen

longcot-qwen2.5-0.5b-full-d3-t1 es un ajuste fino completo del modelo Qwen2.5-0.5B-Instruct, desarrollado por Bartu Önder como parte de un experimento de investigación sobre el efecto de entrenar con trazas de razonamiento largas (long chain-of-thought) en modelos pequeños. El modelo parte de la arquitectura transformer decoder-only de Qwen2.5, con 494 millones de parámetros, y se entrenó sobre 8.000 trazas del conjunto OpenR1-Math-220k, generadas originalmente por DeepSeek-R1.

El objetivo del experimento es estudiar si el entrenamiento con cadenas de razonamiento extensas mejora o degrada el rendimiento matemático en modelos de escala reducida. El resultado es negativo: el ajuste fino reduce la precisión en MATH-500 en 17,2 puntos porcentuales respecto al modelo base, hasta el 13,6%, y el 33,2% de las respuestas no terminan dentro del límite de 16.384 tokens. El propio autor declara explícitamente que se trata de un artefacto de investigación y no de un modelo destinado a uso productivo.

Por tanto, su relevancia es metodológica: documenta con rigor (preregistro, semillas, subconjuntos de datos identificados por hash) el fenómeno de la "long-CoT noise floor" en modelos pequeños, y proporciona las generaciones completas para su análisis. No es un modelo recomendable para aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5; el entrenamiento uso longitud maxima de 16.384 |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bfloat16 es cuantizable a GGUF/AWQ por herramientas externas |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-0.5B-Instruct: un transformer decoder-only con atención por grupos de consultas (GQA), RoPE, activación SwiGLU y normalización RMSNorm, con 24 capas y dimensión oculta de 896 (según la arquitectura estándar de la familia Qwen2.5-0.5B). No incorpora innovaciones arquitectónicas propias; el interés está en el procedimiento de ajuste.

El entrenamiento consistió en un ajuste fino completo (no LoRA) sobre 8.000 trazas de razonamiento del dataset open-r1/OpenR1-Math-220k, con learning rate 5e-5, 4 épocas, batch global de 8, longitud máxima de 16.384 tokens, semilla 1 y subconjunto de datos 3, ejecutado en una GPU NVIDIA A40. Los identificadores exactos de las muestras de entrenamiento se publican en `training_ids.csv`, con hash SHA-256 de la lista, lo que permite reproducir el experimento. No se aplicó RLHF ni DPO posterior; el ajuste es puramente supervisado sobre trazas largas.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento matemático con cadenas de pensamiento largas (el modelo tiende a generar trazas extensas, a menudo superando los 16.384 tokens).
- Generación de código básico y respuesta a instrucciones simples, por herencia del ajuste instructivo del modelo base.
- Soporte limitado de tool calling y function calling, procedente del modelo base, aunque no se ha validado tras el ajuste fino.
- Capacidades multilingües muy reducidas: la model card solo declara inglés.
- No dispone de modo thinking explícito separado ni de etiquetas think estructuradas; las trazas largas son texto generado de forma continua.

## Casos de uso

- Investigación sobre long chain-of-thought: el modelo sirve como punto de comparación controlado para estudiar cómo afectan las trazas largas al rendimiento en modelos de menos de 1.000 millones de parámetros, con datos y semillas documentados.
- Reproducción de experimentos: gracias a `training_ids.csv` y al código en GitHub, un investigador puede replicar el ajuste y verificar la caída de precisión reportada.
- Análisis de fallos de razonamiento: el conjunto de generaciones publicado (longcot-noise-floor-generations) permite estudiar por qué las respuestas no terminan o terminan incorrectamente en problemas de MATH-500.
- Estudio de eficiencia de decodificación: el 33,2% de respuestas truncadas a 16.384 tokens lo convierte en un caso útil para analizar el coste computacional de las trazas largas en modelos pequeños.
- Docencia y divulgación: ejemplo práctico de por qué el entrenamiento con long-CoT no se transfiere automáticamente a modelos pequeños.
- Pruebas de pipelines de evaluación: sirve para validar arneses de evaluación matemática (AIME, AMC, MATH-500) con un modelo cuyo comportamiento degradado es conocido.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precisión | Diferencia vs. base [IC 95%] |
|---|---|---|---|
| aime24 | 8 | 0,0% | -1,2 [-3,3, +0,0] puntos |
| amc23 | 8 | 5,6% | -3,8 [-7,8, -0,3] puntos |
| math500 | 4 | 13,6% | -17,2 [-19,9, -14,5] puntos |

Evaluación con temperatura 0,6, top-p 0,95, top-k y penalización por repetición desactivados, y hasta 16.384 tokens nuevos. El 33,2% de las respuestas de MATH-500 no finalizaron dentro de ese límite, lo que explica en parte la caída de precisión.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 1 GB para los pesos (494 millones de parámetros), más overhead de activaciones y caché KV; en la práctica cabe en cualquier GPU con 4 GB o más.
- Cuantización a 8 bits: alrededor de 0,5 GB; a 4 bits: alrededor de 0,3 GB, con pérdida adicional de calidad no evaluada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para evaluación a gran escala se usó una NVIDIA A40 durante el entrenamiento.
- Cabe holgadamente en GPU de consumo, e incluso en CPU con llama.cpp u Ollama para pruebas puntuales.
- Despliegue: transformers (librería declarada), text-generation-inference (tag presente), vLLM y llama.cpp tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; el principal coste es la generación de hasta 16.384 tokens por respuesta, que domina el tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-full-d3-t1 | 494 M | 32.768 (base) | 13,6% | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494 M | 32.768 | ~30,8% (implícito: +17,2 puntos) | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.540 M | 32.768 | no disponible en la información | Apache-2.0 | Hugging Face |

La comparación directa con el modelo base es la más relevante: el ajuste fino con long-CoT reduce la precisión en MATH-500 de forma estadísticamente significativa. No se dispone de datos de otros ajustes long-CoT comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento matemático degradado de forma sustancial respecto al modelo base (-17,2 puntos en MATH-500, -3,8 en AMC-23).
- Alto porcentaje de respuestas truncadas (33,2% en MATH-500) por generar trazas que exceden los 16.384 tokens.
- El autor declara explícitamente que es un resultado de investigación y no debe usarse más allá de su estudio.
- Solo declara soporte de inglés; el multilingüismo del modelo base no está garantizado tras el ajuste.
- Riesgo elevado de alucinación y de razonamientos largos pero incorrectos, dado el entrenamiento sobre trazas generadas por otro modelo (DeepSeek-R1).
- Licencia Apache-2.0 permite uso comercial, pero las trazas de entrenamiento provienen de OpenR1-Math-220k y, en última instancia, de NuminaMath 1.5 y DeepSeek-R1; conviene revisar las condiciones de cada fuente antes de un uso comercial derivado.
- Sesgos no evaluados en la model card; al ser un modelo pequeño y entrenado solo con matemáticas, su comportamiento fuera de dominio es incierto.
- No apto para producción: sin evaluaciones de seguridad, sin soporte de tool calling validado y con calidad conversacional degradada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-full-d3-t1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de generaciones: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset original de problemas: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Modelo generador de trazas: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Código, preregistro y fuente del paper: https://github.com/bartuonder/longcot-noise-floor
- Paper (DOI): https://doi.org/10.5281/zenodo.25069535
- Código (DOI): https://doi.org/10.5281/zenodo.25068432
- Informe técnico Qwen2.5: https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

# Bartu0nder/longcot-qwen2.5-0.5b-full-d2-t1

## Resumen

longcot-qwen2.5-0.5b-full-d2-t1 es un ajuste fino completo del modelo Qwen2.5-0.5B-Instruct, desarrollado por Bartu Önder como parte de un experimento de investigación sobre el efecto de entrenar con trazas de razonamiento largas (long chain-of-thought) en modelos pequeños. El modelo parte de la arquitectura transformer decoder-only de Qwen2.5, con 494.032.768 parámetros, y se ha entrenado sobre 8.000 trazas del dataset open-r1/OpenR1-Math-220k, generadas originalmente por DeepSeek-R1.

El objetivo del experimento es estudiar si el ajuste fino con cadenas de razonamiento extensas mejora o degrada el rendimiento matemático en modelos de muy pequeño tamaño. El resultado publicado por el propio autor es negativo: el modelo pierde precisión de forma significativa respecto a su base en MATH-500 (14,9 % frente a una base superior, con una caída de 15,9 puntos), además de un 28 % de respuestas que no terminan dentro del límite de 16.384 tokens.

Se trata, por tanto, de un artefacto de investigación y no de un modelo destinado a producción. Su interés es metodológico: documenta con rigor (preregistro, semillas, subconjuntos de datos identificados por hash) el fenómeno del "suelo de ruido" al entrenar con trazas largas en modelos de 0,5B. La licencia es Apache-2.0 y los pesos están en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-0.5B-Instruct); entrenamiento con longitud máxima de 16.384 |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizaciones estándar de transformers/GGUF no verificadas) |
| Idiomas soportados | ingles (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct (revision 7ae557604adf67be50417f59c2c2f167def9a775) |
| Dataset de entrenamiento | open-r1/OpenR1-Math-220k (revision e4e141ec9dea9f8326f4d347be56105859b2bd68), subconjunto de 8.000 trazas |
| Metodo de ajuste | Full fine-tuning |
| Hardware de entrenamiento | NVIDIA A40 |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen2.5-0.5B-Instruct: un transformer decoder-only con atención por grupos (GQA), RoPE y las mejoras estándar de la familia Qwen2.5. No introduce modificaciones arquitectónicas; el experimento se centra exclusivamente en el régimen de datos y de entrenamiento.

El ajuste fino es completo (no LoRA), con learning rate 5e-5, 4 épocas, batch global de 8 y longitud máxima de 16.384 tokens, sobre un subconjunto de 8.000 trazas de open-r1/OpenR1-Math-220k (identificadas en `training_ids.csv` con hash sha256 verificable). La semilla es 1 y el subconjunto de datos es el número 2, lo que sugiere un diseño experimental con múltiples réplicas. Las trazas provienen de DeepSeek-R1 y los problemas de NuminaMath 1.5. No se documenta RLHF ni DPO adicional; el ajuste es supervisado sobre trazas de razonamiento. La innovación metodológica es el preregistro y la publicación de las generaciones de evaluación en un dataset aparte, lo que permite reproducir el análisis del "suelo de ruido".

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento matemático con cadenas de pensamiento largas: el modelo ha sido entrenado para producir trazas extensas, aunque el autor documenta que esto degrada la precisión final.
- Generación de código básica, limitada por el tamaño del modelo base.
- Soporte de conversación multi-turno según la plantilla de chat de Qwen2.5.
- Capacidad multilingüe limitada: la model card declara únicamente inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.
- No se documenta un modo "thinking" explícito con etiquetas think separadas; el razonamiento se emite como texto dentro de la respuesta.

## Casos de uso

- Estudio académico del efecto de las trazas largas en modelos pequeños: el modelo sirve como punto de comparación controlado frente a Qwen2.5-0.5B-Instruct para medir la degradación inducida por el ajuste con long CoT.
- Reproducción de experimentos: el preregistro, los hashes de datos y las generaciones publicadas permiten replicar el pipeline completo en una sola GPU A40 o equivalente.
- Análisis de fallos de razonamiento: el 28 % de respuestas truncadas en MATH-500 a 16.384 tokens es un corpus útil para estudiar límites de longitud y bucles de razonamiento.
- Docencia sobre ajuste fino: ejemplo realista de full fine-tuning de un modelo de 0,5B con hiperparámetros documentados y resultados negativos publicados.
- Evaluación de metodologías de benchmarking: las muestras por pregunta (8 en aime24 y amc23, 4 en math500) y los intervalos de confianza permiten discutir la significación estadística en modelos pequeños.
- Pruebas de infraestructura de inferencia: por su tamaño (1 GB de repo), es adecuado para validar pipelines de transformers, TGI o vLLM en entornos con recursos mínimos.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precisión | Diferencia vs. base [IC 95 %] |
|---|---|---|---|
| aime24 | 8 | 0,0 % | -1,2 [-3,3, +0,0] puntos |
| amc23 | 8 | 5,0 % | -4,4 [-7,5, -1,6] puntos |
| math500 | 4 | 14,9 % | -15,9 [-18,6, -13,2] puntos |

Muestreo con temperatura 0,6, top-p 0,95, sin top-k ni penalización por repetición, y un máximo de 16.384 tokens nuevos. El 28,0 % de las respuestas de MATH-500 no terminaron dentro de ese límite. Las generaciones están publicadas en el dataset Bartu0nder/longcot-noise-floor-generations.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 1 GB para los pesos (494M parámetros × 2 bytes), más el overhead de activaciones y caché KV, que puede elevar el consumo a 2-4 GB según la longitud de contexto.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, así como en GPUs de datacenter (A40, A100, H100).
- También es viable en CPU con llama.cpp u Ollama si se generan pesos GGUF, aunque no se han publicado cuantizaciones oficiales.
- Opciones de despliegue: transformers (recomendado por el autor), text-generation-inference (el tag endpoints_compatible sugiere compatibilidad con Inference Endpoints) y vLLM.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se realizó en una NVIDIA A40.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-full-d2-t1 | 494M | 32.768 (entrenado a 16.384) | 14,9 % | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494M | 32.768 | superior al ajustado (diferencia de +15,9 puntos según el autor; valor absoluto no disponible) | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1.540M | 32.768 | no disponible en esta información | Apache-2.0 | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.540M | 32.768 | no disponible en esta información | MIT | Hugging Face |

La comparación relevante es con el modelo base: el ajuste con trazas largas reduce la precisión en los tres benchmarks evaluados, con intervalos de confianza que excluyen el cero en amc23 y math500. Los modelos alternativos de la tabla se incluyen por categoría y licencia, pero no se dispone de sus cifras en la información proporcionada.

## Limitaciones y advertencias

- El propio autor declara que es un resultado de investigación y no está pensado para uso más allá de su estudio.
- Degradación demostrada frente al modelo base: -15,9 puntos en MATH-500, -4,4 en amc23 y -1,2 en aime24.
- Un 28 % de las respuestas de MATH-500 no terminan en 16.384 tokens, lo que indica tendencia a trazas excesivamente largas o bucles.
- Riesgo elevado de alucinación y de razonamiento incorrecto, agravado por el tamaño de 0,5B y por el ajuste sobre trazas de un modelo mucho mayor (DeepSeek-R1).
- Idiomas: solo inglés declarado; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Contexto efectivo limitado en la práctica por la longitud de las trazas generadas, no por la ventana teórica.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones del dataset de origen (NuminaMath 1.5, sin licencia por fuente) y de las trazas de DeepSeek-R1 (MIT) deben revisarse antes de cualquier uso derivado.
- No se han publicado cuantizaciones oficiales ni métricas de latencia/throughput.
- Sesgos: no documentados específicamente; hereda los del modelo base y los del corpus matemático de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-full-d2-t1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de generaciones de evaluación: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Dataset de problemas de origen: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Modelo generador de las trazas: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Código, preregistro y fuente del paper: https://github.com/bartuonder/longcot-noise-floor
- Informe técnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

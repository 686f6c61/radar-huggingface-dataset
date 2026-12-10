# Bartu0nder/longcot-qwen2.5-0.5b-full-d3-t2

## Resumen

longcot-qwen2.5-0.5b-full-d3-t2 es un ajuste fino completo del modelo Qwen2.5-0.5B-Instruct, desarrollado por Bartu Önder como parte de un experimento de investigación sobre el efecto del razonamiento de cadena larga (long chain-of-thought) en modelos pequeños. El modelo parte de la arquitectura Qwen2, un transformer decoder-only denso de 494 millones de parámetros, y ha sido entrenado sobre 8.000 trazas de razonamiento del dataset OpenR1-Math-220k, generadas originalmente por DeepSeek-R1.

El objetivo declarado del autor es estudiar si el ajuste con trazas de razonamiento largas mejora o degrada el rendimiento matemático en modelos de escala reducida. El resultado es negativo: el ajuste fino reduce la precisión en MATH-500 en 18,1 puntos porcentuales respecto al modelo base, y el 32% de las respuestas no terminan dentro del límite de 16.384 tokens generados. El autor lo describe explícitamente como un resultado de investigación, no apto para uso en producción.

El modelo es relevante como evidencia empírica sobre los límites del razonamiento largo en modelos por debajo de los 1.000 millones de parámetros, y como artefacto reproducible (el autor publica preregistro, código y generaciones). No debe considerarse un modelo de propósito general ni una mejora sobre el base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la model card (el entrenamiento usó longitud máxima 16.384; el base Qwen2.5 soporta 32.768) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se publican GGUF ni otras variantes) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-0.5B-Instruct original: un transformer decoder-only denso con atención de múltiples cabezas con sesgo de consulta (query bias), activación SwiGLU y normalización RMSNorm. El ajuste fino es completo (no LoRA), con tasa de aprendizaje 5e-5, 4 épocas, batch global de 8 y longitud máxima de secuencia de 16.384 tokens, ejecutado sobre una GPU NVIDIA A40 con semilla 2 y el subconjunto de datos número 3.

Los datos de entrenamiento son 8.000 trazas del dataset open-r1/OpenR1-Math-220k (revisión e4e141ec9dea9f8326f4d347be56105859b2bd68), cuyos identificadores se publican en `training_ids.csv` con hash sha256 verificable. Las trazas proceden de DeepSeek-R1 y los problemas de NuminaMath 1.5. No se aplica RLHF ni DPO; es un ajuste supervisado sobre trazas de razonamiento. La innovación metodológica no está en el modelo sino en el diseño experimental: el autor publica preregistro, código y las generaciones completas en el dataset longcot-noise-floor-generations.

## Capacidades

- Generación de texto conversacional, heredada del base Qwen2.5-0.5B-Instruct.
- Razonamiento matemático de cadena larga: el modelo tiende a producir trazas de razonamiento extensas, pero con precisión degradada (ver benchmarks).
- Generación de trazas de razonamiento con etiquetas think, imitando el formato de DeepSeek-R1.
- Soporte de tool calling y function calling: no verificado en este ajuste; el base lo soporta, pero el ajuste fino no lo evalúa y puede haberlo degradado.
- Capacidades de agente y razonamiento multi-paso: no evaluadas.
- Multilingüe: limitado a inglés según la model card; el base soporta más idiomas, pero el ajuste se hizo solo con datos en inglés.
- Modo thinking: sí, produce cadenas de razonamiento largas, aunque con tendencia a no terminar dentro del presupuesto de tokens.

## Casos de uso

- Estudio académico del efecto del long CoT en modelos pequeños: el modelo sirve como punto de datos reproducible para investigar por qué el razonamiento largo degrada la precisión en modelos de menos de 1.000 millones de parámetros, con preregistro y generaciones públicas.
- Reproducción de experimentos: el autor publica código, preregistro y el dataset de generaciones, lo que permite replicar el pipeline de ajuste y evaluación en una sola A40.
- Análisis de fallos de razonamiento: las generaciones del dataset longcot-noise-floor-generations permiten estudiar patrones de divagación, bucles y respuestas truncadas en cadenas de razonamiento largas.
- Referencia negativa en comparativas: útil como baseline de "qué no hacer" al diseñar pipelines de destilación de razonamiento en modelos pequeños.
- Docencia sobre ajuste fino: ejemplo didáctico de ajuste completo con hiperparámetros documentados y evaluación estadística con intervalos de confianza.
- Investigación sobre presupuesto de tokens: el 32% de respuestas truncadas en MATH-500 a 16.384 tokens lo convierte en un caso de estudio sobre la relación entre longitud de generación y precisión.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precisión | Diferencia vs. base [IC 95%] |
|---|---|---|---|
| aime24 | 8 | 0,0% | -1,2 [-3,3; +0,0] puntos |
| amc23 | 8 | 4,4% | -5,0 [-8,8; -1,9] puntos |
| math500 | 4 | 12,8% | -18,1 [-20,8; -15,3] puntos |

Evaluación con temperatura 0,6, top-p 0,95, top-k y penalización por repetición desactivados, y hasta 16.384 tokens nuevos. El 32,0% de las respuestas de MATH-500 no terminaron dentro de ese límite.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB para los pesos (494 millones de parámetros × 2 bytes), más memoria para el KV cache, que crece con la longitud de contexto; con 16.384 tokens de contexto el KV cache puede superar varios GB según la configuración.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para contexto corto; para contexto de 16.384 tokens se recomienda 16 GB o más (A40, A100, RTX 4090).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, entre otras, para contextos moderados.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (el tag endpoints_compatible lo indica), vLLM probablemente compatible por ser arquitectura Qwen2, aunque no está verificado en la model card. No se publican pesos GGUF, por lo que llama.cpp y Ollama requerirían conversión manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-full-d3-t2 | 494 M | no disponible (entrenado a 16.384) | 12,8% | apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494 M | 32.768 | ~30,9% (implícito: 12,8% + 18,1 puntos) | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.540 M | 32.768 | no disponible en la información | apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.780 M | 32.768 | no disponible en la información | MIT | Hugging Face |

La comparación con el base es la más relevante: el ajuste fino pierde 18,1 puntos en MATH-500, 5,0 en AMC23 y 1,2 en AIME24. No se dispone de datos de benchmarks de los otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Degradación severa del rendimiento matemático: pierde 18,1 puntos en MATH-500 respecto al base, con intervalos de confianza que excluyen el cero.
- Truncamiento frecuente: el 32% de las respuestas de MATH-500 no terminan en 16.384 tokens, lo que indica tendencia a la divagación y bucles.
- El propio autor lo declara no apto para uso más allá de la investigación.
- Sesgos: no evaluados; hereda los del base Qwen2.5-0.5B-Instruct y los de las trazas de DeepSeek-R1.
- Riesgo de alucinación: elevado en razonamiento matemático, dado que el modelo produce cadenas largas con precisión baja.
- Idioma: solo inglés en los datos de ajuste; el rendimiento en otros idiomas no está evaluado y probablemente degradado.
- Contexto: la longitud de contexto efectiva no está documentada; el entrenamiento usó 16.384 tokens, pero el base soporta 32.768.
- Tool calling y capacidades de agente: no evaluadas tras el ajuste; pueden haberse degradado.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo no es adecuado para producción por su rendimiento.
- Reproducibilidad: el autor documenta revisión del base, commit de código, semilla y hash de identificadores de datos, lo que facilita la replicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-full-d3-t2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Generaciones de evaluación: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Código, preregistro y fuente del paper: https://github.com/bartuonder/longcot-noise-floor
- Informe técnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Dataset NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Modelo DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

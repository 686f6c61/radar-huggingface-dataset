# Bartu0nder/longcot-qwen2.5-0.5b-full-d1-t1-repeat

## Resumen

longcot-qwen2.5-0.5b-full-d1-t1-repeat es un ajuste fino completo del modelo Qwen2.5-0.5B-Instruct, desarrollado por Bartu Önder como parte de un experimento de investigación sobre el efecto de entrenar con trazas de razonamiento largas (long chain-of-thought). El modelo parte de la arquitectura transformer densa de Qwen2.5, con 494 millones de parámetros, y se entrenó sobre 8.000 trazas del conjunto OpenR1-Math-220k, generadas originalmente por DeepSeek-R1.

El objetivo del experimento es estudiar si el ajuste fino con cadenas de razonamiento extensas mejora o degrada el rendimiento matemático en modelos pequeños. El resultado documentado por el autor es negativo: el modelo pierde precisión frente a su base en todos los benchmarks evaluados, con una caída de 17,2 puntos en MATH-500, 3,8 puntos en AMC23 y 1,2 puntos en AIME24. Además, el 29,4% de las respuestas de MATH-500 no terminaron dentro del límite de 16.384 tokens generados.

Por tanto, no se trata de un modelo destinado a producción, sino de un artefacto de investigación publicado para reproducibilidad. Su interés radica en documentar el fenómeno de "suelo de ruido" (noise floor) en el ajuste fino con cadenas de pensamiento largas, no en sus capacidades prácticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada; el entrenamiento usó longitud máxima de 16.384 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización posible vía herramientas externas como GGUF/AWQ, no documentada por el autor) |
| Idiomas soportados | inglés (según la model card y los tags) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-0.5B-Instruct: un transformer decoder-only denso con atención por grupos (GQA) y las innovaciones estándar de la familia Qwen2.5, incluida una ventana de contexto nativa amplia en el modelo base. El ajuste fino se realizó en modo completo (full fine-tuning) sobre la revisión `7ae557604adf67be50417f59c2c2f167def9a775` del modelo base.

El entrenamiento empleó 8.000 trazas del dataset open-r1/OpenR1-Math-220k (revisión `e4e141ec9dea9f8326f4d347be56105859b2bd68`), con learning rate 5e-5, 4 épocas, batch global de 8 y longitud máxima de 16.384 tokens, sobre una GPU NVIDIA A40. La semilla de entrenamiento fue 1 y el subconjunto de datos 1. Los identificadores de las trazas están en `training_ids.csv`. No se documenta uso de RLHF ni DPO; el proceso es un ajuste fino supervisado sobre trazas de razonamiento generadas por DeepSeek-R1. La innovación metodológica es precisamente el diseño experimental controlado (semilla y subconjunto fijos) para medir el efecto de las cadenas largas.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento matemático con cadenas de pensamiento largas (hasta 16.384 tokens generados), aunque con rendimiento inferior al base.
- Generación de trazas de razonamiento paso a paso, imitando el estilo de DeepSeek-R1.
- Soporte de conversación multi-turno según el formato del modelo base.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo thinking estructurado con etiquetas think.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Estudio académico del efecto de las cadenas de pensamiento largas: el modelo sirve como punto de comparación controlado frente a su base para medir cómo el ajuste fino con trazas extensas afecta a la precisión matemática en modelos de 0,5B.
- Reproducibilidad de experimentos: permite replicar el pipeline descrito en el paper y el repositorio del autor, incluyendo semilla, subconjunto de datos y configuración de evaluación.
- Análisis de fallos en razonamiento matemático: sus generaciones (publicadas en el dataset longcot-noise-floor-generations) permiten estudiar dónde y por qué se degrada el razonamiento en modelos pequeños.
- Investigación sobre longitud de generación: útil para analizar el problema de respuestas que no terminan dentro del límite de tokens (29,4% en MATH-500) y diseñar estrategias de parada.
- Docencia y divulgación: ejemplo didáctico de que más datos de razonamiento no implican mejor rendimiento, útil en cursos de ajuste fino y evaluación de LLM.
- Base para experimentos de destilación: al derivar de trazas de DeepSeek-R1, puede servir como punto de partida para estudiar destilación en modelos muy pequeños.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precisión | Diferencia vs. base [IC 95%] |
|---|---|---|---|
| AIME24 | 8 | 0,0% | -1,2 [-3,3, +0,0] puntos |
| AMC23 | 8 | 5,6% | -3,8 [-6,9, -0,9] puntos |
| MATH-500 | 4 | 13,6% | -17,2 [-19,8, -14,6] puntos |

Evaluación con temperatura 0,6, top-p 0,95, top-k y penalización por repetición desactivados, y hasta 16.384 tokens nuevos. El 29,4% de las respuestas de MATH-500 no finalizaron dentro de ese límite. Las generaciones están publicadas en el dataset longcot-noise-floor-generations.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB para los pesos (494M parámetros), más overhead de activaciones y caché KV; en la práctica, alrededor de 1,5-2 GB según longitud de contexto.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas con suficiente memoria compartida.
- Cuantización a 8 bits o 4 bits reduciría el uso a menos de 1 GB, aunque no está documentada por el autor.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag endpoints_compatible), llama.cpp/Ollama si se generan pesos GGUF (no publicados), vLLM.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se realizó en una NVIDIA A40.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-full-d1-t1-repeat | 494M | no disponible (entrenado a 16.384) | 13,6% | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494M | 32.768 tokens (según documentación de Qwen2.5) | ~30,8% (implícito: 13,6% + 17,2) | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | no disponible en esta información | Apache-2.0 | Hugging Face |

La comparación directa con el base es la más relevante: el ajuste fino degrada el rendimiento matemático de forma consistente. No se dispone de datos de benchmarks de otros modelos pequeños en la información proporcionada para una comparación más amplia.

## Limitaciones y advertencias

- El propio autor indica que es una salida de investigación y no está pensado para uso más allá de su estudio.
- Degrada el rendimiento matemático frente al modelo base en todos los benchmarks evaluados (hasta -17,2 puntos en MATH-500).
- Alto porcentaje de respuestas truncadas por el límite de generación (29,4% en MATH-500), lo que indica tendencia a cadenas excesivamente largas.
- Riesgo de alucinación y razonamiento incorrecto, agravado por el tamaño reducido del modelo (0,5B).
- Solo soporta inglés según la model card.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no es adecuado para producción por su rendimiento degradado.
- Los datos de entrenamiento derivan de NuminaMath 1.5 y trazas de DeepSeek-R1; la model card advierte que NuminaMath no especifica licencia por fuente.
- No se documentan sesgos específicos, pero hereda los del modelo base y del dataset de matemáticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-full-d1-t1-repeat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Generaciones de evaluación: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Repositorio de código y paper: https://github.com/bartuonder/longcot-noise-floor
- Paper (DOI): https://doi.org/10.5281/zenodo.25069535
- Código (DOI): https://doi.org/10.5281/zenodo.25068432
- Informe técnico Qwen2.5: https://arxiv.org/abs/2412.15115
- NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1

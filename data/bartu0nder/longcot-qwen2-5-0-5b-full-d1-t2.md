# Bartu0nder/longcot-qwen2.5-0.5b-full-d1-t2

## Resumen

longcot-qwen2.5-0.5b-full-d1-t2 es un ajuste fino completo del modelo Qwen2.5-0.5B-Instruct realizado por Bartu Önder como artefacto de investigación. El objetivo del experimento es estudiar el efecto del entrenamiento sobre trazas de razonamiento largas (long chain-of-thought) en un modelo pequeño, empleando 8.000 trazas del dataset OpenR1-Math-220k, generadas originalmente por DeepSeek-R1. El modelo se distribuye públicamente para permitir la reproducción y el estudio del fenómeno, no para uso en producción.

El resultado principal del trabajo es negativo: el ajuste fino degrada de forma sustancial la precisión matemática respecto al modelo base. En MATH-500 la exactitud cae hasta el 13,5%, 17,3 puntos porcentuales por debajo de Qwen2.5-0.5B-Instruct, y un 33,3% de las respuestas no terminan dentro del límite de 16.384 tokens. En AIME24 la precisión es del 0,0%. El autor describe explícitamente el modelo como "salida de investigación" y advierte de que no debe usarse más allá de su estudio.

Se trata, por tanto, de un modelo de 494 millones de parámetros con arquitectura transformer densa tipo Qwen2, contexto nativo de 32.768 tokens en la familia Qwen2.5, licencia Apache-2.0 y pesos en safetensors. Su interés es metodológico: documenta cómo el entrenamiento con trazas de razonamiento largas puede producir un "suelo de ruido" que perjudica el rendimiento en modelos de escala reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en la familia Qwen2.5 (entrenamiento realizado con longitud maxima de 16.384) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16; compatible con cuantizacion estandar de transformers/llama.cpp, no verificada por el autor) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct en la revision `7ae557604adf67be50417f59c2c2f167def9a775`, un transformer decoder-only denso de la familia Qwen2 con atención por grupos de consultas (GQA) y RoPE. Sobre esa base se aplicó un ajuste fino completo (no LoRA) con tasa de aprendizaje 5e-5, 4 épocas, batch global de 8 y longitud máxima de 16.384 tokens, semilla 2 y el subconjunto de datos 1. El entrenamiento se ejecutó en una GPU NVIDIA A40 y el código corresponde al commit `5a3df351c9352944885e87fe9130034b7c482b61`.

Los datos de entrenamiento son 8.000 trazas de razonamiento del dataset open-r1/OpenR1-Math-220k (revision `e4e141ec9dea9f8326f4d347be56105859b2bd68`), cuyos identificadores se listan en `training_ids.csv` con hash sha256 `ea0e4391a4ca7324065635fccf1f7223f741bb8c710894120c66b8703aba8446`. Las trazas fueron generadas por DeepSeek-R1 y los problemas provienen de NuminaMath 1.5. No se aplicó RLHF ni DPO posterior; el proceso es un ajuste fino supervisado sobre trazas largas. La innovación metodológica no está en la arquitectura, sino en el diseño experimental: el trabajo mide el "suelo de ruido" que introduce este tipo de entrenamiento en un modelo de 0,5B, con pre-registro, código y paper publicados en Zenodo.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento matemático con trazas largas: el modelo ha sido entrenado para producir cadenas de razonamiento extensas, aunque su precisión final es inferior a la del base.
- Generación de código y matemáticas básicas a nivel de modelo de 0,5B (capacidad limitada por el tamaño).
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero no se ha verificado tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado ni evaluado.
- Capacidades multilingües: la model card declara únicamente inglés; el modelo base Qwen2.5 es multilingüe, pero el ajuste se realizó solo con datos en inglés.
- Modo thinking: el entrenamiento emplea trazas largas con etiquetas think, pero no se documenta un modo de razonamiento controlable.
- Sin capacidades de visión ni audio.

## Casos de uso

- Estudio del efecto del long chain-of-thought en modelos pequeños: el modelo sirve como artefacto de reproducción para investigadores que analicen por qué el entrenamiento con trazas largas degrada la precisión en escalas de 0,5B.
- Reproducción de experimentos: junto con el pre-registro, el código y el paper en Zenodo, permite replicar el pipeline completo de ajuste fino y evaluación.
- Análisis de "noise floor": útil para comparar curvas de precisión frente a longitud de generación y estudiar el 33,3% de respuestas que no terminan en 16.384 tokens.
- Investigación sobre presupuesto de tokens en inferencia: permite medir el coste computacional de generar cadenas largas en un modelo pequeño y su relación con la exactitud.
- Docencia y formación: ejemplo práctico de ajuste fino completo con transformers y de evaluación con muestreo múltiple (8 muestras en AIME24 y AMC23, 4 en MATH-500).
- Auditoría de datasets de razonamiento: permite estudiar cómo trazas generadas por un modelo grande (DeepSeek-R1) se transfieren a un modelo pequeño y qué sesgos o patrones arrastran.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precision | Diferencia vs base [IC 95%] |
|---|---|---|---|
| AIME24 | 8 | 0,0% | -1,2 [-3,3; +0,0] puntos |
| AMC23 | 8 | 3,8% | -5,6 [-10,0; -1,9] puntos |
| MATH-500 | 4 | 13,5% | -17,3 [-20,0; -14,8] puntos |

Evaluación con temperatura 0,6, top-p 0,95, top-k y penalización por repetición desactivados (el `generation_config.json` del base fija top-k 20 y penalización 1,1) y hasta 16.384 tokens nuevos. El 33,3% de las respuestas de MATH-500 no finalizaron dentro de ese límite. Las generaciones están publicadas en el dataset Bartu0nder/longcot-noise-floor-generations.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB para los pesos (494M parámetros), más overhead de activaciones y caché KV; en la práctica, 2-4 GB según longitud de contexto.
- En cuantización de 8 bits: en torno a 0,5 GB de pesos; en 4 bits, alrededor de 0,3 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM es suficiente; el entrenamiento se realizó en una NVIDIA A40, pero la inferencia cabe en RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe holgadamente en GPU consumer, incluidas integradas con memoria compartida para contextos cortos.
- Opciones de despliegue: transformers (soporte nativo, con `torch_dtype="bfloat16"`), text-generation-inference (el modelo declara endpoints compatibles), vLLM y llama.cpp/Ollama previa conversión a GGUF (no publicada por el autor).
- Latencia y throughput: no disponibles en la información proporcionada. El límite de 16.384 tokens nuevos implica generaciones largas y, por tanto, latencias elevadas en hardware consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-full-d1-t2 | 494M | 32.768 (entrenado a 16.384) | 13,5% | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494M | 32.768 | 30,8% (implícito: +17,3 puntos sobre el ajustado) | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 | No disponible en la información proporcionada | MIT | Hugging Face |

La comparación directa más relevante es con el propio modelo base: el ajuste fino reduce la precisión en MATH-500 de forma estadísticamente significativa (intervalo de confianza del 95% que excluye el cero). No se dispone de datos de benchmarks de los otros modelos en la información proporcionada, por lo que las celdas correspondientes se marcan como no disponibles.

## Limitaciones y advertencias

- El autor declara explícitamente que es una salida de investigación y que no debe usarse más allá de su estudio.
- Degradación severa del rendimiento matemático: -17,3 puntos en MATH-500, -5,6 en AMC23 y 0,0% en AIME24 respecto al base.
- Un 33,3% de las respuestas de MATH-500 no terminan en 16.384 tokens, lo que provoca truncamientos y respuestas incompletas.
- Riesgo elevado de alucinación y de cadenas de razonamiento largas sin conclusión correcta.
- Solo se declara inglés; no se ha evaluado el comportamiento multilingüe tras el ajuste.
- Sesgos heredados de Qwen2.5-0.5B-Instruct y de las trazas generadas por DeepSeek-R1 sobre NuminaMath 1.5, cuyo card no especifica licencia por fuente.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no es apto para producción por su rendimiento degradado.
- No se han publicado conversiones a GGUF ni cuantizaciones verificadas; el despliegue en llama.cpp requeriría conversión manual.
- El tokenizador y la configuración de generación del base (top-k 20, penalización 1,1) pueden alterar los resultados si no se ajustan como en la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-full-d1-t2
- Dataset de generaciones: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de problemas original: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Modelo generador de trazas: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Repositorio de codigo, pre-registro y paper: https://github.com/bartuonder/longcot-noise-floor
- Paper (DOI): https://doi.org/10.5281/zenodo.25069535
- Codigo (DOI): https://doi.org/10.5281/zenodo.25068432
- Informe tecnico Qwen2.5: https://arxiv.org/abs/2412.15115

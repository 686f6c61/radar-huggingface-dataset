# Bartu0nder/longcot-qwen2.5-0.5b-lora-d1-t1

## Resumen

longcot-qwen2.5-0.5b-lora-d1-t1 es un adaptador LoRA de investigación entrenado por Bartu Önder sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El objetivo del experimento era estudiar el efecto del fine-tuning sobre trazas de razonamiento largas (long chain-of-thought) en un modelo pequeño, empleando 8.000 trazas del dataset open-r1/OpenR1-Math-220k. El adaptador se publica como resultado de investigación y el propio autor advierte de que no está pensado para uso más allá de su estudio.

El resultado principal del trabajo es negativo: el fine-tuning con cadenas de razonamiento largas degradó la precisión en matemáticas respecto al modelo base. En MATH-500 la precisión cae a 13,9 %, 17,0 puntos por debajo del base; en AMC23 baja 7,2 puntos y en AIME24 el cambio no es significativo. Además, el 39,3 % de las respuestas de MATH-500 no terminaron dentro del límite de 16.384 tokens generados, lo que apunta a un problema de verbosidad y de gestión del presupuesto de generación.

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only de 0,5 mil millones de parámetros de Alibaba Cloud, con contexto nativo de 32.768 tokens y licencia Apache-2.0. Este adaptador hereda esas características técnicas, pero su relevancia es metodológica: documenta con rigor (preregistro, semillas, identificadores de datos y generaciones publicadas) un caso de "suelo de ruido" en el que alargar el razonamiento no mejora y de hecho perjudica el rendimiento en un modelo de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64, alpha 128) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | 0,5 mil millones (modelo base); adaptador LoRA de rango 64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenamiento con longitud máxima de 16.384 |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite cuantizaciones habituales de la comunidad) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre Qwen/Qwen2.5-0.5B-Instruct en la revisión 7ae557604adf67be50417f59c2c2f167def9a775. El entrenamiento usó LoRA con rango 64 y alpha 128, tasa de aprendizaje 2e-4, 4 épocas, batch global de 8 y longitud máxima de 16.384 tokens, con semilla 1 y el subconjunto de datos 1. Se ejecutó en una GPU NVIDIA A40 con el commit de código 0b52f1cc620cb3f04460de255bddee0827364be6.

Los datos son 8.000 trazas de open-r1/OpenR1-Math-220k en la revisión e4e141ec9dea9f8326f4d347be56105859b2bd68; los identificadores están en training_ids.csv con sha256 ea0e4391a4ca7324065635fccf1f7223f741bb8c710894120c66b8703aba8446. Las trazas originales fueron generadas por DeepSeek-R1 y los problemas provienen de NuminaMath 1.5. No se documenta RLHF ni DPO; el método es un fine-tuning supervisado sobre trazas de razonamiento largo. La innovación del trabajo no es arquitectónica sino experimental: un diseño preregistrado con evaluación controlada de muestreo (temperatura 0,6, top-p 0,95, top-k y penalización por repetición desactivados, hasta 16.384 tokens nuevos) para medir si el razonamiento largo aporta o resta.

## Capacidades

- Generación de texto y razonamiento matemático en inglés, heredadas del modelo base Qwen2.5-0.5B-Instruct.
- Producción de cadenas de razonamiento largas (long chain-of-thought) con etiquetas think, inducidas por el entrenamiento.
- Resolución de problemas matemáticos de competición (AIME, AMC, MATH) como dominio principal de entrenamiento y evaluación.
- Seguimiento de instrucciones básico del modelo base, aunque degradado por el adaptador en tareas matemáticas.
- Soporte de tool calling y function calling: no disponible de forma específica en este adaptador; el modelo base Qwen2.5-Instruct documenta soporte, pero no se ha validado tras el fine-tuning.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en este adaptador.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: modo de razonamiento largo; sin visión ni audio.

## Casos de uso

- Estudio académico del efecto del long chain-of-thought en modelos pequeños: el adaptador sirve como artefacto reproducible para analizar por qué alargar el razonamiento degrada la precisión en modelos de 0,5B, con generaciones publicadas para inspección.
- Reproducción de experimentos de "suelo de ruido": útil para investigadores que quieran replicar el protocolo de evaluación (temperatura, top-p, presupuesto de tokens) y comparar con sus propios adaptadores.
- Análisis de verbosidad y presupuesto de generación: el 39,3 % de respuestas truncadas en MATH-500 lo convierte en un caso de estudio para diseñar políticas de parada y límites de tokens en producción.
- Docencia sobre fine-tuning con PEFT: ejemplo práctico de configuración LoRA (rango, alpha, épocas, batch) y de cómo evaluar adaptadores frente al base con intervalos de confianza.
- Auditoría de calidad de datos de razonamiento: permite estudiar cómo trazas generadas por un modelo grande (DeepSeek-R1) transferidas a uno pequeño pueden no aportar señal útil.
- Referencia negativa en pipelines de selección de modelos: sirve para justificar por qué no desplegar un adaptador de razonamiento largo sin validación previa frente al base en tareas matemáticas.
- No se recomienda su uso en producción, atención al cliente ni generación de código, dado el carácter de investigación y la degradación medida.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precisión | Diferencia vs. base [IC 95 %] |
|---|---|---|---|
| aime24 | 8 | 0,4 % | -0,8 [-2,9, +0,8] puntos |
| amc23 | 8 | 2,2 % | -7,2 [-11,6, -3,4] puntos |
| math500 | 4 | 13,9 % | -17,0 [-19,7, -14,2] puntos |

Muestreo con temperatura 0,6, top-p 0,95 y hasta 16.384 tokens nuevos. El 39,3 % de las respuestas de MATH-500 no finalizaron dentro de ese límite.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en bfloat16 ocupa aproximadamente 1 GB de pesos; en cuantización de 8 bits alrededor de 0,5 GB y en 4 bits alrededor de 0,3 GB, más overhead de activaciones y caché KV.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; el entrenamiento se realizó en una NVIDIA A40.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU para inferencia con llama.cpp.
- Opciones de despliegue: transformers con PEFT (método documentado), vLLM y TGI para servir el base con el adaptador, llama.cpp y Ollama tras fusionar el adaptador y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el contexto de entrenamiento de 16.384 tokens y las cadenas largas implican latencias altas por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-lora-d1-t1 | 0,5B + LoRA r64 | 32.768 (base) | 13,9 % | Apache-2.0 | Hugging Face (adaptador) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | ~30,9 % (implícito: base + 17,0 puntos) | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | no disponible en la información | Apache-2.0 | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 | no disponible en la información | MIT | Hugging Face |

La comparación directa más relevante es con el propio modelo base: el adaptador pierde 17,0 puntos en MATH-500, 7,2 en AMC23 y no mejora en AIME24. Frente a destilados de razonamiento de mayor tamaño (1,5B) no hay datos comparables en la información disponible.

## Limitaciones y advertencias

- El autor declara explícitamente que es un resultado de investigación y no está pensado para uso más allá de su estudio.
- Degradación medida frente al base: -17,0 puntos en MATH-500, -7,2 en AMC23 y sin mejora significativa en AIME24.
- Alta tasa de truncamiento: el 39,3 % de las respuestas de MATH-500 no terminan en 16.384 tokens, lo que indica verbosidad excesiva y riesgo de respuestas incompletas.
- Idiomas: solo inglés según la model card; no se ha validado su comportamiento en castellano.
- Riesgo de alucinación: inherente a un modelo de 0,5B y agravado por cadenas de razonamiento largas sin garantía de corrección.
- Sesgos: no documentados en la información disponible; hereda los del modelo base y los del dataset OpenR1-Math-220k.
- Licencia Apache-2.0 permite uso comercial, pero las trazas derivan de DeepSeek-R1 (MIT) y de NuminaMath 1.5 (Apache-2.0 sin licencia por fuente), lo que conviene revisar antes de un uso comercial de los datos.
- No apto para producción en tareas matemáticas sin validación previa frente al base; requiere fusionar el adaptador o cargarlo con PEFT.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-lora-d1-t1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Generaciones de evaluación: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Codigo, preregistro y paper: https://github.com/bartuonder/longcot-noise-floor
- NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Informe tecnico Qwen2.5: https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

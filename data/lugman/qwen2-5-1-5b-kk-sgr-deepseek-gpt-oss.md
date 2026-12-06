# lugman/Qwen2.5-1.5B-KK-SGR-DeepSeek-GPT-OSS

## Resumen

Qwen2.5-1.5B-KK-SGR-DeepSeek-GPT-OSS es un ajuste fino supervisado de Qwen/Qwen2.5-1.5B-Instruct publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de acertijos lógicos del tipo "caballeros y bribones" (Knights and Knaves), un problema clásico de razonamiento deductivo en el que cada personaje miente siempre o dice la verdad siempre y hay que determinar la identidad de cada uno a partir de sus afirmaciones.

El entrenamiento se realizó sobre 3.000 acertijos de entre 3 y 5 personas. Las soluciones del profesor (gpt-oss-120b) se reescribieron mediante una técnica denominada Surprisal-Guided Rewriting (SGR), guiada por una instrucción afinada con DeepSeek v4.1 Flash, con el objetivo de acercar las reescrituras al estilo que produciría el propio modelo estudiante. La semilla de entrenamiento fue 3407.

Se trata de un modelo de nicho, con 1.543.714.304 parámetros y licencia Apache 2.0, que hereda la arquitectura transformer densa de la familia Qwen2.5. Su relevancia es limitada fuera del ámbito de la investigación en razonamiento lógico y destilación de datos sintéticos; no obstante, resulta útil como caso de estudio de ajuste fino con reescritura guiada por sorpresa y como base ligera para experimentos de razonamiento deductivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso con atención causal estándar. No se introduce ninguna modificación arquitectónica: el ajuste es puramente de pesos mediante fine-tuning supervisado sobre el conjunto de datos lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites (configuración `sgr-deepseek-agent`). El repositorio incluye las ramas `epoch-1` y `epoch-2`, que contienen los pesos tras la primera y la segunda de las tres épocas de entrenamiento.

La innovación metodológica reside en el pipeline de generación de datos: se parte de 3.000 acertijos de Knights and Knaves con 3 a 5 personas, un modelo profesor (gpt-oss-120b) produce las soluciones y estas se reescriben bajo una instrucción afinada por DeepSeek v4.1 Flash aplicando Surprisal-Guided Rewriting (SGR). Esta técnica busca reducir la perplejidad de las reescrituras respecto al estudiante, de modo que el texto de entrenamiento se asemeje más a la distribución que el propio modelo base generaría. No se documenta en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base.
- Razonamiento deductivo especializado en acertijos de Knights and Knaves de 3 a 5 personas, tarea para la que fue ajustado.
- Resolución de problemas matemáticos y de instrucción general a nivel básico (ver benchmarks).
- Generación de código Python sencillo (evaluado en MBPP).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en razonamiento deductivo: sirve como banco de pruebas ligero para estudiar cómo el ajuste fino con datos reescritos mejora la precisión en acertijos lógicos de 3 a 5 personas, donde alcanza un 71,1 % de acierto.
- Destilación de datos sintéticos: el pipeline SGR (profesor gpt-oss-120b + instrucción de DeepSeek v4.1 Flash) puede replicarse con este modelo como estudiante para evaluar técnicas de reescritura guiada por sorpresa en modelos de 1,5B.
- Generación de explicaciones paso a paso: el modelo produce cadenas de razonamiento para resolver identidades de personajes, útil como generador de datos de entrenamiento para modelos mayores.
- Evaluación comparativa de ajustes finos: al publicar ramas por época (`epoch-1`, `epoch-2`), permite analizar la evolución del rendimiento y el sobreajuste a lo largo del entrenamiento.
- Prototipado educativo: herramienta de bajo coste computacional para demostrar resolución automática de acertijos lógicos en entornos docentes o de divulgación.
- Filtrado y aumento de datasets: puede usarse para etiquetar o ampliar conjuntos de acertijos Knights and Knaves con soluciones generadas, siempre con validación humana dado su 32,2 % de acierto en 6-8 personas.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje (datos de la model card):

| Benchmark | Puntuación |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 71,1 |
| Knights and Knaves, 6-8 personas (accuracy) | 32,2 |
| MATH (accuracy) | 25,6 |
| IFEval (accuracy) | 38,1 |
| ARC-Challenge (accuracy) | 57,8 |
| MBPP (pass rate) | 35,8 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 3,1 GB solo para pesos (1,54B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6 GB para pesos; en 4 bits, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; para fp16 sin cuantizar basta con 6-8 GB. En数据中心, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU modernas con 6 GB o más.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), así como llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-SGR-DeepSeek-GPT-OSS | 1,54B | no disponible | Knights and Knaves (3-5 personas) | Apache 2.0 | Hugging Face (275 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (según model card del base) | Instrucción general | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B | 1,54B | 32.768 tokens (según model card del base) | Lenguaje general | Apache 2.0 | Hugging Face |

La comparación con el modelo base en las tareas específicas de Knights and Knaves no está disponible en la información proporcionada; los benchmarks publicados corresponden únicamente al modelo ajustado.

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo elevado de alucinación fuera del dominio de Knights and Knaves, dado el reducido tamaño (1,5B) y el ajuste especializado.
- Rendimiento degradado en acertijos de 6 a 8 personas (32,2 % de acierto), muy inferior al de 3 a 5 personas (71,1 %).
- Puntuaciones bajas en tareas generales: MATH 25,6 %, IFEval 38,1 %, MBPP 35,8 %, lo que desaconseja su uso como asistente general o generador de código en producción.
- No se documentan sesgos específicos, pero al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo base.
- No se especifica la longitud de contexto efectiva tras el ajuste; conviene asumir la del modelo base y validarla empíricamente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 0 likes y un volumen de descargas reducido (275), lo que limita la validación comunitaria.
- El pipeline de datos depende de modelos profesor propietarios o de gran tamaño (gpt-oss-120b, DeepSeek v4.1 Flash), lo que dificulta la reproducibilidad completa del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-DeepSeek-GPT-OSS
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct

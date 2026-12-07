# lugman/Llama-3.2-1B-KK-Self-Rewrite-3K-SFT

## Resumen

Llama-3.2-1B-KK-Self-Rewrite-3K-SFT es un ajuste fino (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de acertijos lógicos del tipo "caballeros y escuderos" (Knights and Knaves), un problema clásico de razonamiento deductivo en el que varios personajes hacen afirmaciones sobre su propia naturaleza (caballero, que siempre dice la verdad, o escudero, que siempre miente) y hay que deducir quién es quién.

El entrenamiento se realizó sobre 3.000 acertijos de 3 a 5 personas, cuyas soluciones del profesor (generadas presumiblemente por un modelo mayor, GPT-OSS-120B según el nombre del dataset) fueron reescritas por el propio modelo base antes del ajuste fino. Cuando el modelo no producía una reescritura válida, se empleaba directamente la solución del profesor. Esta técnica de "auto-reescritura" busca alinear el estilo de las soluciones con la distribución del modelo alumno.

Con 1.235.814.400 parámetros, el modelo es una variante compacta de la familia Llama 3.2, pensada para experimentación con razonamiento lógico en entornos con recursos limitados. Su relevancia es fundamentalmente académica y de investigación: permite estudiar cómo el ajuste fino con datos auto-generados afecta al razonamiento deductivo en modelos pequeños, aunque sus resultados en benchmarks generales son modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2-1B-Instruct: 128K tokens segun especificacion oficial de Meta) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de llama.cpp/GGUF, pero no se documenta en la model card) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B-Instruct, un transformer decoder-only de 1.235.814.400 parámetros con atención causal estándar. El ajuste fino se realizó mediante SFT sobre 3.000 acertijos Knights-and-Knaves de 3 a 5 personas. La particularidad del dataset es que las soluciones del profesor (un modelo mayor, presumiblemente GPT-OSS-120B) fueron reescritas por el propio modelo alumno antes del entrenamiento; en los casos en que la reescritura no era válida, se conservó la solución original del profesor. La semilla de entrenamiento fue 3407.

El repositorio incluye ramas `epoch-1` y `epoch-2` con los pesos tras la primera y segunda de las tres épocas de entrenamiento, lo que permite analizar la evolución del modelo a lo largo del ajuste. No se documentan detalles sobre composición exacta del dataset, número de tokens de entrenamiento, ni uso de RLHF o DPO. La innovación técnica principal es el esquema de auto-reescritura de soluciones, que busca reducir la discrepancia de estilo entre el profesor y el alumno.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Instruct.
- Razonamiento deductivo especializado en acertijos Knights-and-Knaves de 3 a 5 personas (su dominio de entrenamiento principal).
- Razonamiento matemático básico (MATH) y resolución de problemas de código (MBPP) a nivel modesto.
- Seguimiento de instrucciones (IFEval) con precisión moderada.
- Razonamiento científico a nivel de escuela secundaria (ARC-Challenge).
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta modo de razonamiento explícito (thinking mode), visión ni audio.

## Casos de uso

- Investigación sobre auto-destilación: el modelo sirve para estudiar cómo la reescritura de soluciones por parte del alumno afecta al aprendizaje de razonamiento deductivo, comparando las ramas epoch-1 y epoch-2.
- Evaluación de razonamiento lógico en modelos pequeños: útil como baseline para medir la brecha entre modelos de 1B y modelos mayores en tareas de lógica proposicional.
- Generación de explicaciones paso a paso en acertijos de caballeros y escuderos: el modelo puede producir cadenas de razonamiento para puzzles de 3 a 5 personas, aunque con precisión limitada (17,0 %).
- Experimentos de ajuste fino reproducible: la semilla fija (3407) y las ramas por época permiten replicar y analizar la dinámica de entrenamiento.
- Docencia y divulgación: como ejemplo práctico de SFT con datos sintéticos auto-generados en un modelo de 1B parámetros que cabe en hardware de consumo.
- Prototipado rápido de pipelines de evaluación de razonamiento: su tamaño reducido permite iterar rápidamente en la construcción de harnesses de evaluación lógica.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones, en porcentaje):

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 17,0 |
| Knights and Knaves, 6-8 personas (accuracy) | 4,0 |
| MATH (accuracy) | 12,9 |
| IFEval (accuracy) | 48,6 |
| ARC-Challenge (accuracy) | 50,7 |
| MBPP (pass rate) | 35,3 |

No se proporcionan comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 3-4 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: en torno a 1,3 GB para pesos; en 4 bits, alrededor de 0,7 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente en fp16; para cuantización 4 bits basta con 2 GB.
- Cabe holgadamente en GPU consumer, incluidas GTX 1650 y superiores en cuantización.
- Opciones de despliegue: transformers (librería indicada), text-generation-inference (tag `text-generation-inference`), llama.cpp/Ollama mediante conversión a GGUF, y vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-KK-Self-Rewrite-3K-SFT | 1,24B | no disponible (heredado de Llama 3.2: 128K) | llama3.2 | Hugging Face, 144 descargas |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128K | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K | Apache 2.0 | Hugging Face |
| Gemma-2-2B-it | 2,6B | 8K | Gemma Terms | Hugging Face |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada. El modelo aquí descrito se distingue por su especialización en Knights-and-Knaves y su esquema de auto-reescritura, no por rendimiento general.

## Limitaciones y advertencias

- Rendimiento bajo en tareas generales: MATH 12,9 %, MBPP 35,3 %, IFEval 48,6 %, lo que lo hace inadecuado para producción en escenarios de razonamiento matemático o generación de código.
- Fuerte degradación al aumentar el tamaño del acertijo: 17,0 % en 3-5 personas frente a 4,0 % en 6-8 personas, lo que indica escasa generalización fuera de la distribución de entrenamiento.
- Entrenado únicamente en inglés; no se garantiza comportamiento correcto en castellano u otros idiomas.
- Riesgo elevado de alucinación en dominios no cubiertos por el ajuste fino, dado el tamaño reducido del modelo y el dataset especializado.
- Sesgos heredados del modelo base Llama 3.2-1B-Instruct y del dataset de reescrituras; no se documenta ningún proceso de mitigación.
- Licencia Llama 3.2 Community License: permite uso comercial con restricciones (umbral de 700 millones de usuarios mensuales, obligación de atribución y denominación "Llama"), pero conviene revisar los términos completos antes de desplegar.
- Solo 144 descargas y 0 likes en el momento de la consulta: modelo de investigación sin validación comunitaria amplia.
- No se documentan limitaciones de contexto específicas más allá de las heredadas del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-Self-Rewrite-3K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct

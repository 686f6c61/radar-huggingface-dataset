# Charlie320/zils-mini-s3a

## Resumen

zils-mini-s3a es un modelo de decisión de 4.539 millones de parámetros (4,5 mil millones) publicado por el usuario Charlie320 en Hugging Face bajo licencia Apache 2.0. Se trata de un fine-tune de Qwen/Qwen3.5-4B orientado a tareas de decisión en formato de examen, desarrollado como "body" (cuerpo) para el pool de mezclas `d3-mini` de Zils, un sistema asociado a la subred 127 de Bittensor. El modelo combina pesos en BF16 con una torre de visión heredada del modelo padre y pesos de lenguaje entrenados específicamente.

El modelo se construye a partir de la media de los miembros del pool mini del 11 de noviembre y una línea base propia del autor, sobre la que se aplicaron tres ejecuciones LoRA de rango 64 con semillas distintas, cuyos resultados se promediaron. Los datos de entrenamiento consisten en ítems de decisión en formato de examen generados con la receta pública de autoría de Zils, a partir de filas de conjuntos de datos públicos (incluyendo tareas de BIG-bench y otros datasets, mayoritariamente en splits de validación y test reservados).

La relevancia de este modelo es acotada: se publica como componente de un ecosistema de evaluación y mezcla de modelos (soup pool) más que como un asistente generalista. No obstante, su tamaño de 4,5 mil millones de parámetros, su contexto presumiblemente heredado de Qwen3.5-4B y su licencia permisiva lo hacen potencialmente interesante para experimentación en tareas de clasificación y decisión estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-4B), con torre de visión heredada del padre |
| Parametros totales | 4.539.265.536 (4,5 mil millones) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (heredada presumiblemente de Qwen3.5-4B, sin confirmar) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se entrena mediante un esquema de "model soup" o mezcla de pesos: el punto de partida es la media de los 11 miembros del pool mini del 11 de noviembre junto con una línea base propia del autor ("house-lineage body"). Sobre esa base se ejecutan tres entrenamientos LoRA independientes con rango 64 y semillas distintas, cuyos adaptadores se promedian para obtener los pesos finales. El resultado se publica en BF16 con los pesos de lenguaje entrenados y la torre de visión conservada del modelo padre.

Los datos de entrenamiento son ítems de decisión en formato de examen, generados con la receta pública de autoría de Zils (`scripts/author_exam.py`) por Claude Opus y por un modelo abierto local. Las fuentes son filas de conjuntos de datos públicos: splits de entrenamiento para las familias de tareas conocidas y, para las tareas de nuevo dominio, filas de los pools públicos de tareas nuevas listados en dicha receta (archivos de tareas de BIG-bench y splits de otros datasets públicos, mayoritariamente de validación y test reservados), excluyendo las tareas de BIG-bench usadas en los exámenes semilla públicos. También se incluyen respuestas del profesor de retransmisión público de Zils. El autor declara que no se usaron ítems de exámenes de validadores ni ítems semilla públicos. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en formato de decisión estructurada (selección de opciones tipo examen).
- Clasificación y toma de decisiones sobre ítems con formato predefinido.
- Capacidades de visión heredadas de la torre del modelo padre Qwen3.5-4B (sin validación específica en la información disponible).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.
- Capacidades especiales: entrenamiento específico para el ecosistema Zils (subred 127 de Bittensor) como cuerpo de un pool de mezclas.

## Casos de uso

- Evaluación de modelos de decisión en formato de examen: el modelo se puede usar como candidato dentro de un pool de mezclas para medir su rendimiento en ítems de decisión estructurada, aprovechando su entrenamiento específico en ese formato.
- Investigación sobre model soups y promediado de LoRA: sirve como caso de estudio reproducible de la técnica de promediar tres adaptadores LoRA de rango 64 sobre una media de pesos, útil para estudiar la estabilidad de este tipo de mezclas.
- Clasificación de opciones múltiples en dominios acotados: dado su entrenamiento con ítems de examen de familias de tareas conocidas, puede emplearse para tareas de selección entre alternativas donde el formato de entrada sea similar.
- Experimentación con fine-tuning sobre Qwen3.5-4B: al ser un fine-tune completo con licencia Apache 2.0, sirve como punto de partida para ajustes posteriores en tareas de decisión.
- Componente en pipelines de mezcla de modelos (Bittensor subnet 127): su propósito declarado es ser un "body" del pool `d3-mini`, por lo que su uso natural es integrarse en ese ecosistema de mezcla y evaluación.
- Prototipado de asistentes con capacidad de visión: la torre de visión heredada permite experimentar con entradas multimodales, aunque sin garantías de calidad al no haberse validado específicamente.
- Investigación sobre datos sintéticos de entrenamiento: el pipeline de autoría de exámenes con modelos generadores (Claude Opus y un modelo abierto local) puede replicarse y estudiarse usando este modelo como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, se recomienda al menos 16-24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB de pesos; en 4 bits, alrededor de 3 GB de pesos (aunque el autor no publica versiones cuantizadas).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto amplio; RTX 3090 (24 GB) también es viable.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con cuantización, y potencialmente en GPUs de 12 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión) y transformers con PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-s3a | 4,5 mil millones | no disponible | Apache 2.0 | Hugging Face | Fine-tune de decisión para el pool Zils |
| Qwen/Qwen3.5-4B | 4 mil millones (aprox.) | no disponible | no disponible | Hugging Face | Modelo base del que deriva |
| Maincode/Matilda-Decision-v1-Mini | no disponible | no disponible | no disponible | Hugging Face | Modelo base declarado, también orientado a decisión |
| PelaAI/KnowLine-4B-Gen5 | 4 mil millones (aprox.) | no disponible | no disponible | Hugging Face | Modelo base declarado de tamaño similar |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: está diseñado como componente de un pool de mezclas para la subred 127 de Bittensor, no como asistente generalista; su rendimiento fuera de ese contexto no está validado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad en tareas estándar (MMLU, HumanEval, GSM8K, etc.).
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; no se ha caracterizado su tasa de error en la información disponible.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas distintos del inglés.
- Sesgos: los datos de entrenamiento provienen de conjuntos públicos y de respuestas generadas por modelos (Claude Opus y un modelo abierto local), lo que puede introducir sesgos de esos generadores y de los datasets de origen.
- Restricciones de licencia: los pesos se publican bajo Apache 2.0, pero el autor advierte de que se deben comprobar los términos de los conjuntos de datos de origen antes de reutilizar el modelo; además, la licencia del modelo base Qwen3.5-4B debe verificarse por separado.
- Contexto y cuantizaciones no documentados: no se especifica la longitud de contexto efectiva ni se ofrecen versiones cuantizadas oficiales.
- Fecha de creación inusual (2026): el repositorio indica fechas de creación y actualización en noviembre de 2026, lo que puede deberse a errores de metadatos; conviene verificar la integridad del repositorio antes de usarlo en producción.
- Uso comercial: permitido por la licencia Apache 2.0, pero sujeto a las condiciones de los datasets de origen y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-mini-s3a
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base qhoenix/zils-mini-decision-l13_avg678: https://huggingface.co/qhoenix/zils-mini-decision-l13_avg678
- Modelo base joamCriff123/zils-mini-sx3: https://huggingface.co/joamCriff123/zils-mini-sx3
- Modelo base perplexity-ai/pplx-decider-flash-v1.2: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2
- Modelo base Maincode/Matilda-Decision-v1-Mini: https://huggingface.co/Maincode/Matilda-Decision-v1-Mini
- Modelo base PelaAI/KnowLine-4B-Gen5: https://huggingface.co/PelaAI/KnowLine-4B-Gen5

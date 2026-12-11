# JaeWooShin/grpo-group-size

## Resumen

GRPO group-size study es una colección de checkpoints publicada por JaeWooShin que documenta un estudio empírico sobre el tamaño de grupo en GRPO (Group Relative Policy Optimization), el algoritmo de aprendizaje por refuerzo con verificación (RLVR) empleado habitualmente para mejorar el razonamiento matemático en modelos de lenguaje. El modelo base sobre el que se entrena es Qwen3-4B-Base, un transformer denso de 4.000 millones de parámetros desarrollado por Alibaba Qwen, y todos los checkpoints se distribuyen bajo licencia Apache 2.0.

El problema que aborda no es tanto ofrecer un modelo final como aislar el efecto de dos hiperparámetros del algoritmo: el tamaño del grupo G sobre el que se calcula la línea base y el número de respuestas K sobre las que se computa la actualización. Para ello se separan explícitamente G y K, algo que las implementaciones estándar de GRPO mantienen acoplado, y se comparan configuraciones a igualdad de respuestas por actualización (estudio 1) o a igualdad de tamaño de actualización (estudio 2). El entrenamiento usa verl sobre la parte inglesa, deduplicada y descontaminada de DAPO-Math-17k (14.410 problemas).

El resultado es un conjunto de pesos bf16 en formato transformers (safetensors) organizados por ejecución y paso global, con rollouts completos, métricas por paso y evaluaciones de validación sobre AIME24, AIME25, AMC23 y MATH-500. Es relevante ahora porque la comunidad de RLVR necesita evidencia reproducible sobre cómo afectan G y K al rendimiento, y este repositorio expone tanto los pesos como las trayectorias de entrenamiento para auditarlas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Base), decodificador causal |
| Parámetros totales | 4.000 millones (heredados del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (las respuestas se generan hasta 8.192 tokens) |
| Tipos de cuantización | no disponible (los checkpoints se publican en bf16) |
| Idiomas soportados | no disponible (el entrenamiento usa DAPO-Math-17k en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, bf16); checkpoints FSDP completos en bucket aparte |

## Arquitectura y entrenamiento

Los checkpoints parten de Qwen3-4B-Base, un transformer denso de tipo decodificador causal con 4.000 millones de parámetros. Sobre esa base se aplica GRPO de estilo DAPO con verl, separando el grupo G de respuestas usado para la línea base del subconjunto K de respuestas empleado en la actualización. La receta concreta incluye pérdida token-mean, clipping 0.2/0.28, AdamW con tasa de aprendizaje 1e-6 y 10 pasos de warm-up, 4 actualizaciones de optimizador por paso, ausencia de término KL, temperatura 1.0 y respuestas de hasta 8.192 tokens con la penalización suave de sobrelongitud de DAPO.

El dataset de entrenamiento es la parte inglesa, deduplicada y descontaminada de DAPO-Math-17k, con 14.410 problemas. El estudio se divide en dos experimentos: el primero fija 1.024 respuestas por actualización y compara K a G constante; el segundo fija 64 preguntas por paso y compara G a tamaño de actualización constante. La validación se realiza con 32 muestras por problema en AIME24, AIME25, AMC23 y MATH-500, y se publican los rollouts completos (prompt, respuesta, recompensa) por paso.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso, con formato de respuesta final dentro de `\boxed{}`.
- Resolución de problemas de competición (AIME, AMC, MATH-500) mediante cadena de razonamiento extendida.
- Generación de hasta 8.192 tokens por respuesta, adecuada para razonamientos largos.
- Entrenamiento RLVR con recompensa verificable, orientado a mejorar la precisión matemática frente al modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso más allá de la cadena de pensamiento: no disponible.
- Capacidades multilingües: no disponible; el entrenamiento es en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación reproducible en RLVR: usar los checkpoints y rollouts para replicar el efecto de G y K en el rendimiento matemático, comparando métricas por paso con las publicadas en `results/metrics.jsonl`.
- Ablación de hiperparámetros de GRPO: cargar distintas ejecuciones (`g8_k4_b64`, etc.) y medir cómo cambia la precisión en AIME24/AMC23 a igualdad de pasos de entrenamiento.
- Fine-tuning continuado: los checkpoints FSDP del bucket permiten reanudar el entrenamiento con verl desde el último paso de cada ejecución.
- Evaluación de descontaminación de datasets: los rollouts por paso permiten auditar qué problemas se resuelven y con qué recompensa, útil para detectar fugas de datos.
- Servicio de razonamiento matemático en producción: desplegar un checkpoint concreto con vLLM para resolver problemas con formato ChatML y respuesta en `\boxed{}`.
- Estudio de estabilidad del entrenamiento: analizar la curva de recompensa y la tasa de respuestas truncadas (penalización de sobrelongitud) a partir de los logs y métricas de TensorBoard.
- Base para comparativas de algoritmos: usar Qwen3-4B-Base entrenado con esta receta como referencia frente a otras variantes de GRPO o DAPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la validación usa AIME24, AIME25, AMC23 y MATH-500, y que los resultados están en `<run>/results/reeval/` y `val_generations/`, pero no se incluyen cifras numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8 GB de pesos para un modelo de 4.000 millones de parámetros, más overhead de activaciones y caché KV para contextos de hasta 8.192 tokens; el total práctico ronda 10-14 GB según lote y longitud.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o A6000 (48 GB) para inferencia y fine-tuning ligero.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bf16 con lotes pequeños, y en GPUs de 16 GB si se cuantiza (aunque el repositorio solo publica bf16).
- Opciones de despliegue: transformers (carga por subcarpeta), vLLM (descarga previa del checkpoint con `hf download`), y reanudación de entrenamiento con verl usando los checkpoints FSDP del bucket.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GRPO group-size study (Qwen3-4B-Base + GRPO) | 4.000 M | no disponible | RLVR matemático con estudio de G/K | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-4B-Base | 4.000 M | no disponible | Modelo base preentrenado | Apache 2.0 | Hugging Face |
| Alternativas RLVR de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparativa cuantitativa con otros modelos de RLVR del mismo tamaño.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo listo para producción: 0 descargas y 2 likes en el momento de la consulta.
- El entrenamiento se limita a matemáticas en inglés sobre DAPO-Math-17k; el rendimiento fuera de ese dominio no está caracterizado.
- No hay datos publicados de sesgos, alucinación o robustez; el modelo base Qwen3-4B-Base puede arrastrar los sesgos de su preentrenamiento.
- El formato de prompt es rígido (un turno de usuario en ChatML con la instrucción de razonar paso a paso y responder en `\boxed{}`); usos fuera de ese formato pueden degradar la calidad.
- El repositorio ocupa 250,8 GB, lo que implica costes de descarga y almacenamiento considerables; conviene descargar solo las subcarpetas necesarias.
- Los checkpoints FSDP están particionados para 2 GPUs, lo que condiciona la reanudación del entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la licencia del modelo base y del dataset DAPO-Math-17k antes de un despliegue comercial.
- No se han publicado resultados de benchmarks en la información disponible, por lo que no es posible validar la mejora frente al modelo base sin ejecutar las evaluaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JaeWooShin/grpo-group-size
- Bucket de checkpoints FSDP: https://huggingface.co/buckets/JaeWooShin/grpo-group-size-checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio de verl: https://github.com/verl-project/verl

# LucyShashank/grpo-paper_amir_grpo-qwen2.5-3b-instruct-amir_gsm8k

## Resumen

`LucyShashank/grpo-paper_amir_grpo-qwen2.5-3b-instruct-amir_gsm8k` es un checkpoint experimental de ajuste fino derivado de `Qwen/Qwen2.5-3B-Instruct`, entrenado mediante GRPO (Group Relative Policy Optimization) en el marco RLVR (Reinforcement Learning with Verifiable Rewards) sobre el conjunto de datos `amir_gsm8k`, orientado a mejorar el razonamiento matemático de tipo GSM8K. El autor, LucyShashank, lo publica como sincronización automática desde la herramienta GRPO-Composer, con trazabilidad de métricas de entrenamiento incluidas en el repositorio.

Se trata de un modelo de 3.397.103.616 parámetros (aproximadamente 3,4 mil millones) en precisión `bfloat16`, con arquitectura Qwen2 y pesos en formato `safetensors`. El entrenamiento está en curso: el checkpoint corresponde al paso 20 de 116, por lo que no debe considerarse una versión final ni validada para producción.

Su relevancia es fundamentalmente metodológica: sirve como ejemplo reproducible de un pipeline GRPO + RLVR con registro de métricas y estado reanudable, más que como un modelo listo para uso general. La información pública disponible es escasa (sin licencia declarada, sin idiomas declarados y sin benchmarks publicados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (decoder-only), según `config.json` del modelo base |
| Parametros totales | 3.397.103.616 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, pero no se confirma en este checkpoint) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en `bfloat16`; no se documentan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (`model*.safetensors`), más `config.json` y `tokenizer.json` |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Librería | transformers |
| Tamaño del repositorio | 13,6 GB |
| Estado de entrenamiento | En curso (20 / 116 pasos) |
| Variante | `paper_amir_grpo` |
| Dataset de entrenamiento | `amir_gsm8k` (preset) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only denso de 3,4 mil millones de parámetros. Sobre esa base se aplica un ajuste fino con GRPO, una variante de optimización por política que estima ventajas relativas dentro de grupos de respuestas generadas, combinada con RLVR (recompensas verificables) sobre el conjunto `amir_gsm8k`, lo que sugiere un enfoque de refuerzo orientado a respuestas matemáticas comprobables.

El checkpoint se sincroniza automáticamente desde GRPO-Composer y el autor incluye `training_metrics.csv` con el registro paso a paso, además de un directorio `_composer_resume/` con estado del dataloader (`data.pt`) y del planificador/RNG (`extra_state*.pt`) para reanudar el entrenamiento a mitad de época. Las métricas más recientes publicadas son: `actor/entropy` = 0,179697, `actor/kl_loss` = 0,129487, `actor/pg_loss` = -0,233745, `actor/reg_term` = 0,238255, `critic/score/mean` = 2,51382 y `response_length/mean` = 178,285 tokens. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas adicionales de DPO o RLHF más allá del propio GRPO.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas heredados del modelo base (no confirmado en este checkpoint).
- Razonamiento matemático orientado a problemas de tipo GSM8K, reforzado mediante GRPO con recompensas verificables.
- Razonamiento multi-paso y cadenas de pensamiento (heredado de Qwen2.5-Instruct).
- Soporte de tool calling / function calling: no confirmado explícitamente en este checkpoint, aunque el modelo base Qwen2.5-Instruct lo soporta.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este ajuste.
- Capacidades multilingües: no disponibles (no declaradas en la model card).
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Investigación en RLVR y GRPO: el checkpoint sirve como referencia reproducible para estudiar la evolución de métricas (`kl_loss`, `pg_loss`, `entropy`) durante el ajuste por refuerzo con recompensas verificables.
- Experimentos de razonamiento matemático: útil para comparar el efecto del ajuste GRPO sobre GSM8K frente al modelo base Qwen2.5-3B-Instruct en entornos de laboratorio.
- Reproducción de pipelines GRPO-Composer: el directorio `_composer_resume/` permite reanudar el entrenamiento desde el paso 20/116, lo que facilita estudios de ablación y comparativas de hiperparámetros.
- Evaluación de checkpoints intermedios: permite analizar cómo evoluciona la calidad de las respuestas a lo largo del entrenamiento (longitud media de respuesta de 178 tokens en el último registro).
- Prototipado de asistentes matemáticos en local: al ser un modelo de 3,4B en `bfloat16`, puede cargarse en una GPU consumer para pruebas de concepto, siempre que se asuma que el checkpoint no está finalizado.
- Docencia y formación: ejemplo didáctico de cómo se registran métricas de entrenamiento RL y cómo se estructura un repositorio de checkpoint con estado reanudable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Las únicas métricas publicadas son internas del entrenamiento (paso 20/116):

| Métrica | Valor |
|---|---|
| `actor/entropy` | 0,179697 |
| `actor/kl_loss` | 0,129487 |
| `actor/pg_loss` | -0,233745 |
| `actor/reg_term` | 0,238255 |
| `critic/score/mean` | 2,51382 |
| `response_length/mean` | 178,285 |

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 6,8 GB solo para pesos (3,4B × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 8-10 GB de VRAM para contexto moderado.
- VRAM estimada en cuantización de 4 bits (si se genera con herramientas externas como `llama.cpp` o `bitsandbytes`): alrededor de 2-2,5 GB para pesos; no se publican versiones cuantizadas oficiales.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, L40S para servido en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia cómoda en `bfloat16`; GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070) solo con cuantización.
- Cabe en GPU consumer: sí, en `bfloat16` en tarjetas de 12 GB o más con contexto moderado; en 8 GB requiere cuantización.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM.from_pretrained`), vLLM (mencionado explícitamente en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no publicado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `LucyShashank/grpo-paper_amir_grpo-qwen2.5-3b-instruct-amir_gsm8k` | 3,4B | No disponible | No disponible | Checkpoint intermedio (20/116) |
| `Qwen/Qwen2.5-3B-Instruct` (modelo base) | 3,1B | 32.768 tokens | Apache 2.0 (según el modelo base) | Modelo final publicado |
| `Qwen/Qwen2.5-3B` (base sin instrucciones) | 3,1B | 32.768 tokens | Apache 2.0 | Modelo final publicado |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,2B | 128.000 tokens | Llama 3.2 Community License | Modelo final publicado |

El checkpoint analizado no es directamente comparable en calidad con los modelos finales de la tabla, ya que se encuentra en el paso 20 de 116 de su entrenamiento y no publica evaluaciones. La comparativa relevante es metodológica: frente al modelo base Qwen2.5-3B-Instruct, este checkpoint introduce un ajuste GRPO sobre `amir_gsm8k` cuyo efecto real no está medido públicamente.

## Limitaciones y advertencias

- Checkpoint intermedio: el entrenamiento está en el paso 20/116, por lo que el modelo no ha completado su ajuste y su comportamiento puede ser inestable o subóptimo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora sobre el modelo base en GSM8K ni en otras tareas.
- Licencia no declarada: no se especifica la licencia del checkpoint, lo que impide confirmar si su uso comercial es legalmente viable. La licencia del modelo base (Apache 2.0 según Qwen) no necesariamente se hereda de forma explícita en este repositorio.
- Idiomas no declarados: no se confirma qué idiomas soporta el ajuste; el entrenamiento con `amir_gsm8k` probablemente esté centrado en inglés.
- Riesgo de alucinación: como cualquier modelo de 3,4B ajustado con RL, puede generar razonamientos matemáticos plausibles pero incorrectos; no hay validación publicada.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Qwen2.5-3B-Instruct, no analizados aquí.
- Contexto: la longitud de contexto efectiva del checkpoint no está confirmada en la información disponible; debe asumirse la del modelo base solo como referencia no verificada.
- Uso en producción: no recomendado sin evaluación previa; el propósito del repositorio es experimental y de investigación.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_amir_grpo-qwen2.5-3b-instruct-amir_gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.

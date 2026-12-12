# micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage10

## Resumen

`deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage10` es un checkpoint de investigación publicado por el usuario micdun en Hugging Face. Se trata del resultado final (etapa 10 de 10) de un proceso de destilación on-policy entre tokenizadores distintos (cross-tokenizer on-policy distillation, OPD), en el que un modelo estudiante de 7.615.616.512 parámetros —un Qwen2.5-7B-Instruct ya destilado previamente y orientado a código— aprende a imitar las distribuciones de probabilidad de un profesor congelado de mayor tamaño, Qwen3.5-27B.

El modelo no se entrena con recompensas de tarea ni verificadores: el profesor únicamente puntúa el texto que genera el propio estudiante, y la pérdida se calcula alineando ambas tokenizaciones a nivel de byte. El resultado es un ajuste fino de todos los parámetros orientado a reproducir el comportamiento del profesor en prompts de programación competitiva, no un modelo nuevo entrenado desde cero.

Es relevante ahora porque documenta una técnica poco habitual (destilación on-policy con tokenizadores distintos y divergencia Jensen-Shannon generalizada) aplicada sobre un modelo de 7B con contexto y arquitectura Qwen2. El autor advierte explícitamente de que no se reportan métricas de precisión de tarea, por lo que debe tratarse como un artefacto experimental y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (arquitectura Qwen2.5, valor exacto no confirmado) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), cargable con transformers 5.5.3 y compatible con transformers 4.x |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct, un transformer decoder-only denso con atención por causalidad estándar y RoPE. El checkpoint conserva la configuración del estudiante de partida (`micdun/deepseekv3_2-code-qwen2.5-7b`), con `rope_theta` duplicado en `config.json` (anidado y en el nivel superior) para garantizar la carga tanto en transformers 5.x como en 4.x. Los pesos se guardan en bf16.

El entrenamiento es una destilación on-policy en 10 etapas sobre 10.000 prompts del split `train` de `nvidia/Nemotron-RL-coding-competitive_coding` (1.000 prompts por etapa, usados solo como fuente de instrucciones). En cada etapa, el estudiante genera una respuesta por prompt con temperatura 0.3, top-p 0.95, penalización de repetición 1.15 y semilla 0; la decodificación es en dos pasos (razonamiento hasta 4.096 tokens, detenido en `</think>`, y respuesta hasta 2.048 tokens). El profesor Qwen3.5-27B, congelado, puntúa cada texto con su distribución top-16 por posición, y ambas tokenizaciones se alinean por bytes. La pérdida es una divergencia Jensen-Shannon generalizada (beta 0.5) sobre la unión de los top-16 de profesor y estudiante. Se usa AdamW con lr 1e-05 constante, sin warmup, batch efectivo de 8 secuencias, clipping de gradiente 1.0, una época por etapa y reinicialización del estado del optimizador al inicio de cada etapa; la actualización se calcula en fp32 y se escribe en bf16 con redondeo estocástico (`adamw_sr`). La etapa 10 completó 125 pasos con una pérdida media que bajó de 0.0404 a 0.0381.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del estudiante Qwen2.5-7B-Instruct.
- Razonamiento explícito en modo "think": el modelo espera que su razonamiento se abra con `think\n` tras el prompt de generación de la plantilla de chat, y el entrenamiento excluye de la pérdida los 8 tokens alrededor del primer `</think>`.
- Generación de código y resolución de problemas de programación competitiva, alineada con el dominio de los prompts de entrenamiento.
- Razonamiento multi-paso acotado por diseño: hasta 4.096 tokens de razonamiento y hasta 2.048 tokens de respuesta final.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente autónomo: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible en la informacion proporcionada.
- Visión o audio: no disponible (modelo solo de texto).

## Casos de uso

- Evaluación de técnicas de destilación cross-tokenizer: el checkpoint sirve como referencia reproducible para comparar OPD con alineación por bytes frente a destilación clásica con tokenizador compartido, usando los ficheros `opd/train_curve.jsonl` y `opd/run_config.json` incluidos en el repo.
- Generación asistida de código en entornos de investigación: puede emplearse para producir soluciones a problemas algorítmicos y comparar su distribución de salida con la del profesor Qwen3.5-27B, lo que permite medir la fidelidad de la destilación.
- Estudio de dinámicas on-policy: al haberse entrenado sobre respuestas generadas por el propio estudiante, es útil para analizar cómo evoluciona la distribución del alumno etapa a etapa y qué sesgos introduce el muestreo con temperatura 0.3.
- Prototipado de pipelines de razonamiento en dos fases: su formato de decodificación (razonamiento acotado seguido de respuesta) encaja en sistemas que separan cadena de pensamiento y salida final, como cuadernos de evaluación o harness de benchmarks.
- Base para ajuste fino posterior: al ser un modelo denso de 7B en bf16 con licencia no especificada, puede servir como punto de partida para experimentos académicos de ajuste supervisado o DPO, siempre que se aclare la licencia antes de cualquier uso.
- Reproducción de experimentos de destilación: los prompts de `nvidia/Nemotron-RL-coding-competitive_coding` y la configuración registrada permiten replicar el entrenamiento en entornos con una sola GPU de 80 GB o con paralelismo de datos en varias GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reportan números de precisión de tarea para estos checkpoints; solo se documenta la evolución de la pérdida de destilación (0.0404 a 0.0381 en la etapa 10).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 16 y 20 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 8 GB de pesos; en 4 bits, alrededor de 4 GB (no se publican cuantizaciones oficiales, habría que generarlas).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) suficiente para bf16 con batch pequeño y contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en bf16 con contexto limitado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (versión indicada 5.5.3, compatible con 4.x), text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), y previsiblemente vLLM y llama.cpp tras convertir los pesos, aunque el autor no publica artefactos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage10 | 7,6 B | no disponible | Destilación OPD desde Qwen3.5-27B | no disponible | Hugging Face (micdun) |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (según documentación pública de Qwen) | Preentrenamiento + SFT + RLHF | Apache 2.0 (según Qwen) | Hugging Face (Qwen) |
| Qwen3.5-27B (profesor) | 27 B (aprox.) | no disponible | no disponible | no disponible | Hugging Face (Qwen) |

La comparación con Qwen2.5-7B-Instruct es la más directa porque el estudiante deriva de él; las diferencias de licencia y de datos de entrenamiento hacen que el checkpoint de micdun no sea sustituible por el original sin revisar términos de uso. No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se reportan métricas de precisión de tarea: el autor indica explícitamente que estos checkpoints no incluyen números de accuracy, por lo que no hay evidencia publicada de mejora frente al estudiante original.
- Licencia no disponible: no se puede asumir uso comercial; es imprescindible contactar con el autor o consultar el repo del modelo base antes de cualquier despliegue productivo.
- Idiomas soportados no documentados: aunque herede el multilingüismo de Qwen2.5, no hay confirmación oficial en la model card.
- Riesgo de alucinación inherente a un modelo de 7B destilado y sin verificación de tareas: el entrenamiento no usa recompensas ni verificadores, solo imitación de distribuciones, lo que puede reproducir errores del profesor sin corregirlos.
- Dependencia de formato: el modelo espera `think\n` tras el prompt de generación y fue entrenado con un esquema de decodificación concreto (razonamiento hasta 4.096 tokens, respuesta hasta 2.048); usarlo con otras plantillas puede degradar la calidad.
- El estado del optimizador se reinicia en cada etapa y el entrenamiento usó solo 10.000 prompts de un único dataset de programación competitiva, lo que limita la generalización fuera de ese dominio.
- Contexto máximo no confirmado en la información disponible; conviene validar el valor de `max_position_embeddings` en `config.json` antes de planificar despliegues con ventanas largas.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage10
- Modelo base (estudiante de partida): https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b
- Profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding

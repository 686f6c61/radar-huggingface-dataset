# micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-nofc8k-stage07

## Resumen

El modelo `micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-nofc8k-stage07` es un checkpoint intermedio de un experimento de destilación on-policy entre tokenizadores distintos (cross-tokenizer on-policy distillation, OPD). Lo publica el usuario micdun y parte de `micdun/deepseekv3_2-code-qwen2.5-7b`, un destilado de Qwen2.5-7B-Instruct, que actúa como estudiante. El profesor es `Qwen/Qwen3.5-27B`, congelado, que únicamente puntúa el texto generado por el estudiante.

El checkpoint corresponde al stage 7 de 10 de un pipeline en el que cada etapa consume 1.000 prompts del split `train` de `nvidia/Nemotron-RL-coding-competitive_coding` (7.000 vistos hasta ahora). El estudiante genera una respuesta por prompt, el profesor aporta su distribución top-16 en cada posición, ambas tokenizaciones se alinean por bytes y el estudiante se entrena una época para imitar al profesor. No hay recompensa de tarea ni verificador, y la actualización es de todos los parámetros.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica poco habitual (destilación on-policy con alineamiento de vocabularios por bytes). Por otro, el autor advierte de un fallo conocido en esta ejecución: el token de cierre de razonamiento del profesor no existe en el vocabulario del estudiante, de modo que el modelo aprendió a no cerrar su bloque de razonamiento. El propio autor pide tratar el run como diagnóstico, no como un test limpio de entrenamiento sin cierre forzado. No es un modelo pensado para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, según tags y config) |
| Parámetros totales | 7.615.616.512 (7,6 mil millones) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usa rollouts de hasta 8.192 tokens) |
| Tipos de cuantización | no disponible en la model card; al ser safetensors en bf16 es convertible a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |
| Modelo base | micdun/deepseekv3_2-code-qwen2.5-7b |
| Profesor de destilación | Qwen/Qwen3.5-27B (congelado) |
| Etapa del pipeline | 7 de 10 |
| Tamaño del repo | 15,2 GB |

## Arquitectura y entrenamiento

El estudiante es un transformer decoder-only de la familia Qwen2 con 7,6 mil millones de parámetros, heredado de un destilado de Qwen2.5-7B-Instruct. El entrenamiento es una destilación on-policy: en cada etapa el estudiante actual genera una respuesta por prompt (hasta 8.192 tokens, tras un cebado con la etiqueta think de apertura), el profesor Qwen3.5-27B puntúa ese texto con su distribución top-16 por posición, y las dos tokenizaciones se alinean a nivel de bytes para construir los objetivos.

La pérdida es una divergencia de Jensen-Shannon generalizada (beta 0,5) sobre la unión de los top-16 del profesor y del estudiante. El optimizador es AdamW con lr 1e-05 constante y sin warmup; la actualización se calcula en fp32 y se escribe en los pesos bf16 con redondeo estocástico (`adamw_sr`). El batch efectivo es de 8 secuencias con recorte de gradiente 1,0, una época por etapa y reinicialización del estado del optimizador al inicio de cada una. El muestreo de rollouts usa temperatura 0,3, top-p 0,95, penalización de repetición 1,15 y penalización de presencia 1,0 con semilla 0.

El fallo documentado por el autor es estructural: el token especial de cierre de razonamiento del profesor no tiene contrapartida en el vocabulario del estudiante, el mapa de vocabulario lo descarta y la probabilidad de cerrar el razonamiento nunca llega a los objetivos de entrenamiento. Sin cierre forzado ni máscara de pérdida, el estudiante acabó entrenándose contra el cierre: el 31,5 % de los rollouts del stage 1 cerraban de forma natural y, a partir del stage 2, prácticamente ninguno lo hacía (entre el 87 % y el 100 % de los rollouts agotaban el límite de 8.192 tokens). En este stage 7 se usaron 996 de 1.000 muestras en 125 pasos de optimizador, con una pérdida media que pasó de 0,0286 a 0,0285 entre el primer y el último 10 % de pasos.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del destilado de Qwen2.5-7B-Instruct.
- Razonamiento con etiquetas think: el estudiante espera que su razonamiento se abra con la etiqueta think de apertura tras el prompt de generación de la plantilla de chat.
- Generación de código: el pipeline de destilación usa prompts de programación competitiva, por lo que el sesgo del entrenamiento apunta a código y resolución de problemas algorítmicos.
- Capacidad de imitación de distribución: el objetivo de entrenamiento es igualar la distribución top-16 del profesor, no maximizar recompensa de tarea.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio): no disponibles; el pipeline es text-generation.
- Cierre de razonamiento: capacidad degradada de forma conocida en este checkpoint (ver limitaciones).

## Casos de uso

- Investigación en destilación cross-tokenizer: el checkpoint sirve para estudiar cómo se alinean por bytes dos vocabularios distintos y cómo se comporta la pérdida JSD generalizada sobre la unión de top-16, comparando stages del mismo run.
- Diagnóstico de fallos de alineamiento de vocabulario: el caso del token de cierre ausente es un ejemplo reproducible de cómo un hueco en el mapa de vocabulario puede invertir el comportamiento aprendido; útil para quien diseñe pipelines OPD.
- Análisis de curvas de entrenamiento: los ficheros `opd/train_curve.jsonl`, `opd/train_summary.json` y `opd/run_config.json` permiten estudiar la evolución de la pérdida, la norma del gradiente y las métricas de masa y solapamiento del profesor paso a paso.
- Reproducción de experimentos de destilación: al estar guardado en bf16 con transformers 5.5.3 y ser compatible con transformers 4.x (por el `rope_theta` duplicado en `config.json`), se puede cargar con `AutoModelForCausalLM` para repetir o extender el pipeline.
- Evaluación de técnicas de redondeo estocástico en pesos bf16: el uso de `adamw_sr` con actualizaciones en fp32 permite estudiar el efecto del redondeo estocástico en modelos de 7,6 mil millones de parámetros.
- Estudio de la degradación por truncamiento: dado que la mayoría de rollouts agotan los 8.192 tokens, el checkpoint es un caso de estudio sobre el impacto del truncamiento plano sin máscara de pérdida en la calidad de la generación.
- Base para experimentos de continuación: quien quiera probar a corregir el mapa de vocabulario y reanudar el entrenamiento puede partir de este stage 7 como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se reportan números de precisión de tarea para estos checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 15,2 GB solo para pesos, más overhead de activaciones y caché KV; cómodo en GPUs de 24 GB o más.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8 GB de pesos; en 4 bits, aproximadamente 4 GB de pesos, más caché KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para bf16; RTX 3090/4090 o superiores para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (versión de referencia 5.5.3, compatible con 4.x), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM y llama.cpp no están confirmados en la información disponible, aunque el formato safetensors permite convertirlo.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (stage 7 OPD) | 7,6 mil millones | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint intermedio con fallo conocido de cierre de razonamiento |
| micdun/deepseekv3_2-code-qwen2.5-7b (base) | 7,6 mil millones | no disponible | no disponible | Hugging Face | Punto de partida del estudiante; destilado de Qwen2.5-7B-Instruct |
| Qwen/Qwen3.5-27B (profesor) | 27 mil millones (aproximado, no confirmado) | no disponible | no disponible | Hugging Face | Profesor congelado; solo puntúa, no se distribuye como parte de este run |
| Qwen2.5-7B-Instruct (referencia de familia) | 7,6 mil millones | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Ancestro arquitectónico del estudiante; los datos de contexto y licencia deben consultarse en su propia model card |

La comparación con alternativas de la misma categoría (destilados de 7B para código) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Fallo conocido de cierre de razonamiento: el token de cierre del profesor no existe en el vocabulario del estudiante y el modelo aprendió a no cerrar; entre el 87 % y el 100 % de los rollouts desde el stage 2 agotan el límite de 8.192 tokens. El autor pide tratar el run como diagnóstico.
- Checkpoint intermedio: es el stage 7 de 10, no un modelo final; no se ha validado su calidad tras completar el pipeline.
- Sin métricas de tarea: no hay números de precisión que permitan afirmar su rendimiento en código, matemáticas o razonamiento.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor o consultar la licencia del modelo base.
- Idiomas no disponibles: no se documenta qué lenguas cubre el destilado.
- Riesgo de alucinación: inherente a un modelo de 7,6 mil millones sin verificación de tareas; el pipeline no usa verificador ni recompensa, solo imitación de distribución.
- Sesgos: no documentados en la información proporcionada; el dataset de prompts es de programación competitiva, lo que puede sesgar el estilo hacia código y problemas algorítmicos.
- Contexto de entrenamiento limitado a 8.192 tokens por rollout: no se confirma la longitud de contexto efectiva del modelo.
- Dependencia de la etiqueta think de apertura: el estudiante espera que su razonamiento se abra con dicha etiqueta tras el prompt de generación; sin ella, el comportamiento puede degradarse.
- Estado del optimizador reinicializado por etapa: la continuidad del entrenamiento entre stages no es equivalente a un entrenamiento continuo.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-nofc8k-stage07
- Modelo base (estudiante de partida): https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b
- Profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
- Ficheros de diagnóstico del run: `opd/train_curve.jsonl`, `opd/train_summary.json` y `opd/run_config.json` dentro del repositorio del modelo.

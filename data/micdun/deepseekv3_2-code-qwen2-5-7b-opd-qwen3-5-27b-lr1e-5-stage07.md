# micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage07

## Resumen

Este checkpoint es el resultado de la etapa 7 de 10 de un proceso de destilación on-policy entre tokenizadores distintos (cross-tokenizer on-policy distillation, OPD) aplicado sobre un modelo Qwen2.5-7B-Instruct ya destilado a partir de DeepSeek V3.2 en tareas de código. El autor, micdun, parte de su propio modelo `deepseekv3_2-code-qwen2.5-7b` como estudiante y utiliza Qwen3.5-27B congelado como profesor. El objetivo es transferir la distribución de siguiente token del profesor al estudiante sobre textos generados por el propio estudiante, evitando el sesgo de exposición típico de la destilación offline.

El modelo tiene 7.615.616.512 parámetros en formato bf16 safetensors (15,2 GB de repositorio) y arquitectura transformer tipo Qwen2. Se trata de un artefacto de investigación intermedio: no es un modelo final, no reporta métricas de precisión de tarea y su licencia no está declarada. Su interés radica en documentar una técnica concreta de destilación entre tokenizadores distintos con alineamiento por bytes y divergencia Jensen-Shannon generalizada, un enfoque poco frecuente en modelos publicados abiertamente.

Es relevante para investigadores que estudien destilación on-policy, alineamiento de tokenizadores y dinámica de entrenamiento por etapas, más que para despliegues en producción. La información disponible no incluye datos de benchmarks ni evaluación cualitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (según tag `qwen2` y `config.json` compatible con transformers 4.x y 5.x) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el entrenamiento usa rollouts de hasta 4.096 tokens de razonamiento más 2.048 de respuesta |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), cargable con transformers |
| Modelo base | micdun/deepseekv3_2-code-qwen2.5-7b |
| Profesor | Qwen/Qwen3.5-27B (congelado) |
| Etapa | 7 de 10 |
| Dataset de prompts | nvidia/Nemotron-RL-coding-competitive_coding (split train, filas 0-6999) |

## Arquitectura y entrenamiento

El estudiante es un transformer decoder-only de la familia Qwen2.5-7B-Instruct, previamente destilado desde DeepSeek V3.2 en tareas de código. El profesor es Qwen3.5-27B, congelado, que únicamente puntúa el texto generado por el estudiante; no se ejecuta como generador en el bucle de entrenamiento. La pérdida es una divergencia Jensen-Shannon generalizada (beta 0,5) calculada sobre la unión de las distribuciones top-16 del profesor y del estudiante, con alineamiento de tokenizaciones por bytes para resolver el desajuste entre ambos vocabularios.

Cada etapa consume 1.000 prompts del dataset de coding competitivo de NVIDIA (7.000 vistos hasta esta etapa). Por cada prompt, el estudiante genera una respuesta con decodificación en dos pasos: razonamiento hasta 4.096 tokens detenido en la etiqueta think de cierre, y respuesta hasta 2.048 tokens; los 8 tokens alrededor del primer cierre de la etiqueta think se excluyen de la pérdida. El muestreo usa temperatura 0,3, top-p 0,95, penalización de repetición 1,15 y penalización de presencia 1,0 con semilla 0. El optimizador es AdamW con lr constante 1e-05, sin warmup, actualización en fp32 escrita en bf16 con redondeo estocástico (`adamw_sr`), batch efectivo de 8 secuencias, clip de gradiente 1,0 y una época por etapa. El estado del optimizador se reinicializa al inicio de cada etapa. No hay recompensa de tarea ni verificador: es destilación pura por distribución. Esta etapa realizó 125 pasos con 996 de 1.000 muestras y la pérdida media pasó de 0,0390 a 0,0362 entre el primer y el último 10 % de pasos.

## Capacidades

- Generación de texto conversacional, heredada del Qwen2.5-7B-Instruct base.
- Razonamiento en formato de dos fases: el modelo espera que su razonamiento se abra con la etiqueta think tras el prompt de generación de la plantilla de chat.
- Generación de código y resolución de problemas de programación competitiva, por el dominio del dataset de prompts usado en la destilación.
- No se documentan capacidades de tool calling ni function calling en la información disponible.
- No se documentan capacidades de agentes ni razonamiento multi-paso más allá del formato de razonamiento y respuesta.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación en destilación on-policy: el checkpoint sirve como punto de partida para reproducir o continuar las etapas 8 a 10 del pipeline, comparando curvas de pérdida y diagnósticos de masa del profesor entre etapas.
- Estudio de alineamiento entre tokenizadores: permite analizar cómo se comporta la divergencia Jensen-Shannon generalizada cuando los vocabularios del profesor y del estudiante no coinciden, usando los ficheros `opd/train_curve.jsonl` como referencia.
- Evaluación de la transferencia de razonamiento: al estar entrenado con rollouts de razonamiento de hasta 4.096 tokens, es útil para medir si el formato de dos fases se mantiene estable tras siete etapas de destilación.
- Generación de código en entornos controlados de investigación: el dominio de prompts es coding competitivo, por lo que puede usarse para generar soluciones candidatas en experimentos internos, sin garantías de calidad en producción.
- Análisis de dinámica de entrenamiento con redondeo estocástico: el uso de `adamw_sr` y la reinicialización del optimizador por etapa permiten estudiar el efecto de estas decisiones sobre la estabilidad del entrenamiento.
- Baseline para comparativas de destilación: sirve como referencia intermedia frente al modelo base y frente a las etapas finales, en experimentos que midan la evolución de la perplejidad o de la coincidencia con el profesor.
- Reproducción de pipelines con transformers: el `config.json` incluye `rope_theta` tanto anidado como en el nivel superior, lo que facilita cargarlo en versiones 4.x y 5.x de la librería para pruebas de compatibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reportan números de precisión de tarea para estos checkpoints. Los únicos datos cuantitativos son de entrenamiento: pérdida media de 0,0390 a 0,0362 en la etapa 7, 125 pasos de optimizador y 996 muestras utilizadas de 1.000.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, alrededor de 16-18 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: no disponible en la información proporcionada; en 4 bits sería del orden de 4-5 GB para pesos, pero no se publican variantes cuantizadas.
- GPU recomendadas: A100 40 GB o H100 para despliegue sin cuantizar con contexto largo; RTX 4090 (24 GB) es viable en bf16 para contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en GPUs de 16 GB si se aplica cuantización, aunque no se ofrecen pesos GGUF oficiales.
- Opciones de despliegue: transformers (versión recomendada 5.5.3, compatible con 4.x), text-generation-inference (tag `text-generation-inference` presente) y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (etapa 7) | 7,6 B | no disponible | no disponible | Hugging Face, 0 descargas | Destilación OPD intermedia, sin benchmarks |
| micdun/deepseekv3_2-code-qwen2.5-7b (base) | ~7,6 B | no disponible | no disponible | Hugging Face | Punto de partida del estudiante; sin datos de rendimiento en la información disponible |
| Qwen/Qwen3.5-27B (profesor) | 27 B (aproximado por nombre) | no disponible | no disponible en la información proporcionada | Hugging Face | Profesor congelado; su licencia y contexto no se detallan en la información disponible |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (dato de la familia Qwen2.5, no verificado en esta ficha) | Apache 2.0 (dato de la familia, no verificado en esta ficha) | Hugging Face | Alternativa genérica de tamaño similar; no comparable directamente por falta de benchmarks del checkpoint |

La comparación cuantitativa de rendimiento no es posible porque el autor no publica métricas de tarea para este checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la etapa 7 de 10; no es un modelo final y puede presentar un comportamiento inestable o incompleto.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad en código, razonamiento o conversación.
- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue.
- Idiomas no declarados: se desconoce el soporte multilingüe real más allá de lo heredado del modelo base.
- Riesgo de alucinación: no evaluado; al ser un modelo de 7 B destilado, es esperable un riesgo similar o superior al de su base.
- Sesgos: no documentados por el autor; no hay evaluación de sesgos en la información disponible.
- Dependencia del formato de razonamiento: el modelo espera la etiqueta think de apertura tras el prompt de generación; usarlo sin ese formato puede degradar la calidad.
- Longitud de contexto no confirmada: aunque el entrenamiento usa rollouts de hasta 6.144 tokens en total, no se especifica la ventana de contexto nativa del checkpoint.
- Dominio estrecho de entrenamiento: los prompts provienen exclusivamente de coding competitivo, lo que puede sesgar el estilo de respuesta hacia ese tipo de tareas.
- Sin datos de throughput ni latencia: no se puede planificar capacidad de producción con la información disponible.
- Fecha de creación futura en los metadatos (2026-12-12): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage07
- Modelo base (estudiante): https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b
- Profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.

# micdun/qwq-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage04

## Resumen

qwq-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage04 es un checkpoint intermedio de destilación en política (on-policy distillation, OPD) con tokenizadores distintos, publicado por el usuario micdun en Hugging Face. El modelo estudiante parte de micdun/qwq-code-qwen2.5-7b, un ajuste fino de Qwen2.5-7B-Instruct orientado a código y razonamiento, y se entrena para imitar las distribuciones de siguiente token de un profesor congelado: Qwen/Qwen3.5-27B. El checkpoint corresponde al paso 4 de 10 de un proceso de destilación por etapas, con 4.000 prompts vistos hasta la fecha.

El modelo resuelve un problema concreto: transferir capacidades de un modelo profesor de 27B parámetros a un estudiante de 7,6B parámetros sin necesidad de recompensas de tarea ni verificadores, usando únicamente la distribución del profesor sobre el texto generado por el propio estudiante. Esto es relevante para la comunidad porque permite explorar la destilación cross-tokenizer (profesor y estudiante con vocabularios distintos, alineados por bytes) sobre un corpus de coding competitivo.

La arquitectura subyacente es Qwen2 (transformer decoder-only denso) con 7.615.616.512 parámetros totales, pesos en bf16 y un total de 15,2 GB en el repositorio. El contexto, los idiomas y la licencia no están disponibles en la información proporcionada. Se trata de un checkpoint de investigación sin métricas de precisión de tarea publicadas, por lo que su uso en producción debe considerarse experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El estudiante es un transformer decoder-only denso de la familia Qwen2, inicializado desde micdun/qwq-code-qwen2.5-7b, que a su vez es un destilado de Qwen2.5-7B-Instruct. El entrenamiento es una destilación en política con tokenizadores distintos: en cada etapa el estudiante genera una respuesta por prompt (decodificación en dos pasos: razonamiento hasta 4.096 tokens detenido en la etiqueta think de cierre, y después respuesta hasta 2.048 tokens), el profesor Qwen3.5-27B puntúa ese texto con su distribución top-16 de siguiente token en cada posición, y ambas tokenizaciones se alinean por bytes. La pérdida es una divergencia Jensen-Shannon generalizada (beta 0,5) sobre la unión de los top-16 del profesor y del estudiante, con actualización de todos los parámetros.

Los detalles de entrenamiento incluyen optimizador AdamW con learning rate constante de 1e-5 sin warmup, cálculo de la actualización en fp32 escrita sobre pesos bf16 con redondeo estocástico (adamw_sr), batch efectivo de 8 secuencias, recorte de gradiente 1,0 y una época por etapa. El estado del optimizador se reinicializa al inicio de cada etapa. El muestreo de rollout usa temperatura 0,3, top-p 0,95, penalización de repetición 1,15, penalización de presencia 1,0 y semilla 0. Los prompts proceden de las filas 0-3999 del split train de nvidia/Nemotron-RL-coding-competitive_coding, en orden del dataset y 1.000 por etapa; el dataset se usa solo como fuente de prompts, sin recompensa de tarea ni verificador. En esta etapa 4 se realizaron 125 pasos de optimizador con 996 de 1.000 muestras, y la pérdida media pasó de 0,0308 (primer 10% de pasos) a 0,0310 (último 10%), es decir, prácticamente plana.

## Capacidades

- Generación de texto conversacional, heredada del estudiante base Qwen2.5-7B-Instruct.
- Razonamiento en modo explícito: el estudiante espera que su razonamiento se abra con la etiqueta think tras el prompt de generación de la plantilla de chat.
- Generación de código y resolución de problemas de programación competitiva, dado que los prompts de entrenamiento provienen de un corpus de coding competitivo.
- Destilación de distribuciones de un profesor de mayor tamaño, orientada a acercar el comportamiento del estudiante al del profesor en el dominio de prompts usado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada; el formato de razonamiento en dos pasos (pensamiento y respuesta) es compatible con flujos multi-paso, pero no se documenta.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): solo el modo de razonamiento con etiqueta think descrito; visión y audio no disponibles.

## Casos de uso

- Investigación en destilación cross-tokenizer: el checkpoint sirve para estudiar cómo se alinean por bytes las distribuciones de un profesor de 27B y un estudiante de 7,6B con vocabularios distintos, usando las curvas de pérdida y los diagnósticos de masa y solapamiento del profesor incluidos en opd/train_curve.jsonl.
- Evaluación de checkpoints intermedios: al ser la etapa 4 de 10, permite comparar el efecto de etapas sucesivas sobre la calidad del estudiante en tareas de código, midiendo la evolución de la pérdida y del comportamiento generativo.
- Generación de código asistida en entornos de desarrollo: el modelo puede producir soluciones a problemas de programación competitiva, aunque su uso en producción requiere validación adicional al no haber métricas de precisión de tarea.
- Base para ajuste fino posterior: al ser un checkpoint de investigación con pesos bf16 y carga estándar en transformers, puede servir como punto de partida para ajustes supervisados o RLHF en dominios específicos.
- Estudio de formatos de razonamiento: el esquema de decodificación en dos pasos con etiqueta think permite analizar cómo el estudiante estructura razonamiento y respuesta, y cómo la destilación afecta a esa estructura.
- Reproducción de experimentos de OPD: los ficheros opd/train_summary.json y opd/run_config.json documentan la configuración de la etapa, lo que facilita reproducir o extender el pipeline con otros profesores o datasets de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reportan números de precisión de tarea para estos checkpoints. El único dato de rendimiento es la pérdida de entrenamiento de esta etapa: 0,0308 en el primer 10% de pasos y 0,0310 en el último 10%, con 125 pasos de optimizador.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, más memoria para activaciones y caché KV; en la práctica se recomienda al menos 18-20 GB de VRAM en bf16.
- VRAM estimada en cuantización de 8 bits: alrededor de 8 GB para pesos; en 4 bits, alrededor de 4-5 GB para pesos, aunque estas cuantizaciones no están publicadas y habría que generarlas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; GPUs consumer con 8-16 GB solo con cuantización.
- Cabe en GPU consumer: sí, en RTX 4090 en bf16 y en GPUs de 8-16 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (versión 5.5.3 usada para guardar, compatible también con 4.x gracias a rope_theta duplicado en config.json), text-generation-inference (tag text-generation-inference) y endpoints compatibles; llama.cpp, Ollama y vLLM no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwq-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage04 | 7,6B | no disponible | sin benchmarks publicados; pérdida de etapa 0,0308-0,0310 | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens (según documentación pública de Qwen) | benchmarks públicos de Qwen | Apache 2.0 (según Qwen) | Hugging Face, ampliamente usado |
| Qwen3.5-27B (profesor) | 27B | no disponible | no disponible | no disponible | Hugging Face |
| micdun/qwq-code-qwen2.5-7b (base del estudiante) | 7,6B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa con Qwen2.5-7B-Instruct se incluye como referencia de la familia arquitectónica; los datos de contexto y licencia de ese modelo provienen de su documentación pública y no de la información proporcionada para este checkpoint. Para el resto de alternativas, los datos no están disponibles en la información recibida.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la etapa 4 de 10, por lo que el proceso de destilación no ha concluido y el modelo puede estar en un estado transitorio.
- Sin métricas de tarea: no se han publicado resultados de benchmarks ni de precisión en código, por lo que no hay evidencia cuantitativa de calidad más allá de la pérdida de destilación.
- Pérdida prácticamente plana en esta etapa (0,0308 a 0,0310), lo que sugiere que la mejora en esta fase concreta es marginal y debe interpretarse con cautela.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución; hay que contactar con el autor antes de usarlo en producción.
- Idiomas no disponibles: no se documenta el soporte multilingüe real del checkpoint.
- Contexto no disponible: se desconoce la ventana máxima efectiva, aunque el entrenamiento usa hasta 4.096 tokens de razonamiento más 2.048 de respuesta.
- Riesgo de alucinación: inherente a los modelos generativos de esta familia y no cuantificado para este checkpoint.
- Sesgos conocidos: no documentados en la información disponible; al heredar el estudiante base de Qwen2.5, pueden persistir sesgos de ese modelo.
- Dependencia del formato: el estudiante espera la etiqueta think tras el prompt de generación de la plantilla de chat; usarlo con otras plantillas puede degradar el comportamiento.
- Corpus de prompts limitado: el entrenamiento usa solo 4.000 prompts de coding competitivo, lo que puede sesgar el estilo hacia ese dominio.
- Sin soporte verificado de tool calling ni de agentes: no hay documentación que lo confirme.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/qwq-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage04
- Modelo base del estudiante: https://huggingface.co/micdun/qwq-code-qwen2.5-7b
- Profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
- Ficheros de entrenamiento en el repo: opd/train_curve.jsonl, opd/train_summary.json, opd/run_config.json (referenciados en la model card)

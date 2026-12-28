# micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-t1-fc8k-jsd-b32-lr1e-6-stage02

## Resumen

`deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-t1-fc8k-jsd-b32-lr1e-6-stage02` es un checkpoint publicado por el usuario micdun que documenta un experimento corto de destilación on-policy entre tokenizadores distintos (OPD, cross-tokenizer on-policy distillation). El modelo estudiante es un ajuste de Qwen2.5-7B-Instruct (publicado previamente por el mismo autor como `micdun/deepseekv3_2-code-qwen2.5-7b`) y el profesor es Qwen3.5-27B congelado.

El objetivo del experimento no es entregar un modelo mejorado, sino validar una tubería de destilación en la que el estudiante genera sus propias respuestas, el profesor puntúa cada posición con su distribución top-16, ambas tokenizaciones se alinean por bytes y el estudiante se entrena para igualar al profesor mediante divergencia Jensen-Shannon generalizada. Solo se dieron 15 actualizaciones de optimizador y el propio autor lo describe como un checkpoint de diagnóstico, no como un modelo utilizable en producción.

Por su naturaleza, se trata de un artefacto de investigación con muy pocas descargas y sin datos de rendimiento publicados. Su interés radica en documentar la metodología y las herramientas asociadas (integración de alineamiento de tokenizadores, gestión de etiquetas think insertadas, registro de la curva de pérdida), no en sus capacidades como modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, pesos derivados de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 (~7,6 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento usa hasta 8.192 tokens de razonamiento y 2.048 de respuesta |
| Tipos de cuantizacion | No disponible (el checkpoint se guarda en bf16; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles (heredados de Qwen2.5, no documentados en la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers 5.5.3, bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, inicializado desde `micdun/deepseekv3_2-code-qwen2.5-7b`, que a su vez es un ajuste de Qwen2.5-7B-Instruct. El ajuste consiste en destilación on-policy: en cada etapa el estudiante genera una respuesta por prompt (rollout con temperatura 1,0 y top-p 1,0, hasta 8.192 tokens de razonamiento y 2.048 de respuesta), el profesor Qwen3.5-27B produce su distribución top-16 en cada posición y el estudiante se entrena durante una época para igualarla mediante divergencia Jensen-Shannon generalizada con beta 0,5 sobre la unión de los top-16 de ambos. Las dos tokenizaciones se alinean por bytes, y la etiqueta de cierre de razonamiento del profesor se mapea al primer trozo del estudiante; los cierres insertados se enmascaran en la pérdida.

Los prompts provienen de las filas 0-499 del split de entrenamiento de `nvidia/Nemotron-RL-coding-competitive_coding`, usadas solo como fuente de instrucciones (400 en la etapa 1 y las filas 100-199 en la etapa 2). El optimizador es AdamW con lr 1e-6 constante sin warmup, precisión mixta con DeepSpeed ZeRO-2 (modelo en bf16 y pesos maestros en fp32), batch de 32 secuencias por actualización, clip de gradiente 1,0 y una época por etapa. No se usan recompensas de tarea ni verificadores: la señal de entrenamiento es únicamente la distribución del profesor. Se realizaron 15 actualizaciones de optimizador en total y se procesaron 480 muestras; la pérdida bajó de 0,0834 (primera actualización de la etapa 1) a 0,0692 (última actualización de la etapa 2). El estado de AdamW se reinicializó al inicio de la etapa 2, mientras que los pesos maestros en fp32 se conservaron entre etapas.

## Capacidades

- Generación de texto en formato conversacional, con plantilla de chat de la familia Qwen.
- Generación de código, heredada del estudiante base ajustado sobre datos de programación competitiva.
- Modo de razonamiento explícito separado de la respuesta, mediante etiquetas think: el estudiante espera que su razonamiento se abra con `<think>\n` tras el prompt de generación de la plantilla de chat.
- Soporte de cuantización no documentado; solo se distribuye bf16.
- No se documenta soporte de tool calling, function calling ni orquestación de agentes multi-paso en la model card.
- Capacidades multilingües no documentadas en la información disponible.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Investigación de destilación entre tokenizadores distintos: el repositorio sirve como ejemplo reproducible de cómo alinear por bytes las distribuciones top-16 de un profesor y un estudiante con vocabularios diferentes dentro de una tubería de OPD.
- Calibración de tuberías de OPD: los archivos de `opd/` con la curva de pérdida por actualización y la configuración de cada etapa permiten fijar hiperparámetros (beta de la JSD, tamaño del batch, número de épocas) antes de lanzar un entrenamiento largo.
- Auditoría de efectos colaterales del entrenamiento: las métricas del autor sobre 100 prompts reservados (20 cierres de razonamiento antes y después, 43 frente a 56 respuestas que alcanzan el límite de longitud, 63 frente a 49 respuestas con bloque de código completo) sirven para estudiar cómo la destilación por distribución puede degradar la finalización de la respuesta aunque la pérdida baje.
- Pruebas de compatibilidad de carga con transformers: el `config.json` incluye `rope_theta` tanto anidado como en el nivel superior, y el checkpoint se guardó con transformers 5.5.3, lo que permite validar la portabilidad entre versiones 4.x y 5.x.
- Evaluación comparativa de checkpoints intermedios: con 15 actualizaciones y pérdida 0,0834 → 0,0692, sirve como punto de referencia para medir cuántas actualizaciones hacen falta antes de que aparezcan mejoras en precisión de tarea.
- Reproducción de experimentos: semilla 0 fijada en el rollout, muestreo determinista con temperatura 1,0 y top-p 1,0, y prompt limitados a las filas 0-499 del dataset de programación competitiva, permiten repetir el experimento de forma controlada.
- No se recomienda su uso como modelo de producción para atención al cliente, generación de código en CI/CD ni ninguna tarea de usuario final: el propio autor lo etiqueta como diagnóstico y reporta un aumento de respuestas que no llegan a cerrarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara de forma explícita que no reporta cifras de precisión de tarea para este checkpoint.

Las únicas métricas disponibles son las del experimento de entrenamiento y las del sondeo sobre 100 prompts reservados (temperatura 0,3, penalización de repetición 1,15, penalización de presencia 1,0, techo de razonamiento 4.096 y de respuesta 2.048):

| Metrica | Estudiante inicial | Este checkpoint |
|---|---|---|
| Cierra el razonamiento por si mismo | 20 | 20 |
| Respuesta alcanza el limite de longitud | 43 | 56 |
| Respuesta con bloque de codigo completo | 63 | 49 |
| Perdida JSD generalizada | 0,0834 (1ª actualizacion etapa 1) | 0,0692 (ultima actualizacion etapa 2) |

## Requisitos de hardware

- Los pesos suman 7.615.616.512 parámetros y el repositorio ocupa 15,2 GB en bf16 (16 bits por parámetro pesan aproximadamente 15,2 GB, lo que cuadra con safetensors sin cuantizar).
- Inferencia en bf16: caben en una GPU con al menos ~16 GB de VRAM para los pesos, más memoria para la caché KV; en contextos largos (hasta 8.192 + 2.048 tokens según la configuración de entrenamiento) la caché KV añade varios GB adicionales.
- GPU de consumo: una RTX 4090 de 24 GB puede cargar los pesos en bf16 con margen ajustado; GPUs de 12-16 GB no son suficientes en bf16 y requerirían cuantización, que no está publicada en este repositorio.
- GPU de datacenter: A100 40/80 GB, H100 o similares permiten bf16 con contextos largos y lotes mayores.
- Opciones de despliegue: la model card solo documenta carga con `transformers` (`AutoModelForCausalLM` + `AutoTokenizer`). Los tags del Hub incluyen `text-generation-inference` y `endpoints_compatible`, por lo que el modelo es compatible con TGI y con Hugging Face Inference Endpoints. No hay artefactos GGUF ni Ollama publicados en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada. Para un modelo de ~7,6 mil millones de parámetros en bf16 sobre una A100 80 GB, los valores esperables se sitúan en decenas de tokens por segundo por petición, pero no se publica ninguna medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | ~7,6 mil millones | No disponible | Sin benchmarks; solo pérdida de entrenamiento y sondeo de 100 prompts | No disponible | Hub, 0 descargas, 0 likes |
| `micdun/deepseekv3_2-code-qwen2.5-7b` | ~7,6 mil millones | No disponible | Sin datos en la información proporcionada | No disponible | Modelo base en el Hub |
| Qwen2.5-7B-Instruct | ~7,6 mil millones | No disponible en la información proporcionada | Usado como base de la familia; el autor no publica comparación | No disponible en la información proporcionada | Disponible en el Hub |
| Qwen3.5-27B (profesor) | ~27 mil millones | No disponible | No disponible | No disponible | Disponible en el Hub, congelado durante la destilación |

No se dispone de datos de benchmarks que permitan establecer una comparación cuantitativa con alternativas de 7 mil millones de parámetros.

## Limitaciones y advertencias

- Checkpoint de diagnóstico: el autor indica explícitamente que consta de 15 actualizaciones de optimizador y que está cerca de su punto de partida; no debe entenderse como un modelo mejorado.
- Degradación observada: en 100 prompts reservados, las respuestas que alcanzan el límite de longitud suben de 43 a 56 y las que incluyen bloque de código completo bajan de 63 a 49.
- Ausencia total de evaluación de precisión: no hay MMLU, HumanEval, GSM8K ni ninguna métrica de tarea; no es posible afirmar que el modelo mejore al estudiante original en ninguna capacidad.
- Entrenamiento con datos muy reducidos: 500 prompts (400 en la etapa 1 y filas 100-199 en la etapa 2) de un único dataset de programación competitiva, lo que limita la generalidad del ajuste.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de tendencia a la fabricación de contenido, ni tampoco datos sobre sesgos.
- Licencia no disponible: el Hub no declara licencia y la model card no la especifica, por lo que el uso comercial no está autorizado de forma explícita y presenta riesgo legal.
- Idiomas no documentados: la card no enumera los idiomas cubiertos.
- Sin versiones cuantizadas: no hay GGUF, GPTQ, AWQ ni fp8 publicados, lo que restringe el despliegue a bf16/fp16 con el requisito de VRAM asociado.
- Convención de razonamiento: el estudiante espera `<think>\n` tras el prompt de generación; usar otra plantilla de chat puede degradar el comportamiento.
- Integración específica: el guardado con transformers 5.5.3 y el `rope_theta` duplicado en el `config.json` son compatibles con 4.x según el autor, pero cualquier conversión posterior debería verificarse.
- Uso en producción desaconsejado: al no existir licencia, benchmarks ni cuantizaciones, no hay base para integrarlo en un pipeline de servicio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-t1-fc8k-jsd-b32-lr1e-6-stage02
- Modelo base (estudiante de partida): https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding

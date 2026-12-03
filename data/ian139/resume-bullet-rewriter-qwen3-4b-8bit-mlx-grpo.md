# ian139/resume-bullet-rewriter-qwen3-4b-8bit-mlx-grpo

## Resumen

Resume Bullet Rewriter es un ajuste fino del modelo Qwen3-4B en su variante cuantizada a 8 bits para MLX, desarrollado por el usuario ian139 y publicado en Hugging Face. El modelo resuelve un problema muy concreto: reescribir viñetas de curriculo para que encajen en presupuestos de linea de una plantilla LaTeX de una pagina, sin inventar competencias no verificadas y maximizando la cobertura de palabras clave frente a sistemas ATS (Applicant Tracking Systems). Parte de una base transformer densa de 4.022 millones de parametros con licencia Apache 2.0.

La relevancia tecnica esta en el metodo de entrenamiento: combina SFT con un proceso de RL llamado Dr.GRPO (variante de GRPO, `R2-GRPO-Proc`) ejecutado en Apple Silicon contra un verificador deterministico estricto. El autor reporta que este ajuste de 4B supera a un modelo profesor MoE de 26B en cobertura ATS soportada (86,69% frente a 86,35%) y en tasa de paso del verificador (64,3% frente a 52,7%), con un tiempo de evaluacion de 168,4 s frente a 723,6 s sobre 30 curriculos.

El modelo es de nicho: no es un asistente general, sino un generador de texto especializado en reescritura de viñetas de curriculo con restricciones de longitud y fidelidad factual. Su formato de pesos es safetensors en 8 bits para la libreria MLX, lo que lo limita en la practica a hardware Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajustado con SFT + Dr.GRPO |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); no se documentan otras variantes en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 en configuracion densa de 4B parametros, cuantizada a 8 bits para el runtime MLX de Apple. Sobre esa base se aplica un pipeline de dos etapas: primero un ajuste supervisado (SFT) y despues un entrenamiento de refuerzo on-policy denominado Dr.GRPO, que el autor etiqueta como `R2-GRPO-Proc`. La recompensa no proviene de un modelo juez sino de un verificador deterministico estricto que comprueba fidelidad factual (ausencia de afirmaciones no soportadas), encaje en el presupuesto de lineas y cobertura de terminos tecnicos requeridos.

El autor publica un checkpoint intermedio solo-SFT (`ian139/resume-bullet-rewriter-qwen3-4b-8bit-mlx-sft`) que sirve de referencia para medir la contribucion del RL. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de alineacion mas alla del SFT y el GRPO. La innovacion destacable es la ejecucion del bucle de RL en hardware Apple Silicon con un verificador programatico, lo que permite iterar sin depender de infraestructura GPU dedicada.

## Capacidades

- Generacion de texto especializada en reescritura de viñetas de curriculo bajo restricciones de longitud de linea.
- Generacion con fidelidad factual controlada: el entrenamiento penaliza afirmaciones no soportadas por el contenido original.
- Compresion de texto preservando terminos tecnicos obligatorios para cobertura ATS.
- Razonamiento de un solo paso orientado a la tarea (no se documenta modo thinking explicito ni etiquetas think en la model card).
- Capacidad conversacional segun el pipeline declarado (`text-generation`, `conversational`), aunque el uso previsto es de reescritura puntual.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.
- Capacidades multilingues: no disponibles; el entrenamiento y la evaluacion descritos se centran en curriculos en ingles.

## Casos de uso

- Optimizacion de curriculos para ATS: el modelo reescribe cada viñeta para incorporar los terminos tecnicos que el sistema de filtrado espera, manteniendo la cobertura soportada en torno al 86,7% en la evaluacion del autor. Es adecuado porque el objetivo de recompensa se definio exactamente sobre esa metrica.
- Ajuste a plantillas LaTeX de una pagina: con una tasa de acierto de compresion del 81,36% y cero desbordamientos de pagina en la evaluacion de 30 ofertas, sirve para pipelines que generan PDFs con presupuesto de lineas fijo.
- Herramienta local de escritorio para candidatos: al ejecutarse con `mlx_lm.server` en Apple Silicon con un peso de 4,3 GB, permite desplegar el rewriter en un portatil Mac sin conexion a servicios en la nube.
- Generacion masiva de variantes de curriculo por oferta: con una latencia p50 de 135,2 ms por decodificacion y 168,4 s para 30 curriculos completos, es viable procesar lotes de ofertas en una sola maquina.
- Control de calidad previo al envio: la tasa de paso del verificador (64,3% en el conjunto de 30 ofertas, 47,8% en el holdout de 15) permite usar el modelo como primer filtro y derivar los rechazos a revision humana.
- Sustitucion de un modelo profesor grande en produccion: el autor lo plantea como reemplazo de un MoE de 26B con 4,3x menos tiempo de evaluacion, util cuando el coste por inference o la privacidad de los datos del candidato son restrictivos.
- Investigacion en RL con verificadores programaticos: el checkpoint SFT y el GRPO publicados permiten reproducir la comparacion entre etapas y estudiar el efecto de Dr.GRPO en tareas de generacion restringida.

## Benchmarks y rendimiento

Evaluacion ATS sobre 30 ofertas reales y holdout de 15 ofertas (datos del autor):

| Brazo | Split | Cobertura soportada | Cobertura bruta | Mantenidas / rechazadas | Paso del verificador | Tiempo |
|---|---|---:|---:|---:|---:|---:|
| Baseline deterministico | train (30) | 83,62% | 52,02% | — | — | ~40 s |
| Qwen3-4B 8-bit SFT | train (30) | 85,32% (+1,70 pp) | 53,08% | 51 / 32 | 61,4% | 113,9 s |
| Profesor MoE 26B | train (30) | 86,35% (+2,73 pp) | 53,72% | 135 / 121 | 52,7% | 723,6 s |
| Qwen3-4B Dr.GRPO (este modelo) | train (30) | 86,69% (+3,07 pp) | 53,93% | 99 / 55 | 64,3% | 168,4 s |
| Qwen3-4B Dr.GRPO (este modelo) | holdout (15) | 86,79% (+6 afirmaciones, 0 perdidas) | 53,49% | 32 / 35 | 47,8% | 84,8 s |

Suite de estres de 150 ofertas (MLX local):

| Modelo | Auditoria | Verificacion | Recompensa media | Cierre de brecha | Acierto de compresion | Lineas recuperadas | Latencia p50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3-4B-8bit | 77,33% | 44,88% | 0,0159 | 29,79% | 9,32% | 11 | 173,2 ms |
| Qwen3-4B SFT | 100,0% | 96,89% | 1,1379 | 88,30% | 81,36% | 96 | 140,2 ms |
| Qwen3-4B Dr.GRPO (este modelo) | 100,0% | 96,89% | 1,1559 | 88,30% | 81,36% | 96 | 135,2 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Peso del repo: 4,3 GB en safetensors de 8 bits, lo que implica una VRAM (o memoria unificada) de aproximadamente 4-5 GB para cargar los pesos, mas overhead de KV cache segun contexto.
- Disenado para Apple Silicon via MLX: se ejecuta en Macs con memoria unificada suficiente (segun el autor, un modelo local de 4,0 GB); no se documentan requisitos minimos de chip.
- No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para CUDA; el formato MLX no es directamente compatible con vLLM, TGI o llama.cpp.
- Opciones de despliegue documentadas: `mlx-lm` mediante `mlx_lm.server --model ... --port 8155`.
- Latencia reportada: p50 de 135,2 ms por decodificacion en la suite de 150 ofertas; 168,4 s para procesar 30 curriculos completos (frente a 723,6 s del profesor de 26B).
- Throughput agregado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cobertura ATS soportada | Paso del verificador | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Resume Bullet Rewriter (este modelo) | 4,0B denso, 8 bits | no disponible | 86,69% (train 30) / 86,79% (holdout 15) | 64,3% / 47,8% | Apache 2.0 | Hugging Face, MLX |
| Qwen3-4B 8-bit SFT (checkpoint intermedio) | 4,0B denso, 8 bits | no disponible | 85,32% (train 30) | 61,4% | Apache 2.0 | Hugging Face, MLX |
| Qwen3-4B-8bit (base) | 4,0B denso, 8 bits | no disponible | 83,62% (baseline determinista) | no disponible | Apache 2.0 | Hugging Face, MLX |
| Profesor MoE 26B (sin identificar) | 26B MoE | no disponible | 86,35% (train 30) | 52,7% | no disponible | no disponible |

La comparacion con modelos de proposito general no es significativa: el rendimiento del modelo esta medido exclusivamente sobre la tarea de reescritura de viñetas con verificador propio, no sobre benchmarks estandar.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para reescritura de viñetas de curriculo en ingles; su uso como asistente general no esta validado y probablemente degrade la calidad frente a la base Qwen3-4B sin ajustar.
- Idiomas: no se documentan idiomas soportados; no hay evidencia de funcionamiento en castellano ni en otras lenguas distintas del ingles.
- Alucinacion: aunque el entrenamiento penaliza afirmaciones no soportadas y el autor reporta cero afirmaciones no soportadas en la evaluacion de 30 ofertas, la tasa de paso del verificador es del 64,3% en train y cae al 47,8% en el holdout, lo que indica que una fraccion relevante de salidas no supera el control de calidad y requiere revision.
- Generalizacion limitada: la caida de rendimiento entre el conjunto de 30 ofertas y el holdout de 15 sugiere sensibilidad a la distribucion de ofertas y plantillas.
- Dependencia de hardware: los pesos en formato MLX 8 bits solo se ejecutan de forma nativa en Apple Silicon; no hay variantes GGUF, AWQ ni GPTQ publicadas, lo que dificulta el despliegue en servidores x86 con GPU.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con curriculos u ofertas de gran extension.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al evaluado.
- Madurez: el repositorio tiene 43 descargas y 0 likes en el momento de la consulta, sin validacion independiente de los resultados reportados.
- Datos de evaluacion generados por el propio autor con su propio verificador: los numeros de benchmarks no son comparables con evaluaciones de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ian139/resume-bullet-rewriter-qwen3-4b-8bit-mlx-grpo
- Checkpoint SFT intermedio: https://huggingface.co/ian139/resume-bullet-rewriter-qwen3-4b-8bit-mlx-sft
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-8bit
- Libreria MLX LM: https://github.com/ml-explore/mlx-lm

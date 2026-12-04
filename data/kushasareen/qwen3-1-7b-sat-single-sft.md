# kushasareen/qwen3-1.7b-sat-single-sft

## Resumen

qwen3-1.7b-sat-single-sft es un ajuste fino completo (full fine-tune) del modelo base Qwen3-1.7B, publicado por el usuario kushasareen en Hugging Face. El modelo está especializado en una tarea muy concreta: resolver instancias del problema 3-SAT etiquetadas dentro de un marco denominado MPLM, entrenándose sobre trazas compactas de un solucionador DPLL. No se trata, por tanto, de un modelo de propósito general, sino de un artefacto de investigación orientado a estudiar el razonamiento algorítmico en modelos de lenguaje.

El entrenamiento consistió en un SFT (supervised fine-tuning) de un solo agente durante 872 pasos, combinando dos conjuntos de datos (sft_sat_single_q317b y su versión v2), con seguimiento en Weights & Biases. Forma parte de la rama sat-team-sft del proyecto teacher_extrap_upstream, lo que sugiere un contexto de experimentación sobre extrapolación de capacidades de razonamiento.

Con 1.720.574.976 parámetros y un repositorio de 6,9 GB en formato safetensors, es un modelo pequeño que puede ejecutarse en hardware de consumo. Su relevancia es fundamentalmente académica: sirve como caso de estudio de cómo el ajuste fino sobre trazas de solucionadores simbólicos puede transferir capacidades de búsqueda y backtracking a un transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la del modelo base Qwen3-1.7B es 32.768 tokens, pero no se confirma en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-1.7B, un transformer decoder-only con atención estándar y mecanismos propios de la familia Qwen3 (no se detallan en la información disponible). Sobre esta base se aplicó un full fine-tune, es decir, se actualizaron todos los parámetros, no solo un adaptador LoRA.

El entrenamiento se realizó mediante SFT de un solo agente sobre trazas compactas de DPLL (Davis-Putnam-Logemann-Loveland), el algoritmo clásico de resolución de SAT. Se ejecutaron 872 pasos combinando los datasets sft_sat_single_q317b y sft_sat_single_q317b_v2, con registros en Weights & Biases (runs wjvfaujq y trahcslk). No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. La innovación principal es el enfoque: destilar el comportamiento de un solucionador simbólico en un modelo neuronal para la tarea de etiquetado 3-SAT dentro del marco MPLM.

## Capacidades

- Generación de texto y razonamiento algorítmico orientado a la resolución de instancias 3-SAT.
- Reproducción de trazas de búsqueda tipo DPLL: asignación de variables, propagación y backtracking.
- Etiquetado de instancias 3-SAT dentro de la tarea MPLM.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso más allá del flujo single-agent del entrenamiento.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Investigación en razonamiento algorítmico: permite estudiar si un transformer pequeño puede aprender a emular la búsqueda sistemática de un solucionador DPLL, comparando sus trazas con las del solucionador simbólico de referencia.
- Generación de trazas de SAT para aumento de datos: el modelo puede producir secuencias de asignaciones y backtracking que sirvan como datos sintéticos para entrenar otros modelos o para analizar sesgos en la búsqueda.
- Evaluación de extrapolación: al ser un fine-tune sobre una tarea acotada, es útil para medir hasta qué punto el modelo generaliza a instancias de mayor tamaño o dificultad que las vistas en entrenamiento.
- Estudio de destilación simbólico-neuronal: sirve como punto de comparación frente a enfoques que integran solucionadores SAT directamente en el bucle de inferencia.
- Reproducción de experimentos: al estar vinculado a un repositorio de documentación (docs/recursive_rl), permite replicar el barrido de SFT y validar los resultados publicados.
- Prototipado educativo: para demostrar en entornos docentes cómo se comporta un LLM ajustado sobre un algoritmo clásico, sin necesidad de infraestructura grande gracias a su tamaño de 1,7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y caché KV (estimación típica de 5-7 GB en total).
- En cuantización de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque el repositorio no incluye versiones cuantizadas.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4090, A10, L4). Para cuantización 4/8 bits, cabe en GPUs de 4-6 GB.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 8 GB o más.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (tras conversión), transformers con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-sat-single-sft | 1,72B | no disponible | 3-SAT / trazas DPLL | no disponible | Hugging Face (0 descargas) |
| Qwen3-1.7B (base) | 1,72B | 32.768 tokens (según documentación pública de Qwen) | Propósito general | Apache 2.0 (según documentación pública de Qwen) | Hugging Face |
| Qwen2.5-1.5B | 1,54B | 32.768 tokens (según documentación pública) | Propósito general | Apache 2.0 | Hugging Face |

La comparación con el modelo base es la más relevante: este fine-tune sacrifica capacidades generales por una especialización estrecha en 3-SAT. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Especialización extrema: el modelo está ajustado para una única tarea (etiquetado 3-SAT con trazas DPLL) y probablemente ha degradado sus capacidades generales de conversación, código o conocimiento factual.
- Sin datos de evaluación: no hay benchmarks publicados, por lo que no se puede verificar su calidad ni compararla objetivamente.
- Licencia no especificada: al no indicarse licencia, no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinación: como todo LLM, puede generar trazas de búsqueda plausibles pero incorrectas, lo que en un contexto SAT produciría respuestas erróneas con apariencia de validez.
- Idiomas no documentados: se desconoce si conserva capacidades multilingües del base o si el fine-tune las ha reducido.
- Contexto no confirmado: aunque el base Qwen3-1.7B soporta 32.768 tokens, no se confirma que este fine-tune mantenga esa ventana.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.
- Sin versiones cuantizadas: para desplegarlo en hardware limitado habría que convertirlo a GGUF o AWQ manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/kushasareen/qwen3-1.7b-sat-single-sft
- Repositorio de documentación del proyecto (referenciado en la model card): docs/recursive_rl/toy_mplm_2026-11-21_sft_sweep.md (no se proporciona URL pública)
- Weights & Biases (runs referenciados): wjvfaujq, trahcslk (no se proporcionan URLs directas)
- Modelo base Qwen3-1.7B: no disponible en la información proporcionada

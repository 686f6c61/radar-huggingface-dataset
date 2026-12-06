# AlexHung29629/gemma4-26b-a4b-mopd-merged-student-78steps

## Resumen

Gemma4-26B-A4B MOPD student 78 steps es un checkpoint de investigación publicado por AlexHung29629, derivado de la familia Gemma 4 de Google. No es un modelo entrenado desde cero, sino un estudiante de destilación multi-profesor (MOPD, *multi-teacher on-policy distillation*) inicializado a partir de una fusión de parámetros DARE-TIES de dos modelos profesores. El objetivo del experimento es evaluar si una inicialización por merge mejora la estabilidad del entrenamiento por refuerzo frente a una inicialización SFT convencional.

El modelo parte de `google/gemma-4-26B-A4B-it`, una arquitectura MoE con 25.805.936.206 parámetros totales y, según la nomenclatura A4B, aproximadamente 4.000 millones de parámetros activos por token. El entrenamiento se realizó con NeMo-RL y NeMo-Gym sobre 1261 prompts de PinchBench, un benchmark de tareas agénticas, usando recompensa de un juez externo y decodificación con contexto de rollout de 131.072 tokens.

Su relevancia es metodológica, no de producto: documenta una receta completa (GRPO, OPD, ICE-POP con importance sampling truncado, DARE-TIES) sobre hardware H100 y publica las curvas de recompensa. La torre de visión conserva los pesos congelados del modelo base; solo la pila de texto recibió los pesos entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4, variante A4B) con torre de visión |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B, sin cifra oficial en la informacion) |
| Longitud de contexto | 131.072 tokens (contexto de rollout usado en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de la familia Gemma 4, modalidad image-text-to-text. El estudiante se inicializó mediante una fusión DARE-TIES con tasa de descarte 0,5 de dos profesores: `AlexHung29629/gemma4-26b-a4b-pinchbench-meeting02-96steps` (especializado en reuniones) y `JohnCheng/gemma-4-26b-ebft-sft-rl-st200` (generalista). Los vectores de tarea se calcularon contra `google/gemma-4-26B-A4B-it`. Los tensores idénticos entre profesores se conservaron sin cambios, mientras que el router MoE, los embeddings y las normas se promediaron sin descarte, con semilla determinista por tensor.

El entrenamiento consistió en 78 pasos de destilación on-policy con logprobs de los profesores sobre tokens muestreados, con una ventaja estilo REINFORCE y muestreo de importancia truncado ICE-POP (ratio 5,0, mínimo 0,2). Se usaron 1261 prompts de entrenamiento de PinchBench (meeting_02 y general), 32 prompts por paso con un rollout, dos épocas. Hiperparámetros: learning rate constante de 1e-6, weight decay 0,01, micro-batch empaquetado de 32.768 tokens, bf16. La recompensa provino de un juez PinchBench (gpt-5.4-mini) en escala 0-1. La infraestructura fue un job SLURM de 8 nodos H100 (2 para rollout vLLM, 4 para el estudiante Megatron, 2 para profesores), con CP8/EP8 tanto en estudiante como en profesores. Solo se actualizó la pila de texto; la torre de visión quedó congelada.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a tareas agénticas.
- Razonamiento multi-paso y ejecución de tareas de agente (entorno OpenClaw, tareas PinchBench).
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la torre de visión no fue entrenada en este run.
- Capacidad de seguir instrucciones heredada del modelo base Gemma 4 instruct.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el entrenamiento agéntico lo hace plausible.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación en destilación on-policy: sirve como referencia reproducible de una receta MOPD con fusión de profesores, útil para comparar estabilidad de recompensa entre inicializaciones por merge y por SFT.
- Evaluación de técnicas de model merging: el checkpoint permite analizar el efecto de DARE-TIES con descarte 0,5 sobre el router MoE y los embeddings en tareas agénticas.
- Automatización de tareas de reuniones: el profesor de origen está especializado en meeting_02, por lo que el estudiante hereda capacidad para resumir, extraer acuerdos y generar actas a partir de transcripciones largas, aprovechando el contexto de 131.072 tokens.
- Agentes conversacionales con contexto extenso: permite mantener hilos de conversación con historiales de decenas de miles de tokens sin truncamiento agresivo.
- Prototipado de pipelines agénticos: integrable con NeMo-Gym y entornos tipo OpenClaw para experimentar con recompensas basadas en juez.
- Análisis de documentos con imagen: al conservar la torre de visión del base, puede procesar capturas o diapositivas junto a texto, aunque con calidad de visión no ajustada al dominio.
- Baseline para ablaciones de RL: su curva de recompensa publicada (media de 0,673 en los últimos 10 pasos) sirve como punto de comparación frente a otras inicializaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la recompensa de entrenamiento del juez PinchBench:

| Paso | 1 | 8 | 16 | 24 | 32 | 40 | 48 | 56 | 64 | 72 | 78 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Recompensa media | 0,629 | 0,649 | 0,690 | 0,728 | 0,728 | 0,619 | 0,696 | 0,687 | 0,696 | 0,706 | 0,616 |

Media de los últimos 10 pasos: 0,673, frente a 0,540 del run con inicialización ebft. No hay evaluaciones en MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 52 GB solo para pesos, más caché KV; se recomienda al menos 80 GB por GPU para contexto largo.
- GPU recomendadas: H100 80 GB o A100 80 GB para bf16 sin cuantizar; el entrenamiento usó 8 nodos H100.
- En GPU de consumo: no cabe en bf16 en una RTX 4090 (24 GB); requeriría cuantización a 4 bits (aproximadamente 13-15 GB de pesos) para intentar encajar, con posible degradación en el router MoE.
- Despliegue: transformers como librería nativa; vLLM para serving con MoE (usado en el rollout del entrenamiento); llama.cpp y Ollama no confirmados para esta arquitectura.
- Latencia y throughput: no disponibles; con ~4B parámetros activos se espera un coste por token inferior al de un denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma4-26B-A4B MOPD student 78 steps | 25,8B totales (MoE) | 131.072 | Apache 2.0 | Checkpoint de investigación, 78 pasos de RL |
| google/gemma-4-26B-A4B-it | 25,8B totales (MoE) | no disponible | Gemma license (no confirmada) | Modelo base instruct original |
| AlexHung29629/gemma4-26b-a4b-mopd-student-78steps | 25,8B totales (MoE) | 131.072 | Apache 2.0 | Misma receta con inicialización SFT (ebft), recompensa 0,540 |
| JohnCheng/gemma-4-26b-ebft-sft-rl-st200 | 25,8B totales (MoE) | no disponible | no disponible | Profesor generalista usado en el merge |

## Limitaciones y advertencias

- Checkpoint de investigación con solo 78 pasos de entrenamiento y 78 descargas; no es un modelo listo para producción.
- La torre de visión conserva pesos congelados del base y no recibió ajuste; el rendimiento multimodal puede no reflejar el del base instruct.
- Riesgo de alucinación inherente a modelos generativos; no hay evaluación de fidelidad factual publicada.
- Sesgos: no documentados; hereda los del modelo base Gemma 4 y los datos de PinchBench.
- Idiomas soportados no declarados; el entrenamiento se realizó sobre tareas en el dominio de PinchBench, lo que puede reducir la generalización fuera de ese dominio.
- Licencia Apache 2.0 declarada por el autor, pero conviene verificar la compatibilidad con la licencia del modelo base Gemma 4 antes de uso comercial.
- El entrenamiento se limitó a la pila de texto; no se actualizaron embeddings ni normas más allá del promedio del merge.
- No hay datos de cuantización ni de despliegue en GPU de consumo; el soporte en llama.cpp u Ollama no está confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-merged-student-78steps
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Profesor especializado: https://huggingface.co/AlexHung29629/gemma4-26b-a4b-pinchbench-meeting02-96steps
- Profesor generalista: https://huggingface.co/JohnCheng/gemma-4-26b-ebft-sft-rl-st200
- Run con inicialización SFT (comparativa): https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-student-78steps
- NeMo-RL: https://github.com/NVIDIA/NeMo-RL
- NeMo-Gym: https://github.com/NVIDIA-NeMo/Gym

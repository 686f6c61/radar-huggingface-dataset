# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step18

## Resumen

`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step18` es un checkpoint de ajuste fino derivado de la familia Qwen3-30B-A3B en su variante "thinking", publicado por el usuario `mseo3` en Hugging Face. Se trata de un paso intermedio (step 18) de un proceso de aprendizaje por refuerzo centrado en el formato de planificación ("planfmt"), entrenado mediante una receta de "teacher plan-swap point RL" sobre rollouts de matemáticas del propio modelo profesor (DAPO-Math), con anclaje KL y un presupuesto de respuesta de 30.463 tokens.

El modelo conserva la arquitectura MoE de Qwen3-30B-A3B (30.532.122.624 parámetros totales según los metadatos del Hub), pero el checkpoint publicado es una copia en bf16 de un guardado fp32 de verl. No es un modelo generalista: es un artefacto de investigación experimental orientado a estudiar el comportamiento de planificación y la adherencia a instrucciones de formato en tareas de razonamiento matemático. Su relevancia es acotada y de nicho, útil para quienes investigan RL sobre modelos de razonamiento y formatos de plan explícitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen3, `qwen3_moe`) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible (heredado de Qwen3-30B-A3B, no confirmado en la ficha) |
| Longitud de contexto | no disponible (presupuesto de respuesta de 30.463 tokens en el entrenamiento) |
| Tipos de cuantizacion | no disponible (checkpoint en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El checkpoint parte de un modelo profesor Qwen3-30B-A3B-thinking (arquitectura MoE de la familia Qwen3) y se somete a una fase de RL denominada "teacher plan-swap point RL". El punto de partida es un guardado de DPO con contraste de planes (`t30b_pcdpo_h256_s222_v2anc/step_188`), que actúa también como referencia de anclaje KL (coeficiente 0,001). El entrenamiento utiliza rollouts de matemáticas del propio profesor (DAPO-Math), con planes forzados de tres tipos: propio, SKIP y alternativo (METHOD / GOAL / NARROWER / WIDER), sin filas "foreign".

Cada punto de entrenamiento genera 8 muestras, de las cuales 2 de cada 8 continúan hasta el final dentro de un presupuesto de respuesta de 30.463 tokens. La puntuación combina adherencia al paso forzado (etiqueta de fin de paso evaluada por un juez G1 con la enmienda OVER-line de la v12: DONE 1, UNDER 0,5, OVER 0,5, OFF 0), resultado final (respuesta en caja correcta según el ground truth de DAPO) sobre los tokens de continuación, penalización por repetición y KL respecto al punto de inicio. Se usan 32 puntos por paso, learning rate 5e-6, y el checkpoint corresponde al paso global 18. El archivo `MANIFEST.md5` lista el resto de ficheros del repositorio.

## Capacidades

- Generación de texto y razonamiento matemático en el dominio de los problemas DAPO-Math.
- Modo "thinking" heredado de la variante Qwen3-30B-A3B-thinking (etiquetas think).
- Seguimiento de planes explícitos de resolución (formato METHOD / GOAL / NARROWER / WIDER) y evaluación de adherencia a pasos forzados.
- Capacidad de "plan-swap": ejecutar un plan alternativo válido para el mismo problema.
- Capacidad multilingüe: no disponible (no se documenta en la ficha).
- Tool calling / function calling: no disponible (no documentado en la ficha).
- Soporte de agentes y razonamiento multi-paso: parcial, orientado a la planificación explícita en problemas matemáticos.

## Casos de uso

- Investigación en RL para razonamiento matemático: el checkpoint sirve como punto intermedio para estudiar cómo evoluciona la adherencia al formato de plan tras 18 pasos de RL con anclaje KL, comparando con el punto de partida DPO.
- Evaluación de "plan-swap": permite medir si el modelo es capaz de ejecutar un plan alternativo (METHOD/GOAL/NARROWER/WIDER) impuesto por el entrenador y mantener la coherencia hasta la respuesta final.
- Análisis de formatos de planificación: útil para estudiar la relación entre la etiqueta de fin de paso (DONE/UNDER/OVER/OFF) y la tasa de acierto final en problemas de matemáticas.
- Reproducción de recetas de RL: el repositorio incluye `MANIFEST.md5` y detalles de hiperparámetros (lr 5e-6, KL 0,001, 32 puntos por paso, presupuesto de 30.463 tokens), lo que facilita replicar el pipeline de entrenamiento.
- Estudio de estabilidad de checkpoints bf16: al ser una copia bf16 exacta de un guardado fp32 de verl, sirve para validar que la conversión no degrada el comportamiento del modelo en tareas de razonamiento.
- Base para ajustes posteriores: puede usarse como punto de partida para continuar el RL o para experimentos de destilación sobre el comportamiento de planificación del profesor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 61 GB de pesos (el tamaño del repo es de 61,1 GB), por lo que se necesita al menos una GPU con 80 GB (A100 80GB, H100 80GB) para cargar el modelo completo en bf16.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU con tensor parallelism.
- Consumer GPU: no cabe en GPUs de consumo (RTX 4090 24GB, RTX 3090 24GB) sin cuantización agresiva; no se documentan cuantizaciones disponibles.
- Opciones de despliegue: no disponible (no se documentan en la ficha; al ser un checkpoint `qwen3_moe` en safetensors, sería compatible con frameworks que soporten Qwen3 MoE, como vLLM o TGI, pero no está confirmado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step18 | 30.532.122.624 | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen3-30B-A3B (base) | ~30B (MoE) | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Qwen3-30B-A3B-Thinking (base) | ~30B (MoE) | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks ni de licencia para establecer una comparativa cuantitativa fiable con alternativas. La comparación se limita a parámetros totales y disponibilidad.

## Limitaciones y advertencias

- Checkpoint experimental de investigación: es un paso intermedio (step 18) de un proceso de RL, no un modelo final ni validado para producción.
- Licencia no disponible: no se especifica licencia, lo que impide confirmar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier uso en producción.
- Idiomas no documentados: no se confirma el soporte multilingüe.
- Riesgo de alucinación: heredado de la familia Qwen3 y potencialmente acentuado por el ajuste con RL sobre un dominio estrecho (matemáticas DAPO); no hay evaluaciones de alucinación publicadas.
- Sesgos: no documentados; al derivar de Qwen3, puede heredar los sesgos del modelo base, pero no hay información específica.
- Dominio estrecho: el entrenamiento se centra en problemas matemáticos DAPO y en formatos de plan concretos; el rendimiento fuera de ese dominio no está caracterizado.
- Sin métricas de rendimiento: no hay benchmarks publicados, por lo que no se puede evaluar su calidad frente al modelo base.
- Tamaño del repo (61,1 GB) y formato bf16: requiere hardware de gama alta para inferencia; no se ofrecen versiones cuantizadas.
- Fecha de creación (2026-12-24) y 0 descargas/0 likes: modelo muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step18

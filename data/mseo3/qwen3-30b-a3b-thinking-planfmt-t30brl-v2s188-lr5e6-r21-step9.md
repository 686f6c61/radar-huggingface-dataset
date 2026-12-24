# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21-step9

## Resumen

Este repositorio contiene un punto de control intermedio (step 9) de un proceso de aprendizaje por refuerzo aplicado a un modelo de la familia Qwen3 MoE de 30B parámetros totales. Lo publica el usuario `mseo3` y no es un modelo entrenado desde cero, sino un checkpoint derivado de un "teacher" de la propia familia `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21`, del que se toma como referencia de anclaje KL el guardado DPO v2 s188.

El entrenamiento emplea una receta denominada "plan-swap RL": para cada problema de matemáticas se fuerzan tres variantes de plan (propio, SKIP y ALT, es decir, un plan alternativo válido del mismo problema clasificado como METHOD, GOAL, NARROWER o WIDER), se generan 8 muestras por punto y se puntúa el cuerpo del paso forzado combinando la etiqueta de fin de paso (DONE=1, UNDER=0,5, OVER=0,5, OFF=0, juzgada por un juez G1 con la enmienda OVER-line v12) con el resultado final (respuesta en caja correcta frente a la verdad de DAPO-Math). Se añaden penalización por repetición y una KL de 0,001 hacia el checkpoint de partida.

Es relevante ahora por su valor metodológico: documenta una receta de RL con datos generados por el propio teacher y filtrado contrastivo de planes, un enfoque poco habitual frente al RLHF/DPO estándar. Al ser un paso intermedio y sin model card de uso final, no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (`qwen3_moe` segun tag de Hugging Face) |
| Parametros totales | 30.532.122.624 (~30,5B) |
| Parametros activos | no disponible (el nombre indica A3B, es decir ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible (el presupuesto de respuesta en entrenamiento fue de 30.463 tokens) |
| Tipos de cuantizacion | no disponible (el repo contiene una copia en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (copia bf16 exacta de un guardado fp32 de verl) |

## Arquitectura y entrenamiento

El modelo pertenece a la arquitectura Qwen3 MoE (`qwen3_moe`), con 30,5B parámetros totales y una rama de "thinking" heredada por el nombre del checkpoint. El checkpoint publicado es una conversión exacta a bf16 del guardado en fp32 producido por verl, el framework de entrenamiento por refuerzo distribuido. El repositorio incluye un `MANIFEST.md5` que lista todos los demás ficheros.

El entrenamiento es RL por puntos con "plan-swap": se toman las rollouts de entrenamiento de DAPO-Math generadas por el propio teacher y se sustituye el plan por uno de tres opciones (propio, SKIP, ALT con subtipos METHOD, GOAL, NARROWER y WIDER), sin filas FOREIGN. Cada punto usa 8 muestras con 2/8 prolongadas hasta el final dentro de un presupuesto de 30.463 tokens; la recompensa combina la puntuación de etiqueta de fin de paso (juez G1, enmienda OVER-line v12) con el acierto final (respuesta en caja igual a la referencia DAPO), penalización por repetición y KL 0,001 al checkpoint de partida. Se ejecutaron 32 puntos por paso, con lr 5e-6, optimizador reiniciado y anclaje KL al DPO save v2 s188. El paso global publicado es el 9.

## Capacidades

- Generación de texto y razonamiento matemático con modo "thinking" (etiquetas think).
- Resolución de problemas de matemáticas con respuesta final en formato "boxed".
- Seguimiento de planes estructurados y capacidad de cambiar de plan (propio, omitir o plan alternativo) en tareas de razonamiento multi-paso.
- Razonamiento multi-etapa con presupuesto de hasta ~30.463 tokens por respuesta.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponibles de forma explícita.
- Multilingüismo: no disponible.
- Otras capacidades (visión, audio): no disponibles.

## Casos de uso

- Investigación en métodos de RL para razonamiento: punto de control útil para reproducir o comparar recetas de plan-swap RL frente a DPO y RLHF estándar, ya que documenta el paso 9 y la referencia de anclaje KL.
- Aprendizaje por destilación: el checkpoint puede servir como base para estudiar cómo el modelo responde a planes forzados (propios vs. alternativos) en tareas matemáticas.
- Evaluación de métodos de puntuación de razonamiento: permite validar si la combinación "etiqueta de fin de paso + acierto final" actúa como una señal de recompensa estable en tareas DAPO-Math.
- Generación de datos sintéticos de matemáticas: al proceder de un teacher filtrado por DAPO-Math, puede usarse para generar rollouts adicionales con estructura de plan explícita.
- Experimentos de control de repetición: por la penalización de repetición usada durante el entrenamiento, hay interés en medir su estabilidad en respuestas largas.
- Base para análisis de anclaje KL: comparar este checkpoint con su referencia DPO s188 para cuantificar el desvío de comportamiento introducido por el RL.
- Advertencia: estos usos son de investigación; el modelo no está validado para tareas de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un MoE de 30,5B en bf16, se requiere típicamente ~61 GB de pesos en bruto (tamaño del repo: 61,1 GB), por lo que la inferencia en bf16 necesita GPU de 80 GB o sharding; en cuantización 4-bit (no implementada en este repo) se estima en 16-18 GB sin buffers.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16 sin cuantizar; RTX 4090 (24 GB) solo con cuantización 4-bit o 8-bit.
- ¿Cabe en consumer GPU?: en bf16, no; en 4-bit, probablemente sí en 24 GB, aunque ello requiere convertir fuera del repo porque este solo contiene bf16.
- Despliegue: se recomienda vLLM o SGLang para `qwen3_moe`; llama.cpp y Ollama requerirían conversión a GGUF; TGI también soporta la arquitectura con backend adecuado. Verificar en las versiones actuales el soporte de la ruta `qwen3_moe`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (mseo3) | 30,5B totales | no disponible | no disponibles | no disponible | repositorio HF con 0 descargas |
| Referencia DPO (mseo3/...-step21) | 30,5B totales | no disponible | no disponibles | no disponible | repositorio HF |
| Qwen3 MoE base 30B-A3B | ~30B totales | no disponible | no disponible en la información | Licencia de Qwen3 (no confirmada aquí) | Hugging Face |

## Limitaciones y advertencias

- Es un paso intermedio (step 9) de un proceso de RL; no se reportan evaluaciones ni hitos de validez.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin verificar los términos del proyecto original.
- Al derivar de DAPO-Math, su rendimiento podría estar sesgado hacia tareas matemáticas y penalizar dominios generales.
- La recompensa combina juicios de un LLM juez (G1) con anclaje KL; existe riesgo de sobreajuste a la señal del juez y de alucinación en diseños de plan no vistos.
- Repositorio recién creado (24-12-2026) con 0 descargas y 0 likes: no hay evidencia empírica de estabilidad.
- Es una copia bf16 de un checkpoint fp32; la precisión efectiva puede diferir ligeramente del original entrenado.
- No se proporcionan idiomas, contexto máximo ni pipeline; cualquier uso en producción exigiría evaluar y documentar estos extremos.
- Riesgo de razonamiento repetitivo o degenerado en respuestas largas si la penalización de repetición no está activa en inferencia.

## Enlaces

- Repositorio del modelo: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21
- Repositorio actual: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21-step9
- Referencia de partida (step 21): https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21
- Referencia DPO v2 s188: no disponible (citada por nombre en la model card, sin enlace)
- Dataset DAPO-Math: no disponible (no se proporciona enlace)
- Otros enlaces (papers, blogs, demos): no disponibles

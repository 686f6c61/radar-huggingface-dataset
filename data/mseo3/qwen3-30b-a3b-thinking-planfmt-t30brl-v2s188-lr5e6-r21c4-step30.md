# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step30

## Resumen

El modelo `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step30` es un checkpoint experimental de investigación publicado por el usuario mseo3 en Hugging Face, derivado de la familia Qwen3-MoE (etiqueta de arquitectura `qwen3_moe`) en su variante de 30B de parámetros totales y 3B activos. No se trata de un modelo base nuevo, sino de un punto intermedio (paso global 30) de un pipeline de ajuste fino por refuerzo (RL) orientado a la generación de planes estructurados ("planfmt") en tareas matemáticas, con un presupuesto de respuesta de 30.463 tokens.

El checkpoint procede de un save en fp32 de verl convertido exactamente a bf16, y continúa desde el paso 21 de una ejecución previa (lr 5e-6) iniciada a su vez desde un save de DPO ("s188"). El entrenamiento combina rollouts de entrenamiento de DAPO-Math del propio profesor, con planes forzados (propio, SKIP o alternativo válido) y puntuación compuesta por seguimiento del plan y resultado final.

No hay pipeline declarado, ni licencia, ni idiomas documentados en la ficha de Hub; el repo ocupa 61,1 GB con pesos en safetensors y 30.532.122.624 parámetros totales registrados en los metadatos. Es un artefacto de interés exclusivamente para investigadores que quieran reproducir o inspeccionar el paso concreto de este procedimiento, no para uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen3_moe`, familia Qwen3) |
| Parámetros totales | 30.532.122.624 |
| Parámetros activos | no disponible en los metadatos (el sufijo "a3b" del nombre sugiere ~3B activos, sin confirmación explícita) |
| Longitud de contexto | no disponible (el entrenamiento usa un presupuesto de respuesta de 30.463 tokens) |
| Tipos de cuantización | no disponible fuera de bf16 (copia exacta del save fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la etiqueta `qwen3_moe` con 30,5B parámetros totales, es decir, una arquitectura Mixture-of-Experts de la familia Qwen3. El repo contiene una copia en bf16 obtenida mediante una conversión exacta `.to(bf16)` del save en fp32 generado por verl, con un tamaño total de 61,1 GB.

El entrenamiento descrito en la model card es un RL de "plan-swap" centrado en puntos de profesor ("teacher plan-swap point RL"). Se parte del checkpoint `qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21`, que era el paso 21 de una ejecución con lr 5e-6 iniciada desde un save de DPO v2 s188; este repo continúa con 4 de 8 muestras continuadas (frente a 2), con filas de entrenamiento de los pasos 1-21 excluidas y la referencia de anclaje KL fijada en el save de DPO v2 s188. Las filas son rollouts de entrenamiento DAPO-Math del propio profesor, con plan forzado propio, SKIP o ALT (otro plan válido del mismo problema con etiquetas METHOD/GOAL/NARROWER/WIDER) y sin filas FOREIGN. Cada punto usa 8 muestras, con 4/8 continuadas hasta el final dentro de un presupuesto de 30.463 tokens por respuesta.

La recompensa por punto se calcula sobre el cuerpo del paso forzado: seguimiento del plan multiplicado por la etiqueta de fin de paso (juez G1 con la enmienda OVER-line de v12), con valores DONE 1, UNDER 0,5, OVER 0,5 y OFF 0; el resultado en los tokens de continuación es la finición y la respuesta encajonada igual al ground truth de DAPO; se añade penalización por repetición y una KL de 0,001 frente al punto de partida. Se usan lr 5e-6 y 32 puntos por paso; este checkpoint corresponde al paso global 30. La card menciona un `MANIFEST.md5` con todos los archivos y hace referencia a "etiquetas think" en el modo de razonamiento del modelo.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" propio de Qwen3 (el nombre y la card aluden a etiquetas think).
- Razonamiento matemático de competición: el modelo se ha entrenado explícitamente sobre rollouts de DAPO-Math.
- Generación de planes estructurados en el formato "planfmt", con campos METHOD, GOAL, NARROWER y WIDER.
- Seguimiento y puntuación de pasos de plan (etiquetas DONE, UNDER, OVER, OFF), usadas como recompensa en el RL.
- Generación de respuestas con "boxed answer" al estilo de matemáticas de competición.
- Soporte de tool calling: no disponible (no documentado en la card).
- Capacidades de agente y razonamiento multi-paso: parcialmente, a través de planes estructurados y continuaciones de 4/8 muestras dentro de 30.463 tokens.
- Multilingüe: no disponible.
- Vision o audio: no disponible; el modelo es solo texto.

## Casos de uso

- Investigación sobre RL con recompensas de proceso: reutilizar el checkpoint como punto inicial para reproducir o continuar el pipeline "plan-swap" de centralia (2026-12) y comparar comportamiento en el paso 30 frente a saves anteriores.
- Análisis de la calidad del seguimiento de planes: evaluar con el juez G1 y la enmienda OVER-line cuántos pasos se etiquetan DONE, UNDER, OVER u OFF sobre problemas de DAPO-Math.
- Ablaciones de continuación de muestras: estudiar el efecto de continuar 4 de 8 muestras en lugar de 2/8 comparando este save con el paso 21 y el save de DPO v2 s188.
- Generación de planes en formato estructurado: usar el modelo como generador de planes METHOD/GOAL/NARROWER/WIDER para problemas matemáticos y como entrada de un juez externo.
- Destilación de profesor: aprovechar el checkpoint como referencia de destilación o como modelo "profesor" de planes para entrenar modelos más pequeños.
- Diagnóstico de artefactos de bf16: verificar que la conversión bf16 conserva la calidad respecto al save fp32 de verl mediante comparaciones de respuestas (contra el `MANIFEST.md5`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la card. Por el tamaño de 30,5B parámetros en bf16 (61,1 GB de repo), una inferencia en bf16 requiere aproximadamente entre 62 y 70 GB de VRAM, incluyendo caché KV; no se documenta una estimación oficial.
- GPU recomendadas: no disponibles. Por tamaño, encajan GPUs con más de 70 GB como A100 80GB, H100 80GB o dos GPU de 48 GB; en una RTX 4090 de 24 GB harían falta versiones cuantizadas que no se han publicado.
- ¿Cabe en consumer GPU?: no en bf16; haría falta cuantización (no disponible) en GPU de 24 GB o menos.
- Opciones de despliegue: no disponibles en la card; por etiqueta `qwen3_moe` y safetensors sería compatible con servidores de inferencia tipo vLLM en un hipotético soporte, pero no está confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step30 | 30.532.122.624 | no disponible | no disponible | público en Hugging Face (0 descargas, 0 likes) | Checkpoint RL de investigación, plan-swap, paso global 30 |
| Qwen3-30B-A3B (base de la familia) | ~30B (MoE, 3B activos según nombre) | no disponible en la información | no disponible en la información | modelo base público de Qwen | Referencia de arquitectura, sin estudio de benchmarks aquí |
| mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21 | no disponible | no disponible | no disponible | público en Hugging Face | Punto previo del mismo pipeline, del que este checkpoint continúa |
| mseo3/qwen3-30b-a3b-thinking-planfmt-... DPO save v2 s188 | no disponible | no disponible | no disponible | referenciado en la card | Punto de anclaje KL y de referencia de este RL |

No hay datos de benchmarks ni comparativas independientes en la información disponible; la comparación se limita a la procedencia del pipeline.

## Limitaciones y advertencias

- No hay licencia declarada en la ficha de Hub: no se puede asumir uso comercial ni redistribución.
- Es un checkpoint intermedio de investigación (paso global 30); no está validado para producción y no hay benchmarks publicados.
- Metadatos incompletos: sin pipeline, sin idiomas, sin contexto documentado; solo se conocen los pesos, la etiqueta `qwen3_moe` y el tamaño del repo.
- El procedimiento de entrenamiento está ligado a ingresos específicos de DAPO-Math y a un juez concreto (G1 con la enmienda OVER-line): puede sobreajustar al formato de planes y al reparto de et.iquetas del juez.
- El presupuesto de 30.463 tokens por respuesta limita la longitud de continuación; respuestas más largas no han sido validadas en este punto.
- Riesgo de alucinación y sesgos: no documentados; por su naturaleza matemática, pueden aparecer respuestas "encajonadas" incorrectas con razonamiento plausible.
- La conversión a bf16 puede introducir pequeñas diferencias respecto al save fp32; la card afirma que es una conversión `.to(bf16)` exacta, pero no hay evaluación numérica publicada.
- La multiplicación de recompensas y la penalización por repetición podrían incentivar patrones repetitivos en algunos casos, sin datos de verificación en la card.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step30
- Checkpoint de continuación (paso 21): https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21
- DPO save v2 s188 (referencia de anclaje KL): no disponible (referenciado en la card sin URL directa)
- Paper de DAPO: no disponible en la información
- Otras fuentes: no disponibles

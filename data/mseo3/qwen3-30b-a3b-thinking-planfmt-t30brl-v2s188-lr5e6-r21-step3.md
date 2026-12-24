# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21-step3

## Resumen

`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21-step3` es un punto de control intermedio de un experimento de ajuste por refuerzo (RL) sobre una variante del modelo Qwen3-30B-A3B en modo "thinking", publicada por el usuario mseo3 en el Hub. No es un modelo base ni una release estable: se trata de una copia en bf16 (cast exacto desde el guardado fp32 de verl) del paso global 3 de un entrenamiento de "teacher plan-swap" que continúa una ejecución previa de RL con lr 5e-6 iniciada desde un guardado DPO (v2 s188).

La arquitectura declarada en los metadatos es `qwen3_moe` con 30.532.122.624 parámetros totales (formato safetensors, repositorio de 61,1 GB), lo que corresponde a la familia Qwen3-30B-A3B: un transformer de mezcla de expertos (MoE) disperso. El entrenamiento descrito en la model card es muy específico: rollouts de entrenamiento de DAPO-Math del propio modelo profesor, con planes forzados (propio / SKIP / ALT), 8 muestras por punto, un presupuesto de respuesta de 30.463 tokens, puntuación por paso con un juez G1 y penalización KL de 0,001 respecto al punto de anclaje.

Su relevancia es acotada y de tipo investigador: sirve para reproducir o diseccionar una receta de RL sobre formato de planificación en un MoE de ~30B con ~3B activables. No hay descargas, likes, licencia declarada ni idiomas especificados en el Hub, por lo que debe tratarse como un artefacto experimental sin garantías de uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (`qwen3_moe` segun metadatos del Hub) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible en los metadatos proporcionados (la denominacion "a3b" del ID sugiere ~3B activos, dato no confirmado) |
| Longitud de contexto | no disponible (el entrenamiento menciona un presupuesto de respuesta de 30.463 tokens) |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16, cast exacto desde un guardado fp32 de verl); `MANIFEST.md5` lista el resto de ficheros |
| Tamano del repositorio | 61,1 GB |
| Pipeline | no disponible |
| Paso de entrenamiento | paso global 3 (equivalente al paso 24 de la ejecucion previa de 21 pasos) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de la familia Qwen3 (`qwen3_moe`), con 30.532.122.624 parámetros en total. Los metadatos no detallan número de capas, dimensión de atención, número de expertos, ni configuración de atención, por lo que esos extremos quedan como no disponibles. El repositorio pesa 61,1 GB en safetensors bf16, coherente con ~30B parámetros más ficheros auxiliares.

El entrenamiento descrito es un punto intermedio de RL con "plan-swap" sobre el profesor: se parten de los rollouts de entrenamiento de DAPO-Math del propio modelo, forzando el plan a propio / SKIP / ALT (otro plan válido del mismo problema con etiquetas METHOD / GOAL / NARROWER / WIDER) y sin filas ajenas. Cada punto utiliza 8 muestras, de las que 2/8 llegan al final dentro de un presupuesto de 30.463 tokens de respuesta. La puntuación por paso combina el seguimiento del plan con la etiqueta de fin de paso de un juez G1 (con la enmienda OVER-line de la receta v12): DONE 1, UNDER 0,5, OVER 0,5, OFF 0; el resultado (terminado + respuesta en caja = verdad de referencia de DAPO) se evalúa sobre los tokens de continuación. Se añade penalización por repetición, KL de 0,001 respecto al punto de inicio, lr 5e-6 y 32 puntos por paso.

El punto de partida es `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21` (commit `31345f2c`), paso 21 de la ejecución con lr 5e-6 iniciada desde el guardado DPO v2 s188. En este repositorio el paso N equivale al paso global 21+N, excluyendo las filas de entrenamiento de los pasos 1-21; la referencia KL y de anclaje sigue siendo el guardado DPO v2 s188 y se reinicia el optimizador.

## Capacidades

- Generación de texto en modo "thinking", con las etiquetas think heredadas de la familia Qwen3.
- Razonamiento matemático y resolución de problemas con respuesta en caja (el entrenamiento se basa en DAPO-Math).
- Seguimiento estructurado de planes de resolución, incluyendo planes alternativos y la opción de omitir el plan (SKIP).
- Autoetiquetado del estado de cada paso (DONE, UNDER, OVER, OFF) en el cuerpo del paso.
- Generación de continuaciones largas: el entrenamiento contempla respuestas de hasta 30.463 tokens.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explícita; el formato de plan y etiquetado por paso es afín a pipelines multi-paso.
- Capacidades multilingües: no disponibles.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación sobre RL con formatos de planificación: el punto de control permite reproducir o analizar el efecto del "plan-swap" sobre un MoE de ~30B, comparando paso 3 frente al punto de partida (paso 21 de la ejecución previa) con la misma referencia KL.
- Estudio de recompensas por paso: los datos de entrenamiento usan un juez G1 con etiquetas DONE/UNDER/OVER/OFF, lo que hace de este modelo un objeto de estudio para validar esquemas de recompensa granular en razonamiento matemático.
- Evaluación de robustez a planes forzados: útil para medir si el modelo mantiene la coherencia cuando se le impone un plan alternativo o se le pide omitirlo, un escenario relevante para sistemas de planificación explícita.
- Análisis de presupuesto de tokens en respuestas largas: el límite de 30.463 tokens del entrenamiento permite estudiar el comportamiento de un MoE con generaciones extensas en tareas de matemáticas.
- Punto de partida para ajustes posteriores: al ser un guardado bf16 exacto de verl, se puede reanudar el entrenamiento o aplicar DPO/SFT adicional con un optimizador nuevo, tal como indica la receta.
- Diagnóstico de artefactos de entrenamiento: comparar logits o perplejidad frente al modelo base Qwen3-30B-A3B para detectar deriva por el RL y la penalización por repetición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: ~61 GB solo de pesos, más overhead de activaciones y caché KV; no cabe en GPU de consumo de 24 GB.
- Con cuantización a 8 bits (no publicada en este repo, pero aplicable a un MoE de ~30B): alrededor de 30-32 GB de pesos, lo que exige A100 80GB, H100 o dos GPU de 24 GB.
- Con cuantización a 4 bits (no publicada): alrededor de 16-18 GB de pesos, potencialmente ejecutable en una RTX 4090 de 24 GB, con margen reducido para contexto largo.
- GPU recomendadas para el formato publicado: A100 80GB, H100 80GB o H200; en consumer, solo configuraciones multi-GPU con cuantización.
- Opciones de despliegue: no hay indicaciones del autor; el formato safetensors bf16 es compatible con vLLM y TGI si se dispone de VRAM suficiente, y con llama.cpp/Ollama tras conversión a GGUF (no incluida en el repo).
- Latencia y throughput: no disponibles.
- Nota: los archivos de entrenamiento de verl en fp32 no se publican aquí; el repo contiene el cast bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este punto de control (paso 3) | 30.532.122.624 totales; activos no disponibles | no disponible | sin benchmarks publicados | no disponible | Hub, 0 descargas |
| Qwen3-30B-A3B (base) | ~30B totales, ~3B activos (familia) | no disponible en esta ficha | ampliamente evaluado en la documentación oficial | Apache 2.0 en la familia Qwen3 (no confirmado para este repo) | Hub oficial |
| `mseo3/...-lr5e6-step21` (punto de partida) | 30.532.122.624 | no disponible | no disponible | no disponible | Hub, mismo autor |
| Guardado DPO v2 s188 (referencia KL) | no disponible | no disponible | no disponible | no disponible | referenciado en la model card |

## Limitaciones y advertencias

- Es un punto de control intermedio (paso global 3) de un entrenamiento de RL; no es una release estable y puede mostrar deriva respecto al modelo base.
- Licencia no declarada en el Hub: no se puede asumir uso comercial sin consultar al autor. La licencia de la familia Qwen3 no se traslada automáticamente a este derivado.
- No hay idiomas ni pipeline declarados, ni resultados de benchmarks que permitan estimar calidad.
- El entrenamiento se restringe a rollouts de matemáticas (DAPO-Math) con planes forzados; puede degradar capacidades generales o favorecer respuestas muy largas y estructuradas fuera de contexto.
- Riesgo de alucinación y de sobreajuste al formato de plan y etiquetado de paso, con posible rigidez ante instrucciones sin estructura de plan.
- La penalización por repetición y la referencia KL son hiperparámetros de entrenamiento que no se aplican en inferencia; su efecto residual es incierto.
- El repo ocupa 61,1 GB; la descarga y el despliegue requieren infraestructura seria.
- El campo "pipeline" no está definido, por lo que el Hub no cargará el modelo automáticamente en tareas estándar.
- Repetición exacta de entrenamiento no garantizada: el optimizador se reinicia y las filas de los pasos 1-21 quedan excluidas.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21-step3
- Punto de partida: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21 (commit `31345f2c`)
- Repositorio de verl (framework de entrenamiento citado): no disponible en la información proporcionada
- Paper de DAPO / DAPO-Math: no disponible en la información proporcionada
- Paper de Qwen3 y Qwen3-30B-A3B: no disponible en la información proporcionada
- Demos: no disponible

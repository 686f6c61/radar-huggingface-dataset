# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step12

## Resumen

`qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step12` es un checkpoint intermedio (step 12 global) del modelo Qwen3-30B-A3B en su variante "thinking", publicado por el usuario `mseo3` en Hugging Face. Deriva de una cadena de ajustes: un guardado DPO (`v2 s188`), un run de RL con learning rate 5e-6 hasta el step 21, y este repositorio, que continúa ese run con 4 de 8 muestras continuadas y donde el paso N corresponde al paso global 21+N. El problema que aborda es el entrenamiento de "plan-swap" sobre rollouts de entrenamiento de DAPO-Math: se fuerza al modelo a seguir el plan propio, a saltarlo (SKIP) o a usar un plan alternativo válido del mismo problema.

La arquitectura subyacente es `qwen3_moe`, con 30.532.122.624 parámetros totales según los metadatos del Hub, lo que corresponde al modelo Qwen3-30B-A3B (MoE, con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos). El repositorio ocupa 61,1 GB en formato `safetensors` en bf16 (copia exacta del guardado fp32 de verl convertido con `.to(bf16)`).

Su relevancia es acotada: se trata de un artefacto de investigación con 0 descargas y 1 like, sin model card estándar ni licencia declarada. Sirve como referencia para reproducir la receta de RL de "plan-swap" descrita por el autor, no como un modelo recomendable para uso directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_moe` (transformer con mezcla de expertos) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible (el autor no lo indica en el repo; la convención del nombre "30b-a3b" sugiere ~3.000 millones activos, pero no está confirmado) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (solo guardado bf16 en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | no declarada en el repo |
| Formato de pesos | safetensors (bf16, copia exacta del guardado fp32 de verl) |

## Arquitectura y entrenamiento

El modelo parte de la clase `qwen3_moe` de Qwen3 y se guarda en bf16 como cast exacto del fp32 producido por el framework verl. El proceso de entrenamiento descrito en la model card es un RL con veredicto de puntos (point RL) que denominan "Teacher plan-swap": sobre los rollouts de entrenamiento de DAPO-Math del propio maestro, se fuerza en cada fila un plan propio, un SKIP o un ALT (otro plan válido del mismo problema, clasificado como METHOD, GOAL, NARROWER o WIDER); no se incluyen filas FOREIGN.

Cada punto de entrenamiento usa 8 muestras, con 4 de 8 continuadas hasta el final dentro de un presupuesto de respuesta de 30463 tokens (frente a 2 de 8 en el checkpoint de partida). La puntuación del paso se calcula sobre el cuerpo del paso forzado como `follow x etiqueta de fin de paso` (juez G1 con la enmienda OVER de la v12): DONE 1, UNDER 0,5, OVER 0,5 y OFF 0; el resultado (finalización más respuesta en caja = gt de DAPO) se puntúa sobre los tokens de continuación, con penalización por repetición y KL de 0,001 frente al checkpoint de inicio. El learning rate es 5e-6, con 32 puntos por paso y 4 puntos de control (r21c4), en el paso global 12. El punto de partida es `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21` (commit `31345f2c`), optimizador nuevo y referencia de anclaje KL igual al guardado DPO v2 s188, no este inicio.

## Capacidades

- Generación de texto con modo "thinking" (etiquetas think en la modalidad de razonamiento de Qwen3).
- Razonamiento matemático encadenado: los datos de entrenamiento provienen de DAPO-Math y evalúan respuestas en caja con veredicto automático.
- Capacidad de seguir, omitir o cambiar un plan explícito (señales DONE, UNDER, OVER, OFF) según la tarea de plan-swap.
- Generación en inglés según las referencias de la model card; el soporte multilingüe real no está documentado.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado, aunque el formato de plan implica razonamiento estructurado.
- Capacidades de visión y audio: no disponibles.

## Casos de uso

- Reproducción de la receta de RL plan-swap: como checkpoint intermedio del run `lr 5e-6`, sirve para inspeccionar cómo evoluciona el seguimiento de instrucciones de plan paso a paso y validar el juez G1.
- Investigación en razonamiento matemático: los rollouts de DAPO-Math y la evaluación con respuesta en caja permiten medir mejoras en razonamiento de varios pasos frente al checkpoint de partida.
- Estudio de robustez a planes alternativos: las filas ALT (METHOD, GOAL, NARROWER, WIDER) permiten analizar si el modelo mantiene la coherencia cuando se le propone un plan distinto al propio.
- Evaluación de ajuste por KL: al ser un checkpoint con anchor KL 0,001 al guardado DPO v2 s188, es útil para medir deriva de comportamiento entre pasos de RL.
- Extracción de trazas de razonamiento: las muestras con presupuesto de 30463 tokens permiten analizar comportamiento en respuestas largas y técnicas de continuación.
- Base para comparaciones antes/después: junto con el step 21 y el guardado DPO v2 s188, permite ablaciones del número de muestras continuadas (2/8 frente a 4/8) y del punto de control intermedio.
- No es adecuado como modelo de producción: sin licencia declarada ni evaluaciones estándar publicadas, su uso se limita a experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas del proceso de RL (etiquetas DONE/UNDER/OVER/OFF y seguimiento de plan) sin valores numéricos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM para inferencia en bf16: no disponible como dato publicado; el repositorio ocupa 61,1 GB, lo que da una referencia del peso en disco (requiere aproximadamente 70-80 GB de VRAM o memoria unificada para cargar los 30.532.122.624 parámetros en bf16).
- GPU recomendadas para el tamaño completo: no disponibles; el autor no publica requisitos.
- Encaje en GPU de consumo: no disponible como afirmación del autor; el guardado en bf16 completo no cabe en GPUs de 24 GB sin cuantizar.
- Opciones de despliegue: no disponibles en la información del repo; la arquitectura `qwen3_moe` es compatible con los formatos estándar de llama.cpp y vLLM, pero no se documenta en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`qwen3-30b-a3b-thinking-planfmt-...-step12`) | 30.532.122.624 | no disponible | sin benchmarks publicados | no declarada | HF, 0 descargas, 1 like |
| `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21` | no disponible (derivado del mismo tronco) | no disponible | no disponible | no declarada | HF (referenciado en la model card) |
| Checkpoint DPO v2 s188 (`mseo3`) | no disponible | no disponible | no disponible | no declarada | HF (referenciado como anclaje KL) |

No se dispone de datos de benchmarks ni de comparativas oficiales entre estos checkpoints más allá de la descripción del autor sobre el número de muestras continuadas (2/8 frente a 4/8).

## Limitaciones y advertencias

- Artefacto de investigación intermedio (step 12 de un run de RL), no un modelo final ni validado.
- Licencia no declarada: no hay permiso explícito de uso comercial ni de redistribución.
- Idiomas soportados no declarados; no se puede asumir comportamiento multilingüe.
- Riesgo de alucinación: no evaluado en el repo; la tarea de plan-swap incluye casos donde el modelo debe seguir o abandonar un plan, lo que puede inducir respuestas inconsistentes.
- Sesgos conocidos: no documentados por el autor.
- El paquete incluye un `MANIFEST.md5` con el listado de ficheros; la autenticidad del contenido debe verificarse contra él antes de usarlo.
- La model card describe la receta encadenada (DPO v2 s188 → run lr 5e-6 step 21 → este step 12) y advierte que la referencia KL sigue siendo el guardado DPO, no el step 21; cualquier comparación directa con el step 21 debe tenerlo en cuenta.
- No hay datos de latencia, throughput ni de rendimiento en tareas estándar; no es desplegable en producción sin una evaluación propia.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step12
- Checkpoint de inicio (step 21): https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21 (commit `31345f2c` citado en la model card)
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios) en la información disponible.

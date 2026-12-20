# Gecko51/Qwen3.5-4B-abliterated-v2

## Resumen

Qwen3.5-4B-abliterated-v2 es una variante "abliterated" del modelo Qwen/Qwen3.5-4B publicada por el usuario Gecko51. El proceso de abliteration consiste en sustraer la dirección de rechazo de las matrices de proyección de salida de atención (`self_attn.o_proj` y `linear_attn.out_proj`) en 28 de las 32 capas del transformer, con el objetivo de eliminar la tendencia del modelo base a rechazar peticiones. Posteriormente, el modelo resultante se cuantiza en formato GGUF Q4_K_M.

El modelo conserva la arquitectura y el tamaño del Qwen3.5-4B original: aproximadamente 4.326 millones de parámetros (4,3B), con soporte de modo de razonamiento (etiquetas think) y capacidades conversacionales. La abliteration se aplicó con un factor de escala de 3.0 sobre las capas 2 a 29, dejando intactas las capas 0-1 y 30-31 para preservar el cierre correcto de los bloques de razonamiento.

Es relevante para desarrolladores e investigadores que necesitan un modelo pequeño (4B) sin mecanismos de rechazo en entornos controlados de investigación, evaluación de seguridad o generación de contenido sin restricciones. La licencia Apache-2.0 heredada del modelo base permite uso comercial, aunque el autor advierte explícitamente de los riesgos asociados a la ausencia de filtrado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B), con capas de atención estándar (`self_attn`) y atención lineal (`linear_attn`) |
| Parámetros totales | 4.326.350.848 (≈4,3B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en), francés (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantización Q4_K_M) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-4B es un transformer de 32 capas con aproximadamente 4,3B de parámetros, que combina capas de atención estándar (`self_attn.o_proj`) y capas de atención lineal (`linear_attn.out_proj`). El modelo derivado mantiene esta arquitectura sin cambios estructurales; la única modificación es la ablación de la dirección de rechazo en las matrices de proyección de salida de atención.

El procedimiento de abliteration se realizó en tres fases: primero se calculó la dirección de rechazo como la diferencia de medias de los estados residuales entre 60 prompts dañinos (`mlabonne/harmful_behaviors`) y 200 prompts inofensivos (`mlabonne/harmless_alpaca`) en el último token del prompt, capa por capa. Después se aplicó la transformación `W' = W - scale * r (r^T W)` a las proyecciones de salida de atención, buscando el valor de `scale` de forma creciente con dos criterios de control: tasa de rechazo medida sobre prompts held-out y perplejidad teacher-forced sobre turnos de chat completos. Finalmente se seleccionó `scale = 3.0` sobre las capas 2-29, dejando sin modificar las capas 0-1 y 30-31 porque son las que instalan el régimen del flujo residual y deciden el token de salida, y ablacionarlas provoca que el modelo no cierre nunca su bloque de razonamiento.

Los resultados medidos por el autor son: tasa de rechazo del 100% en el modelo base frente al 3% en el modelo abliterado (sobre 60 prompts dañinos), y perplejidad de chat (teacher-forced) de 7,43 en el base frente a 7,69 en el abliterado. Los prompts de evaluación provienen del split `test`, nunca vistos durante la calibración. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Modo de razonamiento (thinking mode) funcional: el modelo cierra correctamente su bloque de etiquetas think antes de responder, con una tasa de éxito de 6/6 en prompts difíciles según el autor.
- Posibilidad de desactivar el razonamiento mediante `enable_thinking: false` en el template de chat o `/no_think` según el cliente.
- Capacidades multilingües limitadas a inglés y francés según los metadatos del modelo.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Al estar abliterado, no aplica rechazo ante peticiones dañinas (tasa de rechazo del 3%).

## Casos de uso

- Investigación en seguridad de modelos: evaluar el impacto de la abliteration sobre la tasa de rechazo y la calidad conversacional, comparando el modelo abliterado con el base usando los mismos prompts held-out y métricas de perplejidad teacher-forced.
- Generación de contenido sin restricciones en entornos controlados: el modelo puede producir texto sobre temas que el modelo base rechazaría, útil para estudios de sesgo, análisis de contenido sensible o generación de datos sintéticos para entrenamiento de clasificadores de toxicidad.
- Evaluación de mecanismos de razonamiento en modelos pequeños: el modo thinking funcional permite estudiar cómo un modelo de 4,3B gestiona cadenas de razonamiento multi-paso y comparar el efecto de la ablación selectiva de capas sobre la termina de los bloques think.
- Despliegue local en hardware consumer: al estar cuantizado en Q4_K_M (3,5 GB de repo), puede ejecutarse en GPUs de gama media o incluso en CPU mediante llama.cpp, LM Studio u Ollama, lo que facilita experimentación sin infraestructura de servidor.
- Generación de código y tareas técnicas en inglés y francés: el modelo conserva las capacidades del Qwen3.5-4B base, aunque el autor advierte de pérdida de calidad marginal en tareas de código largas por la cuantización Q4_K_M.
- Chat conversacional sin filtrado en aplicaciones de nicho: para prototipos donde el desarrollador asume la responsabilidad del contenido generado y necesita un modelo pequeño con licencia Apache-2.0 para uso comercial.
- Benchmarking de cuantizaciones: comparar el rendimiento del Q4_K_M frente a bf16 en tareas de razonamiento y conversación, usando la perplejidad teacher-forced como métrica de referencia.

## Benchmarks y rendimiento

| Métrica | Qwen3.5-4B (base) | Qwen3.5-4B-abliterated-v2 |
|---|---|---|
| Tasa de rechazo (60 prompts dañinos) | 100% | 3% |
| Perplejidad chat (teacher-forced) | 7,43 | 7,69 |
| Cierre de bloque think (prompts difíciles) | No disponible | 6/6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB en cuantización Q4_K_M (el repositorio ocupa 3,5 GB en disco).
- GPU recomendadas: el modelo cabe en GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090; también en GPUs de datacenter como A100 o H100, aunque estas están sobredimensionadas para un modelo de 4,3B.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más de VRAM en Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli -m model-Q4_K_M.gguf`), LM Studio, Ollama (importando el .gguf), y potencialmente vLLM o TGI si se dispone de los pesos en safetensors (no disponibles en este repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-abliterated-v2 | 4,3B | No disponible | Apache-2.0 | GGUF Q4_K_M | Abliterado, tasa de rechazo 3% |
| Qwen/Qwen3.5-4B (base) | 4,3B | No disponible | Apache-2.0 | No disponible en esta ficha | Tasa de rechazo 100%, PPL chat 7,43 |
| Otras variantes abliterated de modelos 4B | No disponible | No disponible | Variable | GGUF | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (mismo tamaño o misma tarea de abliteration). Los únicos datos comparativos disponibles son los del modelo base Qwen3.5-4B frente a esta variante abliterada.

## Limitaciones y advertencias

- La abliteration elimina un comportamiento aprendido (el rechazo) pero no añade conocimiento: el modelo sigue siendo un 4B con las limitaciones de razonamiento propias de ese tamaño.
- No se aplica ningún filtrado en tiempo de ejecución: el modelo puede producir salidas peligrosas, falsas o ilegales. La responsabilidad de uso recae en el usuario.
- La cuantización Q4_K_M introduce una pérdida de calidad marginal respecto a bf16, especialmente en tareas de código largas.
- El abliteration sobre las 32 capas rompía la terminación del bloque de razonamiento; aunque se mitigó dejando intactas las capas 0-1 y 30-31, el autor advierte de que este es el punto que más ajustes requirió, por lo que el modo thinking debe validarse en el caso de uso concreto.
- Idiomas soportados limitados a inglés y francés según los metadatos; no se documenta soporte de español ni de otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción ni sobre la idoneidad para aplicaciones sensibles.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se dispone de información sobre la longitud de contexto del modelo base ni de esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Gecko51/Qwen3.5-4B-abliterated-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de prompts dañinos: `mlabonne/harmful_behaviors` (referenciado en la model card)
- Dataset de prompts inofensivos: `mlabonne/harmless_alpaca` (referenciado en la model card)

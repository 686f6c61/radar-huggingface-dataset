# austindixson/skill-cartridges

## Resumen

Skill Cartridges es un repositorio de máscaras de poda (deletion tuning) que funcionan como "cartuchos de habilidad" sobre modelos base congelados. Cada cartucho es un fichero pequeño que desactiva una fracción inferior al 1 % de los pesos de la proyección gate de las capas MLP de un modelo base, con el objetivo de mejorar una habilidad concreta (uso de herramientas, recuperación de valores, razonamiento científico, calibración de confianza). El autor es austindixson y la técnica subyacente procede de Deletion Tuning (Lu et al., arXiv:2611.10866).

La relevancia del enfoque es que el cartucho solo elimina pesos: no escribe valores nuevos. Al aplicarlo en tiempo de inferencia sobre el modelo base congelado se obtiene la mejora, y al expulsarlo los pesos base vuelven bit a bit. Los cartuchos cubren varios modelos base (Qwen3.5-9B, Qwen3.8-27B, Qwen4-35B-A3B y LiquidAI/LFM3-1.7B) y se distribuyen en formato MLX/safetensors, con tamaños que van de 3,0 MB a 69,5 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Máscaras de poda (deletion tuning) sobre la proyección gate de capas MLP de modelos transformer base; no es un modelo completo |
| Parametros totales | No aplica: los cartuchos son máscaras binarias de 3,0 MB a 69,5 MB. Los modelos base asociados van de 1,7B a 35B (MoE) |
| Parametros activos | No disponible (el modelo base Qwen4-35B-A3B es MoE; el resto no) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | Evaluado en bf16 y MLX 4-bit; los cartuchos se aplican sobre el modelo base en la cuantización elegida |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0-and-lfm-open-license-v1.0 (etiqueta `other`) |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

Los cartuchos se entrenan con Deletion Tuning, un método de post-entrenamiento que aprende una máscara binaria sobre los pesos de la proyección gate de las capas MLP. La máscara se inicializa con el criterio Wanda, se entrena con un schedule de sharpness y un regularizador, y el resultado es un conjunto de pesos eliminados (un 0,26 %–0,71 % del total en los casos publicados). El objetivo de entrenamiento, el formato de fichero de máscara y los ajustes de ToolAlpaca y Science provienen de Lu et al.; los datos y scorers de ToolAlpaca y Science provienen de Shenfeld et al. (arXiv:2601.19897). La combinación de máscaras por unión también es idea de esos autores.

No se trata de un modelo entrenado desde cero ni de un fine-tuning con pesos nuevos: el cartucho únicamente indica qué pesos del modelo base se ponen a cero. Por eso el tamaño es tan reducido (por ejemplo, 21,1 MB para Qwen3.5-9B en ToolAlpaca, con 10.702.823 pesos eliminados, el 0,6645 %) y por eso la aplicación y expulsión es reversible sin pérdida de precisión en los pesos base. El repositorio incluye además comparaciones con LoRA r=8 en algunas tareas (tool routing, constraint satisfaction, calibración de confianza) para contrastar el rendimiento de la poda frente a un ajuste paramétrico convencional.

## Capacidades

- Mejora de uso de herramientas (tool calling) sobre el modelo base: ToolAlpaca pasa de 42 a 69 aciertos en Qwen3.5-9B (bf16) y de 11 a 59 en LFM3-1.7B.
- Mejora de razonamiento científico: SciKnowEval Chem L-3 sube de 120 a 316 en Qwen3.5-9B y de 130 a 302 en LFM3-1.7B.
- Mejora de recuperación de valores (latest-value recall y multi-key recall) en tareas sintéticas: de 89 a 200 y de 87 a 199 respectivamente en Qwen3.5-9B.
- Mejora de enrutamiento de herramientas (tool routing con menús de 35 herramientas de ToolACE): de 138 a 152 en LFM3-1.7B.
- Mejora de satisfacción de restricciones (exact match): de 96 a 182 en LFM3-1.7B.
- Mejora de calibración de confianza y abstención (4-way status): de 135 a 202 en LFM3-1.7B.
- Aplicación y expulsión en tiempo de petición sobre el modelo base congelado, con reversibilidad bit a bit.
- Compatibilidad con modelos base de distintos tamaños y arquitecturas (dense y MoE) y con cuantización 4-bit en MLX.
- No se documentan capacidades de visión, audio ni modo thinking propias del cartucho.

## Casos de uso

- Agentes de uso de herramientas en producción: aplicar el cartucho `toolalpaca` sobre Qwen3.5-9B o LFM3-1.7B en el momento de la petición para elevar la tasa de acierto en selección e invocación de herramientas sin reentrenar el modelo base.
- Enrutamiento de herramientas con menús grandes: usar `lfm3-1.7b/tool-routing` en un router que deba elegir entre 35 herramientas de ToolACE, con una mejora de 138 a 152 aciertos sobre 200.
- Asistentes con memoria de contexto: aplicar `memory-multiquery` sobre Qwen3.5-9B para tareas de recuperación de claves múltiples (4 tipos de consulta × 100), donde la tasa sube de 87 a 199.
- Sistemas de abstención y calibración: usar `lfm3-1.7b/confidence-cal` en pipelines que necesiten decidir cuándo responder y cuándo abstenerse, con una mejora de 135 a 202 en clasificación de 4 estados.
- Razonamiento científico asistido: aplicar `science` sobre Qwen3.5-9B o LFM3-1.7B en consultas de química (SciKnowEval Chem L-3), con incrementos de 120 a 316 y de 130 a 302 respectivamente.
- Satisfacción de restricciones en generación estructurada: usar `lfm3-1.7b/constraint-sat` en tareas de exact match donde el modelo base falla sistemáticamente (de 96 a 182).
- Experimentación en investigación: comparar deletion tuning frente a LoRA r=8 en las mismas tareas (los datos de LoRA están incluidos en los resúmenes de evaluación de algunos cartuchos).
- Despliegue con memoria limitada: los cartuchos de 3–21 MB permiten cambiar de habilidad sin cargar un modelo adicional, útil en entornos con VRAM ajustada donde no cabe un segundo modelo.

## Benchmarks y rendimiento

| Cartucho | Modelo base | Tarea (n) | Base → cartucho | Ganados / perdidos | Eliminados | Tamaño |
|---|---|---|---|---|---|---|
| `qwen3.5-9b/toolalpaca-seed1` | Qwen3.5-9B | ToolAlpaca (97) | 42 → 69 (bf16); 38 → 66 (MLX 4-bit) | 27/0; 28/0 | 10.702.823 (0,6645 %) | 21,1 MB |
| `qwen3.5-9b/toolalpaca-seed2` | Qwen3.5-9B | ToolAlpaca (97) | 42 → 71; 38 → 66 (4-bit) | 30/1; 28/0 | 10.950.222 (0,6799 %) | 21,5 MB |
| `qwen3.5-9b/toolalpaca-seed3` | Qwen3.5-9B | ToolAlpaca (97) | 42 → 68; 38 → 61 (4-bit) | 26/0; 24/1 | 10.819.819 (0,6718 %) | 21,3 MB |
| `qwen3.5-9b/science` | Qwen3.5-9B | SciKnowEval Chem L-3 (507) | 120 → 316 (MLX bf16) | 211/15 | 8.696.798 (0,5400 %) | 17,9 MB |
| `qwen3.5-9b/recall-seed1` | Qwen3.5-9B | Latest-value recall (200) | 89 → 200; held-out más largo 8 → 100 | 111/0; 92/0 | 5.078.363 (0,315 %) | 11,3 MB |
| `qwen3.5-9b/recall-seed2` | Qwen3.5-9B | Latest-value recall (200) | 90 → 200; held-out más largo 8 → 99 | no registrado por ítem | 4.719.792 (0,293 %) | 10,6 MB |
| `qwen3.8-27b/toolalpaca-run1` | Qwen3.8-27B | ToolAlpaca (97) | 42 → 65 (bf16); 41 → 67 (MLX 4-bit) | 29/6; 28/2 | 28.730.353 (0,5037 %) | 60,0 MB |
| `lfm3-1.7b/toolalpaca` | LFM3-1.7B | ToolAlpaca (97) | 11 → 59 | 48/0 | 2.690.252 (0,713 %) | 5,2 MB |
| `lfm3-1.7b/science` | LFM3-1.7B | SciKnowEval Chem L-3 (507) | 130 → 302 | 202/30 | 2.623.652 (0,6950 %) | 5,1 MB |
| `lfm3-1.7b/science-mix` | LFM3-1.7B | SciKnowEval Chem L-3 (507) | 130 → 292 | 195/33 | 2.569.733 (0,6807 %) | 5,0 MB |
| `qwen3.5-9b/memory-multiquery-seed1` | Qwen3.5-9B | Multi-key recall (400) | 87 → 199 | 113/1 | 6.361.090 (0,3949 %) | 13,6 MB |
| `qwen3.5-9b/memory-multiquery-seed2` | Qwen3.5-9B | Multi-key recall (400) | 87 → 200 | 113/0 | 7.123.568 (0,4423 %) | 14,9 MB |
| `qwen3.8-27b/toolalpaca-run2` | Qwen3.8-27B | ToolAlpaca (97) | 42 → 65 (bf16) | 29/6 | 34.504.271 (0,6049 %) | 69,5 MB |
| `qwen4-35b-a3b/toolalpaca-e32-step150` | Qwen4-35B-A3B (MLX 4-bit) | ToolAlpaca (97) | 20 → 55 | 39/4 | 3.602.754 (0,2603 %) | 8,1 MB |
| Inkling-2-Mini-ToolCall-Cartridge | Inkling-2-Mini (MLX 4-bit) | ToolAlpaca (97) | 32 → 66 | 35/1 | 13.217.851 (0,3242 % de filas MoE enmascaradas) | 28,0 MB |
| `lfm3-1.7b/tool-routing` | LFM3-1.7B | Tool routing, menús de 35 herramientas (200) | 138 → 152 (seed 1: 149); LoRA r=8: 153 | 24/10 | 1.950.030 (0,5166 %) | 4,1 MB |
| `lfm3-1.7b/constraint-sat` | LFM3-1.7B | Constraint satisfaction, exact match (200) | 96 → 182 (seed 1: 174); LoRA r=8: 175 | 92/6 | 1.507.969 (0,3995 %) | 3,3 MB |
| `lfm3-1.7b/confidence-cal` | LFM3-1.7B | Calibración y abstención, 4-way status (240) | 135 → 202 (seed 1: 196); LoRA r=8: 173 | 73/6 | 1.379.230 (0,3654 %) | 3,0 MB |

Los conteos ganados/perdidos son emparejados y la *p* corresponde a un test exacto de McNemar bilateral según la model card.

## Requisitos de hardware

- Los cartuchos en sí ocupan entre 3,0 MB y 69,5 MB, por lo que el requisito real de VRAM lo marca el modelo base sobre el que se aplican.
- Modelos base implicados: LFM3-1.7B (cabe en GPU de consumo de 8–12 GB en 4-bit), Qwen3.5-9B (16–24 GB en bf16, menos en 4-bit), Qwen3.8-27B (48–80 GB en bf16), Qwen4-35B-A3B (MoE, evaluado en MLX 4-bit).
- GPU recomendadas: A100/H100 para los modelos de 27B y 35B-A3B; RTX 4090 o superior para los de 9B; GPUs de consumo con 8–12 GB para LFM3-1.7B.
- Despliegue: la librería del repositorio es MLX, por lo que el flujo nativo es Apple Silicon (macOS). Para CUDA se requiere portar las máscaras al runtime correspondiente (no se documenta en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Enfoque | Qué modifica | Tamaño del artefacto | Reversible | Rendimiento en ToolAlpaca (Qwen3.5-9B) |
|---|---|---|---|---|
| Skill Cartridges (deletion tuning) | Elimina pesos de la proyección gate | 21,1–21,5 MB | Sí, bit a bit | 42 → 68–71 |
| LoRA r=8 (referencia del propio repo en otras tareas) | Añade pesos de bajo rango | No disponible | Sí (expulsión del adaptador) | No evaluado en ToolAlpaca; 153 vs 152 en tool routing, 175 vs 182 en constraint-sat, 173 vs 202 en confidence-cal |
| Fine-tuning completo | Modifica todos los pesos | Tamaño del modelo base | No sin checkpoint del base | No disponible |
| Máscaras originales de Deletion Tuning (Jacklu0831) | Elimina pesos | No disponible | Sí | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Los cartuchos solo eliminan pesos; no pueden añadir conocimiento nuevo ni corregir sesgos que no estén asociados a los pesos podados.
- La mejora está acotada a la habilidad y al modelo base para los que se entrenó cada máscara; aplicar un cartucho a otro modelo base no está documentado.
- Algunas evaluaciones muestran pérdidas emparejadas (por ejemplo, 30 ganados y 1 perdido en toolalpaca-seed2, o 202 ganados y 30 perdidos en `lfm3-1.7b/science`), por lo que la mejora no es uniforme ítem a ítem.
- En varias tareas, LoRA r=8 iguala o supera al cartucho (tool routing 153 vs 152; constraint-sat 175 vs 182; confidence-cal 173 vs 202), lo que conviene tener en cuenta al elegir el método.
- La licencia es `apache-2.0-and-lfm-open-license-v1.0` (etiqueta `other`): los cartuchos sobre LFM3 heredan restricciones de la licencia LFM Open License v1.0, que deben revisarse antes de uso comercial.
- El soporte nativo es MLX (Apple Silicon); el despliegue en CUDA o en servidores Linux no está documentado en la información disponible.
- No se publican datos de idiomas, contexto efectivo tras la poda ni latencia; la evaluación se limita a las tareas descritas (ToolAlpaca, SciKnowEval, recall sintético, tool routing, constraint satisfaction, calibración).
- Los cartuchos marcados como nuevos (2026-12-10 y 2026-12-11) no están incluidos en el paper; sus métricas proceden de ficheros `summary.json` y `eval_summary.json` del propio repositorio.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación tras aplicar los cartuchos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/austindixson/skill-cartridges
- Cartucho Inkling-2-Mini-ToolCall-Cartridge: https://huggingface.co/austindixson/Inkling-2-Mini-ToolCall-Cartridge
- Código y paper: https://github.com/austindixson/skill-cartridges
- PDF del paper: https://github.com/austindixson/skill-cartridges/blob/main/paper/skill-cartridges.pdf
- Paper Deletion Tuning (arXiv:2611.10866): https://arxiv.org/abs/2611.10866
- Página del proyecto Deletion Tuning: https://agenticlearning.ai/deleting-weights/
- Código de Deletion Tuning: https://github.com/agentic-learning-ai-lab/deleting-weights
- Máscaras originales de Deletion Tuning: https://huggingface.co/Jacklu0831/deletion-tuning-masks
- Paper Self-Distillation Enables Continual Learning (arXiv:2601.19897): https://arxiv.org/abs/2601.19897
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base thinkingmachines/Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini

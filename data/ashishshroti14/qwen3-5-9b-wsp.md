# ashishshroti14/Qwen3.5-9B-WSP

## Resumen

Qwen3.5-9B-WSP es una variante "reparada" mediante Weight-Space Programming (WSP) del modelo Qwen/Qwen3.5-9B, publicada por el usuario ashishshroti14. El objetivo declarado es corregir la patología de bucles de razonamiento y repetición que aparece en decodificación greedy del modelo base, modificando únicamente 524.288 de sus 9.409.813.744 parámetros (el 0,0056%) sin usar retropropagación, fine-tuning ni RL. La técnica se inspira en el trabajo de Takehi et al. (MIT CSAIL, noviembre de 2026) sobre programación en espacio de pesos.

El modelo conserva la arquitectura híbrida de Qwen3.5 (Gated DeltaNet más atención completa) y el pipeline image-text-to-text del modelo base, con licencia Apache 2.0. Su relevancia práctica es que demuestra una intervención quirúrgica mínima que mejora de forma sustancial el rendimiento en razonamiento matemático e instrucciones (hasta +30 puntos en AIME 2025) y reduce el consumo de tokens entre un 25% y un 49%, manteniéndose además robusta frente a cuantización a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (Gated DeltaNet + atención completa) |
| Parametros totales | 9.653.104.368 (metadatos Hub); 9.409.813.744 en la model card |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8, NF4 4-bit, W4A16-RTN 4-bit (auditados en la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer híbrido que combina capas Gated DeltaNet con capas de atención completa, orientado a razonamiento y a entrada multimodal imagen-texto. Sobre ese checkpoint no se realiza entrenamiento adicional: la modificación consiste en una intervención en espacio de pesos llamada `col_steer_think`, que aplica un diagnóstico contrastivo en el residual stream dentro de las etiquetas think y un steering condicional de columnas de `mlp.down_proj`.

Los detalles exactos de la edición son: capas objetivo 23 y 27, 64 columnas modificadas por capa (seleccionadas por `z_diff`), hiperparámetros `alpha=2.0`, `think_weight=1.0` y `vec_source=resid_loop_dir`. En total se modifican 524.288 parámetros (0,0056% del total), sin gradientes ni ajuste fino. El autor incluye artefactos de reproducibilidad (`wsp_patch.pt`, `wsp_patch_summary.json`, `eval_results.json`). No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO, ya que el proceso no conlleva entrenamiento.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con cierre correcto de las etiquetas think en el 86,2% de los casos en MATH-500 (frente al 32,4% del base en decodificación greedy).
- Razonamiento matemático de competición: AIME 2024+2025, MATH-500 y GSM8K.
- Razonamiento científico de nivel doctorado: GPQA Diamond.
- Seguimiento de instrucciones estrictas: IFEval (prompt-strict e inst-strict).
- Generación de código Python: HumanEval pass@1.
- Conocimiento multidisciplinar en 14 dominios: MMLU-Pro.
- Entrada multimodal imagen-texto (pipeline image-text-to-text heredado del modelo base).
- Modo no-thinking (`enable_thinking=False`) con comportamiento idéntico al base (los 64 parámetros editados permanecen dormidos fuera de trazas de bucle).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Razonamiento matemático en producción: el modelo resuelve problemas de GSM8K con un 89,76% de acierto (frente al 69,75% del base) y reduce la truncación por longitud del 41,24% al 4,40%, lo que lo hace adecuado para pipelines de resolución automática de problemas donde el base se quedaba atrapado en bucles.
- Evaluación de competiciones matemáticas: en AIME 2024+2025 con muestreo oficial de Qwen alcanza el 38,33% (frente al 8,33% del base), útil para sistemas de tutoría o generación de soluciones paso a paso con verificación.
- Seguimiento de instrucciones en agentes: IFEval prompt-strict sube del 49,54% al 69,69% en zero-shot OOD, lo que mejora la fiabilidad de prompts estructurados en pipelines de agentes.
- Razonamiento científico asistido: GPQA Diamond pasa del 45,45% al 49,49% con un 25% menos de tokens, adecuado para asistentes de investigación que necesitan respuestas concisas.
- Despliegue con cuantización agresiva: el audit de cuantización muestra que en FP8 el modelo alcanza 91,0% en GSM8K (frente al 69,7% del base), lo que permite servir el modelo en GPUs con menos VRAM sin colapso de calidad.
- Clasificación y análisis multidisciplinar: MMLU-Pro en modo thinking sube del 62,14% al 67,62% con 1,53x menos tokens, útil para tareas de QA sobre 14 dominios.
- Generación de código en pipelines CI/CD: HumanEval pass@1 es del 87,20% (frente al 90,85% del base), con una ligera pérdida de 3,65 puntos que el autor reconoce como trade-off en prompts cortos donde el base ya cerraba las etiquetas think el 97% de las veces.

## Benchmarks y rendimiento

| Benchmark | Split | Base | WSP | Delta |
|---|---|---|---|---|
| GSM8K | Full Test (n=1319) | 69,75% | 89,76% | +20,01 pts |
| MATH-500 | Full Test (n=500) | 41,20% | 64,00% | +22,80 pts |
| IFEval (Prompt-Strict) | Full (n=541, OOD) | 49,54% | 69,69% | +20,15 pts |
| IFEval (Inst-Strict) | Full (n=541, OOD) | 54,20% | 74,34% | +20,14 pts |
| MATH-500 | Muestreo oficial Qwen (8k) | 67,20% | 81,60% | +14,40 pts |
| AIME 2024+2025 | Muestreo oficial (n=60) | 8,33% | 38,33% | +30,00 pts |
| AIME 2024+2025 | Greedy (n=60) | 8,33% | 31,67% | +23,34 pts |
| GPQA Diamond | Greedy (n=198, OOD) | 45,45% | 49,49% | +4,04 pts |
| MMLU-Pro | Thinking, Greedy (n=420) | 62,14% | 67,62% | +5,48 pts |
| MMLU-Pro | Non-Thinking | 32,38% | 33,81% | +1,43 pts |
| HumanEval | Greedy (n=164) | 90,85% | 87,20% | -3,65 pts |

Métricas de eficiencia y mitigación de bucles:

| Métrica | Base | WSP |
|---|---|---|
| Truncación GSM8K (`finish_reason=length`) | 41,24% | 4,40% |
| Tokens medios GSM8K | 2567,0 | 1313,1 |
| Truncación MATH-500 | 71,60% | 32,40% |
| Tasa de cierre de etiquetas think en MATH-500 | 32,40% | 86,20% |
| Truncación IFEval | 58,41% | 27,91% |

Audit de cuantización (GSM8K n=300, MATH-500 n=200):

| Precisión | GSM8K Base -> WSP | Lift | MATH-500 Base -> WSP | Lift |
|---|---|---|---|---|
| BF16 | 72,7% -> 90,3% | +17,7 pts | 46,0% -> 67,5% | +21,5 pts |
| FP8 | 69,7% -> 91,0% | +21,3 pts | 42,5% -> 67,5% | +25,0 pts |
| NF4 4-bit | No disponible en el extracto | No disponible | No disponible | No disponible |
| W4A16-RTN 4-bit | No disponible en el extracto | No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,3 GB en BF16 (tamaño del repo); unos 9,7 GB en FP8; unos 5 GB en cuantizaciones de 4 bits (NF4, W4A16-RTN).
- GPU recomendadas: A100 40GB o H100 para BF16/FP8 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado o FP8 con margen amplio.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 (19,3 GB de pesos) o en GPUs de 24 GB con cuantización 4-bit; en GPUs de 12-16 GB solo con cuantización de 4 bits.
- Opciones de despliegue: transformers (librería declarada), vLLM (usado en el audit de cuantización), llama.cpp, Ollama y TGI como opciones estándar para modelos safetensors; endpoints compatibles con Hugging Face.
- Latencia y throughput: no disponibles de forma absoluta; el modelo reduce el número medio de tokens entre 1,53x y 1,75x en MATH-500 y AIME, lo que se traduce en una aceleración proporcional en throughput efectivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-WSP | 9,65B | No disponible | 89,76% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,65B | No disponible | 69,75% | Apache 2.0 | Hugging Face |
| Alternativas de ~9B de la familia Qwen3 | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Trade-off conocido en código: HumanEval pass@1 cae 3,65 puntos (90,85% -> 87,20%) en prompts cortos donde el base ya cerraba las etiquetas think el 97% de las veces; el autor lo reconoce explícitamente.
- El modo no-thinking apenas se beneficia (+1,43 pts en MMLU-Pro), ya que los 64 parámetros editados permanecen dormidos fuera de trazas de bucle.
- La intervención está calibrada para el modelo base Qwen/Qwen3.5-9B; aplicar el parche a otras variantes o checkpoints no está validado.
- No hay información sobre sesgos, idiomas soportados ni longitudes de contexto máximas en la model card.
- La evaluación se centra en benchmarks de razonamiento, matemáticas e instrucciones; no se han publicado resultados de seguridad, toxicidad ni robustez adversarial.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo hereda el comportamiento del base en dominios no evaluados.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo es una publicación de investigación con 171 descargas y 1 like, sin validación comunitaria amplia.
- Los resultados de benchmarks provienen del propio autor y de su suite de evaluación; no hay replicación independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/ashishshroti14/Qwen3.5-9B-WSP
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Nota de investigación (Weight Surgeon & Hybrid DeltaNet L26 Audit): https://ashishshroti14.github.io/notes/weight-surgeon/
- Código: https://github.com/ashishshroti14/weight-surgeon
- Portfolio del autor: https://ashishshroti14.github.io

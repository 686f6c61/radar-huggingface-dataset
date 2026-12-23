# ashishshroti14/Qwen3.5-4B-WSP

## Resumen

Qwen3.5-4B-WSP es un modelo derivado de Qwen/Qwen3.5-4B desarrollado por el usuario ashishshroti14, que aplica una técnica de programación en el espacio de pesos (Weight-Space Programming, WSP) sin gradientes para corregir una patología de bucle de razonamiento/repetíción en decodificación voraz. La intervención modifica únicamente 491.520 de los 4.539.265.536 parámetros del modelo base (0,0108%), sin retropropagación, sin ajuste fino y sin RL, mediante la técnica `col_steer_think` sobre las capas 23, 26 y 27 (solo `mlp.down_proj.weight`).

El modelo conserva la arquitectura híbrida Gated DeltaNet + Full Attention de Qwen 3.5 y su pipeline image-text-to-text, con 4.659.865.088 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 9,3 GB. Su relevancia radica en que demuestra que una edición quirúrgica mínima del espacio de pesos puede mejorar sustancialmente el rendimiento en razonamiento matemático (GSM8K +11,60 puntos, MATH-500 +22,80 puntos) y reducir drásticamente los truncamientos por repetición, sin necesidad de penalizaciones de repetición en tiempo de inferencia.

La ficha se basa en la información pública del repositorio de Hugging Face y de la model card del autor; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + Full Attention (familia Qwen 3.5) |
| Parametros totales | 4.659.865.088 (metadatos Hub); 4.539.265.536 según model card |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8, NF4 4-bit (BitsAndBytes), W4A16-RTN 4-bit (evaluados en la auditoría de cuantización) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); compatible con vLLM, SGLang y llama.cpp |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 9,3 GB |
| Descargas | 244 |
| Likes | 0 |
| Fecha de creacion | 2026-11-24 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer híbrido que combina capas de atención lineal Gated DeltaNet con capas de Full Attention. La intervención WSP se inspira en Takehi et al. (MIT CSAIL, noviembre de 2026), "Sparks of Weight-Space Programming", y se extiende a la familia densa híbrida Gated DeltaNet + Full Attention de Qwen 3.5.

La técnica aplicada es `col_steer_think`: diagnóstico contrastivo en el residual stream dentro de las etiquetas think (sin gradientes) y steering condicional de columnas en `mlp.down_proj` con SwiGLU. Se editan las capas 23, 26 y 27, con 64 columnas modificadas por capa seleccionadas mediante `z_diff`. Hiperparámetros: `alpha=1.5`, `think_weight=1.0`, `vec_source=resid_loop_dir`. En total se modifican 491.520 parámetros (0,0108%). No hubo entrenamiento ni ajuste fino: la corrección es puramente de espacio de pesos. Se incluyen artefactos de reproducibilidad: `wsp_patch.pt`, `wsp_patch_summary.json` y `eval_results.json`.

La model card advierte de una lección arquitectónica: en modelos híbridos Gated DeltaNet + Full Attention, las ediciones quirúrgicas sin gradientes deben restringirse a capas Full Attention si se requiere despliegue en 4 bits, ya que en este modelo se editó también una capa Gated DeltaNet (L26).

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think).
- Razonamiento matemático (GSM8K, MATH-500) con mejora sustancial frente al base.
- Seguimiento de instrucciones (IFEval) con generalización zero-shot out-of-distribution.
- Mitigación de bucles de repetición en decodificación voraz (`temperature=0`, `presence_penalty=0.0`).
- Capacidad image-text-to-text heredada del pipeline del modelo base (no se detalla en la model card).
- Compatibilidad con vLLM, transformers, SGLang y llama.cpp como reemplazo directo del base.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.

## Casos de uso

- Razonamiento matemático en producción: el modelo reduce el truncamiento en GSM8K del 48,98% al 13,34% y en MATH-500 del 76,20% al 35,20%, lo que permite usarlo en pipelines de resolución de problemas con `max_tokens` acotado y sin penalizaciones de repetición.
- Evaluación de modelos con decodificación voraz: al funcionar limpiamente con `temperature=0` y `presence_penalty=0.0`, es adecuado para benchmarks reproducibles y comparaciones deterministas donde el base entra en bucle.
- Seguimiento de instrucciones estrictas: las mejoras en IFEval (prompt-strict +12,38 puntos, inst-strict +12,59 puntos) lo hacen útil en tareas de formato y restricciones de salida sin necesidad de prompts adicionales.
- Investigación en interpretabilidad mecanicista: los artefactos `wsp_patch.pt` y el escáner `weight-forensics` permiten reproducir y detectar ediciones de baja magnitud, útil para estudiar cómo se codifica el comportamiento de razonamiento en pesos.
- Despliegue como reemplazo directo en vLLM: al ser compatible con vLLM en BF16 o FP8, puede sustituir a Qwen/Qwen3.5-4B en servicios existentes sin cambios de API ni penalizaciones de repetición.
- Auditoría de cuantización: la model card proporciona datos comparativos BF16/FP8/NF4/W4A16 que sirven para decidir el formato de despliegue en entornos con restricciones de memoria.

## Benchmarks y rendimiento

Evaluación completa en held-out, greedy `temp=0`, `presence_penalty=0.0`, `max_tokens=4096`:

| Benchmark | Split | Qwen3.5-4B (Base) | Qwen3.5-4B-WSP | Delta |
|---|---|---|---|---|
| GSM8K | Test completo (n=1319) | 62,55% | 74,15% | +11,60 pts |
| MATH-500 | Test completo (n=500) | 36,80% | 59,60% | +22,80 pts |
| IFEval (Prompt-Strict) | Completo (n=541, zero-shot OOD) | 39,56% | 51,94% | +12,38 pts |
| IFEval (Inst-Strict) | Completo (n=541, zero-shot OOD) | 45,68% | 58,27% | +12,59 pts |

Eficiencia y mitigación de bucles:

| Metrica | Base | WSP-Patched |
|---|---|---|
| GSM8K truncamiento (`finish_reason=length`) | 48,98% | 13,34% |
| GSM8K tokens de salida medios | 2789,0 | 1092,7 |
| MATH-500 truncamiento | 76,20% | 35,20% |
| MATH-500 tasa de cierre de etiqueta think | 25,40% | 87,20% |
| IFEval truncamiento | 69,13% | 48,24% |

Auditoría de integridad de cuantización (vLLM, greedy `temp=0`, `max_tokens=4096`, GSM8K n=300 y MATH-500 n=200):

| Precision | GSM8K Base -> WSP | Lift GSM8K | MATH-500 Base -> WSP | Lift MATH-500 | Cierre etiqueta think (GSM8K) |
|---|---|---|---|---|---|
| BF16 (recomendado) | 63,3% -> 74,0% | +10,7 pts | 43,0% -> 64,5% | +21,5 pts | 53,0% -> 98,7% |
| FP8 (recomendado) | 66,0% -> 70,3% | +4,3 pts | 44,5% -> 64,0% | +19,5 pts | 52,0% -> 99,3% |
| NF4 4-bit (BitsAndBytes) | 66,0% -> 65,7% | -0,3 pts | 39,5% -> 58,5% | +19,0 pts | 51,0% -> 98,7% |
| W4A16-RTN 4-bit (evitar) | 63,0% -> 50,3% | -12,7 pts | 34,0% -> 46,0% | +12,0 pts | 52,7% -> 98,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4,66 mil millones de parámetros, en BF16 se requiere aproximadamente el doble en GB del número de parámetros (no confirmado en la model card); en FP8 y 4 bits, aproximadamente la mitad y un cuarto respectivamente.
- GPU recomendadas: no disponible. El modelo se ha evaluado con vLLM en BF16, FP8, NF4 y W4A16-RTN.
- Compatibilidad con GPU de consumo: no disponible explícitamente; el tamaño de 4,66B sugiere viabilidad en GPUs de consumo con cuantización, pero la model card no lo confirma.
- Opciones de despliegue: vLLM, transformers, SGLang y llama.cpp (reemplazo directo de Qwen/Qwen3.5-4B).
- Latencia y throughput: no disponible. Se documenta reducción de tokens de salida medios en GSM8K de 2789,0 a 1092,7, lo que implica menor coste de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 4,54B (model card) | No disponible | 62,55% | 36,80% | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-WSP | 4,66B (Hub) | No disponible | 74,15% | 59,60% | Apache 2.0 | Hugging Face |
| Otras variantes WSP de la misma familia (0.8B, 2B, 9B) | No disponible | No disponible | No disponible | No disponible | Apache 2.0 (presumible) | No disponible |

Comparativa con modelos de otros autores de tamaño similar: no disponible en la información proporcionada.

## Limitaciones y advertencias

- En cuantización 4-bit (W4A16-RTN) sobre GSM8K, la precisión empeora -12,7 puntos frente al base por repetición tras el cierre de la etiqueta think. La model card recomienda usar BF16 o FP8 y evitar 4-bit RTN ingenuo.
- La edición incluye una capa Gated DeltaNet (L26), lo que según la propia model card compromete la robustez ante cuantización 4-bit; las variantes 0.8B, 2B y 9B editan solo capas Full Attention.
- La corrección se valida en decodificación voraz; no se documenta comportamiento con muestreo estocástico ni con penalizaciones de repetición activas.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma en la información disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Modelo de investigación con 244 descargas y 0 likes; no se documenta soporte ni mantenimiento continuado.
- Los datos de parámetros totales difieren entre metadatos del Hub (4.659.865.088) y la model card (4.539.265.536); conviene verificar antes de planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/ashishshroti14/Qwen3.5-4B-WSP
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Nota de investigación (Weight Surgeon & Hybrid DeltaNet L26 Audit): https://ashishshroti14.github.io/notes/weight-surgeon/
- Código (Weight Surgery & 4-Bit Quantization): https://github.com/ashishshroti14/weight-surgeon
- Escáner de forenses de pesos: https://github.com/ashishshroti14/weight-forensics
- Portfolio del autor: https://ashishshroti14.github.io

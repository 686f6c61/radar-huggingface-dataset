# ashishshroti14/Qwen3.5-2B-WSP

## Resumen

Qwen3.5-2B-WSP es una edición quirúrgica del modelo Qwen/Qwen3.5-2B publicada por el usuario ashishshroti14 en Hugging Face. No es un fine-tuning ni un modelo entrenado desde cero: es una intervención de "programación en el espacio de pesos" (Weight-Space Programming, WSP) que modifica únicamente 262.144 de los 2.213.241.664 parámetros del modelo base (un 0,0118%), sin retropropagación, sin ajuste fino y sin RL.

El objetivo declarado es corregir una patología de bucle de razonamiento y repetición en decodificación greedy del modelo base: el autor reporta mejoras muy grandes en tareas de matemáticas y seguimiento de instrucciones (por ejemplo, GSM8K de 35,86% a 78,17% y MATH-500 de 19,40% a 61,40%), además de una reducción drástica de truncamientos por longitud. El modelo conserva la arquitectura, el contexto y la licencia Apache 2.0 del base, y se presenta como reemplazo directo en vLLM, transformers, SGLang o llama.cpp.

Es relevante ahora porque propone una alternativa de bajo coste computacional al ajuste fino o al RL para corregir comportamientos patológicos en modelos de razonamiento pequeños, con artefactos de reproducibilidad incluidos y auditorías de cuantización en BF16, FP8, NF4 y W4A16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + Full Attention (familia Qwen 3.5), según la model card |
| Parametros totales | 2.274.069.824 (metadatos del Hub); la model card cita 2.213.241.664 como denominador del cálculo de edición |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la evaluación usa ventanas de 4k y 8k tokens) |
| Tipos de cuantizacion | BF16, FP8, NF4 4-bit (BitsAndBytes), W4A16-RTN 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen3.5-2B, descrita en la model card como un transformer denso híbrido que combina capas Gated DeltaNet con capas de atención completa. La intervención WSP actúa solo sobre las capas de atención completa 15 y 19, concretamente sobre `mlp.down_proj.weight`, modificando 64 columnas por capa seleccionadas mediante un criterio `z_diff`.

El método se denomina `col_steer_think`: un diagnóstico contrastivo en el residual stream dentro de las etiquetas think, seguido de un direccionamiento condicional de columnas en el SwiGLU `mlp.down_proj`. Los hiperparámetros reportados son `alpha=1.5`, `think_weight=0.5` y `vec_source=resid_loop_dir`. No hay entrenamiento con gradientes: no se usó backpropagation, ni fine-tuning, ni RL. El autor cita como inspiración el trabajo de Takehi et al. (MIT CSAIL, noviembre de 2026) "Sparks of Weight-Space Programming" y lo extiende a la familia Qwen 3.5.

Se incluyen artefactos de reproducibilidad: `wsp_patch.pt` (direcciones extraídas y puntuaciones de columnas), `wsp_patch_summary.json`, `eval_results.json`, `eval_harder_results.json` y `quant_audit_results.json`.

## Capacidades

- Generación de texto y razonamiento en modo thinking y no-thinking (`enable_thinking=False`).
- Razonamiento matemático: mejoras sustanciales en GSM8K, MATH-500 y AIME 2024+2025 respecto al base.
- Seguimiento de instrucciones: evaluado con IFEval en modo prompt-strict e instruction-strict.
- Generación de código en Python: evaluado con HumanEval pass@1.
- Conocimiento científico y multidisciplinar: evaluado con GPQA Diamond y MMLU-Pro (14 dominios).
- Mitigación de bucles de repetición y truncamientos en decodificación greedy.
- Pipeline declarado `image-text-to-text`, aunque la model card no detalla capacidades de visión específicas del parche.
- Compatibilidad con tool calling, agentes o modo visión: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático en producción educativa: el modelo eleva GSM8K de 35,86% a 78,17% y MATH-500 de 19,40% a 61,40% con decodificación greedy, lo que lo hace viable para tutores automáticos de problemas de primaria y secundaria sin necesidad de muestreo avanzado.
- Generación de código asistida en pipelines de CI: HumanEval pass@1 sube de 53,66% a 56,71% con un 45% menos de tokens generados (2189 a 1505), reduciendo coste y latencia en tareas de autocompletado o generación de tests.
- Evaluación de instrucciones complejas: IFEval prompt-strict pasa de 15,34% a 51,94% en zero-shot fuera de distribución, útil para sistemas que deben cumplir formatos estrictos (JSON, listas, restricciones de longitud).
- Despliegue local en GPU de consumo con cuantización FP8 o NF4: la auditoría muestra que FP8 rinde mejor que BF16 en la mitad de VRAM (78,7% GSM8K), adecuado para estaciones de trabajo con RTX 4090 o similares.
- Servicio de razonamiento con latencia controlada: la reducción de truncamientos en GSM8K (80,74% a 11,14%) y de tokens medios (3578,6 a 1608,5) permite servir más peticiones por segundo en vLLM o SGLang.
- Investigación en interpretabilidad mecanicista: los artefactos `wsp_patch.pt` y los scripts del repositorio permiten reproducir el diagnóstico y estudiar cómo unas pocas columnas de un MLP controlan el cierre de las etiquetas think.
- Auditoría de robustez a cuantización: útil como caso de estudio de cómo un parche de bajo rango protege frente al colapso en 4 bits (W4A16-RTN pasa de 3,3% a 40,0% en GSM8K).

## Benchmarks y rendimiento

Evaluación completa con decodificación greedy (`temp=0`, `presence_penalty=0.0`, `max_tokens=4096`):

| Benchmark | Split | Base | WSP | Delta |
|---|---|---|---|---|
| GSM8K | Test completo (n=1319) | 35,86% | 78,17% | +42,31 pts |
| MATH-500 | Test completo (n=500) | 19,40% | 61,40% | +42,00 pts |
| IFEval (Prompt-Strict) | n=541, OOD zero-shot | 15,34% | 51,94% | +36,60 pts |
| IFEval (Inst-Strict) | n=541, OOD zero-shot | 25,42% | 58,87% | +33,45 pts |

Impacto en eficiencia y mitigación de bucles:

| Métrica | Base | WSP |
|---|---|---|
| GSM8K truncamiento (`finish_reason=length`) | 80,74% | 11,14% |
| GSM8K tokens medios de salida | 3578,6 | 1608,5 |
| MATH-500 truncamiento | 91,20% | 32,00% |
| MATH-500 tasa de cierre de etiquetas think | 9,40% | 92,40% |
| IFEval truncamiento | 95,75% | 44,18% |

Pruebas adicionales fuera de distribución y con muestreo oficial de Qwen (`temperature=0.6, top_p=0.95, top_k=20, presence_penalty=1.5`):

| Benchmark | Modo | Base | WSP | Delta | Tokens medios |
|---|---|---|---|---|---|
| MATH-500 (n=500) | Muestreo oficial (8k) | 42,40% | 71,60% | +29,20 pts | 6663 -> 3555 |
| AIME 2024+2025 (n=60) | Muestreo oficial (8k) | 0,00% | 16,67% | +16,67 pts | 8192 -> 7478 |
| AIME 2024+2025 (n=60) | Greedy (8k) | 0,00% | 15,00% | +15,00 pts | 8192 -> 7512 |
| GPQA Diamond (n=198) | Greedy (8k) | 18,69% | 28,28% | +9,59 pts | 8192 -> 6945 |
| MMLU-Pro (n=420) | Thinking, greedy (4k) | 36,67% | 45,48% | +8,81 pts | 4041 -> 2460 |
| MMLU-Pro (n=420) | Non-thinking | 22,14% | 23,33% | +1,19 pts | 495 -> 489 |
| HumanEval (n=164) | Greedy (4k) | 53,66% | 56,71% | +3,05 pts | 2189 -> 1505 |

Auditoría de cuantización (vLLM, greedy, `max_tokens=4096`, GSM8K n=300, MATH-500 n=200):

| Precisión | GSM8K Base -> WSP | Lift | MATH-500 Base -> WSP | Lift |
|---|---|---|---|---|
| BF16 | 39,3% -> 78,0% | +38,7 pts | 26,5% -> 59,5% | +33,0 pts |
| FP8 | 35,3% -> 78,7% | +43,3 pts | 26,5% -> 62,5% | +36,0 pts |
| NF4 4-bit | 33,3% -> 68,3% | +35,0 pts | 23,5% -> 52,5% | +29,0 pts |
| W4A16-RTN 4-bit | 3,3% -> 40,0% | +36,7 pts | 1,5% -> 30,0% | +28,5 pts |

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 4,5 GB de pesos (2,27B parámetros x 2 bytes) más overhead de activaciones y KV cache; el repositorio ocupa 4,6 GB.
- VRAM estimada en FP8: aproximadamente la mitad, alrededor de 2,3 GB de pesos; el autor la recomienda como opción local por rendir mejor que BF16.
- VRAM estimada en NF4 4-bit: en torno a 1,2-1,5 GB de pesos, apta para GPU de consumo de gama media.
- GPU recomendadas: el autor no publica lista explícita; por tamaño, cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y en GPUs de datacenter como A100, H100 o L40S sin problemas.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más en BF16 y desde 4 GB en cuantización 4-bit.
- Opciones de despliegue: vLLM, transformers, SGLang y llama.cpp, según indica la model card; la auditoría de cuantización se realizó con vLLM.
- Latencia y throughput: no se publican cifras absolutas. Se reportan mejoras relativas de tokens generados: MATH-500 con muestreo oficial 1,87x más rápido (6663 a 3555 tokens), MMLU-Pro 1,64x más rápido (4041 a 2460) y HumanEval 1,45x más rápido (2189 a 1505).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B (base) | 2,27B | no disponible | 35,86% | 19,40% | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-WSP | 2,27B (0,0118% editado) | no disponible | 78,17% | 61,40% | Apache 2.0 | Hugging Face |
| Alternativas de ~2B con razonamiento | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es frente al propio Qwen/Qwen3.5-2B, ya que el parche se presenta como reemplazo directo. No se han proporcionado datos de otros modelos de tamaño comparable para esta ficha.

## Limitaciones y advertencias

- Modelo de investigación con 104 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados reportados.
- Las métricas proceden exclusivamente de la model card del autor; no se han replicado por terceros en la información disponible.
- El pipeline declarado es `image-text-to-text`, pero no se documentan capacidades de visión ni evaluación multimodal; conviene verificar antes de usar en tareas de imagen.
- Los idiomas soportados no están declarados; el comportamiento multilingüe no está evaluado.
- La evaluación se centra en decodificación greedy y en los ajustes de muestreo oficiales de Qwen; no hay datos sobre otros regímenes de decodificación.
- El parche actúa solo sobre dos capas (15 y 19); su efecto en dominios distintos de matemáticas, código e instrucciones es limitado (MMLU-Pro no-thinking solo mejora +1,19 pts).
- Riesgo de alucinación no evaluado de forma específica en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B debe cumplir su propia licencia y términos.
- Aunque el autor reporta mejoras en W4A16-RTN, el rendimiento absoluto en esa cuantización sigue siendo bajo (40,0% GSM8K); no se recomienda para producción en 4 bits agresivos.
- No se publican datos de sesgos, seguridad ni filtrado de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashishshroti14/Qwen3.5-2B-WSP
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Nota de investigación (Weight Surgeon & Hybrid DeltaNet L26 Audit): https://ashishshroti14.github.io/notes/weight-surgeon/
- Código en GitHub: https://github.com/ashishshroti14/weight-surgeon
- Portfolio del autor: https://ashishshroti14.github.io

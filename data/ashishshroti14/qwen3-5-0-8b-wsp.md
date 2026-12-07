# ashishshroti14/Qwen3.5-0.8B-WSP

## Resumen

Qwen3.5-0.8B-WSP es una intervención quirúrgica sobre el modelo denso Qwen/Qwen3.5-0.8B, publicada por el desarrollador independiente ashishshroti14. No se trata de un fine-tuning ni de un reentrenamiento: es una modificación directa del espacio de pesos (Weight-Space Programming, WSP) que altera únicamente 131.072 de los 852.985.920 parámetros del modelo base (un 0,0154%), sin retropropagación, sin ajuste fino y sin RL. El objetivo declarado es corregir la patología de bucle de razonamiento y repetición que el modelo base presenta en decodificación greedy.

La intervención se inspira en el trabajo "Sparks of Weight-Space Programming" (Takehi et al., MIT CSAIL, noviembre de 2026) y se extiende a la familia híbrida Gated DeltaNet + Full Attention de Qwen 3.5. El modelo conserva la arquitectura y el pipeline image-text-to-text del original, por lo que mantiene sus capacidades multimodales de entrada, pero el foco del autor está en el razonamiento textual y la mitigación de bucles.

Su relevancia práctica es doble: por un lado, demuestra que ediciones de magnitud ínfima en capas concretas pueden producir mejoras de decenas de puntos en benchmarks de matemáticas e instrucciones; por otro, ofrece un caso reproducible de auditoría de integridad bajo cuantización (BF16, FP8, NF4 y W4A16-RTN). El repositorio incluye artefactos de reproducibilidad (wsp_patch.pt, wsp_patch_summary.json, eval_results.json) y código de cirugía de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido Gated DeltaNet + Full Attention (familia Qwen 3.5), multimodal image-text-to-text |
| Parametros totales | 873.438.784 (según safetensors); 852.985.920 según la model card |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8, NF4 4-bit (BitsAndBytes), W4A16-RTN 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B base: un transformer denso que combina capas de atención lineal Gated DeltaNet con capas de atención completa (Full Attention). Sobre esa base, la intervención WSP aplica un método denominado `col_steer_signed`, que consiste en un diagnóstico contrastivo zero-gradient del residual stream dentro de las etiquetas think, seguido de un steering condicional de columnas en la matriz `mlp.down_proj` (SwiGLU). Las capas objetivo son la 15 y la 19, ambas de atención completa, y en cada una se modifican 64 columnas seleccionadas por el criterio `z_excess`.

Los hiperparámetros declarados son alpha=0.6, think_weight=1.2 y vec_source=resid_loop_dir. No hubo entrenamiento en el sentido convencional: no se usaron tokens de entrenamiento, ni RLHF, ni DPO, ni ajuste fino supervisado. La edición se limita a 131.072 parámetros (0,0154% del total) y el autor incluye artefactos para reproducir la dirección extraída y las puntuaciones por columna. La innovación técnica destacable es precisamente la metodología: reparación de comportamiento (cierre de bucles de razonamiento) mediante cirugía de pesos sin gradientes, verificada además bajo cuatro precisiones distintas.

## Capacidades

- Generación de texto y razonamiento multi-paso, con especial mejora en la finalización correcta de cadenas de pensamiento (cierre de etiquetas think).
- Razonamiento matemático: resolución de problemas aritméticos y de competición (GSM8K, MATH-500) con tasas de acierto muy superiores al base.
- Seguimiento de instrucciones verificables (IFEval), incluyendo generalización zero-shot fuera de distribución.
- Entrada multimodal image-text-to-text, heredada del modelo base Qwen3.5-0.8B.
- Compatibilidad con tool calling y function calling según las capacidades del modelo base (no detalladas en la model card).
- Despliegue como reemplazo directo en vLLM, transformers, SGLang y llama.cpp.
- Funcionamiento limpio en decodificación greedy estándar (temperature=0, presence_penalty=0) sin trucos de penalización en inferencia.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Razonamiento matemático en producción educativa: el modelo resuelve problemas de GSM8K con un 53,68% de acierto (frente al 12,36% del base), lo que lo hace viable para tutores automáticos de aritmética y álgebra básica donde el modelo original fallaba por bucles.
- Evaluación de agentes con cadenas de pensamiento largas: la tasa de cierre de etiquetas think sube del 0,60% al 92,40% en MATH-500, lo que permite pipelines de agentes que dependen de fases de razonamiento delimitadas y no se quedan colgados.
- Generación de código y prompts en CI/CD con instrucciones estrictas: el 48,20% en IFEval Inst-Strict permite usar el modelo para validar formatos de salida, plantillas y restricciones de longitud en herramientas internas.
- Despliegue en hardware de consumo: con 0,8B parámetros y cuantización NF4 o W4A16, cabe en GPUs de gama media y mantiene el 99,7-100% de cierre de razonamiento, adecuado para prototipos locales y estaciones de trabajo sin GPU de datacenter.
- Servicio de atención al cliente con respuestas acotadas: la reducción de tokens de salida en GSM8K (de 4089,1 a 2981,7 de media) y la caída de truncamientos (de 99,77% a 30,33%) disminuyen coste por consulta y latencia en despliegues vLLM.
- Investigación en interpretabilidad mecanicista: los artefactos wsp_patch.pt y el escáner weight-forensics permiten estudiar cómo direcciones concretas del residual stream controlan el cierre de bucles, útil para laboratorios que analizan circuitos internos.
- Auditoría de cuantización en pipelines MLOps: el modelo sirve como caso de prueba reproducible para verificar que una edición de pesos sobrevive a FP8, NF4 y W4A16-RTN antes de empaquetar modelos en producción.

## Benchmarks y rendimiento

Evaluación completa en held-out, decodificación greedy (temp=0, presence_penalty=0,0, max_tokens=4096):

| Benchmark | Split | Base | WSP | Delta |
|---|---|---|---|---|
| GSM8K | Test completo (n=1319) | 12,36% | 53,68% | +41,32 pts |
| MATH-500 | Test completo (n=500) | 6,20% | 28,00% | +21,80 pts |
| IFEval (Prompt-Strict) | Completo (n=541, zero-shot OOD) | 12,20% | 42,14% | +29,94 pts |
| IFEval (Inst-Strict) | Completo (n=541, zero-shot OOD) | 23,26% | 48,20% | +24,94 pts |

Impacto en eficiencia y mitigación de bucles:

| Métrica | Base | WSP |
|---|---|---|
| Truncamiento GSM8K (finish_reason=length) | 99,77% | 30,33% |
| Tokens de salida medios en GSM8K | 4089,1 | 2981,7 |
| Truncamiento MATH-500 | 99,40% | 67,40% |
| Tasa de cierre de etiquetas think en MATH-500 | 0,60% | 92,40% |
| Truncamiento IFEval | 99,45% | 32,90% |

Auditoría de integridad bajo cuantización (vLLM, greedy, max_tokens=4096, GSM8K n=300 y MATH-500 n=200):

| Precisión | GSM8K Base -> WSP | Lift GSM8K | MATH-500 Base -> WSP | Lift MATH-500 | Cierre think (GSM8K) |
|---|---|---|---|---|---|
| BF16 | 13,7% -> 56,3% | +42,7 pts | 10,0% -> 32,5% | +22,5 pts | 0,3% -> 98,3% |
| FP8 | 15,7% -> 50,3% | +34,7 pts | 9,0% -> 31,0% | +22,0 pts | 1,3% -> 97,3% |
| NF4 4-bit | 13,7% -> 39,0% | +25,3 pts | 4,0% -> 27,0% | +23,0 pts | 0,0% -> 100,0% |
| W4A16-RTN 4-bit | 4,7% -> 32,7% | +28,0 pts | 5,0% -> 18,5% | +13,5 pts | 0,0% -> 99,7% |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: en BF16, aproximadamente 1,7 GB de pesos (873M parámetros); en FP8, en torno a 0,9 GB; en NF4 o W4A16 4-bit, alrededor de 0,5 GB, más overhead de activaciones y caché KV.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas. Para FP8 se recomienda hardware con soporte nativo (H100, L40S) o vLLM con kernels adecuados.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4090 y GPUs integradas con suficiente memoria compartida en cuantización 4-bit.
- Opciones de despliegue: vLLM (recomendado, con dtype bfloat16 o FP8), transformers, SGLang y llama.cpp; también compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponibles de forma explícita; la reducción de tokens de salida medios (de 4089,1 a 2981,7 en GSM8K) implica una mejora indirecta de throughput y coste por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B-WSP | 873M (0,0154% editado) | No disponible | 53,68% | 28,00% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 873M | No disponible | 12,36% | 6,20% | Apache 2.0 | Hugging Face |
| Alternativas de ~1B con razonamiento | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría en la información proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- El modelo es una edición no oficial del Qwen3.5-0.8B; no está respaldado por el equipo de Qwen y su comportamiento puede divergir del original en tareas fuera de las evaluadas.
- La evaluación se centra en GSM8K, MATH-500 e IFEval; no hay datos sobre visión, tool calling, agentes o multilingüismo tras la edición, por lo que esas capacidades deben validarse empíricamente.
- Persisten truncamientos notables en MATH-500 (67,40%) e IFEval (32,90%), aunque muy inferiores a los del base; en problemas de matemáticas complejas el modelo aún puede no cerrar el razonamiento.
- Riesgo de alucinación inherente a un modelo de 0,8B; la mejora en seguimiento de instrucciones no elimina errores factuales.
- Idiomas soportados no documentados; el uso en castellano u otras lenguas requiere verificación previa.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-0.8B conviene revisar también los términos del modelo base.
- La metodología WSP es reciente (paper de noviembre de 2026) y su generalización a otros modelos o dominios no está validada de forma independiente.
- El número de descargas (67) y de likes (0) es bajo; no hay evidencia de adopción en producción ni de auditorías externas.
- La cifra de parámetros totales difiere entre safetensors (873.438.784) y la model card (852.985.920); conviene contrastar el checkpoint antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashishshroti14/Qwen3.5-0.8B-WSP
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Código de cirugía de pesos y cuantización: https://github.com/ashishshroti14/weight-surgeon
- Escáner de forensia de pesos: https://github.com/ashishshroti14/weight-forensics
- Paper de referencia (Takehi et al., MIT CSAIL, noviembre 2026): no disponible enlace directo en la información proporcionada.

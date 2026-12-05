# dellathefella/PauliDeltaNet-Qwen2.5-0.5B

## Resumen

PauliDeltaNet-Qwen2.5-0.5B es un modelo híbrido de destilación desarrollado por el usuario dellathefella a partir de Qwen/Qwen2.5-0.5B-Instruct. Sustituye parte de las capas de atención del transformer original por capas recurrentes lineales basadas en la regla delta (DeltaNet) y variantes con álgebra de Clifford, manteniendo las FFN SwiGLU inicializadas por el profesor. El objetivo es reducir el coste del estado recurrente y del KV cache preservando la calidad del modelo docente, que sirve como referencia de perplejidad.

El modelo se distribuye como una colección de checkpoints verificados en FP32 (no como un modelo unificado listo para `from_pretrained`), con variantes K=12 y K=6 según cuántas capas de atención se conservan y cuántas se reemplazan por capas recurrentes. La arquitectura base tiene 24 capas, hidden de 896 y vocabulario de 151936, heredados de Qwen2.5-0.5B-Instruct.

Es relevante para investigación en atención lineal y arquitecturas híbridas: documenta con detalle la atribución de componentes (DynamicOrthogonalRotor, CliffordLinear, PauliDeltaRuleBlock) y ofrece métricas de perplejidad, ratio frente al profesor, precisión de copia y resistencia a cuantización INT2/ternaria. No es un modelo pensado para producción directa, sino un artefacto experimental reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: capas de atención del profesor alternadas con capas recurrentes DeltaNet / CliffordDelta / Pauli delta-rule y FFN SwiGLU inicializadas por el profesor |
| Parametros totales | No disponible de forma explícita; hereda la configuración de Qwen2.5-0.5B-Instruct (modelo base de ~0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento con max_seq=2048; ratios medidos a 2048 y 8192 tokens |
| Tipos de cuantizacion | FP32 en los checkpoints publicados; se reportan resultados de PTQ INT4, INT2 y ternaria (1.58 bits) sobre variantes concretas |
| Idiomas soportados | No disponible |
| Licencia | other (el modelo base Qwen2.5-0.5B-Instruct es Apache-2.0; consultar su licencia para uso derivado) |
| Formato de pesos | safetensors (FP32, conversiones byte-exactas de los `.pt` verificados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct (24 capas, hidden 896, vocab 151936). En lugar de mantener todas las capas de self-attention, se seleccionan subconjuntos de capas que conservan la atención del profesor y el resto se reemplazan por capas recurrentes lineales. Hay tres familias de capas recurrentes: DeltaNet densa (GDN puro), CliffordDelta (con `CliffordLinear`) y `dense_rotor` (con `DynamicOrthogonalRotor`), además de una variante `pauli` basada en `PauliDeltaRuleBlock` con estado en Cl(3,0) ≅ M₂(ℂ). Los layouts publicados son K=12 con atención en `[0,1,2,3,8,15,16,17,20,21,22,23]`, K=6 con atención en `[0,1,8,16,17,23]` y K=6 L21 con atención en `[0,1,8,16,21,23]`.

El entrenamiento se divide en dos etapas. La etapa 0 (800 pasos) regresiona la salida de self-attention del profesor para cada capa reemplazada, con el objetivo de inicializar localmente los mixers recurrentes. La etapa 1 (500 pasos) destila de extremo a extremo con pérdida CE+KL en streaming. El profesor obtiene una perplejidad de 13.291 en WikiText-2 (secuencia 2048, 40 batches), que sirve como referencia. La atribución de componentes indica que `DynamicOrthogonalRotor` aporta mejoras en FP32, INT4 y 8K frente a GDN puro; `CliffordLinear` aporta compresión 8× en proyecciones y resiliencia a PTQ INT2/ternaria; y `PauliDeltaRuleBlock` reduce el estado recurrente 8× (14.336 vs 114.688 floats por capa) y mejora el seguimiento de estado no abeliano SU(2) (0.9887 vs 0.5065 de paridad a L=128).

## Capacidades

- Generación de texto autoregresiva heredada del modelo docente Qwen2.5-0.5B-Instruct, sujeta a la degradación medida en perplejidad.
- Razonamiento y conocimiento general en la medida en que lo retiene la destilación del profesor.
- Seguimiento de estado recurrente no abeliano (SU(2)) y tareas de copia/paridad, evaluadas explícitamente en la model card.
- Capacidad de operar con contexto extendido más allá de 2048 tokens, con ratios de perplejidad medidos a 8192.
- Resistencia a cuantización agresiva en las variantes CliffordDelta (INT2 y ternaria).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles de forma explícita; dependen del modelo base.

## Casos de uso

- Investigación en atención lineal e híbrida: comparar DeltaNet densa, CliffordDelta y `dense_rotor` bajo el mismo profesor y protocolo de destilación, usando los checkpoints K=12 y K=6 como puntos de referencia reproducibles.
- Estudio de compresión de estado recurrente: emplear la variante `pauli` para analizar el equilibrio entre estado 8× menor (57,3 KB vs 458,8 KB por capa) y perplejidad resultante.
- Evaluación de robustez a cuantización: usar los checkpoints CliffordDelta para medir PTQ INT2 (PPL 1679 frente a 4900–5648 de las variantes densas) y ternaria (113,7 frente a 115,7–116,2).
- Experimentos de destilación por etapas: reutilizar los checkpoints `stage0_*` como inicialización local de mixers en estudiantes inicializados por el profesor, con `qwen_hybrid.load_stage0`.
- Análisis de seguimiento de estado: reproducir las tareas de paridad SU(2) y S₃ documentadas para comparar `PauliDeltaRuleBlock` con alternativas densas.
- Prototipado de inferencia con KV cache reducido: la variante K=6 ofrece un ahorro de 4× en KV cache con un ratio de perplejidad de 1.450× a 2048 tokens, útil para estudiar despliegues con memoria limitada.
- Reproducibilidad académica: los checkpoints son conversiones byte-exactas (`maxdiff = 0.0`) de los `.pt` verificados, lo que facilita replicar los resultados de los runs `stage0`, `stage1_s0` y `stage1_v2`.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (secuencia 2048, 40 batches). Profesor: 13.291.

| Checkpoint | Variante | PPL | Ratio @2048 | Ratio @8192 |
|---|---|---:|---:|---:|
| `k12_s0_dense_rotor_best` | K=12 dense_rotor | 14.769 | 1.111× | 1.165× |
| `k12_s0_delta_best` | K=12 DeltaNet densa | 14.907 | 1.122× | 1.176× |
| `k12_s0_clifford_delta_best` | K=12 CliffordDelta | 16.620 | 1.250× | 1.308× |
| `k6_l21_s0_dense_rotor_best` | K=6 L21 dense_rotor | 19.267 | 1.450× | 1.528× |
| `k6_s0_delta_best` | K=6 DeltaNet densa | 19.964 | 1.502× | 1.590× |

Perplejidad zero-shot tras la etapa 0:

| Layout | FFN-only | Delta densa | dense_rotor | pauli |
|---|---:|---:|---:|---:|
| K=12 | 75.578 | 21.901 | 20.962 | 24.702 |
| K=6 old | 729.489 | 53.625 | 51.225 | 63.615 |
| K=6 L21 | 1584.820 | 53.120 | 50.208 | 69.339 |

Puntuación de la etapa 0 (19 capas): `dense_rotor` con nmse medio 0.33770, cos 0.83879 y R² 0.66230 (checkpoint 291,6 MB); `pauli` con nmse 0.37561, cos 0.80287 y R² 0.62439 (checkpoint 247,2 MB).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- No se proporcionan estimaciones de VRAM en la información disponible.
- El tamaño del repo es de 14,9 GB, correspondiente a la colección completa de checkpoints FP32; cada checkpoint individual es mucho menor (por ejemplo, 291,6 MB y 247,2 MB en etapa 0).
- GPU recomendadas: no disponible. Por el tamaño del modelo base (~0,5B parámetros), la inferencia en FP32 o FP16 es viable en GPUs consumer, pero no se documenta ninguna recomendación oficial.
- Cabe en GPU consumer: previsiblemente sí por el tamaño del modelo base, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama o TGI. La carga requiere los módulos propios `qwen_hybrid`, `blocks`, `clifford_layers`, `pauli_delta` y `engine` incluidos en `code/`, junto con `transformers.AutoConfig` y `safetensors.torch.load_file`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PauliDeltaNet-Qwen2.5-0.5B (K=12 dense_rotor) | ~0,5B (base) | 2048 entrenamiento; ratios a 8192 | 14.769 | other | Hugging Face (checkpoints) |
| Qwen2.5-0.5B-Instruct (profesor) | ~0,5B | 32768 (modelo base) | 13.291 | Apache-2.0 | Hugging Face |
| DeltaNet / GDN puro (K=12, mismo protocolo) | ~0,5B (base) | 2048 entrenamiento | 14.907 | no disponible | Checkpoint incluido en este repo |

No se dispone de datos de benchmarks estándar ni de comparaciones con otros modelos híbridos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo listo para `from_pretrained`: requiere los módulos personalizados de `code/` y la configuración manual de listas de capas de atención y delta.
- La perplejidad es superior a la del profesor en todas las variantes (ratio mínimo 1.111× a 2048 tokens en K=12 dense_rotor), por lo que la calidad generativa es inferior a la del modelo base.
- La variante K=6 degrada más la perplejidad (ratio 1.450× en el mejor caso) y la K=6 L21 empeora especialmente en la etapa 0 (PPL zero-shot 50.208 frente a 20.962 en K=12).
- La variante `pauli` tiene peor perplejidad que `dense_rotor` en todos los layouts, aunque ofrece un estado recurrente 8× menor.
- La licencia es `other`; el modelo base es Apache-2.0 y debe consultarse su licencia para uso derivado. No se aclaran restricciones de uso comercial.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas; deben asumirse los del modelo base Qwen2.5-0.5B-Instruct.
- El contexto de entrenamiento es de 2048 tokens; los ratios a 8192 se miden, pero no se garantiza un comportamiento fiable más allá del contexto entrenado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación externa de la comunidad.
- Los benchmarks publicados se limitan a perplejidad y métricas internas de destilación; no hay evaluación en tareas downstream estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dellathefella/PauliDeltaNet-Qwen2.5-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio `clifford-llm` (referenciado en la model card, sin URL directa): runs `stage0/`, `stage1_s0/`, `stage1_v2/`

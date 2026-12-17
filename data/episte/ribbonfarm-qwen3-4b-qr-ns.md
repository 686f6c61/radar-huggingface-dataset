# Episte/ribbonfarm-qwen3-4b-qr-ns

## Resumen

`Episte/ribbonfarm-qwen3-4b-qr-ns` es un artefacto de aprendizaje continuo (continual learning) que contiene deltas de pesos (`ΔW`) calculados mediante proyección QR en el espacio nulo (QR Null-Space) sobre el modelo base `Qwen/Qwen3-4B`. Lo desarrolla el usuario Episte y se entrena sobre el archivo de ensayos de Venkatesh Rao (Ribbonfarm) junto con pares de transferencia estructural entre dominios. El objetivo no es crear un modelo nuevo, sino demostrar una técnica que permite especializar un modelo en un estilo o dominio concreto minimizando la degradación de capacidades generales (olvido catastrófico).

El repositorio no redistribuye texto de los ensayos originales: solo incluye los ficheros de deltas en formato `safetensors`, manifiestos de evaluación y un resumen de resultados. Se ofrecen dos variantes: `arm_c2_qr_ns_deltas.safetensors` (transferencia entre dominios + SFT con QR-NS) y `arm_c_qr_ns_deltas.safetensors` (SFT directo sobre los ensayos con QR-NS). Ambas actúan sobre las capas 28–35 (`mlp.down_proj` y `self_attn.o_proj`) con rango 512.

La relevancia actual reside en que propone una alternativa práctica al fine-tuning clásico: en lugar de reentrenar todos los pesos, proyecta los deltas en el subespacio ortogonal a las activaciones del modelo base, reduciendo drásticamente la divergencia KL frente al modelo original (hasta 30,4× menor en la variante de transferencia) mientras mejora la perplejidad en el dominio objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B) con deltas QR-NS aplicados sobre capas 28–35 |
| Parametros totales | 4B (modelo base Qwen3-4B); los deltas cubren `mlp.down_proj` y `self_attn.o_proj` de las capas 28–35, rango 512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | No disponible; los deltas se aplican en `bfloat16` sobre el base |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (deltas aditivos, no pesos completos) |

## Arquitectura y entrenamiento

El artefacto no define una arquitectura propia: consiste en deltas de pesos aditivos (`ΔW`) pensados para sumarse a los parámetros de `Qwen/Qwen3-4B`. La técnica QR Null-Space proyecta el gradiente o delta de fine-tuning sobre el subespacio ortogonal a las activaciones del modelo base, de modo que las actualizaciones no interfieran con las direcciones de representación ya aprendidas. Los deltas se restringen a las capas 28–35 y a los módulos `mlp.down_proj` y `self_attn.o_proj` con rango 512, lo que reduce el número de parámetros modificados y limita el impacto sobre el comportamiento general.

El entrenamiento se realizó sobre el archivo de ensayos de Venkatesh Rao (Ribbonfarm) y sobre pares de transferencia estructural entre dominios. La variante `arm_c2` combina transferencia entre dominios con SFT QR-NS, mientras que `arm_c` aplica SFT QR-NS directamente sobre los ensayos. El número exacto de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no se detallan en la información disponible. Como innovación destacable, el autor reporta una reducción de la divergencia KL frente al base de 30,4× (variante `arm_c2`) y 9,4× (variante `arm_c`) respecto a un SFT sin proyectar, además de una mejora de perplejidad fuera de dominio (OOS) en Ribbonfarm de 20,29 a 16,71 y 14,08 respectivamente.

## Capacidades

- Generación de texto en inglés con el estilo y vocabulario de los ensayos de Ribbonfarm.
- Transferencia de estilo y estructura conceptual entre dominios (variante `arm_c2`).
- Aprendizaje continuo con retención de capacidades generales gracias a la proyección en espacio nulo.
- Evaluación de retención mediante KL frente al modelo base en WikiText-50.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información proporcionada.
- Capacidades multilingües: no disponibles; el modelo está etiquetado únicamente como inglés.

## Casos de uso

- Especialización de estilo editorial: aplicar `arm_c_qr_ns_deltas.safetensors` sobre Qwen3-4B para generar textos con la voz y estructura argumental de los ensayos de Ribbonfarm sin reentrenar el modelo completo, manteniendo el rendimiento general gracias a la proyección QR-NS.
- Investigación en aprendizaje continuo: usar los deltas y los manifiestos como referencia reproducible para comparar QR-NS frente a SFT clásico en métricas de retención (KL en WikiText-50) y adaptación (perplejidad OOS en Ribbonfarm).
- Transferencia entre dominios: emplear `arm_c2` para trasladar estructura conceptual de un corpus a otro dominio, útil en experimentos de adaptación de estilo con bajo coste computacional.
- Evaluación de olvido catastrófico: integrar los deltas en un pipeline de evaluación que mida la deriva KL frente al base antes y después de aplicar la actualización, como test de regresión de capacidades.
- Prototipado de modelos de nicho: generar variantes estilísticas de Qwen3-4B para demos o experimentos de escritura asistida, aplicando los deltas en `bfloat16` sobre el modelo base con `transformers`.
- Estudio de métodos de proyección de gradientes: reutilizar el código y los manifiestos del repositorio `patelshaan/ribbonfarm-corpus` para reproducir la proyección QR-NS en otros modelos y corpus.

## Benchmarks y rendimiento

| Metrica | Base Qwen3-4B | `arm_c2` (transfer + QR-NS SFT) | `arm_c` (raw essays QR-NS SFT) |
|---|---:|---:|---:|
| OOS Ribbonfarm PPL | 20,29 | 16,71 | 14,08 |
| WikiText-50 KL vs Base | — | 0,0076 (30,4× menor que SFT sin proyectar, 0,2304) | 0,0343 (9,4× menor que SFT sin proyectar, 0,3229) |
| EB-MDL Gate | — | KEEP (LCB = +0,051) | KEEP (LCB = +0,215) |
| Transferencia entre dominios (25 prompts, clusters conceptuales) | — | 1,16 → 3,04 | — |

El autor reporta además, para el experimento complementario con el profesor `Qwen/Qwen3-30B-A3B`, una reducción de KL de 33,7× y un 61,5% de victorias en juicio ciego frente al base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de deltas sobre Qwen3-4B, los requisitos son los del modelo base. En `bfloat16` (≈8 GB de pesos) se recomienda al menos 10–12 GB de VRAM; en cuantización de 4 bits (no documentada en el repo) podría caber en 4–6 GB.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en `bfloat16`; GPUs consumer de 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080) para el modelo base en precisión reducida.
- Cabe en GPU consumer: sí, en GPUs con 12 GB o más en `bfloat16`; en cuantizaciones menores, en GPUs de 6–8 GB.
- Opciones de despliegue: `transformers` con `safetensors` (método documentado por el autor); vLLM, llama.cpp, Ollama o TGI no están documentados para estos deltas, aunque podrían aplicarse tras fusionar los deltas con el base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Episte/ribbonfarm-qwen3-4b-qr-ns` | 4B (deltas sobre Qwen3-4B) | No disponible | Deltas QR-NS para estilo Ribbonfarm | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| `Qwen/Qwen3-4B` (base) | 4B | No disponible en esta ficha | Modelo generalista | Apache 2.0 | Hugging Face |
| SFT sin proyectar sobre Qwen3-4B (referencia del autor) | 4B | No disponible | Fine-tuning clásico | No aplica como artefacto publicado | No disponible como modelo separado |
| `Qwen/Qwen3-30B-A3B` (profesor en el experimento) | 30B totales / 3B activos (MoE) | No disponible en esta ficha | Modelo generalista de mayor escala | Apache 2.0 | Hugging Face |

La comparativa directa más relevante es frente al SFT sin proyección QR-NS: el autor reporta reducciones de KL de 30,4× y 9,4×, lo que sitúa a estos deltas como una alternativa de bajo coste frente al fine-tuning convencional.

## Limitaciones y advertencias

- Artefacto de investigación no comercial: el autor lo describe explícitamente como "non-commercial continual-learning and conceptual-transfer research artifact".
- Los ensayos originales pertenecen a Venkatesh Rao / Ribbonfarm; el repositorio no redistribuye texto, pero el uso del estilo derivado puede tener implicaciones de atribución.
- Solo inglés: el modelo está etiquetado únicamente como `en`.
- Los deltas deben aplicarse sobre la versión exacta de `Qwen/Qwen3-4B`; cualquier cambio en el modelo base o en la precisión puede invalidar la proyección QR-NS.
- Riesgo de alucinación: no se documenta evaluación de fidelidad factual; el foco del entrenamiento es estilo y transferencia conceptual.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 en el repositorio, pero el aviso de no comercial del autor debe respetarse para el uso del artefacto.
- Repositorio con 0 descargas y 1 like: no hay evidencia de validación comunitaria ni de uso en producción.
- Los deltas cubren solo las capas 28–35 y dos módulos; capacidades que dependan de otras capas no se ven modificadas, pero tampoco se garantiza que la proyección elimine todo el olvido catastrófico.

## Enlaces

- Hugging Face: https://huggingface.co/Episte/ribbonfarm-qwen3-4b-qr-ns
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Corpus Ribbonfarm: https://www.ribbonfarm.com/
- Código de entrenamiento y evaluación: https://github.com/patelshaan/patelshaan/tree/main/ribbonfarm-corpus
- Modelo profesor mencionado: https://huggingface.co/Qwen/Qwen3-30B-A3B

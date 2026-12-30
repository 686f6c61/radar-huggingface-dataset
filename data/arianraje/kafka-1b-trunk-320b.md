# arianraje/kafka-1b-trunk-320b

## Resumen

`arianraje/kafka-1b-trunk-320b` es un repositorio de investigación publicado por el usuario arianraje que contiene checkpoints reanudables y ramificables de un proceso de preentrenamiento denominado `kafka-1b-trunk-0B-to-320B`. No es un modelo final ajustado para instrucciones, sino un artefacto de entrenamiento: estado completo en FP32 (pesos maestros, momentos de AdamW, paso global, tokens vistos y estados RNG por rango) más pesos de inferencia en BF16 exportables en safetensors. La arquitectura es un transformer denso bautizado como `ArchConv-400M`, con 1.101 millones de parámetros totales (1.013 millones no-embedding) y una ventana de entrenamiento planificada de 320.000 millones de tokens sobre Dolma-3.

El interés actual del repositorio es de tipo metodológico: documenta un esquema de reanudación determinista entre clústeres (manifiesto de shards estratificado de Dolma-3, sumas SHA-256 y configuración de entrenamiento) y un plan de ramificación para experimentos de "looped transformer" y cirugía GQA (`Kafka_Mitosis`). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye pipeline, idiomas declarados ni resultados de evaluación publicados en la información disponible.

Por tanto, esta ficha debe leerse como una descripción de un artefacto de preentrenamiento en fase temprana de publicación, no como una recomendación de despliegue en producción: carece de benchmarks, de model card de uso, de plantilla de chat y de confirmación de que el estado de 320.000 millones de tokens esté efectivamente disponible o validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`ArchConv-400M`): 24 capas en disposición 8+8+8, `d=1024`, Wide-Q GQA con 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`), SwiGLU con dimensión intermedia 3328, Peri-LN y QK-Norm compartida por cabeza, RoPE con `theta=500k` |
| Parametros totales | 1.101.184.768 (1,10 B) segun `param_counts.total` del run metadata |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita; el run metadata declara `s_eff = 2684.36` y `global_batch_tokens = 1.048.576`, sin longitud de secuencia por muestra confirmada |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos BF16 para inferencia y estado FP32 para reanudacion) |
| Idiomas soportados | No disponible (no se declara en los metadatos de Hugging Face ni en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (BF16) en `checkpoints/full_<tokens>M/` y `checkpoints/weights_<tokens>M/`; `full_state.pt` (PyTorch, FP32) para reanudacion exacta; `config.json`, `meta.json`, `sha256sums.json` |

Datos adicionales relevantes del metadato: tokenizer base heredado de `HuggingFaceTB/SmolLM2-360M` (vocabulario de 49.152 entradas, `eos_token_id = 0`), `peak_lr = 0.001`, plan de scheduling `wsd` (warmup-stable-decay), `start_tokens = 0`, `total_tokens = 320.000.000.000` y `loop_enabled = false`. El conteo de parametros declarado en la cabecera de la model card (396,5 M no-embedding / 446,8 M totales) corresponde a la configuracion `ArchConv-400M` base, mientras que `param_counts` del run registra 1.101.184.768 totales; ambos datos aparecen en el repositorio y la discrepancia no se explica en la informacion disponible.

## Arquitectura y entrenamiento

La arquitectura `ArchConv-400M` es un transformer denso con 24 bloques organizados en tres tramos de 8 capas. Usa atencion de tipo Wide-Q GQA: 16 cabezas de consulta y 8 de clave/valor con `head_dim=128`, lo que reduce el coste de memoria de la cache KV a la mitad respecto a atencion multi-cabeza completa. Las capas de alimentación usan SwiGLU con dimensión intermedia 3328 sobre un modelo oculto de 1024. Incorpora Peri-LN (normalización aplicada antes y después de cada subcapa) y una QK-Norm compartida por cabeza, una combinacion orientada a estabilizar el entrenamiento a tasas de aprendizaje altas. Las posiciones se codifican con RoPE y una base `theta=500k`, valor habitual cuando se quiere favorecer la extrapolación a contextos largos. El vocabulario está tomado de `HuggingFaceTB/SmolLM2-360M` con 49.152 entradas y pesos de embedding atados a la capa de salida, lo que explica que el embedding aporte 88.080.384 parámetros sobre el total de 1.101.184.768.

El entrenamiento está definido como `kafka-1b-trunk-0B-to-320B`, con lote global de 1.048.576 tokens por paso, tasa de aprendizaje máxima de 0,001, esquema `wsd` y un presupuesto total de 320.000.000.000 tokens. Los datos provienen de Dolma-3 según un manifiesto determinista y estratificado (`config/manifest_dolma3_6t.json`) que permite reconstruir el flujo exacto de tokens con `python -m kafka_looped.data.prepare_dolma3`. El repositorio registra métricas por paso y validación por dominio en BPB (`metrics.jsonl`). El campo `loop_enabled = false` indica que el tramo "trunk" se entrena sin bucles de repetición de capas, dejando el mecanismo "looped" como rama experimental posterior. No se documenta en la información disponible el uso de RLHF, DPO ni datos sintéticos de instrucciones.

## Capacidades

- Modelo base de preentrenamiento: la función documentada es la continuación de texto y la evaluación mediante pérdida/bits-per-byte, no el seguimiento de instrucciones.
- Generación de texto autoregresiva en inglés presumiblemente (dato no declarado): no hay confirmación de idiomas soportados en los metadatos.
- No se declara soporte de tool calling, function calling ni agentes.
- No se declara razonamiento explícito, modo "thinking", visión, audio ni matemáticas avanzadas.
- Reproducción exacta de entrenamiento: reanudación bit a bit desde checkpoints `full_<tokens>M/` con pesos maestros FP32, momentos de AdamW, contador global de pasos y RNG por rango.
- Ramificación determinista entre clústeres: permite bifurcar un entrenamiento (`fork_from_ckpt`) para experimentos de capas en bucle o cirugía GQA (`Kafka_Mitosis`) partiendo del mismo flujo de tokens.
- Evaluación intermedia: exportación de pesos BF16 (`model.safetensors`) para inferencia y evaluación reproducibles.

## Casos de uso

- Reanudación exacta de preentrenamiento en otro clúster: el repositorio incluye todo el estado necesario (FP32 maestro, momentos de AdamW, `tokens_seen`, RNG por rango) para continuar el entrenamiento desde el paso exacto en una máquina distinta, evitando divergencias por reinicios de optimizer o de muestreo de datos.
- Experimentos de arquitectura ramificados: los checkpoints permiten bifurcar desde un punto del "trunk" hacia variantes con capas en bucle (`loop_enabled`), de modo que se comparan arquitecturas partiendo exactamente del mismo flujo de tokens y del mismo estado de optimizador.
- Investigación en atención GQA: la cirugía `Kafka_Mitosis` sobre el bloque Wide-Q GQA (16Q/8KV) hace del repositorio una plataforma para estudiar cambios en la ratio de cabezas sin reentrenar desde cero.
- Estudios de estabilización con Peri-LN y QK-Norm: al distribuir pesos intermedios y métricas por paso en `metrics.jsonl`, permite analizar el efecto de estas técnicas en la curva de pérdida por dominio sobre Dolma-3.
- Evaluación de protocolos de scheduling `wsd`: con `peak_lr = 0.001` y el manifiesto de datos reproducible, sirve para comparar curvas de BPB por dominio frente a otros esquemas de decaimiento manteniendo el dataset y la inicialización constantes.
- Réplica académica de un flujo de tokens deterministico sobre Dolma-3: el manifiesto estratificado junto a las sumas SHA-256 permite auditar qué shards vio el modelo en cada checkpoint, algo relevante para estudios de fuga de datos y de contaminación de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio sí menciona métricas de entrenamiento y validación por dominio en BPB en `metrics.jsonl`, pero no se incluyen los valores ni se comparan contra modelos de referencia en los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 1.101.184.768 parámetros. En BF16 (2 bytes por parámetro) son aproximadamente 2,2 GB de pesos; en FP32 (4 bytes) unos 4,4 GB. A esto hay que sumar la cache KV: con 8 cabezas de clave/valor, `head_dim=128`, 24 capas y 2 bytes en BF16, cada token consume aproximadamente 49 KB, de modo que 4.096 tokens de contexto añaden unos 0,2 GB y 32.768 tokens unos 1,6 GB.
- Estado de reanudación exacto: `full_state.pt` contiene pesos maestros FP32 y momentos AdamW FP32, lo que implica del orden de tres veces el tamaño de los pesos FP32, es decir, en torno a 13-14 GB en disco y capacidad de memoria equivalente si se carga completo en un solo proceso.
- GPU recomendadas: para inferencia en BF16 con 4K de contexto, cualquier GPU de 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060 Ti). Para contexto muy largo o para cargar el estado completo de optimizador junto a los pesos, se recomienda una GPU de 24 GB o más (RTX 4090, RTX 3090, L40S, A6000) o el reparto por rangos que asume el propio entrenamiento, que se lanza con `torchrun --nproc_per_node=4`.
- Compatibilidad con GPU de consumo: sí, los pesos BF16 caben holgadamente en tarjetas de 8-12 GB; la limitación principal es la longitud de contexto, no el número de parámetros.
- Opciones de despliegue: PyTorch con safetensors para evaluación; llama.cpp/Ollama o vLLM requieren una cabecera de arquitectura compatible, que no se declara en la información disponible al tratarse de una arquitectura experimental (`ArchConv-400M`) fuera de las implementaciones estándar de transformers. Para entrenamiento y reanudación, el repositorio exige el paquete `kafka_looped` y `torchrun`.
- Latencia y throughput: no disponibles. No se publican medidas de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arianraje/kafka-1b-trunk-320b` | 1,10 B totales (1,01 B no-embedding) | No disponible; `s_eff = 2684,36` en config de entrenamiento | Sin benchmarks publicados | Apache-2.0 | Repositorio de Hugging Face con checkpoints de entrenamiento; 0 descargas |
| `HuggingFaceTB/SmolLM2-1.7B` | 1,7 B | 2.048 tokens | Publica resultados en MMLU, HumanEval, HellaSwag, ARC y PIQA | Apache-2.0 | Modelo base e instruct ampliamente descargados |
| `HuggingFaceTB/SmolLM2-360M` | 360 M | 2.048 tokens | Publica resultados en benchmarks estándar | Apache-2.0 | Mismo vocabulario empleado por Kafka; muy extendido |
| `Qwen/Qwen2.5-1.5B` | 1,54 B | 32.768 tokens nativos | Publica MMLU, HumanEval, MATH, GSM8K | Apache-2.0 | Modelo base e instruct con buena cobertura multilingüe |

La comparación no es estrictamente equivalente: SmolLM2 y Qwen2.5 son modelos finalizados, con contexto declarado, tokenizer propio y resultados de evaluación publicados, mientras que Kafka es un artefacto de entrenamiento en fase de publicación, sin evaluación y con una arquitectura experimental no soportada de forma estándar por transformers. La única ventaja verificable de Kafka frente a esas alternativas es la trazabilidad del entrenamiento: reproduce de forma determinista el flujo de tokens y el estado de optimizador, algo que los modelos cerrados no ofrecen.

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay benchmarks, ni curva de pérdida publicada, ni modelo instruct; no hay base para afirmar ninguna capacidad de razonamiento, código o matemáticas.
- Idiomas no declarados: los metadatos no confirman el soporte de inglés más allá de la hipótesis razonable derivada del vocabulario de SmolLM2; no hay multilingüismo documentado.
- Longitud de contexto no documentada: `s_eff = 2684,36` y RoPE con `theta=500k` sugieren entrenamiento con secuencias cortas y configuración pensada para contextos largos, pero no se confirma la ventana real digerida durante el preentrenamiento.
- Discrepancia de conteos de parámetros: la cabecera de la model card declara 396,5 M no-embedding y 446,8 M totales para `ArchConv-400M`, mientras que `param_counts` del run registra 1.101.184.768 totales. Conviene verificar el `config.json` de cada checkpoint antes de dimensionar despliegues.
- Riesgo de alucinación no medido: al no existir benchmarks ni tests de generación, se desconoce la calidad del texto producido por los checkpoints expuestos.
- Dependencia de software propio: la reanudación y la reconstrucción del flujo de datos exigen el módulo `kafka_looped`, que no aparece como paquete público en la información disponible; sin él, los checkpoints no son directamente utilizables más allá de la carga de pesos en safetensors.
- Requisitos de integridad: los checkpoints se distribuyen con `sha256sums.json`, y la reanudación debe verificar dichas sumas; saltarse esa comprobación puede provocar continuidades inconsistentes.
- Licencia Apache-2.0 sin restricciones comerciales declaradas, pero al ser un modelo base sin evaluación, cualquier uso en producción requiere un ajuste y una evaluación propios antes de exponerlo a usuarios finales.
- Publicación reciente y sin tracción: 0 descargas y 0 likes; no hay comunidad, issues ni terceros que hayan validado la reproducibilidad declarada del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianraje/kafka-1b-trunk-320b
- Tokenizer de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Proyecto W&B del run: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-1b-trunk-0B-to-320B
- Repositorio de código (`kafka_looped`): no disponible en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada

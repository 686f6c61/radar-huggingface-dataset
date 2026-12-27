# arianraje/kafka-205m-trunk-220b-cd5b

## Resumen

`arianraje/kafka-205m-trunk-220b-cd5b` es un conjunto de checkpoints de entrenamiento reanudable y ramificable (resumable & branching checkpoints) publicado por el usuario `arianraje` en Hugging Face. No se trata de un modelo ajustado para una tarea concreta, sino del estado intermedio de una ejecución de preentrenamiento denominada `kafka-205m-trunk-220B-cd5B`, correspondiente a la arquitectura `ArchConv-400M` (un transformer con capas repetidas o "looped transformer"), capturado entre los 220 000 y los 225 000 millones de tokens. La publicación incluye pesos en BF16 y estado completo en FP32 con momentos de AdamW, el manifiesto de particiones de Dolma-3, el tokenizador y los registros de métricas por paso.

El interés de esta publicación es metodológico: permite reanudar exactamente un entrenamiento de larga duración en otro clúster (reconstruyendo el flujo de tokens determinista a partir del manifiesto) o ramificarlo hacia variantes como un transformer con bucle activado o una cirugía GQA tipo `Kafka_Mitosis`. Por sus características (0 descargas, 0 likes, publicación el mismo día de su creación y ausencia de resultados de evaluación), debe considerarse un artefacto experimental de investigación más que un modelo listo para producción.

El tamaño real del checkpoint es de aproximadamente 254,9 millones de parámetros totales según los metadatos de la ejecución (`embedding`: 50 331 648; `non_embedding`: 204 525 568; `total`: 254 857 216), lo que conviene tener en cuenta frente a la nomenclatura "205m" del nombre del repositorio y a la descripción de la arquitectura como `ArchConv-400M` en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos entre bloques (looped transformer, `loop_enabled: false` en esta ejecución); 24 capas organizadas en 8+8+8, `d=1024`, GQA 16Q/8KV Wide-Q con `head_dim=128`, SwiGLU `3328`, Peri-LN con QK-Norm compartida por cabeza, RoPE con `θ=500k` |
| Parametros totales | 254 857 216 según `param_counts` de la ejecución (la model card describe la arquitectura como `396.5M` no-embeddings / `446.8M` totales, discrepancia no resuelta en la información disponible) |
| Parametros activos | No disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | No disponible (se especifica RoPE θ=500k, pero no la ventana máxima de entrenamiento o evaluación) |
| Tipos de cuantizacion | No disponible (se publican pesos FP32 y BF16; no se mencionan formatos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (BF16) y `full_state.pt` (FP32 con momentos de AdamW y estados RNG); tokenizador y `config.json` en formato Hugging Face |

## Arquitectura y entrenamiento

La arquitectura descrita es un transformer de 24 capas divididas en tres bloques de 8, con dimensión de modelo `d=1024`, atención GQA con 16 cabezas de consulta y 8 de clave-valor, `head_dim=128` en variante Wide-Q, capa SwiGLU de dimensión intermedia `3328`, Peri-LN, QK-Norm compartida por cabeza y RoPE con θ=500k. El vocabulario está empatado y tomado del tokenizador de `HuggingFaceTB/SmolLM2-360M` con 49 152 entradas (`eos_token_id = 0`). El nombre y las etiquetas (`looped-transformer`, `archconv-400m`) indican una familia pensada para compartir pesos entre bloques, aunque en esta ejecución concreta `loop_enabled` figura como `false`.

El entrenamiento se realizó sobre un subconjunto estratificado y determinista de Dolma-3, definido en `config/manifest_dolma3_6t.json` y reproducible con `python -m kafka_looped.data.prepare_dolma3`. Los hiperparámetros documentados son: lote global de 1 048 576 tokens, pico de learning rate de 0,002, planificador WSD (según la etiqueta `wsd`), `s_eff = 2684.36`, y un tramo que va de 220 000 000 000 a 225 000 000 000 tokens. El repositorio no indica si se aplicó RLHF, DPO u otro ajuste posterior; por el contrario, se limita a documentar el estado de preentrenamiento. Se registran métricas por paso y BPB de validación por dominio en `metrics.jsonl`, y la ejecución está asociada a un proyecto de Weights & Biases alojado en CoreWeave.

## Capacidades

- Generación de texto autoregresiva básica propia de un modelo de preentrenamiento de unos 255 millones de parámetros.
- Capacidad para reanudar entrenamiento de forma exacta en otro clúster, incluyendo pesos maestros FP32, momentos de AdamW, `step` global, tokens vistos y estados RNG por rango.
- Capacidad para ramificar el entrenamiento (activar el bucle, aplicar cirugía GQA) mediante `fork_from_ckpt`.
- Tokenización compatible con el vocabulario de SmolLM2-360M (49 152 tokens).
- Registro de métricas de entrenamiento y validación por dominio (BPB) en `metrics.jsonl`.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking".
- Capacidad multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre transformers con pesos compartidos: el checkpoint permite retomar el tramo 220B-225B con `loop_enabled` activado para comparar el efecto del bucle sobre el BPB de validación sin repetir 220 000 millones de tokens de preentrenamiento.
- Reanudación de entrenamientos largos entre clústeres: la combinación de `full_state.pt`, `sha256sums.json`, el manifiesto de Dolma-3 y los estados RNG permite migrar la ejecución sin romper la determinación del flujo de tokens, algo crítico cuando un preentrenamiento supera las semanas de cómputo.
- Estudio de la estrategia de LR WSD: al conservar el planificador y el estado del optimizador, se pueden comparar distintas fases de decaimiento del WSD partiendo del mismo punto exacto.
- Experimentos de cirugía arquitectónica: la mención a `Kafka_Mitosis` GQA sugiere que el checkpoint sirve como base para modificar la configuración de cabezas (por ejemplo, variar relaciones Q/KV) y medir el impacto en pérdida de validación.
- Análisis de dinámica de optimización a escala de cientos de miles de millones de tokens: al incluir momentos de AdamW y `metrics.jsonl` por paso, se pueden estudiar patrones de convergencia, spikes de pérdida o cambios de régimen sin recrear el estado.
- Referencia para calibration o inicialización: sus pesos BF16 portables (`model.safetensors`) pueden cargarse en entornos de evaluación estándar de Hugging Face para medir perplejidad por dominio antes de decidir si continuar el entrenamiento.
- Validación de reproducibilidad de pipelines de datos: usando el manifiesto determinista y los sumatorios SHA-256, se puede verificar que el pipeline `kafka_looped.data.prepare_dolma3` reproduce el mismo flujo de tokens en máquinas distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica mencionada son los valores de BPB de validación por dominio almacenados en `metrics.jsonl` del propio repositorio, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,51 GB solo de pesos (254,9 M de parámetros × 2 bytes), más overhead de activaciones, caché KV y el propio entorno de ejecución; en la práctica cabe holgadamente en cualquier GPU con 4 GB o más.
- VRAM estimada para reanudar entrenamiento completo: los pesos FP32 y los momentos de AdamW suponen del orden de 3 GB solo para el estado del optimizador, además de activaciones y gradient checkpointing; con el lote global de 1 048 576 tokens documentado, el requisito real de memoria depende de la estrategia de paralelismo.
- GPU recomendadas: para inferencia, cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente por tamaño; para reanudar el entrenamiento con `torchrun --nproc_per_node=4`, se asume un nodo de 4 GPU de gama de centro de datos (A100/H100) acorde a la escala de la ejecución documentada, aunque la información no especifica el hardware original.
- Cabe en GPU consumer: sí, sin problema en inferencia; en entrenamiento solo con configuraciones reducidas de lote y paralelismo.
- Opciones de despliegue: los pesos `model.safetensors` con `config.json` son cargables mediante la librería `transformers`; el entrenamiento se lanza con `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer --config <yaml>`. No se mencionan soporte para vLLM, llama.cpp, Ollama, TGI ni cuantizaciones GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-trunk-220b-cd5b` | 254,9 M (según `param_counts`) | No disponible | No disponible (solo BPB interno) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| SmolLM2-360M (referencia de vocabulario y tamaño) | ~362 M | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| `ArchConv-400M` (familia descrita en la model card) | 396,5 M no-embeddings / 446,8 M totales | No disponible | No disponible | Apache 2.0 (la del repositorio) | No disponible |

Se indica "no disponible" en los modelos alternativos porque la información proporcionada no incluye cifras de rendimiento ni contexto verificables para esa comparación.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento intermedio, no un modelo ajustado para instrucciones ni para chat: no debe esperarse calidad de respuesta conversacional.
- No se han publicado evaluaciones (MMLU, HumanEval, GSM8K ni BPB por dominio con cifras), por lo que no hay base para estimar calidad.
- El nombre del repositorio ("205m") no coincide con el recuento documentado de parámetros (254,9 M) ni con la descripción `ArchConv-400M` (446,8 M); la discrepancia no está resuelta en la información disponible y debe verificarse antes de usar los pesos en comparativas.
- La ejecución se realizó con `loop_enabled: false`; el comportamiento de la arquitectura en modo bucle no está validado por este artefacto.
- El estado de reanudación incluye estados RNG y momentos del optimizador; reanudar de forma no determinista (por ejemplo, cambiando el manifiesto de datos, el lote global o el número de procesos) invalidará la reproducción exacta descrita en la model card.
- Licencia Apache 2.0: no impone restricciones específicas de uso comercial más allá de las obligaciones de atribución y aviso propias de Apache 2.0; no se documentan restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes y fue publicado el 2026-12-26, sin señales de uso comunitario ni validación externa.
- Al proceder de Dolma-3 como corpora de entrenamiento, cabe esperar sesgos de dominio web y riesgo de alucinación habituales en cualquier modelo de preentrenamiento; no se han documentado análisis de sesgo específicos.
- La ventana de contexto máxima no está documentada; el uso de RoPE θ=500k sugiere capacidad de extrapolación, pero no hay datos de validación de contexto largo.
- No se ofrece tokenizador diferente al de SmolLM2-360M; la compatibilidad con prompts fuera de su vocabulario no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianraje/kafka-205m-trunk-220b-cd5b
- Ejecución de Weights & Biases: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-trunk-220B-cd5B
- Tokenizador de referencia: `HuggingFaceTB/SmolLM2-360M` (repositorio de Hugging Face)

# arianraje/kafka-205m-loop-100b-abrupt

## Resumen

`arianraje/kafka-205m-loop-100b-abrupt` es un punto de control de entrenamiento (checkpoint) publicado en Hugging Face por el usuario arianraje bajo el proyecto de preentrenamiento `Kafka`, con la etiqueta de arquitectura `ArchConv-400M` y la variante `looped-transformer`. No se trata de un modelo ajustado para chat o instrucciones, sino de un modelo base de lenguaje de aproximadamente 205 M de parametros activos (254,9 M totales segun los recuentos del autor) en fase de preentrenamiento sobre Dolma-3.

El checkpoint corresponde a una bifurcacion de entrenamiento que arranca en 100 000 millones de tokens y se reanuda hasta 120 000 millones, con una parada abrupta al final; de ahi el sufijo `abrupt`. Incluye estado completo reanudable (pesos maestros FP32, momentos de AdamW, numero de paso global, tokens vistos y estados RNG por rango), lo que lo hace util para investigacion en reanudacion entre clusters, ramificacion de experimentos y cirugia de arquitectura, no para despliegue de producto.

Su relevancia radica en que documenta una receta reproducible de preentrenamiento con programacion de tasa de aprendizaje WSD, transformer con bucles (looped transformer) de 24 capas configuradas como 8+8+8, agrupacion de consultas amplia (Wide-Q GQA 16Q/8KV), RoPE con theta de 500k y tokenizador de SmolLM2-360M, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), etiquetada por el autor como `ArchConv-400M`: 24 capas organizadas como 8+8+8, `d=1024`, 16 cabezas de consulta y 8 de clave/valor (Wide-Q GQA, `head_dim=128`), SwiGLU de dimension intermedia 3328, Peri-LN, QK-Norm compartida por cabeza y RoPE con theta=500k |
| Parametros totales | 254 857 216 (50 331 648 de embeddings y 204 525 568 no pertenecientes a embeddings), segun `param_counts` del README |
| Parametros activos | No aplica: no es un modelo MoE; el bucle reutiliza las mismas 8 capas en tres pasadas |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible: solo se publican pesos de inferencia en BF16 y estado maestro en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (BF16 para inferencia/evaluacion) y `full_state.pt` (pesos maestros FP32, momentos AdamW, paso y tokens vistos, estados RNG por rango) |

## Arquitectura y entrenamiento

El modelo es un transformer denso con peso compartido entre bloques: las 24 capas se organizan en tres grupos de 8 que se recorren en bucle, con parametros activos de aproximadamente 205 M frente a los 254,9 M totales. Emplea SwiGLU en las capas de alimentacion, normalizacion Peri-LN junto con QK-Norm por cabeza equilibrada en tres bloques, RoPE con theta de 500k y conexiones GQA en configuracion 16Q/8KV con dimension de cabeza de 128. El vocabulario, de 49 152 entradas, se toma del tokenizador de `HuggingFaceTB/SmolLM2-360M` con `eos_token_id = 0`.

El entrenamiento usa un lote global de 1 048 576 tokens por paso, tasa de aprendizaje maxima de 0,002, `s_eff` de 2693,08 y programacion WSD segun las etiquetas del autor. El checkpoint se bifurca desde 100 000 millones de tokens y reanuda hasta 120 000 millones sobre un reparto estratificado determinista de Dolma-3 descrito en `manifest_dolma3_6t.json`. No se documentan fases de RLHF, DPO ni ajuste por instrucciones: es exclusivamente preentrenamiento. El repositorio incluye `metrics.jsonl` con registro de BPB por paso y por dominio de validacion, y el registro de experimento esta en W&B bajo `araje/Kafka_Pretraining`.

## Capacidades

- Continuacion de texto y modelado de lenguaje autorregresivo en fase base.
- Inferencia y evaluacion en BF16 a partir de `model.safetensors`.
- Reanudacion exacta del entrenamiento y ramificacion desde checkpoints completos en otro cluster, con verificacion de integridad mediante `sha256sums.json`.
- Soporte de cirugia arquitectonica (`Kafka_Mitosis` GQA) para experimentos de reconversion de cabezas.
- Tokenizacion compatible con el vocabulario de SmolLM2-360M (49 152 entradas).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio, modo de pensamiento ni multilingueismo.

## Casos de uso

- Reanudacion de preentrenamiento entre clusters: el paquete `checkpoints/full_<tokens>M/` contiene pesos maestros FP32, momentos de AdamW, paso global, tokens vistos y estados RNG por rango, de modo que un `torchrun --nproc_per_node=4` puede retomar el hilo exacto sin divergencia en la secuencia de tokens.
- Reproducibilidad de la secuencia de datos: `config/manifest_dolma3_6t.json` permite regenerar el flujo token a token mediante `python -m kafka_looped.data.prepare_dolma3`, util para auditoria de mezcla de dominios.
- Investigacion sobre programacion WSD y paradas abruptas: comparar los checkpoints `100B`–`120B` frente a estados intermedios en `weights_<tokens>M/` para medir el efecto de truncar la decaida final en `metrics.jsonl` (BPB por dominio).
- Experimentos de modelos con bucles: reutilizar el bucle 8+8+8 como linea base al estudiar profundidad efectiva contra parametros activos, ya que 205 M activos operan como una red de 24 capas.
- Punto de partida para ajuste supervisado o destilacion: al ser un modelo base de 205 M con licencia Apache 2.0, sirve como inicializacion economica en GPU de consumo para tareas concretas.
- Banco de pruebas de conversiones GQA: la configuracion 16Q/8KV con `head_dim=128` y el flujo `Kafka_Mitosis` documentado permiten validar tecnicas de fusion o expansion de cabezas.
- Evaluacion de BPB por dominio: usar `val_meta.json` y `metrics.jsonl` para seguir la evolucion de la perdida en distintos dominios de Dolma-3 durante el tramo 100B–120B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de calidad es el registro de BPB por paso y por dominio en `metrics.jsonl`, cuyos valores no se incluyen en la model card.

## Requisitos de hardware

- Inferencia en BF16: con 254,9 M de parametros totales, los pesos ocupan aproximadamente 0,5 GB, lo que cabe sin problema en cualquier GPU de consumo con 4 GB o mas y en CPU con quantizacion posterior (no publicada).
- Precisión FP32 para reanudacion: los pesos maestros ocuparian aproximadamente 1 GB, y el estado completo con momentos AdamW (dos tensores mas) rondaria los 3 GB, ademas de los estados RNG por rango.
- Entrenamiento con lote global de 1 048 576 tokens: requiere memoria de activaciones muy superior al tamano de los pesos; el autor usa `torchrun --nproc_per_node=4`, coherencia con 4 GPU de datacenter (A100/H100) o nodos multi-GPU equivalentes.
- GPU recomendadas: para entrenar, 4 GPU A100 o H100; para inferencia o ajuste ligero, RTX 3060/4060/4090, L4 o T4.
- Opciones de despliegue: `transformers` con `model.safetensors`, PyTorch para reanudacion y evaluacion; despliegue con vLLM, llama.cpp, Ollama o TGI no disponible (sin versiones GGUF ni presets de servicio publicados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `arianraje/kafka-205m-loop-100b-abrupt` | 254,9 M totales (205 M activos) | no disponible | Apache 2.0 | Checkpoint de preentrenamiento en Hugging Face |
| `HuggingFaceTB/SmolLM2-360M` | 360 M | no disponible (referencia para el vocab de Kafka) | Apache 2.0 | Modelo base y ajustado en Hugging Face |
| Pythia 160M / 410M | 160 M / 410 M | 2048 tokens tipico | Apache 2.0 | Serie de estudio de escalado en Hugging Face |
| MobileLLM-125M | 125 M | 2048 tokens tipico | No disponible en la informacion | Modelo base en Hugging Face |

Comparado con `SmolLM2-360M`, Kafka reduce el numero de parametros totales (254,9 M frente a 360 M) y comparte su tokenizador, pero no se han publicado evaluaciones que permitan afirmar equiparacion de rendimiento. Frente a Pythia 410M o MobileLLM-125M, la diferencia principal es la arquitectura con bucle y la inclusión de estado completo de entrenamiento reanudable, no resultados de benchmarks.

## Limitaciones y advertencias

- Es un checkpoint intermedio de preentrenamiento sin ajuste por instrucciones ni RLHF: no debe usarse directamente como asistente en produccion.
- El sufijo `abrupt` indica una parada abrupta en 120B tokens, probablemente sin completar la decaida final de la programacion WSD, por lo que la perdida de validacion puede ser peor que la de un modelo con programa completo.
- No hay informacion sobre idioma de datos ni evaluaciones multilingues; Dolma-3 es un corpus predominantemente en ingles.
- No se publican resultados de MMLU, HumanEval, GSM8K ni similares, ni valores concretos de BPB; no hay evidencia publicada de calidad.
- La model card presenta cifras internamente inconsistentes: la etiqueta `ArchConv-400M` y el total de 446,8 M mencionados en la descripcion no coinciden con `param_counts` (254 857 216 totales y 204 525 568 activos). Hay que verificar antes de citar tamanos.
- Licencia Apache 2.0 permite uso comercial del codigo y pesos, pero se trata de un artefacto de investigacion sin garantias de idoneidad.
- No hay cuantizaciones GGUF ni conversion a formatos de despliegue listos para servidor.
- Riesgo de alucinacion inherente a un modelo base de 205 M parametros activos sin sintonizar para fidelidad.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-loop-100b-abrupt
- Registro W&B del entrenamiento: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-loop-fork100B-to-120B-abrupt
- Tokenizador de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Codigo de entrenamiento y datos: no disponible como enlace publico; la model card menciona el modulo `kafka_looped` (`kafka_looped.train.trainer`, `kafka_looped.data.prepare_dolma3`) sin URL.

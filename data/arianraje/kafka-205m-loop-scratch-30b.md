# arianraje/kafka-205m-loop-scratch-30b

## Resumen

`arianraje/kafka-205m-loop-scratch-30b` es un punto de control (checkpoint) de entrenamiento intermedio de un modelo de lenguaje de tipo transformer con bucles (*looped transformer*) denominado internamente `kafka-205m-loop-scratch-0B-to-30B`, del proyecto `ArchConv-400M`. Lo publica el usuario `arianraje` en Hugging Face bajo licencia Apache 2.0. No es un modelo afinado ni listo para produccion, sino un paquete de reanudacion y ramificacion de entrenamiento: incluye el estado completo en precision FP32 (pesos maestros, momentos de AdamW, paso global, tokens vistos y estados de RNG por rango) junto con pesos portables en BF16 para inferencia y evaluacion.

El modelo describe una arquitectura de 24 capas organizadas en tres bloques de 8 capas con reutilizacion por bucles, dimension oculta `d=1024`, atencion GQA *wide-Q* con 16 cabezas de consulta y 8 de clave/valor (cabeza de dimension 128), SwiGLU con tamaño intermedio 3328, Peri-LN, QK-Norm por cabeza compartida, RoPE con theta 500k y tokenizador de SmolLM2-360M con vocabulario de 49.152 tokens y `eos_token_id = 0`. Los recuentos de parametros varian entre la model card y los metadatos del run: la cabecera cita 396,5 M no-embebido y 446,8 M totales, mientras el JSON de metadatos del run indica 204.525.568 no-embebido y 254.857.216 totales (embebido de 50.331.648). Esta discrepancia debe tenerse en cuenta al evaluar el modelo.

Su relevancia es fundamentalmente metodologica: documenta un entrenamiento de 30.000 millones de tokens sobre Dolma-3 con un split determinista estratificado, planificador WSD (*warmup-stable-decay*) con tasa de aprendizaje maxima de 0,002 y tamaños de lote global de 1.048.576 tokens. El repositorio ocupa unos 1,0 GB y, a la fecha de la ficha, no registra descargas ni *likes*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), 24 capas en tres bloques de 8 (`8+8+8`); GQA wide-Q 16Q/8KV con `head_dim=128`; SwiGLU 3328; Peri-LN y QK-Norm por cabeza compartida; RoPE theta 500k |
| Parametros totales | 254.857.216 segun metas del run; la cabecera de la model card cita 446,8 M (discrepancia sin resolver) |
| Parametros activos | No aplica (no es MoE; el bucle reutiliza capas, no expertos) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (solo se publican pesos BF16 y estado maestro FP32) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16); estado completo de entrenamiento en `full_state.pt` (FP32) |

## Arquitectura y entrenamiento

La arquitectura es un transformer *looped*: 24 capas fisicas agrupadas en tres segmentos de 8 capas que se recorren de forma iterativa, una variante que aumenta la profundidad efectiva sin incrementar linealmente los parametros (el campo `s_eff` del run vale 2693,08). La atencion emplea GQA con 16 cabezas de consulta y 8 de clave/valor y `head_dim=128`, con RoPE de theta 500k, Peri-LN y QK-Norm por cabeza compartida. El MLP es SwiGLU con dimension intermedia 3328. El tokenizador se toma de `HuggingFaceTB/SmolLM2-360M` (49.152 tokens, `eos_token_id = 0`) y los embeddings estan atados (*tied*).

El entrenamiento se hizo desde cero sobre Dolma-3 (split determinista estratificado en `manifest_dolma3_6t.json`) hasta 30.000 millones de tokens, con lote global de 1.048.576 tokens, tasa de aprendizaje pico de 0,002 y planificador WSD. El paquete publicado incluye `metrics.jsonl` con seguimiento por paso y validacion por dominio en BPB. No consta en la informacion disponible el uso de RLHF, DPO ni instruccion fine-tuning; se trata de un checkpoint de preentrenamiento. El autor documenta un procedimiento de reanudacion exacta en otro cluster (`torchrun --nproc_per_node=4 -m kafka_looped.train.trainer`) y de ramificacion (*fork*) para cirugia GQA del proyecto `Kafka_Mitosis`.

## Capacidades

- Modelo base de preentrenamiento: genera texto y completa secuencias; no esta afinado para instrucciones ni dialogos.
- La model card no declara capacidades especificas de razonamiento, codigo o matematicas.
- Soporte de *tool calling* o *function calling*: no disponible.
- Soporte de agentes y razonamiento multi-paso explicito: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidad especial: el mecanismo de bucles puede reutilizar capas en inferencia (*loop_enabled*), pero no se documentan tasas de acierto ni comparativas con el modo sin bucles.
- No se declaran capacidades de vision, audio ni etiquetas *think*.

## Casos de uso

- Reproduccion e investigacion de reanudacion exacta: descargar un `checkpoints/full_<tokens>M/`, verificar `sha256sums.json` y relanzar el entrenador con `fork_from_ckpt` o `checkpoints/rolling_latest` para continuar el preentrenamiento en otro cluster sin deriva de estado.
- Estudios sobre *looped transformer*: comparar rendimiento con y sin bucle a igualdad de parametros fisicos para medir el efecto de la profundidad efectiva (`s_eff = 2693,08`) en la perdida y en BPB por dominio.
- Ablaciones de arquitectura tipo *Kafka_Mitosis*: usar los checkpoints como base para modificar cabezas GQA o esquema de atencion sin reiniciar el entrenamiento desde cero.
- Investigacion de planificadores de tasa de aprendizaje: los pesos intermedios (`weights_<tokens>M/`) permiten analizar el efecto de WSD en cada punto de decaimiento.
- Evaluacion comparativa de tokenizadores y datos: dado el split determinista de Dolma-3, sirve para reproducir experimentos de datos con el mismo flujo de tokens.
- Prototipos de generacion de texto y medicion de perplejidad/BPB en tareas de investigacion, usando `model.safetensors` en BF16 con `transformers`; no es adecuado como asistente de produccion sin un proceso de ajuste e instruccion y evaluacion adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `metrics.jsonl` con perdida por paso y BPB de validacion por dominio, pero no se han transcrito valores concretos en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada: con 254,9 M a 446,8 M de parametros, la inferencia en BF16 requiere del orden de 0,5-0,9 GB para pesos, mas la memoria de activaciones y KV-cache. Con contexto largo y lote grande la huella puede crecer de forma no trivial por la atencion GQA (leer la configuracion real desde `config.json`).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4070, RTX 4090) es suficiente para inferencia BF16 o FP16 en lote pequeno. Para reproducir el entrenamiento completo con lote de 1.048.576 tokens y precision mixta se requiere un entorno multi-GPU; el autor documenta `torchrun --nproc_per_node=4`, lo que sugiere al menos 4 GPU de datacenter (A100, H100) con memoria suficiente para optimizador FP32 y gradientes.
- Cabe en GPU consumer: si, para inferencia y evaluacion. El entrenamiento desde cero no es viable en una sola GPU consumer.
- Opciones de despliegue: `transformers` (pesos `safetensors` BF16), script de entrenamiento propio `kafka_looped.train.trainer` con `torchrun`. No hay constancia de soporte GGUF, vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-loop-scratch-30b` | 254,9 M (metas) o 446,8 M (cabecera) | no disponible | Looped transformer, checkpoint de entrenamiento | Apache 2.0 | Hugging Face (repo publico, 0 descargas) |
| SmolLM2-360M (HuggingFaceTB) | ~362 M | no disponible en esta ficha | Transformer denso, modelo afinado con instrucciones | Apache 2.0 | Hugging Face |
| SmolLM2-135M (HuggingFaceTB) | ~135 M | no disponible en esta ficha | Transformer denso | Apache 2.0 | Hugging Face |

La comparativa se limita al ambito de tokenizador y tamaño: el modelo aqui descrito reutiliza el tokenizador de SmolLM2-360M (49.152 tokens) y tiene un orden de magnitud de parametros similar. No comparte objetivo inmediato (es un checkpoint de investigacion, no un modelo afinado) y no hay datos de benchmark que permitan comparar rendimiento.

## Limitaciones y advertencias

- No es un modelo afinado para instrucciones ni para uso en produccion: es un checkpoint de preentrenamiento parcial de un experimento.
- Discrepancia de parametros: los metas del run (254,9 M) y la cabecera de la model card (446,8 M) no coinciden; conviene verificar `config.json` y `meta.json` antes de dimensionar hardware o publicar resultados.
- No se informan idiomas soportados ni evaluaciones multilingues.
- No hay benchmarks publicados, por lo que no se puede comparar rendimiento con resultados reproducibles.
- Riesgo de alucinacion y sesgos inherentes a un modelo de preentrenamiento sin alineamiento; no se documentan mitigaciones.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios, sin garantia implicita; aun asi, el propio estado del modelo no justifica uso en produccion sin evaluacion adicional.
- No hay informacion sobre longitud de contexto ni sobre el comportamiento del modo con bucles en inferencia.
- Estado del repositorio: 0 descargas y 0 *likes* en el momento de la publicacion; el autor y el proyecto no cuentan con validacion externa documentada en la informacion proporcionada.
- Los pesos y el estado de entrenamiento dependen de scripts y configuraciones fuera de este repositorio (`kafka_looped`), por lo que la reproductibilidad exige obtener esos scripts.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-loop-scratch-30b
- Ejecucion de Weights & Biases documentada en la model card: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-loop-scratch-0B-to-30B
- Tokenizador base citado (HuggingFaceTB/SmolLM2-360M): https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Conjunto de datos citado: Dolma-3 (no se proporciona URL en la informacion disponible)
- Repositorio del codigo `kafka_looped`: no disponible en la informacion proporcionada

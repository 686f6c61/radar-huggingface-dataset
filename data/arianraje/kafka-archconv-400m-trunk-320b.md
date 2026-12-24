# arianraje/kafka-archconv-400m-trunk-320b

## Resumen

`arianraje/kafka-archconv-400m-trunk-320b` es un punto de control de entrenamiento reanudable (checkpoint) del modelo ArchConv-400M, un transformer denso de tipo looped-transformer desarrollado por el usuario arianraje dentro del proyecto Kafka. El repositorio no contiene un modelo final listo para uso en produccion, sino el estado completo de un tramo de preentrenamiento: pesos maestros en FP32, momentos de AdamW, estados de RNG por rango y metricas por paso, correspondientes al tramo de 120.000 a 320.000 millones de tokens (trunk) de una ejecucion sobre Dolma-3.

El modelo base tiene 24 capas organizadas en tres bloques de 8 (`8+8+8`), dimension oculta `d=1024`, atencion agrupada Wide-Q GQA con 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`), SwiGLU con dimension intermedia 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE con `θ=500k` y vocabulario de 49.152 tokens heredado de SmolLM2-360M. Suma 396,5 millones de parametros no de embedding y 446,8 millones totales.

Su relevancia es de caracter metodologico: permite reanudar de forma determinista el preentrenamiento en otro cluster, o bifurcar (branching) hacia variantes con bucle habilitado o cirugia GQA del tipo `Kafka_Mitosis`, una practica poco habitual en repositorios publicos de modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con estructura looped-transformer (24 capas `8+8+8`, `d=1024`, Wide-Q GQA 16Q/8KV `head_dim=128`, SwiGLU `3328`, Peri-LN, QK-Norm por cabeza compartida, RoPE `θ=500k`) |
| Parametros totales | 446.798.848 (446,8M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos BF16 y estado FP32) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) para inferencia/evaluacion y `full_state.pt` (FP32) para reanudacion de entrenamiento |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 24 capas agrupadas en tres bloques de 8. Emplea atencion GQA de rango amplio (Wide-Q GQA) con 16 cabezas de consulta y 8 de clave/valor a `head_dim=128`, MLP SwiGLU con dimension intermedia 3328, normalizacion Peri-LN y QK-Norm compartida por cabeza. La tokenizacion usa el vocabulario de 49.152 entradas de HuggingFaceTB/SmolLM2-360M con `eos_token_id=0` y pesos de embedding atados. El campo `loop_enabled` del manifiesto de ejecucion indica `false` para este tramo, de modo que los pesos publicados corresponden a la configuracion sin bucle activado.

El tramo publicado abarca de 120.000 a 320.000 millones de tokens, con `global_batch_tokens = 1.048.576`, learning rate pico de 0,002, `s_eff = 2684.36` y un esquema de planificacion WSD (warmup-stable-decay). Los datos provienen de Dolma-3, con particion estratificada determinista documentada en `config/manifest_dolma3_6t.json` y registro de BPB por paso y por dominio en `metrics.jsonl`. No consta en la informacion disponible el uso de RLHF o DPO; el repositorio documenta exclusivamente preentrenamiento. El identificador de ejecucion en Weights & Biases es `araje/Kafka_Pretraining/runs/archconv-400m-trunk-120B-to-320B`.

## Capacidades

- Generacion de texto autoregresiva y modelado de lenguaje en el sentido estandar de un modelo de preentrenamiento.
- Razonamiento y conocimiento factual: no disponible; no se han publicado evaluaciones.
- Generacion de codigo y matematicas: no disponible; no se han publicado evaluaciones.
- Tool calling y function calling: no disponible; el modelo card no documenta plantilla de chat ni formato de herramientas.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el card no declara idiomas.
- Capacidades especiales: reanudacion exacta de entrenamiento (estado FP32, momentos de AdamW, paso global y tokens vistos, RNG por rango) y bifurcacion a variantes con bucle o cirugia GQA.
- No se documenta vision ni audio.

## Casos de uso

- Reanudacion exacta de preentrenamiento en otro cluster: cargar `full_<tokens>M/full_state.pt`, verificar `sha256sums.json` y apuntar `checkpoints/rolling_latest` al directorio para lanzar `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer`. Es el caso principal y el unico documentado explicitamente por el autor.
- Bifurcacion a variante con bucle: usar `fork_from_ckpt` apuntando a un checkpoint full para continuar el entrenamiento con `loop_enabled=true`, aprovechando las metricas WSD ya registradas.
- Cirugia GQA (`Kafka_Mitosis`): reutilizar los pesos del tramo como punto de partida para modificar la configuracion de cabezas de consulta/clave-valor sin volver a entrenar desde cero.
- Investigacion en planificacion de tasa de aprendizaje: el tramo cubre de 120.000 a 320.000 millones de tokens, por lo que sirve para estudiar la transicion estable-decreciente (WSD) con `metrics.jsonl` y BPB por dominio.
- Analisis de eficiencia de parametros: con 396,5M no de embedding sobre 446,8M totales, sirve como base para estudios de escalado y ablaciones de arquitectura en el rango de 400M.
- Evaluacion comparativa de checkpoints intermedios: `checkpoints/weights_<tokens>M/` permite evaluar puntos intermedios en BF16 sin cargar el estado completo de FP32.
- Fine-tuning posterior: los pesos BF16 en `model.safetensors` con `config.json` se pueden cargar con librerias de Hugging Face para ajuste supervisado, siempre que la arquitectura sea compatible con el framework de destino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo informa de BPB (bits per byte) por paso y por dominio en `metrics.jsonl`, sin valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 446,8M de parametros, en BF16 el peso ocupa aproximadamente 0,89 GB; con cuantizacion a 8 bits seria cercano a 0,45 GB y a 4 bits cercano a 0,22 GB (estimacion propia a partir del recuento de parametros, no publicada por el autor).
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 2 GB o mas de VRAM en BF16 (estimacion). El entrenamiento documentado usa `torchrun --nproc_per_node=4`, es decir, cuatro procesos, sin especificar el modelo de GPU.
- Opciones de despliegue: no disponibles; el autor solo documenta el script de entrenamiento `kafka_looped.train.trainer` y pesos compatibles con `safetensors`. No hay confirmacion de compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arianraje/kafka-archconv-400m-trunk-320b` | 446,8M totales (396,5M no embedding) | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| SmolLM2-360M | 361,8M | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparacion es meramente dimensional: ninguno de los dos modelos alternativos aparece evaluado en la informacion disponible para esta ficha, por lo que no se puede establecer una jerarquia de rendimiento. La diferencia practica principal es que el modelo de arianraje se publica como checkpoint de entrenamiento reanudable con estado FP32, mientras que las alternativas se distribuyen como modelos de inferencia con plantilla de chat y evaluaciones publicas.

## Limitaciones y advertencias

- El repositorio es un checkpoint de entrenamiento intermedio (hasta 320.000 millones de tokens de una coleccion Dolma-3 de 6 billones), no un modelo final ajustado ni alineado.
- No se documenta plantilla de chat, ajuste por instrucciones ni RLHF; no debe usarse directamente como asistente conversacional.
- No hay evaluaciones de benchmarks publicadas, por lo que se desconoce su calidad frente a modelos comparables.
- No se declaran idiomas soportados; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; siendo un modelo de preentrenamiento sobre Dolma-3, hereda los sesgos de esa coleccion de datos.
- No se documenta la longitud de contexto efectiva; el campo de contexto aparece como no disponible.
- No hay confirmacion de compatibilidad con runners de inferencia estandar (vLLM, llama.cpp, Ollama, TGI) dado que la arquitectura incluye componentes no estandar como Peri-LN y Wide-Q GQA.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones y de plantilla de chat desaconseja el despliegue en produccion sin validacion previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de uso.
- La ruta de ejecucion en Weights & Biases apunta a una instancia de CoreWeave (`forge.coreweave.com`), que puede no ser accesible publicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianraje/kafka-archconv-400m-trunk-320b
- Ejecucion de entrenamiento (Weights & Biases): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/archconv-400m-trunk-120B-to-320B
- Tokenizer base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M

# arianraje/kafka-205m-trunk-320b

## Resumen

`arianraje/kafka-205m-trunk-320b` es un checkpoint intermedio de entrenamiento (a 320.000 millones de tokens) de la serie `kafka-205m-trunk-120B-to-320B`, un modelo de lenguaje tipo transformer con arquitectura denominada en la model card como ArchConv-400M y variantes con "looping" de capas (looped transformer). Lo publica el usuario arianraje y su proposito declarado no es tanto la inferencia final como facilitar la reanudacion exacta del entrenamiento y la ramificacion (branching) de experimentos entre clusters de computo distintos.

El checkpoint ocupa aproximadamente 254,9 millones de parametros totales (50,3 millones en el embedding y 204,5 millones en el cuerpo no-embedding), con 24 capas estructuradas como `8+8+8`, dimension oculta de 1024, atencion GQA con 16 cabezas de consulta y 8 de clave/valor, y RoPE con theta 500k. Se distribuye en FP32 y BF16, bajo licencia Apache 2.0, con vocabulario de 49.152 tokens tomado de SmolLM2-360M.

Su relevancia actual es metodologica: es un ejemplo de "resumable training" con estado completo (pesos maestros FP32, momentos AdamW, contador de tokens y RNG por rank) y de preentrenamiento a escala de centenas de miles de millones de tokens sobre Dolma-3 con un modelo de ~200 millones de parametros. No incluye, segun la informacion disponible, resultados de benchmarks ni evaluaciones de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con proposito experimental ArchConv-400M; 24 capas `8+8+8`, atencion GQA (16Q/8KV, `head_dim=128`), SwiGLU de 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE con `theta=500k`; soporte de looped transformer (desactivado en este checkpoint) |
| Parametros totales | 254.857.216 (embedding 50.331.648 + no-embedding 204.525.568) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; pesos publicados en FP32 (estado completo) y BF16 (inferencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16) y `full_state.pt` (PyTorch, FP32, estado resumible) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer derivada del diseno "ArchConv-400M": el cuerpo se describe como 24 capas organizadas en tres bloques de 8 (`8+8+8`), con anchura `d=1024`, atencion GQA de 16 cabezas de consulta y 8 de clave/valor con `head_dim=128`, capa SwiGLU con dimension intermedia 3328, Peri-LN, QK-Norm compartida por cabeza y RoPE con base `theta=500k`. El vocabulario es el de SmolLM2-360M (49.152 tokens, `eos_token_id=0`). El checkpoint incluye la variante "looped transformer", pero el campo `loop_enabled` del run aparece como `false`; la infraestructura de reanudacion permite bifurcar hacia una rama con looping o hacia cirugia GQA del tipo `Kafka_Mitosis`.

El preentrenamiento cubre la ventana de 120.000 a 320.000 millones de tokens del run `kafka-205m-trunk-120B-to-320B`, con batch global de 1.048.576 tokens, `peak_lr` de 0,002 y un `s_eff` de 2684,36. El dataset se define de forma deterministica y estratificada sobre Dolma-3 a partir de `config/manifest_dolma3_6t.json`, y el esquema de learning rate indicado en las etiquetas es WSD (warmup-stable-decay). No se documenta en la informacion disponible si hubo RLHF, DPO u otra fase de alineacion posterior.

## Capacidades

- Generacion de texto autoregresiva (capacidad base derivada de la arquitectura; no hay evaluaciones publicadas).
- Preentrenamiento a gran escala (hasta 320.000 millones de tokens) con un modelo de ~255 millones de parametros.
- Reanudacion exacta del optimizador y del flujo de datos entre clusters mediante `full_state.pt`, `sha256sums.json` y el manifiesto determinista de shards de Dolma-3.
- Ramificacion de experimentos (branching) y cirugia de atencion GQA mediante el parametro `fork_from_ckpt`.
- Trazado por dominio durante el entrenamiento mediante `metrics.jsonl` con BPB de validacion por dominio.
- Tool calling, soporte de agentes y razonamiento multi-paso no documentados en la informacion disponible.
- Capacidades multilingues no documentadas; no se especifica el idioma de entrenamiento.
- Modo de razonamiento extenso ("thinking mode"), vision o audio: no disponibles.

## Casos de uso

- Reanudacion exacta de preentrenamiento en otro cluster: descargar un `checkpoints/full_<tokens>M/`, verificar `sha256sums.json` y lanzar `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer` apuntando `checkpoints/rolling_latest` a esa carpeta. Es el caso de uso principal para el que se publica el checkpoint.
- Ramificacion de experimentos: usar `fork_from_ckpt` para continuar el entrenamiento desde los 320.000 millones de tokens hacia variantes con looping de capas o modificaciones de atencion GQA, reutilizando el estado de optimizador y el flujo determinista de Dolma-3.
- Reproducibilidad de investigacion: reconstruir el mismo flujo de tokens con `python -m kafka_looped.data.prepare_dolma3` y el manifiesto `manifest_dolma3_6t.json`, permitiendo comparar dos ramas con datos identicos.
- Estudios de dinamica de entrenamiento: analizar la curva BRB por dominio en `metrics.jsonl` a lo largo de los 200.000 millones de tokens adicionales de este checkpoint.
- Linea base para modelos pequenos en investigacion de arquitectura: un transformer de 255 millones de parametros entrenado a 320.000 millones de tokens sirve como punto de partida controlado para comparar tecnicas de eficiencia de datos.
- Ajuste fino en tarea especifica: usar `model.safetensors` en BF16 como base para fine-tuning con el tokenizer de SmolLM2-360M en dominios concretos, siempre que se acepten los riesgos de un modelo sin alineacion documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento registrado es el `metrics.jsonl` con perdida (BPB) de entrenamiento y de validacion por dominio, que no acompana cifras concretas en la ficha del repositorio.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 0,5 GB en BF16 para los 254,9 millones de parametros (mas el overhead de claves/valores segun contexto); alrededor del doble en FP32.
- Para reanudar el entrenamiento completo hacen falta los 50,3 millones de parametros de embedding mas los 204,5 millones del cuerpo en FP32, con momentos AdamW en FP32, lo que situa el estado del optimizador en el orden de varios GB y exige GPU con memoria suficiente para entrenar a 1M de tokens por batch global; no se detalla configuracion de hardware recomendada.
- Cabe sin problemas en GPUs de consumo (RTX 3060, RTX 4070, RTX 4090) para inferencia, y con margen amplio en GPUs de datacenter (A100, H100) para entrenamiento o continuacion.
- Opciones de despliegue: la model card solo documenta `torchrun` con el paquete `kafka_looped`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI. `config.json` se distribuye junto a los `safetensors`, por lo que los formatos que lean configuraciones de Hugging Face podrian cargarlo, pero no es una garantia documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| `arianraje/kafka-205m-trunk-320b` | ~255 M (50 M embedding) | No disponible | Apache 2.0 | Checkpoint intermedio de preentrenamiento con estado resumible |
| `HuggingFaceTB/SmolLM2-360M` | 361,8 M (según el nombre del modelo) | No disponible en esta ficha | Apache 2.0 | Proporciona el tokenizer que usa Kafka; referencia natural por tamano y vocabulario |
| No disponibles | No disponible | No disponible | No disponible | No hay mas modelos comparables documentados en la informacion proporcionada |

## Limitaciones y advertencias

- Es un checkpoint intermedio de preentrenamiento (320.000 millones de tokens de un run de 120.000 a 320.000 millones), no un modelo final ajustado ni alineado; es previsible un rendimiento pobre en instrucciones, razonamiento y seguridad.
- No hay benchmarks publicados que permitan estimar calidad; el unico indicador son las metricas de BPB del propio entrenamiento.
- Sesgos conocidos: no documentados; el entrenamiento sobre Dolma-3 hereda los sesgos del corpus web y de sus filtros, pero el autor no lo analiza.
- Riesgo de alucinacion: no evaluado; con 255 millones de parametros y sin RLHF documentado, cabe esperar un modelo con poca capacidad factual y de anclaje.
- Idiomas soportados: no disponibles; no se especifica la composicion linguistica del dataset ni si hay cobertura del castellano.
- Longitud de contexto: no documentada en la informacion disponible; el RoPE con `theta=500k` sugiere entrenamiento para contexto largo, pero no se da el valor efectivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se acompaña cadena de atribucion ni documentacion sobre el dataset Dolma-3, cuyas condiciones propias deberian revisarse antes de uso en produccion.
- Para produccion: el estado entrenable en FP32 (`full_state.pt`) es heavy y no es un artefacto de despliegue; los pesos BF16 (`model.safetensors`) son los que se prestarian a inferencia.
- El modelo depende de un paquete de entrenamiento especifico (`kafka_looped`) y de un manifiesto determinista; reproducir el flujo de datos requiere ejecutar `prepare_dolma3`.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-trunk-320b
- Tokenizer base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- WandB del run: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-trunk-120B-to-320B
- No se han encontrado en la busqueda web enlaces adicionales (paper, repositorio de codigo, demo).

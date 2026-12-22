# arianraje/kafka-205m-loop-10b

## Resumen

`arianraje/kafka-205m-loop-10b` es un punto de control (checkpoint) de un modelo de lenguaje de tipo transformer con bucles (*looped transformer*) denominado internamente `kafka-205m-loop-fork10B-to-30B-ramp5B`, desarrollado por el usuario `arianraje`. El repositorio no contiene un modelo listo para uso en produccion, sino el estado completo de entrenamiento (pesos maestros FP32, momentos AdamW, estado del RNG por rango y contador exacto de tokens) en el hito de 10.000 millones de tokens de una carrera que se extiende hasta 30.000 millones, junto con checkpoints intermedios en BF16 y registros de metricas.

La arquitectura, etiquetada como `ArchConv-400M`, consta de 24 capas organizadas en tres bloques de 8 (`8+8+8`), dimension `d=1024`, atencion GQA Wide-Q con 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`), SwiGLU de dimension intermedia 3328, Peri-LN, QK-Norm por cabeza compartida, RoPE con `theta=500k` y vocabulario de 49.152 tokens tomado del tokenizer de `HuggingFaceTB/SmolLM2-360M`. El recuento reportado en la model card es de 396,5 millones de parametros no de embedding y 446,8 millones totales, mientras que el bloque de metadatos de la ejecucion indica 204,5 millones no de embedding y 254,9 millones totales; esta discrepancia no se resuelve en la informacion disponible.

Su relevancia es fundamentalmente metodologica: documenta un protocolo de reanudacion determinista entre clusters y de ramificacion (*branching*) de carreras de preentrenamiento, con particion estratificada reproducible de Dolma-3, planificador WSD y verificacion por SHA-256. Es util para investigadores que quieran reproducir o bifurcar un entrenamiento, no como modelo de inferencia general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (*looped transformer*), `ArchConv-400M`, 24 capas en 3 bloques de 8 (`8+8+8`) |
| Parametros totales | 446,8 M segun la model card; 254.857.216 segun los metadatos de la ejecucion (dato contradictorio, no disponible un valor unico) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos BF16 y estado FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (BF16) y `full_state.pt` (FP32, estado completo de reanudacion) |

Otros detalles tecnicos declarados: `d=1024`, atencion GQA Wide-Q con 16 cabezas Q y 8 KV, `head_dim=128`, SwiGLU con dimension intermedia 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE con `theta=500k`, vocabulario de 49.152 tokens (tokenizer de `HuggingFaceTB/SmolLM2-360M`, `eos_token_id=0`), `global_batch_tokens=1.048.576`, `peak_lr=0.002`, `s_eff=2693.08`, `loop_enabled=true`.

## Arquitectura y entrenamiento

El modelo es un transformer denso con mecanismo de bucle: las 24 capas se agrupan en tres bloques de 8 que se reaplican, lo que aumenta la profundidad efectiva sin incrementar el numero de parametros. La atencion emplea GQA con 16 cabezas de consulta y 8 de clave/valor y `head_dim=128`, combinada con Peri-LN y una QK-Norm por cabeza compartida entre consultas, una configuracion orientada a estabilizar el entrenamiento con tasas de aprendizaje altas. La normalizacion posicional usa RoPE con `theta=500k`, lo que sugiere intencion de soportar contextos largos, aunque no se declara la longitud de contexto final. El vocabulario y el tokenizer se heredan de SmolLM2-360M.

El preentrenamiento se realiza sobre Dolma-3 con una particion estratificada determinista de shards documentada en `manifest_dolma3_6t.json`, y utiliza un planificador de tasa de aprendizaje WSD (*warmup-stable-decay*). La carrera parte de 10.000 millones de tokens y llega a 30.000 millones con un `ramp` de 5.000 millones, con un tamano de lote global de 1.048.576 tokens y un pico de tasa de aprendizaje de 0,002. El repositorio publica el estado completo necesario para reanudar de forma exacta en otro cluster: pesos maestros FP32, momentos AdamW FP32, paso global, tokens vistos y estados RNG por rango, ademas de sumas SHA-256 para verificacion. Tambien se documenta un mecanismo de bifurcacion (`fork_from_ckpt`) orientado a ramas con bucle o a cirugia GQA denominada `Kafka_Mitosis`. No se especifica en la informacion disponible si hubo fases de RLHF, DPO o ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva como capacidad base derivada de un modelo de lenguaje preentrenado.
- Razonamiento y calculo de profundidad variable mediante el mecanismo de bucle, si bien no se documentan evaluaciones que lo cuantifiquen.
- Capacidad multilingue: no disponible; no se declaran idiomas soportados.
- Tool calling y function calling: no disponible; no hay indicios de ajuste para ello.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no disponibles.
- Lo que si ofrece es capacidad de reanudacion determinista y bifurcacion reproducible de carreras de entrenamiento, con verificacion criptografica de integridad.

## Casos de uso

- Reproduccion de investigacion en preentrenamiento: reconstruyendo el flujo de tokens desde `config/manifest_dolma3_6t.json` con `python -m kafka_looped.data.prepare_dolma3` y verificando `sha256sums.json`, se puede repetir exactamente la carrera desde el hito de 10.000 millones de tokens en un cluster distinto.
- Migracion entre clusters y proveedores de computo: el estado completo (`full_state.pt` con momentos AdamW y RNG por rango) permite continuar el entrenamiento sin deriva numerica ni reinicio del planificador WSD.
- Estudio de transformers con bucles: la configuracion `8+8+8` con `loop_enabled=true` y `s_eff=2693.08` sirve como banco de pruebas para analizar el efecto del bucle sobre la profundidad efectiva y la estabilidad del entrenamiento.
- Experimentos de ramificacion (*branching*): el campo `fork_from_ckpt` permite bifurcar la carrera en el hito de 10.000 millones para probar hiperparametros alternativos, cambios de planificador o variantes de la cirugia GQA `Kafka_Mitosis` sin repetir el coste computacional previo.
- Analisis de dinamica de entrenamiento: `metrics.jsonl` registra BPB por paso y por dominio de validacion, lo que permite estudiar la evolucion de la perdida por dominio a lo largo de la carrera.
- Base para ajuste posterior en tareas concretas: los pesos BF16 portables (`model.safetensors`) con `config.json` pueden cargarse en frameworks estandar para fine-tuning supervisado o evaluacion, siempre que se acepte que el modelo es un checkpoint intermedio de preentrenamiento.
- Docencia y formacion en ingenieria de entrenamiento distribuido: el repositorio ilustra un protocolo completo de reanudacion reproducible con particion estratificada de dataset y sumas de verificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Unicamente se declaran metricas de entrenamiento (BPB por dominio en `metrics.jsonl`) y el parametro `s_eff=2693.08`, sin valores comparativos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 254,9 millones de parametros totales en BF16, los pesos ocupan aproximadamente 0,5 GB; con 446,8 millones totales, aproximadamente 0,9 GB. El estado completo de reanudacion (`full_state.pt` con pesos maestros FP32 y momentos AdamW FP32) requiere del orden de 3 a 4 GB en disco y una cantidad comparable de memoria si se carga completo en un solo dispositivo.
- GPU recomendadas: no se especifica en la informacion disponible. El comando de reanudacion documentado usa `torchrun --nproc_per_node=4`, lo que indica un entrenamiento distribuido en al menos 4 procesos.
- Cabe en GPU de consumo: si, por el tamano de los pesos BF16, cualquier GPU con 4 GB o mas de VRAM puede alojar los pesos de inferencia; las necesidades de entrenamiento dependen del estado FP32 y del tamano de lote global de 1.048.576 tokens.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El flujo documentado es `torchrun` con el paquete `kafka_looped` y el script `kafka_looped.train.trainer`, mas la carga directa de `model.safetensors` en frameworks compatibles con safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-loop-10b` | 254,9 M (metadatos) / 446,8 M (model card) | No disponible | Apache-2.0 | Repositorio de checkpoints de entrenamiento | Transformer con bucles, checkpoint intermedio a 10B tokens |
| `HuggingFaceTB/SmolLM2-360M` | ~360 M | 8192 tokens | Apache-2.0 | Modelo final con model card y evaluaciones | Referencia de la familia; comparte tokenizer y vocabulario |
| `HuggingFaceTB/SmolLM2-135M` | ~135 M | 8192 tokens | Apache-2.0 | Modelo final | Alternativa de menor tamano de la misma familia |

La comparacion con SmolLM2 es pertinente porque el modelo comparte su tokenizer y vocabulario de 49.152 tokens, pero las cifras de contexto y rendimiento de `kafka-205m-loop-10b` no estan disponibles, por lo que no es posible establecer una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- Es un checkpoint intermedio de preentrenamiento a 10.000 millones de tokens de una carrera planificada hasta 30.000 millones; no es un modelo final ni ha pasado por fases de ajuste por instrucciones, por lo que su comportamiento en tareas conversacionales o de seguimiento de instrucciones no esta caracterizado.
- Existe una discrepancia sin resolver en el recuento de parametros entre la model card (396,5 M no de embedding / 446,8 M totales) y los metadatos de la ejecucion (204,5 M / 254,9 M). Debe verificarse antes de cualquier uso que dependa de esa cifra.
- No se declara la longitud de contexto soportada, pese a usar RoPE con `theta=500k`; asumir un contexto largo sin validacion es arriesgado.
- No se declaran idiomas soportados ni datos de composicion linguistica del corpus Dolma-3 empleado; el sesgo linguistico y cultural es desconocido.
- Riesgo de alucinacion: inherente a un modelo de lenguaje preentrenado sin ajuste; no hay evaluaciones de fidelidad factual en la informacion disponible.
- No hay benchmarks publicados, por lo que no se puede recomendar para tareas de produccion sin evaluacion propia.
- El repositorio pesa 1,5 GB y contiene estado de entrenamiento completo; no esta pensado para descarga ligera ni para despliegue en entornos con requisitos de tamano reducidos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda el tokenizer de SmolLM2-360M (tambien Apache-2.0); conviene revisar las condiciones del dataset Dolma-3 para usos derivados.
- La reanudacion exacta depende de reconstruir el flujo de tokens con `kafka_looped.data.prepare_dolma3` y del manifiesto de shards; cualquier cambio en la version del paquete o del dataset puede romper la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arianraje/kafka-205m-loop-10b
- Tokenizer de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Ejecucion de Weights & Biases: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-loop-fork10B-to-30B-ramp5B
- Proyecto de W&B: `araje/Kafka_Pretraining` (referenciado en los metadatos de la ejecucion)

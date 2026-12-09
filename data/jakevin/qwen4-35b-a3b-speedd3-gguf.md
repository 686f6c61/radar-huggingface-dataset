# Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF

## Resumen

Qwen4-35B-A3B-SpeedD3-GGUF es una cuantizacion GGUF de precision mixta del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Jakevin. El objetivo no es otro que reducir el coste de memoria durante la decodificacion manteniendo la fidelidad respecto al original: el modelo resultante ocupa 19,52 GB (mas 0,90 GB del proyector de vision en BF16) frente a los 56.376.690.560 parametros reales del modelo base almacenados en safetensors. La receta Speed-D3 asigna precisiones distintas por tensor segun su sensibilidad, y comprime la tabla n-gram PLE de 20B parametros a formato Q1_0 (1,125 bits por peso), reduciendola de 21,76 GB en Q8_0 a 2,88 GB.

Se trata de un modelo MoE con backbone denso (DeltaNet, Hyper-Connections, atencion QSA y expertos compartidos) que conserva la cabeza MTP NextN (blk.40) para decodificacion especulativa nativa y soporte multimodal de imagen a texto mediante el proyector incluido. La licencia es Apache-2.0, heredada del modelo base, y los idiomas declarados son ingles y chino.

Su relevancia practica esta en el rendimiento medido: en un Apple M4 Pro con llama.cpp b12973 alcanza 55,83 tok/s en decodificacion con MTP (86,1 % de aceptacion) y un PPL de 7,8069 en WikiText-2 frente al 7,2608 de la referencia Q8_0. Es, por tanto, una opcion pensada para desplegar un MoE de 35B con vision en hardware de gama alta de consumo o estaciones de trabajo con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con backbone denso (DeltaNet, Hyper-Connections, atencion QSA, expertos compartidos) y cabeza MTP NextN; transformer multimodal imagen-texto |
| Parametros totales | 56.376.690.560 (modelo base en safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | No disponible con precision; el nombre del modelo sugiere ~3B activos, pero no se confirma en la informacion proporcionada |
| Longitud de contexto | No disponible (el ejemplo de lanzamiento usa `-c 8192`) |
| Tipos de cuantizacion | GGUF de precision mixta: q2_k/q3_k/q4_k en expertos enrutados, q4_k en DeltaNet y expertos compartidos, q5_k en atencion QSA, q6_k en `output.weight`, Q8_0 en `hc_*` y `ssm_beta_alpha`, Q1_0 en la tabla PLE; proyector de vision en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF dividido en dos shards (`00001-of-00002`, `00002-of-00002`) mas `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina un backbone denso con capas de mezcla de expertos enrutados. Segun la model card de la cuantizacion, los expertos MoE enrutados representan solo ~14,5 % del trafico de memoria por token en decodificacion, mientras que los pesos del backbone denso (DeltaNet, Hyper-Connections, LM Head, QSA y experto compartido) consumen mas del 80 %. La tabla n-gram PLE (`per_layer_token_embd.weight`) ocupa 21,76 GB en Q8_0 pese a leer solo 16 filas por token, lo que motivo su compresion a Q1_0.

La receta Speed-D3 aplica una asignacion MCKP de precisiones a los expertos enrutados (q2_k/q3_k/q4_k) y mantiene en Q8_0 los tensores sensibles (`hc_*`, `ssm_beta_alpha`). El shard 00002 contiene exclusivamente la tabla PLE en Q1_0 (bloque de 128, escala `mean(|x|)`, 1,125 bpw), que segun el autor preserva mejor las estadisticas de magnitud que Q2_0 en filas con media cercana a cero y valores atipicos. Se conserva la cabeza MTP NextN (`blk.40`) para decodificacion especulativa de un solo modelo. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y respuesta multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Entrada multimodal de imagen gracias al proyector `mmproj-BF16.gguf` incluido.
- Decodificacion especulativa nativa mediante la cabeza MTP NextN (`--spec-type draft-mtp --spec-draft-n-max 1`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso con llama.cpp b12973 o posterior (rama `qwen4exp`).
- No se confirman en la informacion disponible capacidades de tool calling, agentes, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional multilingue (ingles/chino): el modelo gestiona dialogos multi-turno con un coste de memoria de 19,52 GB, adecuado para servidores con una sola GPU de 24 GB o estaciones Apple Silicon con memoria unificada amplia.
- Analisis de imagenes con descripcion textual: el proyector BF16 permite enviar imagenes junto a preguntas en texto, util para extraccion de informacion de capturas, diagramas o documentos escaneados en un flujo `image-text-to-text`.
- Despliegue en hardware de consumo de gama alta: con 19,52 GB de pesos, cabe en GPUs de 24 GB (RTX 4090, RTX 3090) y en Mac con memoria unificada de 24 GB o mas, usando llama.cpp con `-ngl 99`.
- Servicio de inferencia de baja latencia en Apple Silicon: los 55,83 tok/s medidos con MTP en un M4 Pro permiten atender peticiones interactivas en una estacion de trabajo sin GPU dedicada.
- Prototipado e investigacion de tecnicas de cuantizacion: el repo incluye `speed_d3_tensor_types.txt` con las reglas `--tensor-type-file` de `llama-quantize`, reutilizable para reproducir o adaptar la receta a otros modelos.
- Evaluacion comparativa de fidelidad: con PPL 7,8069 y 82,43 % de coincidencia en Top-1 frente a Q8_0, sirve para estudiar el impacto de la compresion agresiva de tablas de embeddings en tareas de generacion.
- Generacion de texto en produccion con llama-server: el binario `llama-server` con MTP ofrece un endpoint HTTP compatible con clientes OpenAI, adecuado para integrar el modelo en aplicaciones internas.

## Benchmarks y rendimiento

Medidos por el autor en Apple M4 Pro con llama.cpp b12973, sobre WikiText-2 test chunks 0-19 (`-c 512`), comparados con la referencia Q8_0 del modelo original (PPL 7,2608):

| Metrica | Valor |
|---|---|
| Tamano del modelo principal (00001+00002) | 19,52 GB (19.516.116.224 bytes) |
| Shard PLE (00002, Q1_0) | 2,88 GB (2.880.064.704 bytes) |
| PPL (WT-2, 20 chunks) | 7,8069 |
| KL medio frente a Q8_0 | 0,2433 |
| Mismo Top-1 | 82,43 % |
| `llama-bench` pp512 / tg128 | 587,26 / 48,23 tok/s |
| Decodificacion en `llama-server` sin MTP (4 prompts) | 48,50 tok/s |
| Decodificacion en `llama-server` con MTP (`--spec-type draft-mtp --spec-draft-n-max 1`) | 55,83 tok/s (86,1 % de aceptacion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,52 GB para los pesos GGUF mas aproximadamente 0,90 GB del proyector de vision; el contexto adicional consume memoria extra (KV cache no cuantificada en la informacion disponible).
- GPUs recomendadas: RTX 4090 o RTX 3090 (24 GB) para carga completa con `-ngl 99`; A100 o H100 para mayor contexto y concurrencia.
- Cabe en GPU de consumo de 24 GB; en GPUs de 16 GB requeriria offload parcial a CPU o la variante IQ2XXS de 12 GB (repo separado, solo texto).
- Apple Silicon: medido en M4 Pro con memoria unificada; el rendimiento depende del ancho de banda de memoria del chip.
- Opciones de despliegue: llama.cpp (b12973 o posterior, rama `qwen4exp`) via `llama-server`, `llama-cli` o `llama-bench`. No se confirma soporte en vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: 48,23 tok/s en `tg128` sin MTP y 55,83 tok/s con MTP en M4 Pro; 587,26 tok/s en prefill `pp512`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SpeedD3-GGUF (este repo) | 56,38B (base) | No disponible | PPL 7,8069; 55,83 tok/s con MTP (M4 Pro) | Apache-2.0 | GGUF, 19,52 GB + 0,90 GB vision |
| Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF (mismo autor) | 56,38B (base) | No disponible | EN PPL 9,89; ZH PPL 12,76; 53,2 tok/s | Apache-2.0 | GGUF, 11,03 GB, solo texto |
| Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX (mismo autor) | 56,38B (base) | No disponible | PPL 7,43; 43,7 tok/s texto | Apache-2.0 | MLX, 30,53 GB, vision BF16 |
| Qwen4-35B-A3B-uncensored-GGUF (referencia Q8_0) | 56,38B (base) | No disponible | PPL 7,28 (referencia) | Apache-2.0 | GGUF, 60,90 GB con mmproj |

No se dispone de datos de benchmarks estandar que permitan comparar con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: PPL 7,8069 frente a 7,2608 del Q8_0 y solo 82,43 % de coincidencia en Top-1, lo que puede degradar tareas sensibles a la precision del token exacto.
- La tabla PLE en Q1_0 (1,125 bpw) es una compresion extremadamente agresiva; su impacto en dominios alejados de WikiText-2 no esta medido en la informacion disponible.
- Idiomas declarados limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de factualidad.
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- Requiere llama.cpp b12973 o posterior (rama `qwen4exp`); versiones anteriores pueden no cargar el formato o la cabeza MTP.
- El repo tiene solo 1 like y 1594 descargas, lo que sugiere validacion comunitaria escasa; conviene verificar la calidad en el caso de uso concreto antes de produccion.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- No se confirma soporte en vLLM, TGI u Ollama, lo que limita las opciones de despliegue en infraestructura GPU estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante uncensored GGUF: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante 12 GB IQ2XXS (solo texto): https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX Balanced VL (original): https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Variante MLX Fast VL (original): https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Referencia Q8_0 uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF

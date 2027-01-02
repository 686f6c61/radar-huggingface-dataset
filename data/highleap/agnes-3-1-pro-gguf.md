# HighLeap/Agnes-3.1-Pro-GGUF

## Resumen

Agnes-3.1-Pro-GGUF es la cuantizacion Q5_K_M, distribuida por HighLeap, del modelo multimodal Agnes-AI/Agnes-3.1-Pro, un modelo de lenguaje de tipo mezcla de expertos (MoE) con 197.682.708.160 parametros totales orientado a tareas de razonamiento y de "image-text-to-text". El modelo base combine un backbone MoE de ~146,5B parametros, una tabla PLE n-gram de ~51B (per-layer token embeddings) y una torre de vision ViT de ~0,45B, lo que da un total de ~198B.

Esta ficha es relevante para desarrolladores que necesiten ejecutar localmente un modelo de ~198B en infraestructura propia: la cuantizacion Q5_K_M reduce el peso a 154,9 GiB (166,3 GB) y permite un despliegue hibrido que mantiene la tabla PLE de 51B en memoria del sistema y los expertos del backbone en GPU. El modelo soporta 32k tokens de contexto en la configuracion de ejemplo y llega a ~1M de contexto con un consumo de cache KV estimado de ~57 GiB. Solo se publica ingles y chino como idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (backbone Qwen4-exp) + tabla PLE n-gram + ViT; 42 capas con atencion completa cada 4 y atencion lineal personalizada (`agnes_delta_attention`) en el resto |
| Parametros totales | 197.682.708.160 (~198B): ~146,5B backbone + ~51B tabla PLE + ~0,45B ViT |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo; soporta hasta ~1M con cache KV de ~57 GiB |
| Tipos de cuantizacion | Q5_K_M (expertos/backbone), Q8_0 (tabla PLE, `token_embd.weight`, `output.weight`, `blk.1.ple_key`, `blk.1.ple_value`), F16 (`blk.1.ple_conv1d`) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | other (licencia no estandar; consultar el terminos del modelo base) |
| Formato de pesos | GGUF (llama.cpp, generado con llama.cpp master b13880-era) |
| Tamano del repositorio | 332,6 GB (archivo principal Q5_K_M de 154,9 GiB / 166,3 GB) |
| Modelo base | Agnes-AI/Agnes-3.1-Pro (BF16) |
| Etiquetas Hub | gguf, quantized, qwen4exp, moe, reasoning, image-text-to-text, conversational, endpoints_compatible |
| Libreria | gguf |
| Torre de vision | No incluida en esta subida; mmproj F16 de 0,84 GiB aparte |

## Arquitectura y entrenamiento

Agnes-3.1-Pro es un transformer de tipo MoE con una topologia Qwen4-exp (`AgnesProForConditionalGeneration` mapeado a la arquitectura `qwen4exp`). El backbone consta de 42 capas que alternan atencion completa cada 4 capas con atencion lineal recurrente (`agnes_delta_attention`) en las demas, reduciendo el coste de atencion frente a un transformer denso puro. El modelo incorpora ademas una tabla PLE n-gram (per-layer token embeddings, ~51,2B parametros) que se recolecta de forma O(1) y puede mantenerse en memoria del sistema para ahorrar ~51 GiB de VRAM, y una torre de vision ViT de ~0,45B parametros para entrada de imagen, aunque esta ultima no esta incluida en esta subida GGUF.

La cuantizacion Q5_K_M se genero con `llama-quantize` desde el estado BF16 con llama.cpp master (b13880-era). Los expertos y el backbone emplean Q5_K_M, mientras que la tabla PLE se fija en Q8_0 mediante `--tensor-type`. El conversor genero `qwen4exp.attention.recurrent_layers` con todo en falso, por lo que se parcheo en sitio la mascara de capas: atencion completa cada 4 capas. Se indica que este parche es necesario para la validacion PLE-on-linear en tiempo de carga. El modelo tiene un modo de razonamiento que emite un bloque de etiquetas think antes de la respuesta. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `image-text-to-text` y tag `conversational`).
- Razonamiento con modo de razonamiento explicito (bloque de etiquetas think antes de la respuesta).
- Capacidad multimodal de entrada de imagen-texto a nivel de modelo base, aunque la torre de vision no esta incluida en este GGUF y debe descargarse por separado (mmproj F16, 0,84 GiB).
- Soporte de contexto largo: 32k en la configuracion de ejemplo y hasta ~1M con ~57 GiB de cache KV.
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con endpoints (`endpoints_compatible`), orientado a despliegue conversacional.
- Capacidad de ejecucion hibrida GPU/CPU: la tabla PLE puede permanecer en RAM del sistema.
- No se han publicado capacidades especificas de tool calling, function calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Razonamiento asistido en produccion local: el modelo base esta disenado como "reasoner" y emite un bloque de etiquetas think antes de la respuesta, lo que permite integrarlo en pipelines que requieran justificacion de la respuesta, siempre que se inspeccione o descarte el bloque antes de mostrar la respuesta al usuario.
- Despliegue en servidor de inferencia con llama-server: el archivo GGUF Q5_K_M de 154,9 GiB puede servirse con `llama-server`, con `-ngl 22` y `-c 32768`, manteniendo la tabla PLE en CPU (`-ot "per_layer_token_embd.weight=CPU"`), lo que reduce el requisito de VRAM en ~51 GiB.
- Atendicion a usuarios chino/ingles: el modelo soporta en/zh, lo que lo hace apto para conversaciones multi-turno en ambos idiomas con la ventana de 32k.
- Analisis de documentos extensos: el contexto de hasta ~1M tokens (con 57 GiB de cache KV) permite ingerir libros, contratos o repositorios completos y responder preguntas sobre ellos.
- Investigacion y experimentacion con arquitecturas MoE y atencion lineal: los patrones de capa (completa cada 4, lineal en el resto) y la tabla PLE son utililes para estudiar la eficiencia de atencion recurrente frente a transformer densos.
- Prototipado multimodal: aunque la torre ViT no esta incluida en el GGUF, el modelo base soporta image-text-to-text, por lo que se puede combinar con un mmproj F16 de 0,84 GiB para tareas como descripcion de imagenes o VQA (requiere descargar el mmproj aparte).
- Entornos con VRAM limitada: al permitir delegar la tabla PLE a la RAM del sistema, es viable ejecutar el modelo en configuraciones hibridas con un numero reducido de capas en GPU (`-ngl 22`), adecuado para nodos con memoria mixta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q5_K_M ocupa 154,9 GiB (166,3 GB) en disco; con la tabla PLE en RAM del sistema se ahorran ~51 GiB de VRAM, por lo que la parte en GPU del backbone (Q5_K_M) ronda los ~104 GiB en una carga completa, mas la cache KV.
- Cache KV: ~57 KB/token; 32k de contexto supone ~1,9 GiB y 1M de contexto ~57 GiB. Planificar VRAM/RAM en consecuencia.
- GPU recomendadas: no se especifican modelos concretos; por el volumen de pesos, se requieren configuraciones multi-GPU de clase servidor (varias A100/H100 o similar) o un despliegue hibrido GPU/RAM.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) a cuantizacion Q5_K_M salvo que se delegue la mayoria de capas a CPU (con `-ngl` bajo), lo que degradaria el throughput de forma significativa.
- Opciones de despliegue: llama.cpp (`llama-server`) es la via oficial documentada; el formato GGUF tambien permite usar Ollama y otros frontends compatibles con GGUF. No se mencionan vLLM ni TGI.
- Configuracion de ejemplo: `llama-server -m Agnes-3.1-Pro-Q5_K_M.gguf -ot "per_layer_token_embd.weight=CPU" -ngl 22 -c 32768 --load-mode none --jinja`.
- Throughput y latencia: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada; no disponible.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Agnes-3.1-Pro-GGUF (Q5_K_M) | 197.682.708.160 (~198B) | 32k (ejemplo); hasta ~1M | other | Cuantizacion Q5_K_M de Agnes-AI/Agnes-3.1-Pro; EN/ZH; modo de razonamiento |
| Agnes-AI/Agnes-3.1-Pro (base) | ~198B (146,5B+51B+0,45B) | no disponible | other | Modelo base BF16 del que deriva esta cuantizacion |
| Modelos alternativos | no disponible | no disponible | no disponible | No se proporcionan datos de modelos comparables en la informacion consultada |

## Limitaciones y advertencias

- La licencia es "other" y no se detalla el texto de la licencia en la informacion disponible; es imprescindible revisar los terminos del modelo base Agnes-AI/Agnes-3.1-Pro antes de cualquier uso comercial.
- Solo se soportan ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado.
- La torre de vision (mmproj, F16, 0,84 GiB) no forma parte de esta subida, por lo que las capacidades de imagen requieren descargar ese archivo por separado.
- El modelo emite un bloque de etiquetas think antes de la respuesta; debe filtrarse o procesarse antes de exponer la salida al usuario final.
- El parche de metadatos (`qwen4exp.attention.recurrent_layers` corregido a 42 capas con atencion completa cada 4) es necesario para la validacion PLE-on-linear en tiempo de carga; si se re-convierte el archivo con otro runner o version de llama.cpp puede perderse o volverse a corromper.
- La cuantizacion Q5_K_M puede introducir perdida de precision frente al base BF16, especialmente en tareas de razonamiento sensible; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El modelo es de tipo reasoner, por lo que la latencia por respuesta puede ser mayor que la de un modelo no-razonador.
- El repositorio ocupa 332,6 GB, lo que implica requisitos de almacenamiento considerables.
- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- [HighLeap/Agnes-3.1-Pro-GGUF en Hugging Face](https://huggingface.co/HighLeap/Agnes-3.1-Pro-GGUF)
- [Modelo base Agnes-AI/Agnes-3.1-Pro](https://huggingface.co/Agnes-AI/Agnes-3.1-Pro)
- llama.cpp (formato GGUF y `llama-server`): repositorio oficial de ggerganov/llama.cpp (no.link directo proporcionado en la informacion).

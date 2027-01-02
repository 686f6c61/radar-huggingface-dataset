# IteraCompute/Qwen3.8-27B-Riemann-8K-NVFP4

## Resumen

Qwen3.8-27B-Riemann-8K-NVFP4 es una cuantizacion de solo pesos en formato NVFP4 (perfil W4A16 con `compressed-tensors`) del modelo multimodal WaltonFuture/Qwen3.8-27B-Riemann-8K, un VLM de razonamiento y matematicas de 27B parametros bajo licencia MIT y arquitectura Qwen3_5ForConditionalGeneration. El trabajo lo firma IteraCompute, que reduce el artefacto original de 50,96 GiB en BF16 a 18,39 GiB, un 63,9 % menos, manteniendo en BF16/FP32 nativo los modulos sensibles: torre de vision, gates DeltaNet (in_proj_a/b, conv1d, A_log, dt_bias), embeddings, lm_head y normalizaciones.

El modelo resuelve el cuello de botella de memoria de un VLM de 27B en un unico GPU de consumo: el objetivo declarado es 1x RTX 4090 de 24 GB o un Mac de 32 GB, con despliegue directo en vLLM (`--max-model-len 8192`). La cuantizacion afecta a 400 matrices lineales (12,74 GiB empaquetados) y conserva 5,64 GiB de capas sensibles sin tocar, con un SQNR medio de reconstruccion de 20,461 dB (minimo 20,44 dB).

Su relevancia radica en que el modelo base (27B, MIT, razonamiento matematico, multimodal, con ventana de 8K) no tenia publicaciones previas en NVFP4 ni MXFP4; esta edicion es, segun el autor, la primera de la comunidad en ese formato, lo que habilita inferencia local de un VLM de ese tamano en hardware consumer o en una instancia unica de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con modulo DeltaNet; vision tower + LLM) |
| Parametros totales | 27B (en el nombre del modelo; recuento no verificado en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de despliegue con vLLM; nombre "Riemann-8K") |
| Tipos de cuantizacion | NVFP4 W4A16 (formato comprimido con `compressed-tensors`); modulos sensibles en BF16/FP32; existe edicion MXFP4 separada |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors en 5 shards; repo de 19,8 GB |

## Arquitectura y entrenamiento

El modelo es la cuantizacion de un VLM de la familia Qwen3.5/Qwen3.8, con clase `Qwen3_5ForConditionalGeneration`. La arquitectura combina una torre de vision (`model.visual.*`) con un modulo de lenguaje que incluye capas DeltaNet identificables por sus parametros `in_proj_a/b`, `conv1d`, `A_log` y `dt_bias`, ademas de gates. La cuantizacion NVFP4 se aplica solo a matrices lineales: 400 matrices comprimidas ocupando 12,74 GiB empaquetados, y 5,64 GiB de modulos protegidos que se mantienen sin cuantizar.

El proceso de cuantizacion, verificado con SQNR de reconstruccion por tensor offline, integridad estructural y comprobaciones de ausencia de NaN/Inf, alcanza un SQNR medio de 20,461 dB (minimo 20,44 dB, equivalente a un RMSE del 9,48 %). Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. El repositorio fija la revision upstream `22952f157a4a7ebbf05c66886be5cde1b8243e7c` de WaltonFuture/Qwen3.8-27B-Riemann-8K y publica un `SHA256SUMS` para verificacion bit-exact.

## Capacidades

- Generacion de texto y razonamiento, con etiquetas think para modo de razonamiento extendido.
- Razonamiento matematico destacado, segun los tags del modelo (reasoning, math).
- Capacidades de vision-lenguaje: entrada imagen-texto (pipeline image-text-to-text) gracias a una torre visual protegida en precision nativa.
- Comprension y generacion en ingles y chino.
- Conversacion multi-turno.
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se declara explicitamente).
- Capacidades de audio: no disponibles.

## Casos de uso

- Razonamiento matematico asistido: resolucion de problemas con muestra de pasos intermedios (etiquetas think), aprovechando el entrenamiento del modelo base en tareas matematicas y su contexto de 8192 tokens.
- Analisis de documentos con imagenes: extraccion de datos de tablas o graficos escaneados y posterior razonamiento sobre ellos, gracias a la torre de vision conservada en BF16.
- Asistente de investigacion en ingles y chino: lectura y resumen de material tecnico en ambos idiomas dentro de una ventana de 8K tokens.
- Despliegue local en estacion de trabajo: inferencia de un VLM de 27B en un unico RTX 4090 de 24 GB mediante vLLM, sin depender de API externa.
- Evaluacion comparativa de cuantizacion: uso del artefacto como referencia de calidad de reconstruccion (SQNR 20,461 dB) para medir el impacto de NVFP4 frente al BF16 original en tareas de vision-lenguaje.
- Servicio de API compatible con OpenAI: el tag `endpoints_compatible` permite exponer el modelo tras un endpoint compatible con el esquema de la plataforma IteraCompute o con vLLM.
- Prototipado de asistentes de escritorio: integracion en un agente local (IteraBot) para tareas de pregunta-respuesta sobre imagenes y texto sin GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion del autor es la metrica de reconstruccion de pesos: SQNR medio de 20,461 dB (minimo 20,44 dB; RMSE equivalente de 9,48 %), sin afirmaciones de precision a nivel de tarea mas alla del modelo upstream. El model-index oficial no declara resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto pesa 18,39 GiB (19,74 GB) en 5 shards; con activaciones y cache KV para 8192 tokens hay que sumar overhead, por lo que el objetivo declarado es 1x RTX 4090 de 24 GB o Mac de 32 GB.
- GPU recomendadas: RTX 4090 (24 GB) como minimo; tambien compatible con GPUs de datacenter (A100, H100) si se quiere margen de contexto o batching.
- Cabe en GPU de consumo: si, en una RTX 4090 de 24 GB; en Mac de 32 GB via descompresion en memoria.
- Opciones de despliegue: vLLM (`vllm serve IteraCompute/Qwen3.8-27B-Riemann-8K-NVFP4 --dtype auto --max-model-len 8192`); llama.cpp, Ollama y TGI no estan declarados como soportados en la informacion disponible (la cuantizacion es `compressed-tensors`, no GGUF).
- Latencia y throughput: no disponibles.
- Alternativa sin GPU: API en la plataforma IteraCompute (sujeta a una comision de servicio de pago del 8 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Qwen3.8-27B-Riemann-8K-NVFP4 | 27B | 8192 | NVFP4 W4A16 (`compressed-tensors`) | MIT | HF, vLLM |
| WaltonFuture/Qwen3.8-27B-Riemann-8K | 27B | 8192 | BF16 nativo | MIT | HF |
| IteraCompute/Qwen3.8-27B-Riemann-8K-MXFP4 | 27B | 8192 | MXFP4 | MIT | HF |
| Otras alternativas de 27B open-weight | no disponible | no disponible | no disponible | no disponible | no disponible |

La ventaja concreta frente al BF16 upstream es la reduccion de 50,96 GiB a 18,39 GiB (63,9 %), que lleva el modelo de un perfil de VRAM alto a uno compatible con una unica GPU de 24 GB. Frente a la edicion MXFP4 no se ofrecen datos comparativos de SQNR en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion de solo pesos: el autor no afirma precision a nivel de tarea; recomienda ejecutar evaluacion downstream en el hardware objetivo antes de produccion. La unica garantia es el SQNR de reconstruccion (20,461 dB medio) y la ausencia de NaN/Inf.
- El recuento de parametros del repo no esta verificado; los 27B proceden del nombre y de la model card, no de un conteo contrastado.
- Idiomas limitados a ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Ventana de contexto de 8192 tokens (segun el ejemplo de despliegue); textos o imagenes con mucho contenido asociado pueden truncarse.
- Riesgo de alucinacion en tareas de razonamiento y vision-lenguaje no cuantificado en la informacion disponible.
- Sesgos conocidos y datos de entrenamiento: no disponibles; heredados del modelo base.
- Licencia MIT heredada del upstream: permite uso comercial, pero conviene conservar los avisos de copyright y verificar la procedencia frente al `SHA256SUMS`.
- El servicio de API de IteraCompute aplica una comision no reembolsable del 8 % por canales de pago externos (terminos, clausula 8.1).
- La cuantizacion NVFP4 requiere soporte de `compressed-tensors` en el runtime; no es directamente portable a formatos GGUF.
- El modelo esta recien creado (2027-01-02) con 0 descargas y 0 likes: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3.8-27B-Riemann-8K-NVFP4
- Modelo base: https://huggingface.co/WaltonFuture/Qwen3.8-27B-Riemann-8K
- Edicion MXFP4: https://huggingface.co/IteraCompute/Qwen3.8-27B-Riemann-8K-MXFP4
- Perfil del autor: https://huggingface.co/IteraCompute
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Plataforma IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N

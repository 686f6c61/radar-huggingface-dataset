# IteraCompute/InternVL2-2B-NVFP4

## Resumen

InternVL2-2B-NVFP4 es una cuantizacion weight-only en formato NVFP4 (W4A16) del modelo vision-lenguaje OpenGVLab/InternVL2-2B, publicada por IteraCompute mediante la libreria `compressed-tensors`. El modelo base combina un encoder visual InternViT con un backbone de lenguaje InternLM2 de 2B parametros, y esta orientado a tareas image-text-to-text en entornos con recursos muy limitados.

La aportacion principal es la reduccion del peso del artefacto de 4,11 GiB (BF16) a 1,83 GiB (-55,4%), con 121 matrices lineales cuantizadas a 4 bits y 0,94 GiB de modulos sensibles (encoder visual, conector vision-lenguaje, cabeza de salida, embeddings y normalizaciones) preservados en BF16/FP32. El objetivo declarado es ejecutar el modelo en una unica GPU consumer o edge de 4 GB.

Es relevante ahora porque permite desplegar un VLM multimodal con licencia MIT en hardware de gama baja, con integracion en vLLM a traves de `compressed-tensors`. No obstante, el propio autor no aporta evaluaciones de precision por tarea: solo verifica la reconstruccion de pesos mediante SQNR (20,437 dB de media) y comprobaciones de integridad estructural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: encoder visual InternViT + conector MLP + LLM InternLM2 (transformer) |
| Parametros totales | 2B (modelo base; recuento sin verificar segun la ficha de Hugging Face) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (weight-only, `compressed-tensors`); modulos sensibles en BF16/FP32 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (1 shard, 1,83 GiB), `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de InternVL2-2B: un encoder de vision InternViT que procesa las imagenes, un conector MLP (`mlp1.*`) que proyecta las representaciones visuales al espacio del modelo de lenguaje y un backbone InternLM2 de 2B parametros para la generacion de texto. La cuantizacion es weight-only: los pesos de 121 matrices lineales se comprimen a NVFP4 (4 bits) con escalas, mientras que el encoder visual, el conector, la cabeza de salida, los embeddings y las normalizaciones se mantienen en BF16/FP32 (0,94 GiB del total).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF o DPO en el modelo base; la model card no detalla el proceso de entrenamiento de OpenGVLab/InternVL2-2B. La innovacion tecnica de esta publicacion es exclusivamente la cuantizacion arquitectura-consciente: preserva modulos sensibles y verifica la reconstruccion de pesos con un SQNR medio de 20,437 dB (minimo 20,42 dB, RMSE equivalente del 9,51%), con comprobaciones de cero valores NaN/Inf y sumas SHA256.

## Capacidades

- Generacion de texto a partir de imagenes y texto (image-text-to-text) en modo conversacional.
- Extraccion de caracteristicas multimodales (pipeline `feature-extraction`).
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y dialogo multi-turno con imagenes.
- Soporte limitado a dos idiomas: ingles y chino.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- No se documenta soporte de audio pese a que la model card menciona "vision/audio/norm/embedding" entre los modulos protegidos.

## Casos de uso

- Asistente visual en dispositivos edge: el artefacto de 1,83 GiB cabe en una GPU de 4 GB, lo que permite ejecutar un VLM local para describir imagenes o responder preguntas sobre capturas en equipos sin acceso a la nube.
- Moderacion de contenido visual en pipelines ligeros: clasificacion y descripcion de imagenes subidas por usuarios en un servicio con presupuesto de VRAM reducido.
- Extraccion de informacion de documentos escaneados: preguntas y respuestas sobre formularios o recibos en ingles o chino, con el modelo sirviendo como primera pasada antes de un OCR especializado.
- Prototipado de agentes multimodales: integracion en vLLM con `compressed-tensors` para validar flujos de vision-lenguaje en entornos de desarrollo con una sola RTX de gama media.
- Accesibilidad: generacion de descripciones textuales de imagenes en aplicaciones de escritorio con requisitos de privacidad (procesamiento local, sin envio de datos a terceros).
- Investigacion academica con recursos limitados: punto de partida cuantizado para experimentos de evaluacion de degradacion por cuantizacion FP4 en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card aparece vacio y el autor declara explicitamente que no se afirma ninguna mejora de precision por tarea respecto al modelo upstream OpenGVLab/InternVL2-2B. La unica metrica reportada es el SQNR de reconstruccion de pesos: 20,437 dB de media (minimo 20,42 dB, RMSE equivalente del 9,51%).

## Requisitos de hardware

- VRAM estimada para inferencia: el peso del modelo ocupa 1,83 GiB; con activaciones y cache KV, el objetivo declarado por el autor es una unica GPU consumer o edge de 4 GB en W4A16.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de FP4 en vLLM, o GPUs de 4-8 GB para despliegue en BF16 mixto; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: si, segun el autor, en GPUs de 4 GB o superiores (no se detallan modelos concretos como RTX 4090 o similares).
- Opciones de despliegue: vLLM (soporte declarado via `compressed-tensors`), transformers con `trust_remote_code` (el repo usa codigo personalizado, `internvl_chat`). No se menciona compatibilidad con llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/InternVL2-2B-NVFP4 | 2B | No disponible | NVFP4 (`compressed-tensors`), safetensors | MIT | Hugging Face |
| OpenGVLab/InternVL2-2B (upstream) | 2B | No disponible | BF16, safetensors | MIT | Hugging Face |
| IteraCompute/InternVL2-2B-MXFP4 | 2B | No disponible | MXFP4, safetensors | MIT | Hugging Face (referenciado en la model card) |

La diferencia principal frente al modelo upstream es el tamano del artefacto (1,83 GiB frente a 4,11 GiB) y la preservacion de modulos sensibles en BF16/FP32; la ficha no reporta comparativas de precision frente a alternativas. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor no aporta evaluaciones de precision por tarea; la degradacion real de calidad respecto al modelo BF16 debe medirse en el hardware y el caso de uso de destino antes de pasar a produccion.
- La cuantizacion weight-only W4A16 puede introducir errores acumulados en tareas de percepcion visual fina; el SQNR de 20,437 dB indica una reconstruccion aproximada, no exacta.
- Riesgo de alucinacion inherente al modelo base InternVL2-2B, no mitigado por la cuantizacion.
- Cobertura linguistica limitada a ingles y chino; no se garantiza buen rendimiento en castellano.
- El repositorio requiere codigo personalizado (`custom_code`, `trust_remote_code`), lo que implica revisar el codigo antes de ejecutarlo en entornos de produccion.
- Recuento de parametros sin verificar segun la ficha de Hugging Face; no se debe inferir el tamano de pesos ni la VRAM a partir de ese dato.
- Licencia MIT heredada del modelo upstream; permite uso comercial, pero se recomienda conservar la atribucion y revisar los terminos de la licencia del modelo base.
- El modelo base incluido en el perfil de cuantizacion procede de una revision fijada (`e4f6747bd20f139e637642c6a058c6bd00b36919`); los cambios posteriores del upstream no estan reflejados.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/InternVL2-2B-NVFP4
- Modelo base: https://huggingface.co/OpenGVLab/InternVL2-2B
- Edicion MXFP4: https://huggingface.co/IteraCompute/InternVL2-2B-MXFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Plataforma IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de la API: https://iteracompute.com/docs.html
- IteraBot: https://iteracompute.com/harness/
- Libreria compressed-tensors: https://github.com/vllm-project/compressed-tensors

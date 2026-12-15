# BobClawblaw/MiniMax-M3.1-Flash-MLX-mix256k

## Resumen

MiniMax-M3.1-Flash-MLX-mix256k es un checkpoint comunitario derivado de MiniMaxAI/MiniMax-M3.1-Flash, convertido por BobClawblaw para el motor nativo Metal de TensorFold (familia `minimax_m3`). Se trata de una cuantizacion con perdida (lossy) del modelo original, dimensionada para ejecutarse en un unico Apple M5 Ultra con 256 GB de memoria unificada. El modelo base es multimodal (`model_type` `minimax_m3_vl`, con el modelo de lenguaje bajo `text_config`) e incluye torre de vision y projector en bf16.

La conversion aplica cuantizacion afina de MLX con anchos mixtos: 4 bits en los expertos enrutados de las capas 22, 24 y 59 (las tres con mayor ganancia), 3 bits en los otros 57 expertos enrutados, y 8 bits en atencion, experto compartido, capas densas, embeddings y cabeza de salida. El checkpoint ocupa aproximadamente 189 GiB, incluyendo dos drafters (DSpark y DFlash2) de los que el motor carga solo uno.

Su relevancia radica en que permite servir un modelo de la clase MiniMax-M3.1-Flash en hardware Apple Silicon de gama alta con una ventana efectiva de 147.456 tokens usando cache key/value en bf16 exacto (el nombre "mix256k" proviene de los 262.144 tokens que ofrecia con cache int8). No es un modelo autonomo: depende de TensorFold y no carga en mlx-lm ni mlx-vlm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`minimax_m3_vl`), con mezcla de expertos enrutados y experto compartido; modelo de lenguaje bajo `text_config` |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 147.456 tokens con cache key/value bf16 exacto en 256 GB; 262.144 tokens con cache int8 |
| Tipos de cuantizacion | Afina MLX: 4 bits (grupos de 128) en expertos enrutados de capas 22, 24 y 59; 3 bits (grupos de 64) en los otros 57; 8 bits (grupos de 64) en atencion, experto compartido, capas densas, embeddings y cabeza de salida; router en fp32; torre de vision y projector en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax Community License (uso no comercial gratuito; uso comercial sujeto a atribucion y aviso o autorizacion); el drafter DFlash2 es Apache-2.0 |
| Formato de pesos | safetensors (layout MLX de cuantizacion afina); libreria `tensorfold`; ficheros `model-vision.safetensors`, `model-dspark.safetensors`, `model-dflash2.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con mezcla de expertos (MoE) que combina expertos enrutados con un experto compartido, mas una torre de vision y un projector para entrada de imagenes. La conversion no reentrena el modelo: cada ancho de cuantizacion es un reajuste por minimos cuadrados de los pesos NVFP4 originales (escalas y sesgos ajustados a los valores NVFP4, no un simple redondeo al vecino mas cercano). La atencion (q, k, v y las proyecciones del indexador lightning) y el resto de componentes densos derivan de los pesos MXFP8 originales, exactos en bf16 antes de cuantizar. El router se mantiene en fp32 tal como se publico.

La innovacion tecnica principal es el esquema de cuantizacion mixta orientado a memoria: se asignan 4 bits solo a las tres capas de expertos donde la perdida de calidad es menor, 3 bits al resto de expertos y 8 bits a los componentes sensibles. El checkpoint incluye dos drafters para decodificacion especulativa: el DSpark del release original y el DFlash2 de incoai, con sus proyecciones en el mismo layout afino. Segun la model card, el motor TensorFold carga uno de los dos. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en el modelo de lenguaje subyacente.
- Capacidades multimodales: torre de vision y projector en bf16, con entrada de imagenes.
- Atencion con indexador lightning y ventana larga (hasta 147.456 tokens con cache bf16 en 256 GB).
- Decodificacion especulativa mediante drafters DSpark y DFlash2.
- Ejecucion nativa en Apple Silicon via TensorFold (familia `minimax_m3`, Metal).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el checkpoint esta dimensionado para servir en un unico Apple M5 Ultra con 256 GB, lo que permite ejecutar un modelo de la clase MiniMax-M3.1-Flash sin GPU dedicada ni infraestructura en la nube, usando el motor Metal de TensorFold.
- Procesamiento de documentos largos: la ventana de 147.456 tokens con cache bf16 exacto permite analizar contratos, informes o bases de codigo extensas en una sola pasada, con menor riesgo de degradacion por cuantizacion de la cache.
- Analisis de imagenes y documentos escaneados: la torre de vision en bf16 sin cuantizar (solo la convolucion de patch en fp32) permite tareas de descripcion, extraccion de informacion y respuesta a preguntas sobre imagenes.
- Evaluacion comparativa de cuantizaciones: el checkpoint publica metricas de divergencia KL y acuerdo top-1 frente a los pesos NVFP4 del release, lo que lo hace util como referencia para estudiar el impacto de esquemas de cuantizacion mixta en modelos MoE.
- Investigacion en decodificacion especulativa: al incluir dos drafters intercambiables (DSpark y DFlash2), sirve para comparar estrategias de aceleracion de inferencia sobre el mismo modelo base.
- Prototipado no comercial de asistentes multimodales: la licencia MiniMax Community permite uso no comercial gratuito, adecuado para proyectos de investigacion y demos academicas.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a los pesos NVFP4 del release: divergencia KL de next-token y acuerdo top-1, calculadas sobre las 1.024 posiciones de una conversacion, con teacher forcing y cache key/value bf16 exacto de TensorFold (engine cb35b7c28).

| Checkpoint | Mean KL | Acuerdo top-1 |
|---|---|---|
| mix34 | 0.244 | 80,7% |
| mix256k | 0.295 | 78,4% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: aproximadamente 189 GiB de pesos (DSpark y DFlash2 incluidos; el motor carga un solo drafter), dimensionado para un Apple M5 Ultra con 256 GB de memoria unificada.
- Ventana efectiva: 147.456 tokens con cache key/value bf16 exacto en 256 GB; 262.144 tokens con cache int8.
- GPU: orientado a Apple Silicon (Metal). No se proporcionan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no disponible; el checkpoint esta pensado para memoria unificada de Apple Silicon de gama alta.
- Despliegue: exclusivamente TensorFold, familia `minimax_m3` (pull request #1235, en revision), con la receta `BobClawblaw/minimax-m31-flash-mlx-m5-ultra`. No carga en mlx-lm ni mlx-vlm.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M3.1-Flash-MLX-mix256k | no disponible | 147.456 (bf16) / 262.144 (int8) | KL 0.295, top-1 78,4% frente a NVFP4 | MiniMax Community | Hugging Face, requiere TensorFold |
| MiniMax-M3.1-Flash-MLX-mix34 | no disponible | no disponible | KL 0.244, top-1 80,7% frente a NVFP4 | MiniMax Community | Mencionado en la model card; intercambia ventana por calidad |
| MiniMaxAI/MiniMax-M3.1-Flash (release) | no disponible | no disponible | Referencia NVFP4 | MiniMax Community | Hugging Face |

No se dispone de datos de parametros ni de contexto del release original en la informacion proporcionada, por lo que la comparativa se limita a las variantes de cuantizacion documentadas.

## Limitaciones y advertencias

- Conversion con perdida: la cuantizacion mixta introduce degradacion medible (KL 0.295 y 78,4% de acuerdo top-1 frente al release NVFP4).
- Dependencia de motor: no carga en mlx-lm ni mlx-vlm; requiere TensorFold con la familia `minimax_m3`, cuyo pull request #1235 estaba en revision en el momento de la model card.
- Hardware muy especifico: 189 GiB de pesos exigen un Apple M5 Ultra con 256 GB; no es desplegable en equipos de consumo convencionales.
- Licencia: uso comercial restringido por la MiniMax Community License (requiere atribucion y aviso o autorizacion); el drafter DFlash2 tiene licencia Apache-2.0 independiente.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; aplican los riesgos habituales de modelos de lenguaje generativos.
- Idiomas soportados: no disponible.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/BobClawblaw/MiniMax-M3.1-Flash-MLX-mix256k
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Drafter DFlash2: https://huggingface.co/incoai/MiniMax-M3.1-Flash-DFlash2
- Motor TensorFold: https://github.com/ashhart/TensorFold
- Pull request de soporte `minimax_m3`: https://github.com/ashhart/TensorFold/pull/1235
- Receta de conversion: https://github.com/BobClawblaw/minimax-m31-flash-mlx-m5-ultra
- Licencia: https://huggingface.co/BobClawblaw/MiniMax-M3.1-Flash-MLX-mix256k/blob/main/LICENSE

# mesmertech/MAGI-2-SwiGLU-535

## Resumen

MAGI-2-SwiGLU-535 es una cuantizacion asimetrica de precision mixta del modelo MAGI-2 de Sand AI, un DiT (Diffusion Transformer) de tipo Mixture-of-Experts para generacion conjunta de video y audio, publicado por el usuario mesmertech en Hugging Face. El checkpoint cuantizado parte del modelo base `sand-ai/MAGI-2` y ocupa 275,7 GB (256,79 GiB) en disco, frente a los unos 482.000 millones de parametros del modelo original.

La propuesta tecnica del autor es aprovechar la asimetria de sensibilidad de las proyecciones SwiGLU (`up + 1`) combinada con la Gaussianizacion ConvRot-256 para aplicar precision distinta a la compuerta (`gate`, 5 bits) y a la proyeccion ascendente (`up`, 3 bits), empaquetando ambas en 4,0 bits por parametro. Segun la model card, este esquema iguala el tamano del formato W4A8-ConvRot (256,1 GiB) pero mejora entre 5,7 y 6,9 dB la relacion senal-ruido de las capas MoE enrutadas y conserva un 99,36 % de acuerdo con el router Top-8 del modelo original, frente al 95,1 % de W4A8.

Es relevante para desarrolladores e investigadores que quieran ejecutar un modelo de generacion de video y audio de escala muy grande en hardware con menos memoria que el checkpoint original, manteniendo capas criticas (adaptadores y capas de frontera) en precision completa. La licencia MAGI Model Community License v1.0 restringe el uso comercial sin autorizacion escrita de Sand AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) Mixture-of-Experts para video y audio; cuantizacion ConvRot-256 |
| Parametros totales | 270.340.997.484 (metadatos del Hub; la model card menciona 482B en el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta asimetrica: fp32 (adaptadores), bf16 (capas MM de frontera L00 y L39), int8 tensorwise ConvRot-256 (capas internas L01/L38 y proyecciones densas MoE), SwiGLU-535 (gate 5b + up 3b, 4,0 bpp) y LM5 (5,0 bpp) para `W_down`; codebooks Lloyd-Max Gaussianos LUT5 (32 B) y LUT3 (8 B) |
| Idiomas soportados | no disponible |
| Licencia | magi-model-community-license (MAGI Model Community License Agreement v1.0); solo uso no comercial |
| Formato de pesos | safetensors (shards cuantizados con indices `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo base MAGI-2 es un DiT con capas de mezcla expertas (MoE) que genera video y audio de forma conjunta, y admite las tareas text-to-video, image-to-video y generacion de audio. Esta ficha corresponde a una modificacion no oficial del checkpoint: no hay entrenamiento nuevo, sino conversion de los pesos del transformer a formatos cuantizados con escalas por fila y codebooks Gaussianos Lloyd-Max universales.

La conversion aplica criterios diferenciados por componente. Los adaptadores `pre_adapter` y `post_adapter` se mantienen en fp32 sin perdida; las capas de mezcla multimodales de frontera (L00 y L39) se conservan en bf16 para eliminar los valores atipicos de 68,5 sigma y 190,8 sigma que el autor senala; las capas internas (L01 y L38) y las proyecciones densas MoE (`qkv`, `proj`, `split`, `merge`, `shared`, `modality`) pasan a int8 tensorwise por fila con ConvRot-256. Las proyecciones enrutadas usan `swiglu_53_convrot` en `W_gate_up` (4096 x 4096 x 512, con gate a 5 bits y up a 3 bits empaquetados en 1 byte por par) y `lm5_bp_convrot` en `W_down` (4096 x 512 x 2048, plano bajo de 4 bits y plano alto de 1 bit). No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de texto a video y de imagen a video.
- Generacion de audio asociada al video (el modelo base combina audio y video).
- Mezcla de expertos con enrutamiento Top-8 en las capas MoE.
- Salida de video con resolucion y duracion no disponibles en la ficha.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no disponible.
- Soporte multilingue: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Prototipado academico de generacion de video: investigadores sin licencia comercial pueden ejecutar el checkpoint en un servidor con un solo nodo de GPUs de 512 o 640 GB y comparar la degradacion de calidad frente al modelo en fp16.
- Generacion de clips de imagen a video para demostraciones o materiales internos no comerciales: la tarea image-to-video esta declarada en la pipeline del repositorio y el checkpoint cabe en menos de 256,79 GiB de disco, reduciendo los requisitos respecto al base.
- Validacion de tecnicas de cuantizacion para modelos DiT de gran escala: el propio autor publica metricas de SNR en capas MoE y acuerdo de enrutamiento Top-8, por lo que sirve como referencia en estudios de precision mixta.
- Experimentacion con generacion audiovisual conjunta: el modelo produce video y audio en una sola pasada, lo que facilita pruebas de sincronizacion audiovisual sin usar dos pipelines separados.
- Investigacion sobre desigualdad de sensibilidad en SwiGLU: la asignacion asimetrica gate 5b / up 3b permite medir el impacto por rama sin cambiar el resto del grafo.
- Evaluacion de infraestructura de inferencia para MoE cuantizados: util para comparar throughput y consumo de VRAM de esquemas ConvRot en despliegues de investigacion, siempre dentro del uso permitido por la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de video o audio en la informacion disponible. La model card solo aporta metricas de la propia cuantizacion:

| Metrica | MAGI-2-SwiGLU-535 | W4A8-ConvRot |
|---|---|---|
| Tamano en disco | 275,73 GB (256,79 GiB) | 256,1 GiB |
| SNR en capas MoE enrutadas | +5,7 a +6,9 dB sobre W4A8 | referencia |
| Acuerdo con router Top-8 | 99,36 % | 95,1 % |

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 256,79 GiB solo para los pesos del transformer cuantizado; hay que anadir memoria para activaciones, latentes de difusion, decodificadores de video y audio y el resto de componentes del pipeline, que no se detallan en la informacion disponible.
- GPU recomendadas: no hay recomendaciones publicadas por el autor; por tamano, un nodo con 4 a 8 GPUs de 80 GB (A100, H100) o una GPU de 141 GB (H200) es el perfil plausible, sin confirmacion oficial.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas consumer actuales sin un esquema de descarga por capas muy agresivo.
- Opciones de despliegue: no disponible. El formato es safetensors cuantizado con codebooks propios, por lo que no se garantiza carga directa en vLLM, llama.cpp o Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MAGI-2-SwiGLU-535 | 270.340.997.484 (metadatos) | no disponible | MAGI Model Community License (no comercial) | Hugging Face, repo de 275,7 GB |
| sand-ai/MAGI-2 (base) | 482B MoE segun la model card | no disponible | MAGI Model Community License | Hugging Face |
| W4A8-ConvRot (referencia citada) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de contexto ni de benchmarks comparativos con otros modelos de generacion de video y audio.

## Limitaciones y advertencias

- La cuantizacion introduce perdida en las proyecciones enrutadas: aunque el acuerdo de router es del 99,36 %, no hay evaluaciones publicadas de calidad perceptual del video o audio resultante.
- Es una modificacion no oficial de MAGI-2; Sand AI no la respalda ni la ha validado.
- Restriccion de licencia: uso solo no comercial. Cualquier uso por una organizacion con animo de lucro o el alojamiento de inferencia para terceros, incluso gratuito, requiere licencia escrita de Sand AI (opensource@sand.ai).
- La seccion V.2 de la licencia prohibe usar el modelo o sus salidas para desarrollar o mejorar otros modelos de IA sin autorizacion previa; solo se exceptuan derivados no comerciales basados en los pesos de MAGI-2.
- Al redistribuir hay que mantener la licencia, el aviso y la atribucion, identificar las modificaciones e informar a los receptores de las mismas restricciones.
- No hay informacion sobre idiomas, sesgos, resolucion, duracion de video ni requisitos exactos de inferencia; la model card no los documenta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- El checkpoint depende de codebooks Lloyd-Max y formatos de empaquetado propios (`swiglu_53_convrot`, `lm5_bp_convrot`); sin el codigo de carga adecuado los shards no son interpretables por herramientas estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mesmertech/MAGI-2-SwiGLU-535
- Modelo base: https://huggingface.co/sand-ai/MAGI-2/tree/main
- Contacto de licencias de Sand AI: opensource@sand.ai

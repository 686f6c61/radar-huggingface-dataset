# local-inference-lab/NemoChonk-Nano-95B-A7B-Preview

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo multimodal de tipo image-text-to-text desarrollado por local-inference-lab, derivado de la familia Mistral 5 Nano y distribuido en formato de paquetes firmados del runtime FLARE. Se trata de un modelo Mixture-of-Experts (MoE) con 95.000 millones de parámetros totales y 7.000 millones activos por token, orientado a inferencia local en una única GPU de gama profesional.

El modelo se publica como paquete preparado y firmado para el runtime nativo en Rust de NVIDIA (FLARE >= v0.7.8), con kernels precompilados y grafos de ejecución capturados. No es cargable mediante Transformers, vLLM, SGLang ni llama.cpp, lo que lo convierte en un artefacto dependiente de un runtime específico.

Su relevancia reciente radica en la combinación de tres factores: una ventana de contexto de 1.048.576 tokens, visión Pixtral integrada, y la capacidad de residir por completo en una RTX PRO 6000 Blackwell de 96 GB (62,15 GiB de VRAM, sin offload) gracias a cuantización MXFP4 y a la técnica denominada Compact-Sparse C2. Las cifras de velocidad verificadas por el autor son de 391,8 tok/s con decodificación especulativa MTP-3 y 2.081 tok/s a concurrencia 16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal, derivada de Mistral 5 Nano |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4, MXFP8, FP8, BF12, BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Paquete firmado FLARE (weights preparados + kernels precompilados + execution graphs + publisher.json); no compatible con safetensors estandar, GGUF ni otros formatos de vLLM/llama.cpp |
| Pipeline declarado | image-text-to-text |
| Hardware objetivo | 1x NVIDIA RTX PRO 6000 Blackwell (96 GB, SM120, TP=1) |
| Revision publicada | gb202 |
| Tamano del repositorio | 124,6 GB |
| Tamano del paquete gb202 | 58,24 GiB |

## Arquitectura y entrenamiento

La informacion disponible indica que NemoChonk-Nano-95B-A7B-Preview es un modelo MoE de la familia Mistral 5 Nano, con 95B parámetros totales y 7B activos. Incorpora un encoder de visión Pixtral para entrada de imagenes junto a texto. Sobre la arquitectura se aplica una optimizacion propietaria denominada Compact-Sparse C2, que el autor presenta como sin perdida de calidad: 0,00000 KL de divergencia respecto a la referencia, con 10/10 en T1, 16/16 en el benchmark hotel y 4/4 en NIAH. El modelo soporta decodificacion especulativa Multi-Token Prediction (MTP) con 3 o 7 tokens de borrador configurables.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF/DPO) ni la metodologia concreta de Compact-Sparse C2 mas alla de las metricas reportadas. Tampoco hay datos sobre longitud de entrenamiento o recetas de destilacion.

## Capacidades

- Generacion de texto multimodal: entrada combinada de imagen y texto (pipeline image-text-to-text) con vision Pixtral.
- Razonamiento y generacion de texto con ventana de contexto de 1.048.576 tokens.
- Tool calling con formato Mistral, expuesto a traves de la API compatible con OpenAI que sirve el runtime FLARE en `/v1`.
- Decodificacion especulativa mediante Multi-Token Prediction (MTP) con 3 o 7 tokens de borrador.
- Cache KV en GPU de hasta 5.283.840 tokens (32,27 GiB de VRAM en el paquete gb202, 741 snapshots, 0 B de offload).
- Codigo y matematicas: no hay datos especificos publicados; la ficha del autor no reporta benchmarks de codigo o matematicas.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta declarado en el repositorio).
- Soporte de agentes y razonamiento multi-paso: no declarado explicitamente, aunque la exposicion via API compatible con OpenAI y el soporte de tool calling lo hacen tecnicamente posible.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes (capturas, fotos de producto) junto al texto del usuario y mantiene conversaciones con contexto de hasta 1 MB de tokens, lo que permite adjuntar historiales largos e imagenes sin truncar.
- Analisis de documentos extensos con imagenes: la ventana de 1.048.576 tokens y la vision Pixtral permiten procesar informes, manuales o expedientes completos con figuras y diagramas en una sola pasada.
- Inferencia local en estacion de trabajo: residiendo integramente en una RTX PRO 6000 Blackwell (96 GB) con 62,15 GiB de VRAM y 0 B de offload, es adecuada para entornos donde no se puede enviar datos a la nube.
- Agentes con tool calling: el servidor expone la API compatible con OpenAI en `/v1`, por lo que se puede conectar directamente a frameworks de agentes que usen el formato Mistral para funciones.
- Servicio de alta concurrencia: las cifras verificadas de 2.081 tok/s a concurrencia 16 y 391,8 tok/s en flujo único con MTP-3 son relevantes para despliegues multi-usuario con un solo GPU.
- Analisis de larga duracion con cache KV reutilizable: la cache en GPU de 5,28M tokens permite mantener contextos de trabajo persistentes sin recomputar prefill entre turnos.
- Prototipado de investigacion sobre MoE multimodal: 95B totales con 7B activos facilita experimentos sobre decodificacion especulativa, cuantizacion MXFP4/FP8 y politicas de KV cache sin necesidad de un cluster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta exclusivamente las siguientes metricas de fidelidad y rendimiento del runtime:

| Metrica | Valor |
|---|---|
| Divergencia KL con Compact-Sparse C2 | 0,00000 (sin perdida) |
| T1 | 10/10 |
| Hotel | 16/16 |
| NIAH | 4/4 |
| Velocidad MTP-3 (flujo unico) | 391,8 tok/s (489,9 pk) |
| Velocidad a concurrencia C=16 | 2.081 tok/s |
| Prefill 8K | 29,3K tok/s |
| Prefill 128K | 26,7K tok/s |
| Cache KV en GPU | 5.283.840 tok / 32,27 GiB / 741 snap / 0 B offload |

No hay cifras de MMLU, HumanEval, GSM8K ni de benchmarks de vision comparables con otros modelos.

## Requisitos de hardware

- VRAM estimada: 62,15 GiB para el paquete gb202 completo en MXFP4 con cache KV incluida (32,27 GiB de cache KV, 58,24 GiB de paquete).
- GPU recomendada: 1x RTX PRO 6000 Blackwell de 96 GB (SM120, TP=1). Es el unico hardware con revision publicada.
- No cabe en GPUs de consumo: las RTX 4090 (24 GB) o RTX 5090 (32 GB) no tienen VRAM suficiente para alojar el paquete completo sin offload.
- Opciones de despliegue: exclusivamente el runtime FLARE de NVIDIA en version >= v0.7.8 (Rust nativo). Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Exportacion a GGUF o safetensors: no disponible en el repositorio.
- Latencia y throughput: 391,8 tok/s en flujo unico con MTP-3, 2.081 tok/s con C=16, prefill de 29,3K tok/s para 8K y 26,7K tok/s para 128K.

## Comparativa con modelos similares

| Modelo | Parametros (totales / activos) | Contexto | Vision | Licencia | Runtime |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | 1.048.576 | Si (Pixtral) | mistral-5-ecosystem-open-weight-license | FLARE (formato propietario) |
| Mistral 5 Nano (modelo base referenciado) | no disponible | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | no disponible |
| Alternativas MoE de tamano comparable | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

El modelo base se identifica como Mistral 5 Nano, pero no se han incluido en la informacion datos comparativos de parametros, contexto ni rendimiento frente a el. Tampoco hay benchmarks comparados con otros MoE multimodales de la misma categoria.

## Limitaciones y advertencias

- Portabilidad muy limitada: el formato FLARE firmado solo es cargable por el runtime FLARE de NVIDIA; no funciona con Transformers, vLLM, SGLang ni llama.cpp, lo que supone dependencia total del proveedor del runtime y de NVIDA.
- Licencia no estandar: la licencia mistral-5-ecosystem-open-weight-license es de tipo "other"; las condiciones comerciales concretas no estan detalladas en la informacion proporcionada y deben revisarse en LICENSE.md antes de uso en produccion.
- Idiomas no declarados: no se especifica que idiomas soporta el modelo, lo que impide garantizar calidad en castellano u otros idiomas distintos del ingles.
- Ausencia de benchmarks publicados: no hay cifras verificadas de MMLU, HumanEval, GSM8K ni de calidad de vision, lo que dificulta la comparacion objetiva con modelos equivalentes.
- Las metricas de calidad reportadas (0,00000 KL, NIAH, hotel) son internas del autor y se refieren a la fidelidad del runtime de cuantizacion, no a la calidad del modelo base.
- Riesgo de alucinacion: no disponible informacion especifica; se aplican las advertencias estandar de los modelos de lenguaje, agravadas por la ausencia de datos de alineacion.
- Requisitos de hardware no consumibles: no cabe en GPU de consumo (24-32 GB), lo que limita el uso a estaciones con RTX PRO 6000 Blackwell o superiores.
- Dependencia de version de runtime: se requiere FLARE >= v0.7.8; versiones anteriores u otros entornos no estan soportados.
- Repositorio sin popularidad: 32 descargas y 1 like en el momento de la consulta, lo que implica poca validacion comunitaria independiente.
- Estado "Preview": el propio nombre indica que es una version preliminar, sin garantias de estabilidad de API, pesos o soporte a largo plazo.
- Las etiquetas del repo mencionan BF12 y MXFP8, pero el paquete gb202 publicado se describe en MXFP4; no hay detalle sobre disponibilidad de otras variantes.

## Enlaces

- Hugging Face (repositorio): https://huggingface.co/local-inference-lab/NemoChonk-Nano-95B-A7B-Preview
- Guia de configuracion gb202: https://huggingface.co/local-inference-lab/NemoChonk-Nano-95B-A7B-Preview/blob/gb202/README.md
- Runtime FLARE (NVIDIA): https://github.com/NVIDIA/flare-local-inference
- FLARE Launchpad: https://flare.local-inference-lab.ai/?model=recipe-mistral5-nano
- FLARE releases: https://flare.local-inference-lab.ai/releases
- Discord de Local Inference Lab: https://discord.com/invite/localinferencelab

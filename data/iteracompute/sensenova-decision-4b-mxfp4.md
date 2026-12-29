# IteraCompute/SenseNova-Decision-4B-MXFP4

## Resumen
SenseNova-Decision-4B-MXFP4 es una cuantizacion de precision mixta en formato OCP MXFP4 del modelo multimodal sensenova/SenseNova-Decision-4B, desarrollada por IteraCompute. El modelo base es un sistema de 4B parametros basado en el backbone Qwen3.5-4B con cabeceras especializadas para decisiones tipadas (typed decisions), grounding espacial de imagenes y grounding temporal de video. El problema que resuelve es el de producir salidas estructuradas y verificables (coordenadas de cajas delimitadoras, intervalos temporales y decisiones con nivel de confianza) a partir de entradas imagen-texto y video-texto, mas que generar texto libre.

La version MXFP4 comprime los pesos de 8.47 GiB a 5.37 GiB (-36.6%) mediante cuantizacion por bloques de 32 pesos con escalas E8M0 (busqueda MSE de tres candidatos por bloque), mientras preserva integramente en BF16 el vision tower, las cabeceras de grounding y confianza, las compuertas DeltaNet, los embeddings, el lm_head y todas las RMSNorm. El resultado es un checkpoint desplegable en una unica GPU de 4-6 GB, compatible con Blackwell, Marlin y AMD ROCm.

Su relevancia actual radica en que permite ejecutar un modelo multimodal con capacidades de grounding casi a nivel de modelo completo en GPU de consumo, manteniendo SQNR medio de 19.013 dB, y liberarlo bajo licencia Apache-2.0 con articulos de verificacion reproducibles (SHA256SUMS, quantization-run.json).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal híbrido con backbone Qwen3.5-4B (incluye atención lineal DeltaNet) + vision tower + cabeceras de decision/grounding espacial y temporal |
| Parametros totales | 4B (modelo base SenseNova-Decision-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, group_size=32, escalas E8M0 con búsqueda MSE de 3 candidatos por bloque); cuantizacion de 96 proyecciones lineales, resto en BF16 nativo |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards, 844 tensores, 5.37 GiB) |

## Arquitectura y entrenamiento
El modelo base SenseNova-Decision-4B es un modelo multimodal image-text-to-text construido sobre el backbone Qwen3.5-4B, que incorpora atencion lineal DeltaNet junto a atencion estandar y un vision tower. Sobre ese backbone se añaden cabeceras especializadas: bbox_head y bbox_confidence_head para localizacion espacial de objetos en imagenes, y temporal_head y temporal_confidence_head para localizacion temporal de eventos en video. El modelo esta diseñado para emitir decisiones tipadas con confianza calibrada, en contraste con la generacion libre de texto.

La version MXFP4 es un proceso de cuantizacion post-entrenamiento realizado por IteraCompute a partir del commit e45a98aeb216903eb96e8f0b446b93a2e1d4a454 del modelo base. Se cuantizan 96 proyecciones lineales (1.12 GiB) usando bloques de 32 pesos con escalas E8M0 seleccionadas por busqueda MSE entre tres candidatos (E_base-1, E_base, E_base+1); el resto del modelo (4.25 GiB) se preserva en BF16 nativo, incluido el vision tower, las proyecciones de self-attention (--protect-attention), las compuertas DeltaNet (in_proj_a, in_proj_b, A_log, dt_bias, conv1d), los embeddings, el lm_head y todas las RMSNorm. El resultado reportado es un SQNR medio lineal de 19.013 dB con minimo de 18.87 dB y un RMSE aproximado del 11.20%.

## Capacidades
- Generacion de texto multimodal con entradas de imagen y video (pipeline image-text-to-text).
- Decisiones tipadas (typed decisions) con niveles de confianza calibrados.
- Grounding espacial: deteccion y localizacion de objetos mediante coordenadas de cajas delimitadoras.
- Grounding temporal: localizacion de eventos y segmentos en video.
- Razonamiento multimodal y conversacion multi-turno en formato conversational.
- Capacidades bilingues en ingles y chino.
- Integracion con tool calling / function calling no documentada de forma explicita (no disponible).
- Modo de razonamiento explicito (etiquetas think) no documentado (no disponible).
- Soporte de agentes multi-paso: no documentado de forma explicita (no disponible).

## Casos de uso
- Analisis de documentos y pantallas: el modelo puede recibir capturas o fotografias de interfaces y localizar elementos concretos mediante cajas delimitadoras, util para automatizacion de formularios y extraccion estructurada de informacion.
- Anotacion automatica de video: dado que incluye temporal_head y temporal_confidence_head, puede segmentar eventos y marcar intervalos temporales en videos de inspeccion industrial, grabaciones de seguridad o archivos de vigilancia.
- Grounding visual en asistentes de accesibilidad: permite describir objetos localizados en el escenario y devolver coordenadas calibradas, util para sistemas que describen el entorno a personas con discapacidad visual.
- Verificacion de calidad y deteccion de defectos en imagenes de linea de produccion: la combinacion de grounding espacial con confianza calibrada permite marcar regiones defectuosas y asignar un nivel de confianza verificable.
- Procesamiento de video en tiempo casi real en GPUs de consumo: el checkpoint cabe en 1x GPU de 4-6 GB (Blackwell, Marlin o AMD ROCm), permitiendo desplegar pipelines de analisis de video en equipos locales sin infraestructura dedicada.
- Moderacion de contenido multimodal: al clasificar imagenes y videos con salidas tipadas y confianza, se puede integrar en pipelines de moderacion que requieran decisiones auditables.
- Sistemas de recuperacion de contenido visual en buscadores internos: combina descripcion, localizacion espacial y segmentacion temporal para indexar imagenes y video con etiquetas estructuradas.
- Automatizacion de robotica basica asistida: las cajas delimitadoras con confianza pueden servir como entrada a controladores que se benefician de grounding visual de baja latencia en GPU local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta unicamente metricas de fidelidad de cuantizacion: SQNR medio lineal de 19.013 dB, minimo de 18.87 dB y RMSE aproximado de 11.20% sobre las 96 proyecciones cuantizadas. Tambien reporta la reduccion del tamaño del checkpoint de 8.47 GiB a 5.37 GiB (-36.6%).

## Requisitos de hardware
- VRAM estimada para inferencia: 5.37 GiB de pesos; con overhead de activaciones y cache KV, el autor recomienda 1x GPU de 4-6 GB como tier practico. Para el BF16 de referencia se indica 1x 12-16 GB.
- GPU recomendadas: NVIDIA Blackwell (compatibilidad MXFP4 nativa), GPUs con soporte Marlin (Ampere/Hopper via kernel Marlin) y AMD ROCm.
- Cabe en GPU de consumo: si, en GPUs de 6 GB o superiores con soporte de kernels MXFP4/W4A16 (el autor lo situa en el tier de 4-6 GB).
- Opciones de despliegue: vLLM (libreria declarada library_name: vllm, con soporte compressed-tensors), rocm para AMD; no se documenta compatibilidad explicita con llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / detalle | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| ItraCompute SenseNova-Decision-4B-MXFP4 | 4B | no disponible | SQNR 19.013 dB; checkpoint 5.37 GiB | Apache-2.0 | Hugging Face |
| IteraCompute SenseNova-Decision-4B-NVFP4 | 4B | no disponible | ~4.0 GiB (~-53% vs BF16), SQNR medida en su repo; solo GPU Blackwell | Apache-2.0 | Hugging Face |
| sensenova/SenseNova-Decision-4B (BF16) | 4B | no disponible | Referencia sin cuantizar, 8.47 GiB | Apache-2.0 | Hugging Face |

El eje diferencial entre las dos versiones cuantizadas es el hardware objetivo: NVFP4 maximiza fidelidad y compresion en Blackwell, mientras MXFP4 sacrifica algo de compresion para ganar versatilidad en GPUs NVIDIA Ampere/Hopper via Marlin y en AMD ROCm.

## Limitaciones y advertencias
- El recuento de parametros de la ficha de Hugging Face aparece marcado como "sin verificar"; no se debe inferir tamaño de pesos ni VRAM a partir de el. El tamaño real del checkpoint si esta verificado en 5.37 GiB.
- Los idiomas soportados se limitan a ingles y chino; el rendimiento en castellano y otros idiomas no esta documentado.
- No hay datos publicados de benchmarks (MMLU, HumanEval, GSM8K u otros), por lo que no se puede comparar de forma cuantitativa con modelos de la misma categoria.
- La cuantizacion MXFP4 introduce un RMSE aproximado del 11.20% en las 96 proyecciones lineales cuantizadas; las cabeceras de grounding y confianza se mantienen en BF16 para mitigar deriva en coordenadas, pero el efecto sobre precision final no esta medido en benchmarks publicos.
- La longitud de contexto no esta indicada en la model card; no se puede confirmar el limite maximo de tokens.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el modelo base es un modelo multimodal con datos de entrenamiento no descritos; los sesgos hereditarios no estan documentados.
- La version MXFP4 no es compatible con todos los runtimes: requiere kernels con soporte compressed-tensors/MXFP4 (vLLM, Marlin, ROCm); no se garantiza funcionamiento en llama.cpp, Ollama o TGI.
- La model card incluye informacion de cuantizacion y verificacion, pero no describe la composicion del dataset de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Enlaces
- Hugging Face (checkpoint MXFP4): https://huggingface.co/IteraCompute/SenseNova-Decision-4B-MXFP4
- Modelo base BF16: https://huggingface.co/sensenova/SenseNova-Decision-4B
- Hermano NVFP4: https://huggingface.co/IteraCompute/SenseNova-Decision-4B-NVFP4
- Coleccion de cuantizaciones IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-171-models-6b17b7402d966c3919ccd775
- Catalogo de modelos IteraCompute: https://iteracompute.com/models/
- Aplicacion IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio de referencia del commit de cuantizacion: no disponible como URL directa; se cita el commit e45a98aeb216903eb96e8f0b446b93a2e1d4a454 en la model card.
- Paper, blog o demo adicionales: no disponibles.

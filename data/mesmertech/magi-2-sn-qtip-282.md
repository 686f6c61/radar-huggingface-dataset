# mesmertech/MAGI-2-SN-QTIP-282

## Resumen

MAGI-2 SN-QTIP-282 es un checkpoint cuantizado del modelo MAGI-2 de Sand AI, un transformer de difusion (DiT) multimodal de tipo mixture-of-experts capaz de generar video y audio, incluyendo la modalidad de imagen a video. La cuantizacion la publica el usuario mesmertech en Hugging Face y se presenta como una modificacion no oficial del modelo base `sand-ai/MAGI-2`, que en su version original se describe en la model card como un MoE de 482.000 millones de parametros.

El checkpoint aplica una tecnica propia llamada Adaptive Super-Neuron Sorting combinada con una cuantizacion en retícula trellis (`QTIP-L12`) y rotaciones ConvRot-256, con el objetivo de reducir el peso del transformer hasta unos 172,79 GB repartidos en 41 shards, es decir, unos 96 GiB menos que otras alternativas de cuantizacion mencionadas por el autor (`SwiGLU-535` y `W4A8-ConvRot`). Segun la model card, el resultado cabe de forma residente en 192 GiB de VRAM (por ejemplo, 4x L40S o 2x RTX PRO 6000) con unos 31 GiB de margen para activaciones y cache KV.

La relevancia de esta publicacion es operativa: permite ejecutar un modelo de generacion de video con audio de escala muy grande en un cluster de GPU de gama profesional, sin recurrir a un numero mayor de aceleradores. El repositorio tiene muy poca traccion en el momento de la consulta (0 descargas y 2 likes) y su licencia restringe explicitamente el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) multimodal con mixture-of-experts (MoE) en las capas enrutadas; el checkpoint mantiene un backbone protegido y pesos MoE enrutados cuantizados |
| Parametros totales | 184.392.238.533 segun metadatos del Hub; la model card describe el modelo base como MoE de 482B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `sn_qtip_l12` (trellis QTIP-L12 de 12 bits de estado) con tasas de 1,5 / 2,0 / 2,5 / 3,0 / 3,5 bpp en los pesos MoE enrutados; `int8_tensorwise` ConvRot-256 en proyecciones densas; FP32 y BF16 sin perdida en capas frontera, adaptadores, normas, routers y sinks |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (etiqueta `license: other`); solo uso no comercial |
| Formato de pesos | safetensors (41 shards en el repositorio del modelo base segun la model card) |

## Arquitectura y entrenamiento

El modelo base es un DiT multimodal de Sand AI que combina generacion de video y de audio, con soporte de text-to-video e image-to-video, y un bloque MoE enrutado cuyas neuronas ocultas tienen anchura 2048 por experto. El checkpoint cuantizado conserva un backbone "protegido" de 20,27 GiB con adaptadores pre y post en FP32, capas multimodales frontera L00 y L39 en BF16 (para evitar valores atipicos de 68,5σ y 190,8σ), capas multimodales internas L01 y L38 y proyecciones densas del MoE (`qkv`, `proj`, `split`, `merge`, `shared_*`, `modality_*`) en INT8 por fila con rotacion ConvRot-256, ademas de normas, routers, sinks y capas `mhc_*` y `linear_g` en FP32.

Los pesos MoE enrutados (`W_gate`, `W_up`, `W_down`) se rotan con ConvRot-256 (Hadamard ortonormal de base 4, H256) y se codifican en bloques circulares tail-biting de 256 elementos sobre un trellis De Bruijn de 12 bits con 4096 estados, usando dos tablas universales compartidas por todas las capas y modelos (LUT_V1 para tasas enteras y LUT_V2 para tasas semienteras). La decodificacion es paralela en O(1) por peso mediante un desplazamiento circular de 32 bits, sin dependencia serial dentro del bloque. Las tasas empleadas y sus SQNR medidos sobre gaussiana unitaria son: 1,5 bpp (8,45 dB frente a un limite de Shannon de 9,03 dB), 2,0 bpp (11,35 dB), 2,5 bpp (14,11 dB), 3,0 bpp (17,13 dB) y 3,5 bpp (19,60 dB).

La cuantizacion es 100% data-free: no se usan datos de calibracion. La importancia de cada neurona se calcula sin datos como el producto de normas L2 entre columnas de `W_gate` y filas de `W_down`, y se ordena en tres niveles: Tier 0 (1024 neuronas, Q0+Q1), Tier 1 (512, Q2) y Tier 2 (512, Q3). Dentro de cada nivel se aplica intercalado estricto de bloques de 256 para igualar la varianza, y la misma permutacion se aplica offline a `W_gate`, `W_up` y `W_down`, de modo que no hay despermutacion en tiempo de ejecucion.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base uso RLHF o DPO. El checkpoint en si no entrena ningun parametro: solo convierte pesos.

## Capacidades

- Generacion de video a partir de texto (pipeline declarado: `text-to-video`).
- Generacion de imagen a video (tag `image-to-video`).
- Generacion de audio conjuntamente con el video (tag `audio-generation`).
- Inferencia con arquitectura MoE enrutada por tokens y decodificacion trellis paralela por bloque de 256 pesos.
- Ejecucion completamente en GPU: la cuantizacion esta disenada para residir en 192 GiB de VRAM con margen para activaciones y cache KV.
- Soporte multimodelo de decodificacion: los codebooks universales (`LUT_V1` de 4 KiB y `LUT_V2` de 8 KiB) son compartidos entre capas y modelos.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, modo "thinking" ni capacidades multilingues en la informacion disponible.
- No se documenta licencia de codigo de inferencia ni scripts de decodificacion publicados en el repositorio.

## Casos de uso

- Investigacion academica en generacion de video: el checkpoint permite estudiar el comportamiento de un DiT multimodal de gran escala (audio + video) en un nodo de 4x L40S, sin necesidad de infraestructura de mayor VRAM.
- Generacion de clips cortos con audio sincronizado para prototipos de previsualizacion audiovisual: se dispone de las modalidades de texto a video y audio en un unico modelo, evitando orquestar dos pipelines distintos.
- Image-to-video en proyectos de refugio de archivo audiovisual: se anima una imagen fija existente sin requerir una segunda red para el paso de imagen a video.
- Gestacion creativa en equipos de diseno con infraestructura local: la licencia permite uso no comercial, por lo que encaja en areas de I+D y proyectos artisticos internos que no monetizan el resultado.
- Estudio de la degradacion por cuantizacion en modelos de difusion: el autor publica tasas de bits, SQNR y politicas por nivel (super-neuron sorting), lo que convierte el checkpoint en una referencia para comparar tecnicas de cuantizacion sin datos.
- Comparativa de viabilidad de despliegue en GPU de gama profesional como RTX PRO 6000: la model card indica que la ejecucion completa cabe en 2x RTX PRO 6000 (192 GiB), lo que permite evaluar el modelo en hardware de estacion de trabajo.
- Benchmark interno de codec trellis: la implementacion QTIP-L12 con tablas `LUT_V1` y `LUT_V2` compartidas se puede usar como referencia para validar implementaciones propias de decodificacion O(1) por peso.
- Experimentos de inferencia con limitaciones de memoria: la cuantizacion por capa (FP32 en normas y routers, BF16 en frontera, INT8 en densas, trellis en MoE enrutado) sirve como plantilla para conservar la calidad de enrutamiento Top-8 (>99,3% de acuerdo segun el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos publicados por el autor son de calidad de la cuantizacion, no de la generacion:

| Metrica | Valor |
|---|---|
| Tamano total del checkpoint transformer | ~160,92 GiB (~172,79 GB) en 41 shards |
| Ahorro frente a `SwiGLU-535` | 96 GiB (~256,8 GiB de referencia) |
| Ahorro frente a `W4A8-ConvRot` | 96 GiB (~256,1 GiB de referencia) |
| Backbone protegido | 20,27 GiB |
| VRAM para residencia completa | 192 GiB (4x L40S o 2x RTX PRO 6000), con ~31 GiB de margen |
| Acuerdo de enrutamiento Top-8 | >99,3% |
| Dispersión de RMS entre bloques de 256 por nivel | <3% |
| SQNR a 1,5 / 2,0 / 2,5 / 3,0 / 3,5 bpp | 8,45 / 11,35 / 14,11 / 17,13 / 19,60 dB |

## Requisitos de hardware

- VRAM para inferencia completa: 192 GiB segun el autor, con unos 31 GiB adicionales de margen para activaciones y cache KV.
- GPU recomendadas para ejecucion completa: 4x NVIDIA L40S (192 GiB en total) o 2x NVIDIA RTX PRO 6000 (192 GiB en total).
- Ejecucion en GPU de consumo: no disponible. El checkpoint no cabe en una RTX 4090 (24 GiB) sin tecnicas adicionales no documentadas; el autor no publica una variante para una sola GPU.
- Opciones de despliegue: no se documentan motores compatibles concretos (vLLM, TGI, llama.cpp, Ollama). El formato es safetensors y requiere un decodificador QTIP propio para los pesos MoE enrutados.
- Latencia y throughput: no disponible.
- Almacenamiento: 190,2 GB de repositorio; la model card indica ~172,79 GB para los shards del transformer.
- Dependencia de memoria L1/SMEM: los codebooks ocupan 4 KiB (`LUT_V1`) y 8 KiB (`LUT_V2`), lo que permite decodificacion en registro o memoria compartida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 SN-QTIP-282 (este) | 184.392.238.533 (metadatos del Hub); base 482B MoE | no disponible | Sin benchmarks publicados; SQNR de cuantizacion 8,45-19,60 dB segun tasa | MAGI Model Community License v1.0, solo no comercial | safetensors, 190,2 GB, 41 shards |
| sand-ai/MAGI-2 (modelo base) | 482B MoE segun la model card | no disponible | no disponible | MAGI Model Community License v1.0 | safetensors en Hugging Face |
| MAGI-2 `SwiGLU-535` (cuantizacion alternativa del autor) | misma arquitectura base | no disponible | no disponible | MAGI Model Community License v1.0 | ~256,8 GiB |
| MAGI-2 `W4A8-ConvRot` (cuantizacion alternativa del autor) | misma arquitectura base | no disponible | no disponible | MAGI Model Community License v1.0 | ~256,1 GiB |

No se dispone de datos sobre modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: uso exclusivamente no comercial. Cualquier uso comercial del modelo o de sus salidas, incluido el alojamiento de inferencia gratuito, requiere licencia escrita separada de Sand AI (`opensource@sand.ai`).
- La seccion V.2 prohibe usar el modelo o sus salidas para desarrollar o mejorar otros modelos de IA sin autorizacion previa escrita; solo se exceptuan derivados no comerciales basados en pesos de MAGI-2.
- La redistribucion debe hacerse segun la seccion IV, manteniendo licencia, aviso (`NOTICE`), atribucion e identificacion de modificaciones, y comunicando las mismas restricciones a los destinatarios.
- Es una modificacion no oficial: el autor declara explicitamente que las referencias a Sand AI identifican el origen y no implican respaldo.
- Advertencia de reproducibilidad: el repositorio no documenta el codigo de decodificacion QTIP-L12 ni los scripts de conversion, por lo que la reproducibilidad del checkpoint depende de que el autor publique o se reimplemente el codec.
- No hay datos sobre sesgos, idiomas soportados, riesgo de alucinacion ni evaluaciones de calidad de video o audio en la informacion disponible.
- Requiere decodificacion trellis compatible con `sn_qtip_l12`; un cargador generico de safetensors no interpretara los pesos MoE enrutados.
- El requisito de 192 GiB de VRAM excluye el despliegue en estaciones de una sola GPU de consumo.
- Los SQNR publicados se miden sobre gaussiana unitaria; no hay evaluacion del impacto de la cuantizacion sobre la calidad perceptual del video o del audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mesmertech/MAGI-2-SN-QTIP-282
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Licencia del modelo (archivo LICENSE del repositorio): https://huggingface.co/mesmertech/MAGI-2-SN-QTIP-282/blob/main/LICENSE
- Aviso de atribucion (archivo NOTICE del repositorio): https://huggingface.co/mesmertech/MAGI-2-SN-QTIP-282/blob/main/NOTICE
- Contacto de Sand AI para licencias comerciales: opensource@sand.ai

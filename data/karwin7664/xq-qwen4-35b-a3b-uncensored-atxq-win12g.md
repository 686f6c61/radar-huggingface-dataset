# karwin7664/XQ-Qwen4-35B-A3B-Uncensored-ATXQ-Win12G

## Resumen
XQ-Qwen4-35B-A3B-Uncensored-ATXQ-Win12G es una cuantización arquitectura-específica en formato GGUF v3 (codec propietario XQ v4.0 / ATXQ) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, derivado de la familia Qwen4 de Qwen y publicado por el autor karwin7664. Su objetivo es ejecutar un modelo MoE de aproximadamente 35B de parámetros totales (con unos 3B activos por token) en GPUs de 12 GB de VRAM, algo inalcanzable con una cuantización estándar de 4 bits para un modelo de este tamaño.

La ficha técnica declara 55.518.065.792 parámetros en los metadatos del Hub (el bit de embebidos y cabezales queda inflado respecto al nombre comercial) y un tamaño de repositorio de 23,1 GB, con un GGUF total de 21,542 GiB distribuido en varios shards, más un sidecar PLE en IQ4_NL de 10,74 GiB pensado para alojarse en RAM de sistema. Se apoya en el motor CUDAXceed y sus forks por arquitectura (Turing, Ampere, Ada, Hopper, Blackwell, Volta) para explotar los Tensor Cores nativos.

La licencia Apache-2.0 del modelo base se conserva. El checkpoint está etiquetado como "uncensored", es decir, derivado de un ajuste que elimina parcialmente las capas de alineación estándar, lo cual es relevante para su uso en producción. No tiene descargas ni likes en el momento del análisis, lo que indica que es una publicación muy reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 de Qwen, rama 35B-A3B) |
| Parametros totales | 55.518.065.792 (metadatos del Hub); nombre comercial 35B |
| Parametros activos | ~3B por token (según denominación "A3B" de la rama Qwen4) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | XQ v4.0 ATXQ Win12G: ATXQ_T2 (expertos enrutados), NVFP4 (capas densas), ATXQ_T3P5 (cabeza LM), Q8_0 (embeddings), IQ4_NL (sidecar PLE) |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (multi-shard, 21,542 GiB) + sidecar PLE IQ4_NL (10,74 GiB, para RAM del host) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) de la rama Qwen4-35B-A3B, que enruta cada token a una fracción pequeña de sus expertos para mantener una activación efectiva de ~3B parámetros. El checkpoint que nos ocupa no reentrena pesos: aplica el codec XQ v4.0 de cuantización tipo trellis/microescalado arquitectura-específica, asignando precisiones diferenciadas por módulo (ATXQ_T2 a los expertos enrutados, NVFP4 a las capas densas, ATXQ_T3P5 a la cabeza de salida, Q8_0 a los embeddings) y separando un sidecar PLE en IQ4_NL que reside en memoria del host para no consumir VRAM.

Esta aproximación permite encajar el núcleo en unos 10,81 GiB de VRAM, compatible con GPUs de 12 GB como RTX 3060, RTX 4070 o RTX 5070 tanto en Windows (WDDM) como en Linux con VRAM completa. El formato concreto (GGUF v3 con codec VTQ 1.0 / ATXQ) está pensado para el motor CUDAXceed y sus forks por arquitectura, que compilan kernels para sm_61 hasta sm_121a. No hay datos públicos sobre el número de tokens de entrenamiento, composición del dataset ni si el ajuste upstream empleó RLHF o DPO.

## Capacidades
- Generación de texto conversacional en inglés, coreano, chino y japonés.
- Razonamiento multi-paso y seguimiento de instrucciones largas heredado del modelo base Qwen4.
- Generación de código y uso de herramientas (function calling / tool calling) en la medida en que lo soporte el modelo base.
- Capacidad de modo "uncensored": parte de un ajuste que reduce la capa de rechazo del modelo original, pensado para investigación y casos de uso sin restricciones editoriales.
- Ejecución local en GPUs de 12 GB mediante los kernels CUDAXceed.
- Integración cloud 1-click en Vast.ai y RunPod mediante las plantillas referenciadas por el autor.
- Compatibilidad con endpoints de inferencia estándar ("endpoints_compatible" en los tags), aunque el runtime real es CUDAXceed.
- No se declaran capacidades de visión, audio ni tool use nativo verificadas en la documentación aportada.

## Casos de uso
- Despliegue local en una RTX 4070 o RTX 5070 (12 GB) para asistentes personales en inglés o coreano: el checkpoint está dimensionado para 12 GB de VRAM, con el sidecar PLE en RAM del host.
- Investigación lingüística en chino y japonés: el modelo declara soporte de zh y ja, lo que permite experimentos con idiomas asiáticos sin infraestructura de centro de datos.
- Prototipado rápido de aplicaciones conversacionales en un portátil de gama alta con GPU de 12 GB, usando las plantillas de Vast.ai o RunPod del autor si la GPU local es insuficiente.
- Exploración de investigación sobre alineación y censura: al estar etiquetado como uncensored, se puede estudiar el comportamiento de un modelo Qwen4 sin la capa de rechazo habitual comparándolo con el original.
- Evaluciones de eficiencia del motor CUDAXceed: los benchmarks públicos del repositorio del motor (sección Discussions) sirven para medir throughput con kernels especializados por arquitectura.
- Generación de código en workflows de desarrollo, con la advertencia de que el modelo base Qwen4 es una familia con soporte de código, pero no se publican métricas verificadas en esta ficha.
- Educación e investigación sobre cuantización avanzada: útil como ejemplo de cuantización mixta por módulo (MoE, densas, head, embeddings) en GGUF v3.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: 10,81 GiB de núcleo en VRAM, más 10,74 GiB de sidecar PLE en RAM del host. Total GGUF en disco de 21,542 GiB (repositorio 23,1 GB).
- GPUs recomendadas por el autor: RTX 3060, RTX 4070, RTX 5070 (12 GB). Compatible también con A100, H100, B200, RTX 6000 Ada y otras familias mediante los forks CUDAXceed correspondientes (AmpereXceed, HopperXceed, BlackwellXceed, AdaXceed, TuringXceed, VoltaXceed).
- Cabe en GPUs de consumo: sí, en GPUs de 12 GB o más. No cabe en GPUs de 8 GB sin offload parcial a RAM/SSD.
- Opciones de despliegue: CUDAXceed (hub principal) y forks Turing/Ampere/Ada/Hopper/Blackwell/Volta Xceed. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el checkpoint usa un codec GGUF v3 con cuantizaciones propietarias ATXQ que requieren el toolchain XQ / CUDAXceed.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad / runtime |
|---|---|---|---|---|---|
| XQ-Qwen4-35B-A3B-Uncensored-ATXQ-Win12G | 55,5B (MoE ~3B activos) | no disponible | GGUF v3 ATXQ | Apache-2.0 | CUDAXceed y forks; 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B (MoE ~3B activos) | no disponible | pesos sin cuantizar | Apache-2.0 | Hugging Face; requiere VRAM mucho mayor |
| Qwen4-35B-A3B (modelo base de Qwen) | ~35B MoE | no disponible | safetensors | Apache-2.0 en familia Qwen | Ecosistema estándar (vLLM, TGI) |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | ~35B | no disponible | GGUF estándar (Q4_K_M, etc.) | Apache-2.0 | llama.cpp, Ollama |

Advertencia: los datos de Qwen4-35B-A3B original no están en la información proporcionada y algunos campos quedan como "no disponible" por falta de referencias verificables. La diferencia clave del checkpoint analizado es su ajuste estricto a 12 GB de VRAM mediante cuantización mixta y sidecar en RAM, algo que las cuantizaciones GGUF estándar de un MoE de 35B no consiguen sin offload severo.

## Limitaciones y advertencias
- Es un modelo "uncensored": el ajuste upstream reduce la capa de rechazo, con el consiguiente riesgo de alucinaciones y contenido inapropiado. No apto para producción orientada al público sin filtros adicionales.
- El checkpoint es una cuantización agresiva (NVFP4 en densas, ATXQ_T2 en expertos): la pérdida de calidad frente al modelo base en tareas de razonamiento fino y código no está medida ni cuantificada.
- Depende de un runtime concreto (CUDAXceed) y codecs GGUF propietarios: no es directamente utilizable con llama.cpp, Ollama o vLLM estándar, lo que limita la portabilidad en producción.
- Requiere al menos 10,74 GiB adicionales de RAM del host para el sidecar PLE, además de los 10,81 GiB de VRAM; un sistema con 16 GB de RAM total puede quedar muy justo.
- Idiomas: solo en, ko, zh, ja. No hay soporte declarado de español ni de la mayoría de idiomas europeos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es uncensored y las implicaciones legales de contenido generado recaen sobre el usuario.
- Publicación con 0 descargas y 0 likes: no hay validación comunitaria, benchmarks propios ni informes de reproducibilidad. El autor liga la ficha a su proyecto CUDAXceed y enlaza afiliados de Vast.ai y RunPod, lo que conviene tener en cuenta al evaluar su imparcialidad.
- No hay datos de fecha de corte, contexto máximo ni de calidad de cuantización verificada en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/XQ-Qwen4-35B-A3B-Uncensored-ATXQ-Win12G
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Herramienta XQ (cuantizador): https://github.com/wjsghk7664/XQ
- Forks por arquitectura: https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/BlackwellXceed, https://github.com/wjsghk7664/VoltaXceed
- Simulador de setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd
- RunPod: https://runpod.io?ref=f5b5tjov

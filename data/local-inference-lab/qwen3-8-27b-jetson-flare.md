# local-inference-lab/Qwen3.8-27B-Jetson-Flare

## Resumen

Qwen3.8-27B-Jetson-Flare es un artefacto de despliegue experimental publicado por local-inference-lab que empaqueta los pesos ya preparados, los kernels CUDA compilados para SM87 y las gráficas CUDA capturadas de un modelo Qwen de 27B, con el objetivo de servirlo de forma nativa en NVIDIA Jetson Orin mediante el runtime Hyperflare (Flare/Helios) escrito en Rust, sin Python ni compilación en tiempo de ejecución. No es un modelo entrenado desde cero: deriva de Qwen/Qwen3.8-27B (licencia Apache 2.0), un transformer causal de atención híbrida con 48 capas de atención lineal Gated DeltaNet y 16 capas de atención completa con grouped-query attention, vocabulario de 248.320 tokens y una longitud máxima de contexto de 262.144 tokens.

La segunda pieza de la cadena es la cuantización ternaria de Prism ML (Ternary-Bonsai-2.5-27B, PTQ1_0): el tronco de 27B se reduce a pesos ternarios exactos en el conjunto {-1, 0, +1}, agrupados de 128 en 128 y expresados en una base Walsh-Hadamard por bloques de 1024, lo que supone aproximadamente 1,76 bits efectivos por peso contando las escalas FP16. A ello se añade una cabeza de borrador Multi-Token Prediction de una sola capa en Q4_0 que habilita decodificación especulativa.

El resultado es un núcleo de inferencia con una huella cargada fija de unos 5,84 GiB, caché KV empaquetada en FP8 E4M3 a dos planos con páginas de 128 tokens (4,25 MiB por página), concurrencia 1 y prefill en trozos de 64 tokens. Es relevante ahora porque demuestra que un modelo de 27B puede caber y ejecutarse en hardware de borde con memoria unificada muy limitada, incluida una Jetson Orin Nano Super de 8 GB, a cambio de renunciar a los stacks de inferencia convencionales: estos ficheros solo los carga Flare y no funcionan con Transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de atención híbrida: 48 capas Gated DeltaNet (atención lineal) + 16 capas de atención completa con grouped-query attention; cabeza MTP de una capa para decodificación especulativa |
| Parametros totales | 27B (modelo base Qwen3.8-27B); pesos del tronco cuantizados a ternario exacto |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; en este núcleo el contexto efectivo queda limitado por la memoria disponible para caché KV (páginas de 128 tokens, 4,25 MiB/página) |
| Tipos de cuantizacion | Ternario exacto {-1, 0, +1} con grupos de 128 (PTQ1_0) en base Walsh-Hadamard por bloques de 1024, ~1,76 bits efectivos/peso con escalas FP16; cabeza MTP en Q4_0; caché KV en FP8 E4M3 a dos planos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Núcleo empaquetado propietario del runtime Flare (no safetensors, no GGUF cargable por otros motores); el origen incluye un GGUF PTQ1_0 con cabeza MTP |
| Hardware objetivo | NVIDIA Jetson Orin (SM87 / ga10b), GPU única (tp1) |
| Huella cargada | ~5,84 GiB (pesos, kernels compilados, gráficas CUDA y workspaces) |
| Estado GDN de continuación | ~79,3 MiB (80 MiB alineado a VMM) por fila activa o snapshot prestado |
| Concurrencia máxima | 1 |
| Tamano de trozo de prefill | 64 tokens |
| Decodificacion especulativa | Cabeza MTP con anchos de verificación adaptativos 1, 2, 3, 4 y 5 (hasta 4 borradores por ronda) |
| Muestreo por defecto | temperature 1.0 (rango 0.7–1.0), top_p 0.95 (0.8–0.95), top_k 20, presence_penalty 0.0 (0–2) |
| Hardware probado | Jetson AGX Orin 64 GB, Jetson Orin Nano Super 8 GB |
| Tamano del repositorio | 6,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida que alterna 48 capas de Gated DeltaNet, un mecanismo de atención lineal con estado recurrente, y 16 capas de atención completa con grouped-query attention. Esta combinación reduce el coste de atención en secuencias largas manteniendo la capacidad de recuperación exacta en las capas full-attention. El vocabulario es de 248.320 tokens y el contexto máximo declarado alcanza los 262.144 tokens. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del corpus ni las etapas de alineación (RLHF, DPO u otras) en la documentación proporcionada.

Sobre ese tronco, Prism ML aplica una cuantización post-entrenamiento ternaria (PTQ1_0): los pesos se proyectan a valores exactos en {-1, 0, +1} en grupos de 128, transformados a una base Walsh-Hadamard por bloques de 1024, lo que permite implementar las multiplicaciones como sumas y restas con escalas FP16. La innovación práctica del paquete de local-inference-lab es el núcleo Flare para ga10b: kernels CUDA escritos a mano para SM87, gráficas CUDA capturadas de antemano y un ejecutor en Rust que evita por completo el intérprete de Python. La decodificación especulativa se apoya en una cabeza MTP de una capa cuantizada en Q4_0 (bloque 64) que propone hasta cuatro tokens por ronda, verificados con anchos adaptativos de 1 a 5. La caché KV se empaqueta en dos planos FP8 E4M3 (trunk_kv y draft_kv) y el estado recurrente de GDN se mantiene en unos 79,3 MiB por fila activa.

## Capacidades

- Generación de texto en modalidad exclusivamente textual: la torre de visión del modelo base se ha omitido deliberadamente en este núcleo.
- Razonamiento y conocimiento general heredados del tronco Qwen3.8-27B, sujetos a la degradación propia de una cuantización ternaria.
- Generación de código y matemáticas, con la misma advertencia sobre la pérdida de precisión por la cuantización a ~1,76 bits efectivos.
- Decodificación especulativa integrada mediante cabeza MTP, con hasta cuatro tokens borrador por ronda y verificación adaptativa.
- Manejo de contextos largos gracias a la atención híbrida del modelo base, limitado en la práctica por la memoria disponible para caché KV.
- Muestreo configurable con valores por defecto documentados (temperature, top_p, top_k, presence_penalty).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada; la concurrencia 1 limita el despliegue multi-sesión.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponible (el núcleo es text-only y no se documenta un modo de razonamiento explícito).

## Casos de uso

- Inferencia de borde en robótica móvil: un robot con Jetson AGX Orin puede ejecutar un modelo de 27B localmente para interpretar instrucciones en lenguaje natural y planificar acciones sin depender de la nube, gracias a la huella de 5,84 GiB y a la atención lineal GDN que abarata el coste en secuencias largas.
- Asistente de texto en Jetson Orin Nano Super de 8 GB: tras aplicar la guía de bajo consumo de memoria del autor (arranque headless, drenaje del pool nvmap, zram unificado, swiotlb reducido), el sistema deja unos 7.330 MiB disponibles, suficientes para cargar el núcleo y reservar caché KV para sesiones cortas.
- Procesamiento de documentos largos en el dispositivo: con contexto de hasta 262.144 tokens en el modelo base, se puede resumir o extraer información de contratos y manuales técnicos en un equipo de campo, siempre que la memoria permita asignar las páginas KV necesarias (4,25 MiB por cada 128 tokens).
- Generación de código en estaciones de trabajo aisladas: entornos sin conectividad ni GPU de datacenter pueden usar el modelo para autocompletar y explicar código, aceptando la pérdida de precisión de la cuantización ternaria y validando la salida con tests.
- Prototipado de decodificación especulativa: investigadores pueden medir el efecto real de la cabeza MTP Q4_0 con anchos de verificación de 1 a 5 sobre hardware SM87, usando el paquete como referencia reproducible de un pipeline especulativo completo.
- Evaluación de cuantización ternaria extrema: el núcleo sirve para estudiar la degradación de calidad de un 27B a ~1,76 bits efectivos por peso en tareas concretas, comparando contra el GGUF original de Prism ML en el mismo hardware.
- Servicio de un solo usuario en dispositivo dedicado: con concurrencia 1 y prefill en trozos de 64 tokens, encaja en escenarios de kiosco, vehículo o electrodoméstico inteligente donde solo hay una sesión activa a la vez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta métricas de despliegue (huella de 5,84 GiB, 4,25 MiB por página KV, 79,3 MiB de estado GDN por fila, concurrencia 1, prefill de 64 tokens) y no incluye cifras de latencia, throughput ni evaluaciones de calidad.

## Requisitos de hardware

- VRAM o memoria unificada: unos 5,84 GiB para el núcleo cargado, más 160 MiB para dos filas de ejecución GDN antes de asignar la caché KV, más 4,25 MiB por cada página de 128 tokens de contexto.
- GPU objetivo: NVIDIA Jetson Orin con arquitectura SM87 / ga10b en configuración de GPU única (tp1). No se soportan otras arquitecturas.
- Hardware probado por el autor: Jetson AGX Orin de 64 GB y Jetson Orin Nano Super de 8 GB. En AGX Orin de 32 GB y 64 GB el adelgazamiento del sistema operativo es opcional; en Orin Nano de 8 GB es necesario para dejar memoria libre.
- No cabe en GPUs de consumo x86 (RTX 4090, etc.) tal como se distribuye: los kernels están compilados para SM87 y el runtime es un binario Linux arm64.
- Despliegue: exclusivamente mediante el binario flare (v0.4.1 o posterior) desde NVIDIA/hyperflare-inference. No es compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni Transformers.
- Dependencias del sistema: libibverbs1 e ibverbs-providers en el host arm64. En Ubuntu 22.04 / JetPack 6 (glibc 2.35) el binario publicado, compilado contra glibc 2.39, requiere compilación desde fuente con cargo build --release.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.8-27B-Jetson-Flare (este) | 27B | 262.144 en el base; limitado por memoria KV | Ternario PTQ1_0 + MTP Q4_0 | Apache 2.0 | Solo Flare en Jetson Orin SM87 |
| Qwen/Qwen3.8-27B (base) | 27B | 262.144 | BF16/FP16 original | Apache 2.0 | Transformers, vLLM, SGLang y otros |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 27B | no disponible | Ternario PTQ1_0 + MTP Q4_0 en GGUF | Apache 2.0 | Motores compatibles con GGUF (llama.cpp y similares) |

El paquete de local-inference-lab se diferencia de ambos por su orientación exclusiva a hardware Jetson: sacrifica portabilidad y funcionalidades (sin visión, concurrencia 1) a cambio de un arranque sin Python y de kernels y gráficas CUDA precompiladas para SM87. Frente al GGUF de Prism ML, que conserva el formato estándar, este núcleo no es reutilizable fuera de Flare. No se dispone de datos de rendimiento comparado entre las tres opciones.

## Limitaciones y advertencias

- Estado experimental: el propio autor lo etiqueta como vista previa experimental; no debe tratarse como un artefacto estable para producción.
- Compatibilidad restringida: los ficheros solo los carga Flare y no funcionan con Transformers, vLLM, SGLang ni llama.cpp; además requieren Linux arm64 y GPU SM87.
- Cuantización agresiva: ~1,76 bits efectivos por peso implica una degradación de calidad no cuantificada en la documentación; conviene validar las tareas concretas antes de confiar en la salida.
- Concurrencia 1: no admite múltiples usuarios o peticiones simultáneas, lo que descarta su uso como servicio multiusuario.
- Prefill en trozos de 64 tokens: la latencia en prompts largos será alta en comparación con motores que usan trozos mayores.
- Contexto efectivo limitado por memoria: aunque el modelo base declara 262.144 tokens, en Orin Nano de 8 GB el espacio para caché KV es muy reducido tras cargar el núcleo.
- Sin torre de visión: cualquier caso de uso multimodal del modelo base queda fuera de este paquete.
- Idiomas soportados no documentados: no se puede garantizar el comportamiento en castellano ni en otras lenguas distintas del inglés sin evaluación propia.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; son heredados del modelo base y potencialmente amplificados por la cuantización.
- Fricción de instalación: en JetPack 6 es necesario compilar flare desde fuente por el desajuste de glibc; en Orin Nano de 8 GB hay que aplicar ajustes de sistema (nvmap, zram, swiotlb, cma) documentados por el autor.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.8-27B conviene revisar también las condiciones del modelo base y del GGUF de Prism ML, ambos declarados Apache 2.0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/local-inference-lab/Qwen3.8-27B-Jetson-Flare
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantización ternaria y cabeza MTP: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Prism ML: https://prismml.com
- Runtime Hyperflare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Releases de Hyperflare: https://github.com/NVIDIA/hyperflare-inference/releases
- Recetas para Jetson: https://github.com/local-inference-lab/hyperflare-jetson-recipes
- Guía de bajo consumo de memoria en Jetson Orin de 8 GB: https://github.com/local-inference-lab/hyperflare-jetson-recipes/blob/main/docs/jetson-low-memory.md

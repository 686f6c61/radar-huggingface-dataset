# desert-ant-labs/inkling-2-mini

## Resumen

Inkling-2-Mini es un modelo de lenguaje multimodal de tipo mezcla de expertos (MoE) desarrollado originalmente por Thinking Machines Lab y redistribuido por Desert Ant Labs como pesos convertidos al formato `.antk` para su SDK homónimo. El modelo acepta texto e imágenes como entrada y está orientado a generación de código, matemáticas y razonamiento técnico, con especial énfasis en la ejecución local en equipos de escritorio y portátiles.

La versión publicada en este repositorio es una cuantización del modelo base `thinkingmachines/Inkling-2-Mini` (licencia Apache-2.0) que Desert Ant Labs empaqueta en dos ediciones: Desert Ant Silver (inferior a 4 bits, 12,72 GB) y Standard 4-bit con NVFP4 y NL4 (18,12 GB). Ambas integran en el mismo archivo de pesos la cabeza de predicción multi-token DSpark y un codificador de visión Q8 de 344 MB.

Su relevancia actual radica en que demuestra una inferencia multimodal con decodificación especulativa nativa sobre Apple Silicon (Metal), NVIDIA (CUDA) y otras GPU (Vulkan), alcanzando hasta 300 tokens/s en una RTX 5090 y 54,7 tokens/s en un Mac mini M6, con requisitos de memoria de 24 GB o más en escritorio y 16 GB o más en CPU para la edición Silver.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con predicción multi-token DSpark y codificador de visión Q8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Silver sub-4-bit (expertos MoE enrutados a 3 bits en las 24 capas, capas densas a 4 bits, embeddings a 8 bits); Standard 4-bit NVFP4 y NL4 |
| Idiomas soportados | inglés y multilingüe (según etiquetas de la model card); lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (formato propietario del SDK Desert Ant) |
| Tamano del repositorio | 128,3 GB |
| Ventana de contexto | no disponible |
| Entradas | texto e imagen |
| Plataformas | macOS, Linux, Windows |
| Estado | Beta |

## Arquitectura y entrenamiento

Inkling-2-Mini es un modelo de mezcla de expertos con 24 capas, según se detalla en la descripción de la edición Silver, que enruta los expertos a 3 bits mientras mantiene capas densas a 4 bits y embeddings a 8 bits. El modelo incluye de serie una cabeza de predicción multi-token denominada DSpark y, en las ediciones de Desert Ant, un codificador de visión cuantizado a Q8 de 344 MB embebido en el archivo de pesos y cargado de forma diferida en el primer uso de imagen en Metal y Vulkan.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del conjunto de datos, ni si se emplearon técnicas de ajuste como RLHF o DPO, ya que la model card proporcionada documenta únicamente la conversión y el empaquetado de los pesos originales de Thinking Machines Lab. La innovación técnica destacable en esta distribución es la decodificación especulativa con la cabeza DSpark, que el SDK activa por defecto y que eleva el rendimiento de decodificación en la mayoría de dispositivos comparado con la inferencia sin borrador (por ejemplo, 269 tokens/s frente a 169 con llama.cpp UD-Q4_K_M en RTX 5090).

## Capacidades

- Generación de texto en modo conversacional y de chat multi-turno.
- Generación y razonamiento sobre código.
- Resolución de problemas matemáticos.
- Razonamiento técnico general.
- Comprensión de imágenes combinada con texto (entrada multimodal).
- Modo de razonamiento (thinking mode), accesible mediante las etiquetas think según la guía del SDK.
- Salida en streaming token a token mediante la API Swift del SDK.
- Soporte multilingüe (etiqueta "multilingual" en los metadatos; idiomas concretos no disponibles).
- Ejecución local en Apple Silicon (Metal), NVIDIA (CUDA), otras GPU (Vulkan) y CPU.
- Carga y selección explícita de backend desde el SDK.
- Decodificación especulativa nativa con la cabeza DSpark.

## Casos de uso

- Asistente de programación local: el modelo puede integrarse en editores o terminales mediante el SDK Swift o la CLI para autocompletar, explicar y refactorizar código sin enviar datos a servicios externos, aprovechando sus capacidades de código y su ejecución en portátiles con 24 GB de memoria.
- Análisis de capturas y diagramas: la entrada image-text-to-text permite describir capturas de pantalla, diagramas de arquitectura o figuras técnicas directamente en el portátil, con carga diferida del codificador de visión para no penalizar el arranque cuando no se usan imágenes.
- Automatización de experimentos en macOS: un investigador puede lanzar la CLI `da bench inkling-2-mini --share` para medir la velocidad de decodificación en su propio equipo y comparar configuraciones antes de integrarlo en un pipeline.
- Generación de JSON y datos estructurados: el conjunto de evaluación de velocidad incluye un prompt de JSON, lo que indica que el modelo está capacitado para responder con salida estructurada, útil para extracción de información y JSON por lotes en backend local.
- Prototipado rápido de aplicaciones Swift: con el paquete `desert-ant-core` y el módulo `LLM`, se pueden construir asistentes conversacionales con streaming y sesiones multi-turno sin infraestructura de servidor.
- Educación y tutoría técnica: el modo de razonamiento y las capacidades de matemáticas lo hacen adecuado para resolver problemas paso a paso en dispositivos personales, manteniendo la privacidad del estudiante.
- Procesamiento de imágenes en el borde (edge): en una GPU con Vulkan como la Radeon 780M integrada, un usuario puede hacer preguntas sobre imágenes con un rendimiento de 25,1 tokens/s, suficientes para casos interactivos ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica una tabla de velocidad de decodificación en tokens/s (greedy, 256 tokens generados tras cuatro prompts de código, matemáticas, JSON y prosa, mediana de 5 ejecuciones alternas):

| Dispositivo | Desert Ant | llama.cpp | MLX |
|---|---:|---:|---:|
| NVIDIA RTX 5090 (32 GB, CUDA) | 300 | 238 | — |
| Mac Studio M3 Ultra (96 GB) | 97,0 | — | — |
| MacBook Pro M4 Max (36 GB) | 80,5 | — | — |
| Mac mini M5 Pro (24 GB) | 77,6 | — | — |
| Mac mini M6 (32 GB) | 54,7 | 24,6 | 33,6 |
| MacBook Pro M1 Max (32 GB) | 46,9 | — | — |
| AMD Radeon 780M (30 GB, Vulkan) | 25,1 | — | — |

Mediciones adicionales sin borrador: 269 tokens/s en RTX 5090 (frente a 169 con llama.cpp UD-Q4_K_M y 175 con UD-Q3_K_XL), 47,0 tokens/s en Mac mini M6 (frente a 20,1 de llama.cpp UD-Q3_K_XL) y 22,2 tokens/s en Radeon 780M. El tiempo hasta el primer token con una imagen de 1 MP y una mediana tibia de 5 ejecuciones es de 1,56 s en RTX 5090 (dato parcialmente truncado en la información disponible).

## Requisitos de hardware

- VRAM/memoria recomendada: 24 GB o más en escritorio para cualquiera de las dos ediciones; 16 GB o más si se ejecuta en CPU con la edición Silver.
- Tamaño de archivo de pesos: Silver 12,72 GB (sub-4-bit) y Standard 18,12 GB (4-bit NVFP4/NL4), más 344 MB para el codificador de visión embebido.
- GPU probadas en la documentación: RTX 5090 (300 tokens/s), Mac Studio M3 Ultra, MacBook Pro M4 Max, Mac mini M5 Pro, Mac mini M6, MacBook Pro M1 Max y Radeon 780M (integrada, Vulkan, 25,1 tokens/s).
- Compatibilidad con consumer GPU: sí; el modelo cabe en GPUs de escritorio de 24 GB o más y se ejecuta en Apple Silicon desde 24 GB unificados. No hay datos para tarjetas de 16 GB o menos.
- Opciones de despliegue: SDK Desert Ant (CLI y módulo Swift `LLM`), además de comparativas publicadas frente a llama.cpp y MLX para los formatos GGUF equivalentes. No se mencionan vLLM ni TGI.
- Latencia y throughput: hasta 300 tokens/s en RTX 5090 y 25–97 tokens/s en portátiles y equipos Apple; 1,56 s hasta el primer token con imagen de 1 MP en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (Desert Ant Silver) | no disponible (MoE, 24 capas) | no disponible | Apache-2.0 | `.antk` | 12,72 GB, multimodal, decodificación especulativa DSpark |
| Inkling-2-Mini (Standard 4-bit) | no disponible | no disponible | Apache-2.0 | `.antk` | 18,12 GB, NVFP4/NL4 |
| Inkling-2-Mini original (Thinking Machines Lab) | no disponible | no disponible | Apache-2.0 | no disponible | Repositorio base usado para la conversión |
| Versiones GGUF (UD-Q4_K_M, UD-Q3_K_XL) | mismas que el original | no disponible | Apache-2.0 (presumible) | GGUF | Usadas en las comparativas de llama.cpp; rendimiento inferior al SDK |
| Versión MLX | no disponible | no disponible | no disponible | MLX | 33,6 tokens/s en Mac mini M6 frente a 54,7 del SDK |

La información disponible no detalla alternativas de mercado del mismo tamaño o tarea (por ejemplo, otros MoE multimodales para escritorio), por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- El estado declarado de la distribución es Beta; el SDK y los pesos `.antk` pueden cambiar entre versiones (la versión actual se fija a v0.2.4).
- No se han publicado métricas de calidad (benchmarks) en la información disponible; las cifras publicadas son exclusivamente de velocidad.
- Riesgo de alucinación y sesgos: no disponible información específica del modelo base.
- Uso comercial permitido por la licencia Apache-2.0, pero debe respetarse también la licencia upstream (Apache-2.0) y las condiciones del SDK Desert Ant, que es software propio.
- Dependencia de un formato propietario `.antk` y del SDK de Desert Ant para aprovechar la decodificación especulativa DSpark; otros motores pueden requerir formatos alternativos y ofrecen rendimiento inferior según las tablas publicadas.
- La edición Standard requiere 18,12 GB de pesos, lo que puede no caber en equipos con 16 GB de memoria unificada; en esos casos la documentación recomienda la edición Silver en CPU.
- La compatibilidad con idiomas distintos del inglés no está detallada (solo la etiqueta "multilingual"), por lo que conviene validar el comportamiento en castellano antes de producción.
- La información sobre longitud de contexto es inexistente en la model card; hay que confirmarla con el repositorio upstream si se requieren ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pesos v0.2.4: https://huggingface.co/desert-ant-labs/inkling-2-mini/tree/v0.2.4
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- CLI: https://github.com/Desert-Ant-Labs/desert-ant-cli
- Guía del módulo LLM: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- Documentación del modelo en el repositorio: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/inkling-2-mini.md
- Script de instalación (macOS/Linux): https://desertant.com/install.sh
- Script de instalación (Windows): https://desertant.com/install.ps1

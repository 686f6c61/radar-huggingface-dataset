# jellards/inferforge-llm-weights

## Resumen

InferForge LLM Weights es un repositorio de pesos pre-empaquetados publicado por el usuario jellards para el SDK InferForge (`IF_LLM`), orientado a inferencia en el borde (edge). El repositorio contiene un único bundle para el modelo `qwen3_5_4b_w8a16`, una variante multimodal de Qwen3.5-4B cuantizada en W8A16 con codificador de visión ViT de 24 capas activado, empaquetada en dos ficheros emparejados criptográficamente (`.if` + `.ifw`) con un total aproximado de 4,37 GiB de pesos.

El problema que resuelve es la distribución de modelos listos para ejecutar en dispositivos locales (macOS ARM64 con Metal/SME2, Windows x64 con D3D12/D3D11 y Windows ARM64) sin depender de stacks de inferencia pesados, mediante la API en C11 del SDK InferForge. Es relevante ahora porque permite desplegar un VLM de 4B parámetros con cuantización W8A16 (grupo de 64) y embeddings en FP16 en portátiles y equipos de escritorio convencionales.

No se dispone de información pública sobre el número exacto de parámetros activos, la longitud de contexto, los idiomas soportados ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + codificador de visión ViT de 24 capas), base Qwen3.5-4B |
| Parametros totales | 4B (según nomenclatura del bundle `qwen3_5_4b_w8a16`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 con `group_size = 64`; embeddings en FP16; codificador de visión ViT de 24 capas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Bundle propietario de dos ficheros: `.if` (5,35 MiB / 5.610.350 B) + `.ifw` (4,37 GiB / 4.694.802.432 B), emparejados por SHA-256 |

## Arquitectura y entrenamiento

El bundle corresponde a Qwen3.5-4B en una variante multimodal con codificador de visión ViT de 24 capas y pesos cuantizados en W8A16 con tamaño de grupo 64, manteniendo los embeddings en FP16. El empaquetado se distribuye en dos ficheros: un `.if` de 5,35 MiB que contiene la configuración y metadatos del bundle, y un `.ifw` de 4,37 GiB con los pesos. Ambos ficheros están emparejados criptográficamente (SHA-256 `e8772ec4…` para el `.if` y `3efb8a41…` para el `.ifw`) y deben mantenerse juntos en el mismo directorio para que el SDK los cargue correctamente.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo fases de RLHF/DPO ni sobre técnicas de optimización adicionales (decodificación especulativa, atención lineal, etc.). Tampoco se indica si la arquitectura interna del LLM base es densa o híbrida más allá de la referencia a Qwen3.5.

## Capacidades

- Generación de texto en modalidad LLM.
- Capacidades multimodales (VLM): el bundle incluye un codificador de visión ViT de 24 capas, por lo que admite entrada de imágenes junto con texto.
- Ejecución local en el borde mediante la API C11 del SDK InferForge (`IF_LLM_InitConfig`, `IF_LLM_Create`).
- Compatibilidad multiplataforma: macOS ARM64 (SME2, Metal, ARMv8.2), Windows x64 (x86 FMA, D3D12, D3D11) y Windows ARM64.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Asistentes de escritorio con visión: el bundle incluye ViT de 24 capas y está pensado para Windows/macOS de escritorio, lo que permite construir asistentes locales que capturan pantalla o analizan imágenes sin enviar datos a la nube.
- Procesamiento de documentos escaneados en local: al ser un VLM de 4B en W8A16 (≈4,37 GiB), cabe en equipos con 8-16 GB de VRAM/unified memory y permite extraer texto y estructura de imágenes o PDFs renderizados sin conexión.
- Inferencia en el borde en macOS ARM64: el soporte explícito de SME2 y Metal permite ejecutar el modelo en portátiles Apple Silicon aprovechando la GPU integrada y la memoria unificada.
- Integración en aplicaciones C/C++ nativas: la API C11 (`IF_LLM_Create`) permite incrustar el modelo directamente en software de escritorio o herramientas industriales escritas en C/C++ sin necesidad de un runtime Python.
- Clasificación y moderación visual en tiempo real: con cuantización W8A16 por grupos de 64 y un ViT de 24 capas, el modelo es adecuado para tareas de etiquetado o filtrado de imágenes en el dispositivo en escenarios con requisitos de privacidad.
- Prototipado rápido de pipelines multimodales: al empaquetar configuración y pesos en dos ficheros emparejados por SHA-256, la verificación de integridad y el despliegue en máquinas objetivo se simplifican respecto a distribuciones multi-shard convencionales.
- Ejecución en Windows ARM64: es una de las plataformas declaradas oficialmente, útil para dispositivos tipo Surface o equipos Snapdragon X donde el soporte de modelos locales es limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos `.ifw` ocupa 4,37 GiB (4.694.802.432 B), por lo que se recomienda un mínimo de 6-8 GB de memoria disponible para el modelo y margen para el KV cache, el ViT y buffers de inferencia.
- Plataformas oficialmente soportadas: macOS ARM64 (SME2, Metal, ARMv8.2), Windows x64 (x86 FMA, D3D12, D3D11) y Windows ARM64.
- Cabida en GPU de consumo: por tamaño (≈4,4 GiB en W8A16), el modelo cabe en GPUs de consumo con 8 GB o más, así como en Apple Silicon con 8 GB unificados o superior; no se especifican modelos concretos como RTX 4090 o A100 en la documentación.
- Opciones de despliegue: SDK InferForge (`IF_LLM`) mediante API C11; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| InferForge `qwen3_5_4b_w8a16` (este bundle) | 4B | no disponible | no disponible | Apache-2.0 | `.if` + `.ifw` (SDK InferForge) |
| Qwen3.5-4B (modelo base, referencia) | 4B | no disponible | no disponible | Apache-2.0 (según el bundle) | safetensors (no confirmado en la información) |
| Alternativas de VLM de ~4B en el borde | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa numérica con alternativas concretas.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes, y la fecha de creación es muy reciente (28 de diciembre de 2026), por lo que no hay evidencia pública de uso ni validación comunitaria.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto.
- Riesgo de alucinación: no cuantificado en la información disponible; al tratarse de un modelo de 4B, conviene validar salidas en tareas críticas.
- El formato `.if`/`.ifw` es propietario del SDK InferForge: los ficheros no son directamente utilizables en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y crea dependencia del SDK.
- Los dos ficheros están emparejados criptográficamente por SHA-256; separarlos o modificarlos invalidará la carga.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base subyacente (Qwen3.5) puede tener sus propios términos que conviene revisar antes de producción.
- No se especifican requisitos de memoria ni latencias medidas, por lo que la planificación de capacidad debe validarse empíricamente en el hardware objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jellards/inferforge-llm-weights
- Carpeta del bundle `qwen3_5_4b_w8a16`: https://huggingface.co/jellards/inferforge-llm-weights/tree/main/qwen3_5_4b_w8a16
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.

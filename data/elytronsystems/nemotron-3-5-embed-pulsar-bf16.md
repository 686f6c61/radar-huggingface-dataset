# ElytronSystems/Nemotron-3.5-Embed-pulsar-bf16

## Resumen

Nemotron-3.5-Embed-pulsar-bf16 es un contenedor de pesos en BF16 del modelo de embeddings NVIDIA Nemotron-3.5-Embed-8B, empaquetado por ElytronSystems para su motor de inferencia pulsar. Incluye el modelo completo de NVIDIA, torre de visión mediante, sin cuantizar ni redondear, con el objetivo de servir embeddings de recuperación (retrieval) en GPUs con tensor cores BF16.

El modelo resuelve la tarea de feature extraction multilingüe y multimodal: genera vectores de 4096 dimensiones, normalizados a longitud unitaria, a partir de texto o de pares imagen-texto, con ventana de 16.384 tokens. La arquitectura corresponde a un decoder Mistral3 de 8B parámetros orientado a embeddings, según los metadatos del Hub.

Es relevante porque permite desplegar un modelo de embeddings de última generación con soporte multimodal en infraestructura local mediante una API compatible con OpenAI (`/v1/embeddings`) enriquecida con el parámetro `input_type` de NVIDIA NIM (`query` y `passage`). El repositorio ocupa 32,7 GB y los pesos pesan aproximadamente 16,8 GB en disco y en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (mistral3), con torre de vision y proyector multimodal |
| Parametros totales | 8.381.155.328 |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | 16.384 tokens por entrada |
| Tipos de cuantizacion | BF16 sin cuantizar en este contenedor; existe version 4-bit (pulsar-k4, 5,7 GB) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (licencia `other` en el Hub) |
| Formato de pesos | safetensors en BF16, formato de contenedor pulsar |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-3.5-Embed-8B, derivado a su vez de Ministral-3-8B-Instruct-2512 (Apache-2.0). La arquitectura es un decoder tipo Mistral3 con capas lineales de atención (q/k/v/o) y MLP (gate/up/down) en BF16, más un módulo de embedding de tokens, capas de normalización, una torre de visión y un proyector multimodal. El pooling es la media sobre los tokens de entrada seguida de normalización L2, idéntico al original de NVIDIA. Los vectores resultantes son de 4096 dimensiones.

Este repositorio concreto no entrena ni modifica el modelo: es un contenedor de pesos verificado byte a byte contra el checkpoint de NVIDIA. El autor indica que todos los tensores se han comprobado con `SHA256SUMS`. Los detalles de entrenamiento del modelo base (composición del dataset, número de tokens, uso de RLHF/DPO, estrategia de preentrenamiento) no están disponibles en la información proporcionada.

## Capacidades

- Generación de embeddings de texto para búsqueda y recuperación de información.
- Embeddings multimodales: las pasajes pueden ser imágenes (PNG o JPEG) o pares imagen-texto; las consultas son únicamente de texto.
- Soporte de prefijo de rol automático en el servidor: `input_type` `query` para preguntas y `passage` (por defecto) para documentos, sin que el usuario deba prefijar el texto.
- Ventana de 16.384 tokens por entrada, con opción de truncado por el final (`"truncate": "END"`).
- Salida configurable: vector de 4096 floats de longitud unitaria o `encoding_format: "base64"` en little-endian f32.
- API HTTP compatible con OpenAI (`POST /v1/embeddings`) más el parámetro `input_type` de NVIDIA NIM.
- Hasta 128 imágenes por petición, una por pasaje.
- Opción de desactivar la torre de visión (`--no-vision`).
- No dispone de generación de texto, tool calling ni capacidades de agente: es un modelo de feature extraction.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar manuales, RFCs y guías como `passage` y consultar con `query`, aprovechando la ventana de 16.384 tokens para fragmentos extensos sin perder contexto.
- RAG sobre bases de conocimiento corporativas: generar embeddings de chunks de documentos y almacenarlos en un índice vectorial para alimentar sistemas de preguntas y respuestas con recuperación previa.
- Búsqueda multimodal de figuras y diagramas: indexar gráficos e imágenes técnicas (por ejemplo curvas de derating o esquemas) junto con su pie de texto y recuperarlos desde consultas textuales.
- Deduplicación y agrupamiento de documentos: calcular embeddings de grandes corpus y detectar duplicados o clústeres temáticos por similitud coseno de vectores unitarios.
- Clasificación y enrutado por similitud: usar los embeddings como características para clasificadores ligeros, moderación de contenido o enrutado de tickets hacia equipos especializados.
- Sistemas de recomendación basados en contenido: representar ítems y consultas de usuario en el mismo espacio de 4096 dimensiones para ordenar resultados por afinidad.
- Evaluación de calidad de recuperación: ejecutar experimentos con los prefijos `query` y `passage` para medir recall y precisión en pipelines de búsqueda antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta métricas de recuperación (MTEB, BEIR u otras) y advierte explícitamente de que, aunque la integridad de los tensores se ha verificado byte a byte, este contenedor todavía no se ha ejecutado en una GPU; la ruta de imagen se evaluó con un tronco en 4 bits sobre una tarjeta Turing frente al código de NVIDIA en fp32.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,8 GB para los pesos en BF16 (viajes no indicados); el repositorio en disco ocupa 32,7 GB.
- GPU recomendadas: tarjetas con tensor cores BF16, es decir, Ampere (sm_80, como A100) o posteriores. El ejemplo de compilación del autor usa `CUDA_ARCH=sm_86` (por ejemplo RTX 3090/3080) y menciona `sm_120f` para DGX Spark.
- GPUs de consumo: cabe en tarjetas Ampere en adelante con 24 GB o más (RTX 3090, RTX 4090). En tarjetas con menos memoria o arquitecturas anteriores el autor recomienda el contenedor 4-bit (5,7 GB, con torre de visión incluida).
- Despliegue: motor pulsar v0.5.9-beta.3 o superior, compilado para la arquitectura CUDA destino; servidor HTTP con `pulsar-server -m /ruta/al/repo --host 0.0.0.0 --port 8400`. No se mencionan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ElytronSystems/Nemotron-3.5-Embed-pulsar-bf16 | 8,38B | 16.384 tokens | Texto e imagen | OpenMDW-1.1 | Hugging Face (contenedor pulsar) |
| ElytronSystems/Nemotron-3.5-Embed-pulsar-k4 | no disponible (mismo modelo base, 4-bit) | 16.384 tokens | Texto e imagen | OpenMDW-1.1 | Hugging Face (contenedor pulsar) |
| nvidia/Nemotron-3.5-Embed-8B-BF16 | 8B (nombre del repositorio) | no disponible | Texto e imagen | OpenMDW-1.1 | Hugging Face (modelo original) |

Otros modelos comparables de la misma categoría (embeddings de 8B) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Estado de verificación: los tensores se han comprobado contra el checkpoint de NVIDIA, pero el contenedor no se ha probado aún en GPU; la ruta de imagen se validó con un tronco 4-bit en Turing frente a fp32.
- Compatibilidad de versiones: requiere pulsar v0.5.9-beta.3 o superior; versiones anteriores rechazan el contenedor. La versión solo texto anterior corresponde a la revisión `6dba399e6e881f5d07a1e3066a36c23451de703c`.
- Mezcla de vectores: los embeddings de este contenedor y los del 4-bit son parecidos pero no idénticos; hay que indexar y consultar con un único contenedor.
- Prefijos de rol: el servidor añade el prefijo de rol según `input_type`; prefijar el texto manualmente produce resultados incorrectos.
- Imágenes: una por pasaje, PNG o JPEG en línea, máximo 128 por petición; las consultas no admiten imagen.
- Licencia: OpenMDW-1.1 para el modelo; el base Ministral-3-8B-Instruct-2512 es Apache-2.0, con avisos recogidos en `NOTICE`. Revisar los términos de OpenMDW-1.1 antes de uso comercial en producción.
- Idioma: no hay información sobre idiomas soportados, por lo que el rendimiento multilingüe no está verificado.
- Sesgos y alucinación: no se documentan sesgos conocidos; al ser un modelo de embeddings no genera texto, aunque los vectores pueden heredar sesgos del modelo base.
- Requisito de hardware: sin soporte BF16 (tarjetas anteriores a Ampere) o con menos de ~17 GB de VRAM no es viable este contenedor; usar la variante 4-bit.

## Enlaces

- Hugging Face: https://huggingface.co/ElytronSystems/Nemotron-3.5-Embed-pulsar-bf16
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Contenedor 4-bit: https://huggingface.co/ElytronSystems/Nemotron-3.5-Embed-pulsar-k4
- Motor pulsar: https://github.com/tylerwagler/pulsar
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Modelo instruct base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16

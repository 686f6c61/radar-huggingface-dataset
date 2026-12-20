# CerebralCoding/Muse-Glimmer-1.5-30B-Refract-HINT8

## Resumen

Muse-Glimmer-1.5-30B-Refract-HINT8 es un checkpoint cuantizado a 8 bits puros del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, empaquetado por el proyecto comunitario CerebralCoding para su motor de inferencia Refract. El modelo original es un transformer de aproximadamente 29,6B de parámetros con capacidad de entrada texto e imagen, ventana de contexto de más de 1M de tokens y un cabezal de visión ViT-G/14 de 50 capas y 1,8B de parámetros.

Este checkpoint no es un modelo nuevo, sino una conversión a formato binario propio `RFRT v1` con cuantización `HINT8-PC`: pesos int8 simétricos con escalado por canal en FP32, transformada rápida de Walsh-Hadamard de 256 puntos y kernels `W8A8` específicos para los Neural Accelerators de Apple M5 con Metal 4. Incluye además el borrador especulativo `DFlash-2` (5 capas, ~2,8B) pre-cuantizado a INT8, todo en un único fichero de 30,42 GiB.

Su relevancia es doble: por un lado, demuestra una vía de despliegue de un modelo de 30B con visión y contexto de 1M en Macs Apple Silicon de 48-64 GiB de memoria unificada sin dependencias de Python, MLX, PyTorch ni llama.cpp; por otro, es software experimental (Refract 0.5.2-experimental) con 0 descargas y 0 likes en el momento de la consulta, por lo que debe tratarse como material de investigación y no como artefacto listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión), con torre ViT-G/14 de 50 capas y borrador especulativo DFlash-2 de 5 capas |
| Parámetros totales | ~29,6B en el modelo base; ~2,8B en el borrador DFlash-2; 1,8B en el codificador de visión |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M+ tokens (soporte de configuración hasta 1.048.576 tokens; 32.768 tokens en la configuración por defecto) |
| Tipos de cuantización | HINT8-PC (int8 simétrico W8A8 con FWHT-256 y escalado por canal FP32); KV cache en i8, q4 (Q4-G32) o f32; embeddings en affine U8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RFRT v1 (fichero único binario `muse-glimmer-1.5-30b-hint8.rfrt`, 32.665.143.264 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de ~29,6B de parámetros que acepta texto e imagen y genera texto. La torre de visión es un ViT-G/14 de 50 capas y 1,8B de parámetros (`muse_glimmer_vision`), cuantizada también a HINT8-PC y acelerada con kernels de Vision FlashAttention `hd=96` sobre Metal 4 NAX. El checkpoint incluye un borrador especulativo `DFlash-2` de 5 capas y ~2,8B de parámetros, con bloque de 16 tokens, que comparte `embed_tokens` y `lm_head` con el modelo objetivo sin duplicar VRAM.

La cuantización aplica una transformada rápida de Walsh-Hadamard de 256 puntos con signo y matriz diagonal dependiente de semilla (`H_256 · D(seed)`) antes de la cuantización int8, y usa kernels GEMM `int8 × int8 → int32` con bloques `BK=128 SG=4` y `BK=64` de 8 subgrupos. El motor Refract está escrito en Zig y Metal 4, sin dependencias de Python, MLX, PyTorch ni llama.cpp, y está diseñado para los Neural Accelerators `MTLGPUFamilyApple10` de Apple M5. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 1M de tokens.
- Comprensión de imágenes mediante el codificador ViT-G/14 embebido (pipeline `image-text-to-text`).
- Razonamiento y generación de código (capacidades heredadas del modelo base; no se detallan benchmarks).
- Tool calling nativo mediante detección de XML `<atem:function_calls>`, manteniendo activa la decodificación especulativa durante flujos agénticos.
- Decodificación especulativa con DFlash-2 y SuffixDecoding en cascada, con kernels GPU para Top-K (`K <= 64`), `sum_exp` y penalizaciones incrementales (`presence_penalty`, `frequency_penalty`, `repetition_penalty`).
- Decodificación estocástica (`T > 0`, `top_p`, `top_k`, `min_p`) sin escaneos CPU sobre el vocabulario de 202K.
- Batching continuo con `B=2..8` streams concurrentes y aislamiento GuestScope para peticiones sidecar disjuntas.
- Caché de prefijos con rollback en vivo y sin blit, con holgura de rollback para SWA.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente multimodal local en Mac: el modelo acepta imagen y texto en una sola petición y mantiene conversaciones multi-turno con contexto largo, lo que permite usarlo como asistente personal con capturas de pantalla o documentos escaneados sin salir del equipo.
- Agente con tool calling en flujos de automatización: la detección nativa de `<atem:function_calls>` mantiene activa la decodificación especulativa durante llamadas a herramientas, útil para agentes que encadenan búsquedas, ejecución de código y consultas a APIs.
- Análisis de documentos extensos: con contexto configurable hasta 1.048.576 tokens y KV cache en Q4-G32 (29,17 GiB de VRAM a 73,8K tokens activos), es adecuado para resumir o interrogar repositorios de documentos largos en un solo pase.
- Servidor de inferencia local con batching continuo: con `B=2..8` streams concurrentes y carga en frío de ~2,0-2,5 s en M5 Max, puede servir a un pequeño equipo de desarrollo en red local.
- Evaluación de decodificación especulativa: el checkpoint incluye el borrador DFlash-2 y kernels de verificación fusionados, por lo que sirve como banco de pruebas para medir aceleración especulativa en Metal 4.
- Investigación en cuantización W8A8: al ser un checkpoint HINT8-PC con FWHT-256, es un caso de estudio reproducible para comparar calidad y latencia frente a BF16 en Apple Silicon.
- Prototipado de pipelines visión-lenguaje: el pipeline `image-text-to-text` y el codificador ViT-G/14 embebido permiten experimentar con tareas de descripción de imágenes o VQA sin montar infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de sistema: carga en frío de ~2,0-2,5 s en Apple M5 Max, 31,05 GiB de residencia de pesos en GPU, 31,8-32,3 GiB de pico de memoria GPU a 32.768 tokens de contexto con `--kv-quant i8`, y +2,39 ms de sobrecoste de decodificación por KV cache Q4-G32 a 73,8K tokens de contexto activo.

## Requisitos de hardware

- Memoria unificada recomendada: Apple Silicon Mac con al menos 48 GiB; el autor recomienda la serie Apple M5 para los kernels NAX W8A8.
- Residencia de pesos en GPU: 31,05 GiB; pico de memoria GPU de 31,8-32,3 GiB a 32.768 tokens de contexto con KV en i8 (incluyendo torre de visión y borrador DFlash-2).
- Configuración de contexto largo: 29,17 GiB de VRAM a 73,8K tokens activos con KV en Q4-G32 y `--max-context 1048576`.
- GPU compatibles: exclusivamente Apple Silicon con Metal 4 (`macOS 26.0+ arm64`); no hay soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon de 48-64 GiB de memoria unificada; no cabe en GPUs de consumo con 24 GiB de VRAM.
- Opciones de despliegue: motor Refract (Zig + Metal 4) mediante el fichero `muse-glimmer-1.5-30b-hint8.rfrt`; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles más allá de los tiempos de carga y el sobrecoste de KV citados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Refract-HINT8 | ~29,6B + 2,8B borrador + 1,8B visión | 1M+ | RFRT v1 (int8 W8A8) | Apache 2.0 | Hugging Face, 0 descargas |
| Muse-Glimmer-1.5-30B (base BF16) | ~29,6B | 1M+ | BF16 (safetensors, presumible) | No disponible en la información | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-assistant | ~2,8B (borrador) | No disponible | No disponible | No disponible | Hugging Face (meta-models) |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Software experimental: Refract 0.5.2-experimental y el esquema binario RFRT v1 no son aptos para producción; los formatos binarios, flags de CLI y APIs de servido pueden cambiar antes de la versión 1.0.
- Exclusivo de Apple Silicon: requiere macOS 26.0+ arm64 con Metal 4 y, para los kernels NAX, Apple M5; no funciona en Linux, Windows ni GPUs NVIDIA o AMD.
- Empaquetado comunitario sin afiliación ni respaldo de Meta Superintelligence Labs ni de Apple.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad del checkpoint cuantizado frente al BF16 original.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del motor y del formato binario desaconseja su uso en producción.
- 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni informes independientes de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/CerebralCoding/Muse-Glimmer-1.5-30B-Refract-HINT8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Borrador asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor Refract: https://github.com/CerebralCoding/refract

# JMNI-Labs/Hy4.1-Flash-220B-Superalloy

## Resumen

Hy4.1-Flash-220B-Superalloy es un "ingot" nativo de Metal 4, empaquetado y firmado por JMNI-Labs a partir del modelo base tencent/Hy4.1-flash-INT4. Se trata de un modelo multimodal de tipo imagen-texto-a-texto con arquitectura híbrida MoE (Mezcla de Expertos) de 220B parámetros totales y 11,3B parámetros activos, que integra un codificador de visión SigLIP2 de 27 capas, decodificación especulativa nativa y una ventana de contexto de hasta 1M de tokens.

El modelo está diseñado específicamente para ejecutarse en Apple Silicon de gama alta, en concreto en un Mac Studio M5 Ultra con 96 GB o más de memoria unificada y macOS 27.x. Su rasgo diferencial es el uso de tablas Engram en BF16 sin pérdida almacenadas en SSD y transmitidas en streaming sin swap, lo que permite mantener 78,41 GiB de pesos residentes en memoria unificada y 118,02 GiB de Engram en NVMe, con un arranque de 11 segundos y 0,00 MB de crecimiento de swap.

Su relevancia actual radica en que demuestra que un modelo MoE de 220B con visión y contexto de 1M puede servirse localmente en hardware de consumo profesional (Apple Silicon) con velocidades de decodificación de 124,6 tok/s en modo directo y 280 tok/s agregados con concurrencia C=16, algo impensable hace poco en un equipo de escritorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención MLA, visión SigLIP2 27L y Engram SSD |
| Parámetros totales | 220B (según nombre del modelo y model card) |
| Parámetros activos | 11,3B (MoE: 512 expertos, 16 activos en 41 capas enrutadas) |
| Longitud de contexto | Hasta 1M tokens (817.216 tokens KV en FP8 en 96 GB) |
| Tipos de cuantización | INT4 nativo en capas MoE enrutadas, INT8 en proyecciones densas, BF16 sin pérdida en tablas Engram |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License, Version 1.0 (license: other) |
| Formato de pesos | Safetensors (ingot Superalloy nativo Metal 4, directorio firmado) |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido MoE derivado de tencent/Hy4.1-flash-INT4, con 41 capas MoE enrutadas que contienen 512 expertos cada una y activan 16 por token, lo que resulta en 11,3B parámetros activos sobre 220B totales. Utiliza atención MLA (Multi-head Latent Attention) para gestionar el contexto largo de forma eficiente en memoria. La capa de visión es un SigLIP2 de 27 capas que procesa hasta 4.096 parches por imagen. Adicionalmente incorpora decodificación especulativa nativa (MTP, Multi-Token Prediction) con verificación adaptativa y un mecanismo Engram que almacena tablas de embeddings en BF16 sin pérdida en SSD, transmitidas en streaming al host con una caché configurable de 512 MiB por defecto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El empaquetado Superalloy de JMNI-Labs preserva las capas MoE enrutadas en 4 bits nativos, las proyecciones densas en 8 bits y las tablas Engram en BF16 sin pérdida, con firma de producción y verificación de integridad mediante publisher.json.

## Capacidades

- Generación de texto en modo directo (reasoning_effort="none") y en modo razonamiento con etiquetas think.
- Razonamiento multi-paso con soporte nativo de OpenAI "reasoning_effort": "none" para respuestas rápidas sin tokens de pensamiento.
- Generación de código en múltiples lenguajes: SQL, Python, TypeScript, Rust y C11 verificados en benchmarks.
- Comprensión de imágenes mediante SigLIP2 27L, con hasta 4.096 parches por imagen.
- Soporte de tool calling y function calling, con JSON Schema y stop sequences.
- Compatibilidad con APIs de Chat, Completions, Anthropic Messages y Responses API.
- Contexto largo de hasta 1M tokens con 817.216 tokens KV en FP8 en 96 GB de memoria unificada.
- Decodificación especulativa nativa con MTP adaptativo (7 tokens de borrador por defecto).
- Capacidad de cancelación y recuperación de KV cache.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación local en Mac Studio: con 124,6 tok/s medios y 138,6 tok/s de pico en tareas de código directo (SQL, Python, TypeScript, Rust, C11), es adecuado para autocompletado y generación de código en un flujo de desarrollo local sin depender de la nube, gracias a la decodificación especulativa nativa y al modo reasoning_effort="none".
- Análisis de documentos largos y bases de código: la ventana de 1M tokens con 817.216 tokens KV en FP8 permite procesar repositorios completos o contratos extensos en una sola pasada, con una retención de decodificación del 92,4% entre 8K y 128K.
- Atención al cliente multimodal: el modelo combina SigLIP2 para interpretar capturas o documentos adjuntos con generación de texto multi-turno, y su concurrencia sostenida de C=16 con 280 tok/s agregados permite atender varias conversaciones simultáneas en un único equipo.
- Procesamiento de imágenes técnicas: con hasta 4.096 parches por imagen, puede analizar planos, diagramas o capturas de alta resolución para extraer información estructurada o responder preguntas sobre el contenido visual.
- Agentes autónomos con tool calling: el soporte de function calling, JSON Schema y Anthropic Messages API permite integrar el modelo en pipelines de agentes que encadenan llamadas a herramientas y APIs externas, con cancelación y recuperación de KV cache para gestionar errores.
- Búsqueda y recuperación sobre corpus extensos (RAG de contexto largo): los 16/16 needles PASS en prefill frío de 512 a 128K validan la capacidad de recuperar información enterrada en contextos muy largos, adecuada para sistemas de preguntas y respuestas sobre documentación corporativa.
- Servicio de inferencia local para equipos pequeños: el despliegue con Superalloy en un Mac Studio M5 Ultra de 96 GB ofrece 280 tok/s agregados con C=16 y 0,00 MB de swap, lo que permite servir a un equipo de desarrollo sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Los siguientes datos provienen de la model card del autor y están verificados en un Mac Studio M5 Ultra de 96 GB (GPU de 80 núcleos, --memory-limit 87G, 0,00 MB de swap).

### Decodificación de usuario único (C=1)

| Carga de trabajo | Throughput | Notas |
|---|---:|---|
| Codificación directa en 5 tareas (reasoning_effort="none", 768 tok) | 124,6 tok/s medio · 138,6 pico | SQL 138,6 · Python 134,8 · TypeScript 131,7 · Rust 123,0 · C11 104,1 |
| Modo razonamiento rápido C=1 (256 tok) | 101,4 STEM · 94,2 Code · 90,2 Prose | Business 86,4 tok/s |
| C=1 no especulativo (--mtp-draft-tokens 0) | 59,8–60,7 tok/s | ITL base de 16,5 ms |

### Concurrencia multiusuario sostenida (C=2..16)

| Concurrencia | Throughput agregado | Por petición |
|---|---:|---:|
| C=2 sostenido | 130,4 tok/s | 65,8 tok/s |
| C=4 sostenido | 165,5 tok/s | 42,5 tok/s |
| C=8 sostenido | 217,8 tok/s | 28,0 tok/s |
| C=16 sostenido | 280,0 tok/s | 17,7 tok/s |

### Prefill frío y decodificación en contexto profundo

| Contexto | Tasa de prefill frío | TTFT | Decodificación profunda (C=1) |
|---|---:|---:|---:|
| 4K | 4.133 tok/s | 0,99 s (prefijo caliente: 109,8 ms, 12,23×) | — |
| 8K | 4.324 tok/s | 1,90 s | 74,7 tok/s |
| 16K | 4.598 tok/s | 3,55 s | — |
| 32K | 4.586 tok/s | 7,15 s | 75,4 tok/s (101,0%) |
| 64K | 4.417 tok/s | 14,80 s | 80,0 tok/s |
| 128K | 4.008 tok/s | 32,72 s | 69,0 tok/s (92,4% retención) |

### Calidad, multimodal y memoria

- Smoke de API y protocolo: 19/19 PASS (Chat, Completions, Anthropic Messages, Responses API, Tool Calling, JSON Schema, Stop Sequences, Cancel/KV Recovery).
- Needles en prefill frío de 128K (512 → 128K): 16/16 (100%).
- Evaluaciones de razonamiento: needle-checksum 4/4 (15,3 s), math 4/4 (7,2 s), code 4/4 (19,2 s) — 12/12 (100%).
- Visión (SigLIP2 27L ViT): comprensión de imagen en vivo verificada hasta 4.096 parches.
- Higiene de memoria: 0,00 MB de crecimiento de swap en exportación, arranque, prefill de 128K y decodificación C=16.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 78,41 GiB de pesos residentes más 118,02 GiB de tablas Engram en SSD (streaming sin swap). En un Mac Studio de 96 GB se recomienda --memory-limit 87G y elevar el límite wired de GPU a 88 GiB (sudo sysctl iogpu.wired_limit_mb=90112).
- GPU recomendadas: Apple Silicon M5 Ultra con 96 GB o más de memoria unificada (macOS 27.x). No está diseñado para GPUs NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta (M5 Ultra 96 GB); no en GPUs de consumo convencionales con menos memoria.
- Opciones de despliegue: runtime Superalloy nativo Metal 4 (comando superalloy run con publisher.json para verificación de firma). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: TTFT de 0,99 s en 4K y 32,72 s en 128K; decodificación de 124,6 tok/s medio en modo directo y 60 tok/s en modo no especulativo; agregado de 280 tok/s con C=16.
- Almacenamiento: se requiere NVMe SSD con al menos 118,02 GiB libres para las tablas Engram, más espacio para los pesos (tamaño del repo: 211,0 GB).
- Ajustes recomendados: ulimit -n 8192 para ingots de directorio, --embedding-table-cache-size 512M (valor por defecto), --embedding-table-workers 32, --mtp-draft-tokens 7 con --mtp-adaptive-verification.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Hy4.1-Flash-220B-Superalloy (este) | 220B totales / 11,3B activos | Hasta 1M | Tencent Hy License 1.0 | Apple Silicon M5 Ultra 96 GB | Empaquetado Metal 4 firmado, Engram SSD, visión SigLIP2 |
| tencent/Hy4.1-flash-INT4 (base) | 220B / 11,3B activos | No disponible | Tencent Hy License 1.0 | No disponible | Modelo base sin empaquetado Superalloy |
| tencent/Hy4.1-Flash-220B-A11B | 220B / 11,3B activos | No disponible | Tencent Hy License 1.0 | No disponible | Variante referenciada en la model card |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la información proporcionada. La comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Licencia Tencent Hy License, Version 1.0: es una licencia "other" con términos específicos que deben revisarse antes de cualquier uso comercial; no es una licencia permisiva estándar.
- Hardware restringido: el empaquetado Superalloy está diseñado exclusivamente para Apple Silicon M5 Ultra con macOS 27.x; no es portable a GPUs NVIDIA, AMD ni a versiones anteriores de Apple Silicon.
- Dependencia de SSD NVMe: las tablas Engram de 118,02 GiB se transmiten en streaming desde SSD; un SSD lento o con poca caché degradará el rendimiento.
- Idiomas soportados no disponibles: no se especifica la cobertura multilingüe, por lo que no se puede garantizar calidad fuera del inglés.
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación; los benchmarks de calidad se limitan a evaluaciones internas (needles, math, code) sin comparación con modelos de referencia.
- Contexto efectivo: aunque la ventana es de 1M tokens, la decodificación sostenida se ha verificado hasta 128K con una retención del 92,4%; el rendimiento más allá de 128K no está documentado.
- Modelo derivado: al ser un fine-tuning/empaquetado de tencent/Hy4.1-flash-INT4, hereda los sesgos y limitaciones del modelo base, que no se detallan en la información disponible.
- Sin datos de entrenamiento: no se conoce el número de tokens, la composición del dataset ni si hubo RLHF/DPO, lo que dificulta evaluar riesgos de sesgo.
- Repositorio sin descargas ni likes en el momento de la consulta: el ecosistema de soporte y la comunidad alrededor de este empaquetado son incipientes.
- Requiere elevar el límite wired de GPU del sistema (sudo sysctl iogpu.wired_limit_mb=90112), lo que implica privilegios de administrador y modificación de parámetros del sistema operativo.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/Hy4.1-Flash-220B-Superalloy
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Superalloy: https://superalloy.dev
- Licencia: LICENSE.md (incluido en el repositorio, Tencent Hy License, Version 1.0)

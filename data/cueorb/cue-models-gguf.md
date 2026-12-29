# CueOrb/Cue-Models-GGUF

## Resumen

Cue Models GGUF es la colección oficial de pesos cuantizados en formato GGUF publicada por CueOrb para Cue Browser, un navegador con asistencia de IA local. El repositorio agrupa varios modelos especializados: una flota conversacional de cuatro escalas (Cue Nano 0.8B, Cue Mini 2B, Cue Pro 9B y Cue Ultra 30B MoE con 3B activos), dos modelos de embeddings para RAG (0.6B y 4B), dos rerankers (0.6B y 4B) y un modelo de voz de 82M parámetros.

Los modelos están afinados para navegación autónoma de navegador, orquestación de escritorio en Windows, esquemas estrictos de herramientas en JSON, recuperación semántica híbrida con RAG y privacidad local. Se distribuyen como archivos GGUF únicos fusionados, listos para ejecutarse con llama.cpp, y se actualizan mediante un manifiesto con verificación SHA-256.

Su relevancia actual radica en que ofrecen una alternativa ejecutable en local, con licencia Apache 2.0, para agentes de navegador y pipelines RAG sin dependencia de API externas. El repositorio ocupa 141,9 GB y acumula 41.961 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3/Qwen3.5); el modelo Ultra es MoE |
| Parametros totales | 30.532.122.624 (metadatos del Hub, correspondientes a Cue Ultra 30B); el resto de tiers oscila entre 82M y 9B |
| Parametros activos | 3B (Cue Ultra 30B, designado MoE A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F32, F16 (proyectores mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file), con adaptadores adicionales en `adapters/` |

Desglose de artefactos del repositorio:

| Modelo | Archivo GGUF | Version | Tamano |
|---|---|---|---|
| Cue Nano 0.8B | `Cue-UltraLite-0.8B-Q4_K_M.gguf` | v0.1.4 | 510 MB |
| Cue Mini 2B | `Cue-Lite-2B-Q4_K_M.gguf` | v0.1.4 | 1,20 GB |
| Cue Pro 9B | `Cue-Mid-9B-Q4_K_M.gguf` | v0.1.4 | 6,41 GB |
| Cue Ultra 30B (MoE A3B) | `Cue-Heavy-30B-Q4_K_M.gguf` | v0.1.4 | 17,62 GB |
| Cue RAG Embed 0.6B | `Cue-RAG-Embed-0.6B-Q8_0.gguf` | v0.1.1 | 610 MB |
| Cue RAG Embed 4B | `Cue-RAG-Embed-4B-Q4_K_M.gguf` | v0.1.1 | 2,33 GB |
| Cue RAG Rerank 0.6B | `Cue-RAG-Rerank-0.6B-Q8_0.gguf` | v0.1.1 | 610 MB |
| Cue RAG Rerank 4B | `Cue-RAG-Rerank-4B-Q4_K_M.gguf` | v0.1.1 | 2,33 GB |
| Cue Voice 82M | `Cue-Voice-82M-F32.gguf` | v0.0.1 | 59 MB |

## Arquitectura y entrenamiento

Los modelos conversacionales derivan de modelos base abiertos de Qwen Team / Alibaba Cloud (Qwen3, Qwen3.5, Qwen3-Embedding y Qwen3-Reranker) bajo licencia Apache 2.0, cuantizados con Unsloth AI, Qwen y gorse-io, y fusionados con `llama-export-lora` de llama.cpp. Cue Ultra es una arquitectura MoE con 30B totales y 3B activos (A3B).

El ajuste fino combina SFT y DPO: los tiers Nano, Mini y Pro se entrenaron con 2.731 ejemplos SFT y 394 DPO, mientras que Ultra usó 760 SFT y 160 DPO. Los modelos incluyen deltas QR-SVD con tamaño entre 12,79 MB y 58,21 MB. El modelo de voz se entrenó en Kaggle con 2×T4 y cubre 14 voces personalizadas. Hay proyectores multimodales (`mmproj`) en F16 para vision en Nano, Mini y Pro, así como un decodificador acústico con banco de 68 estilos de voz para Cue Voice.

Métricas reportadas por el autor: la perplejidad en los models conversacionales baja tras el ajuste (0.8B: 6,764 → 2,479; 2B: 5,973 → 1,993; 9B: 4,785 → 1,519; 30B: 44,625 → 3,671), con precisión DPO del 86,25%, 87,50%, 88,89% y 71,88% respectivamente.

## Capacidades

- Generación de texto conversacional y multirronte.
- Navegación autónoma de navegador y orquestación de escritorio en Windows.
- Generación de llamadas a herramientas con esquemas JSON estrictos.
- Recuperación semántica híbrida (RAG) mediante modelos de embedding y reranking dedicados.
- Capacidades de visión a través de los proyectores `mmproj` (Nano, Mini, Pro).
- Síntesis de voz con 14 voces Cue y Companion, a 24 kHz.
- Actualización automática mediante `manifest.json` con verificación SHA-256.
- Modo pila de agente con Full-CRUD sin rechazos y recall de contexto muy largo (según evaluación del autor).

## Casos de uso

- Automatización de navegador: Cue Browser delega la navegación y extracción de datos en los modelos Nano/Mini/Pro, que generan acciones y llamadas de herramienta en JSON estricto.
- Orquestación de escritorio en Windows: los modelos controlan flujos de aplicación mediante llamadas estructuradas, lo que permite integrar tareas del sistema operativo.
- Búsqueda semántica y RAG local: los modelos Cue RAG Embed 0.6B/4B generan embeddings y los Rerank 0.6B/4B reordenan candidatos, todo ejecutable en local sin enviar documentación a la nube.
- Asistente de soporte con contexto largo: los tiers 9B y 30B pueden mantener conversaciones con recall prolongado gracias al ajuste SFT/DPO orientado a memoria de contexto.
- Agente de código con tool calling: los modelos pueden invocarse desde pipelines locales con salida JSON verificable.
- Interfaz por voz: Cue Voice 82M sintetiza respuestas a 24 kHz con 14 voces, permitiendo asistentes locales con privacidad.
- Análisis de capturas o imágenes: los proyectores de visión permiten procesar capturas de pantalla en flujos de navegador.
- Despliegue en entornos sin conectividad: al ser GGUF con llama.cpp, los pipelines pueden operar íntegramente offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible salvo las métricas internas del autor:

| Modelo | Harness en vivo | DPO acc | Perplejidad (pre → post) |
|---|---|---|---|
| Cue Nano 0.8B | 24/24 (100%) | 86,25% | 6,764 → 2,479 |
| Cue Mini 2B | 24/24 (100%) | 87,50% | 5,973 → 1,993 |
| Cue Pro 9B | 24/24 (100%) | 88,89% | 4,785 → 1,519 |
| Cue Ultra 30B | 24/24 (100%) | 71,88% | 44,625 → 3,671 |

Modelos RAG: Cue RAG Embed 0.6B obtiene MRR@5 0,8908 y paridad 100% en PairAcc de Hugging Face; Cue RAG Rerank 0.6B obtiene MeanPos 1,0000 y MeanMargin +0,9127 en Hugging Face.

## Requisitos de hardware

- VRAM estimada según cuantización Q4_K_M: 0.8B ~0,5-1 GB; 2B ~1,5-2 GB; 9B ~7-9 GB; 30B MoE ~18-22 GB.
- Cabe en GPU de consumo para los tiers hasta 9B (RTX 3060 12 GB, RTX 4070, RTX 4090). Cue Ultra 30B requiere RTX 4090 24 GB o GPUs de datacenter.
- GPUs recomendadas: RTX 4090 para Ultra; A100/H100 para despliegue en servidor y múltiples sesiones.
- Despliegue: llama.cpp (llama-server), llama-cpp-python, y cualquier runtime compatible con GGUF. Cue Browser descarga automáticamente cada tier.
- Cue Voice 82M corre a RTF ~0,09 en llama-server sobre GPU con T4 y superiores.
- Latencia y throughput exactos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Distribución |
|---|---|---|---|---|
| Cue Pro 9B | ~9B | no disponible | Apache 2.0 | GGUF local |
| Qwen3 8B (base) | ~8B | no disponible | Apache 2.0 | HF múltiples |
| Llama 3.1 8B | 8B | 128K (según modelo base) | Llama 3.1 Community | HF múltiples |
| Mistral 7B v0.3 | 7B | 32K | Apache 2.0 | HF múltiples |

En la categoría RAG, los modelos Cue RAG Embed 0.6B/4B compiten con bge y Qwen3-Embedding, y los rerankers con bge-reranker y Qwen3-Reranker, todos con licencias Apache 2.0. No se dispone de comparativa numérica fiable entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Los modelos están optimizados para Cue Browser y tareas de agente; su rendimiento fuera de ese dominio no está documentado.
- El tamaño de contexto no está especificado en la model card, por lo que no se puede garantizar el comportamiento en prompts muy largos.
- Los idiomas soportados no están listados; la model card está redactada en inglés y no confirma capacidades multilingües específicas.
- Riesgo de alucinación inherente a los LLM y a las herramientas de agente; los esquemas JSON estrictos reducen pero no eliminan la generación incorrecta de acciones.
- El repositorio completo ocupa 141,9 GB; conviene descargar solo el GGUF necesario.
- Los modelos de voz (82M) y los embeddings/rerankers tienen usos muy restringidos; no son intercambiables entre sí.
- Aunque la licencia base es Apache 2.0, verificar `THIRD_PARTY_NOTICES.txt` para atribuciones de Qwen y otras dependencias antes de redistribuir.
- Las métricas de evaluación proceden del propio autor y no de benchmarks estándar independientes.

## Enlaces

- Hugging Face: https://huggingface.co/CueOrb/Cue-Models-GGUF
- Proyecto Cue Browser: https://cueorb.com
- Manifiesto de actualización: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/manifest.json
- Adaptadores: https://huggingface.co/CueOrb/Cue-Models-GGUF/tree/main/adapters
- Licencia: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/THIRD_PARTY_NOTICES.txt

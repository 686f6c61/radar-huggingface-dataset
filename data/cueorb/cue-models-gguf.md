# CueOrb/Cue-Models-GGUF

## Resumen

Cue Models GGUF es una familia de pesos cuantizados en formato GGUF publicada por CueOrb para Cue Browser, un navegador con IA local integrada. El repositorio reúne ocho variantes: cuatro modelos generativos (Ultra-Lite 0.8B, Lite 2B, Mid 9B y Heavy 30B MoE con 3B activos), dos modelos de embeddings para RAG (0.6B y 4B) y dos modelos de reranking (0.6B y 4B), además de tres proyectores de visión `mmproj` en F16 para las variantes de 0.8B, 2B y 9B.

Los modelos están afinados para navegación autónoma de navegador, orquestación de escritorio en Windows, esquemas estrictos de herramientas en JSON y recuperación semántica híbrida con reranking. Cada archivo `.gguf` es un modelo fusionado listo para ejecutar con llama.cpp, sin necesidad de configurar adaptadores, y se actualiza mediante un `manifest.json` con verificación SHA-256.

La relevancia actual radica en su enfoque de privacidad local: todo el pipeline (generación, visión, embeddings y reranking) se ejecuta en el dispositivo del usuario con pesos Apache 2.0 derivados de la familia Qwen3/Qwen3.5. Los metadatos del Hub indican 30.532.122.624 parámetros de pesos completos y un tamaño de repositorio de 138,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3/Qwen3.5; la variante Heavy 30B es MoE (A3B) |
| Parámetros totales | 30.532.122.624 (metadatos del Hub); por variante: 0.8B, 2B, 9B, 30B MoE, 0.6B y 4B (embeddings/reranking) |
| Parámetros activos | 3B en Cue Heavy 30B (MoE A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (generativos y RAG 4B), Q8_0 (RAG 0.6B), F16 (proyectores mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file fusionado), adaptadores LoRA en `adapters/` |

## Arquitectura y entrenamiento

Los modelos parten de pesos base abiertos Apache 2.0 de Qwen Team / Alibaba Cloud (Qwen3, Qwen3.5, Qwen3-Embedding y Qwen3-Reranker), cuantizados por Unsloth AI, Qwen y gorse-io, y fusionados con `llama-export-lora` de llama.cpp. Sobre esas bases se aplican ajustes finos con deltas SVD acumulados de pequeño tamaño (12,79 MB en Ultra-Lite 0.8B hasta 58,21 MB en Mid 9B) y entrenamiento con DPO, con precisiones reportadas entre 0,8158 y 0,9474 y perplejidades entre 1,059 y 1,150 según la variante.

La variante Heavy 30B emplea una arquitectura MoE con 3B parámetros activos, lo que reduce el coste de inferencia respecto a un modelo denso de 30B. El repositorio incluye proyectores de visión `mmproj` en F16 para las variantes de 0.8B, 2B y 9B, lo que habilita entrada multimodal en esas tallas. No se especifican el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso orientado a agentes.
- Navegación autónoma de navegador y orquestación de escritorio en Windows.
- Tool calling y function calling con esquemas JSON estrictos.
- RAG híbrido: modelos de embeddings (0.6B y 4B) con soporte MRL@512 y modelos de reranking (0.6B y 4B) con métricas de precisión y margen.
- Capacidades de visión en las variantes de 0.8B, 2B y 9B mediante proyectores mmproj.
- Identidad propia del modelo (Cue/CueOrb) aprendida en el ajuste fino.
- Ejecución local soberana con privacidad de datos.
- Actualización automática mediante `manifest.json` con verificación SHA-256.

## Casos de uso

- Automatización de navegador: el modelo ejecuta tareas de navegación web autónoma (rellenar formularios, extraer datos, navegar por flujos) gracias al ajuste específico para Cue Browser y a su soporte de esquemas JSON estrictos.
- Orquestación de escritorio en Windows: la variante Heavy 30B MoE, con 3B parámetros activos y 17,62 GB en Q4_K_M, permite coordinar acciones del sistema operativo con latencia contenida en hardware de consumo alto.
- Asistente RAG local: combinando Cue RAG Embed 0.6B o 4B con Cue RAG Rerank 0.6B o 4B se construye un pipeline de recuperación semántica y reranking completamente en local, con métricas reportadas de Top-1 del 100 % en la evaluación del autor.
- Atención al cliente en el dispositivo: las variantes Lite 2B (1,20 GB) y Ultra-Lite 0.8B (510 MB) permiten desplegar conversaciones multi-turno en portátiles sin GPU dedicada.
- Análisis de capturas de pantalla: con los proyectores mmproj en F16, las variantes de 0.8B, 2B y 9B pueden interpretar imágenes para tareas de automatización visual.
- Agentes de código y automatización de CI/CD: el soporte de tool calling con JSON estricto permite integrar los modelos en pipelines que invocan herramientas externas de forma determinista.
- Búsqueda semántica en bases documentales privadas: los modelos de embeddings con MRL@512 permiten truncar dimensiones para reducir memoria en índices vectoriales.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a evaluaciones internas ("live harness" y "Senior Craft") y métricas de RAG, no a benchmarks estándar como MMLU o HumanEval.

| Modelo | Live harness | Senior Craft | DPO acc | PPL |
|---|---|---|---|---|
| Cue Ultra-Lite 0.8B | 51/52 (98,1 %) | 17/20 (85 %) | 0,9474 | 1,073 |
| Cue Lite 2B | 50/52 (96,2 %) | 19/20 (95 %) | 0,8947 | 1,066 |
| Cue Mid 9B | 24/24 (100 %) | 19/20 (95 %) | 0,9474 | 1,059 |
| Cue Heavy 30B MoE | 23/24 (95,8 %) | 17/20 (85 %) | 0,8158 | 1,150 |

| Modelo RAG | Métrica reportada |
|---|---|
| Cue RAG Embed 0.6B | Top-1 6/6, margen +0,3361, MRL@512 +0,3332, PairAcc 100 %, MRR@5 0,8908 |
| Cue RAG Embed 4B | Top-1 6/6, margen +0,2967, MRL@512 +0,2949, margen coseno +0,4430 |
| Cue RAG Rerank 0.6B | Top-1 6/6, MeanPos 1,0000, MeanPoison 0,1006, MeanMargin +0,7480 |
| Cue RAG Rerank 4B | Top-1 6/6, MeanPos 0,9363, MeanPoison 0,0517, MeanMargin +0,8706 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Ultra-Lite 0.8B Q4_K_M: 510 MB de pesos; cabe en CPU y en cualquier GPU consumer con 1 GB de VRAM libre.
- Lite 2B Q4_K_M: 1,20 GB; ejecutable en CPU y en GPU integradas o RTX de gama baja.
- Mid 9B Q4_K_M: 6,41 GB; requiere aproximadamente 8 GB de VRAM para inferencia cómoda en GPU (RTX 3060 12 GB, RTX 4070, RTX 4090).
- Heavy 30B MoE Q4_K_M: 17,62 GB; con 3B activos, recomendable en GPUs de 24 GB (RTX 4090, A10, L4) o en A100/H100 para mayor throughput.
- RAG Embed/Rerank 0.6B Q8_0: 610 MB; cabe en cualquier equipo.
- RAG Embed/Rerank 4B Q4_K_M: 2,33 GB; cabe en GPUs de 4 GB o superiores.
- Proyectores mmproj F16: añaden memoria proporcional a la resolución de imagen; no se especifica el tamaño exacto.
- Despliegue: llama.cpp (formato nativo GGUF), Cue Browser con actualización automática vía `manifest.json`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Cue Models GGUF (familia) | 0,8B a 30B MoE | No disponible | Apache 2.0 | Navegador, agentes, RAG local |
| Qwen3 (base) | Hasta 32B | No disponible | Apache 2.0 | Propósito general |
| Qwen3-Embedding / Reranker | 0,6B y 4B | No disponible | Apache 2.0 | Embeddings y reranking |

La familia Cue se diferencia de los modelos base Qwen por su ajuste específico para automatización de navegador y orquestación de escritorio, además de empaquetar todo el pipeline RAG y visión en un solo repositorio GGUF. No se dispone de datos comparativos de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Los benchmarks publicados son evaluaciones internas del autor (live harness, Senior Craft), no comparables directamente con benchmarks estándar de la comunidad.
- No se especifican los idiomas soportados; el ajuste fino está orientado a tareas de navegador y escritorio, probablemente con sesgo hacia inglés.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con ventanas largas.
- Riesgo de alucinación inherente a modelos de 0,8B a 9B en tareas fuera de su dominio de ajuste.
- El ajuste fino con identidad propia (Cue/CueOrb) puede introducir sesgos hacia respuestas alineadas con el producto.
- La licencia Apache 2.0 permite uso comercial, pero se debe respetar `THIRD_PARTY_NOTICES.txt` por los pesos base de Qwen y las cuantizaciones de terceros.
- El tamaño del repositorio (138,2 GB) implica descargas grandes si se quieren todas las variantes; conviene descargar solo el archivo necesario.
- La evaluación de visión mediante mmproj no incluye métricas publicadas en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CueOrb/Cue-Models-GGUF
- Sitio del producto: https://cueorb.com
- Manifest de actualizaciones: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/manifest.json
- Adaptadores LoRA: https://huggingface.co/CueOrb/Cue-Models-GGUF/tree/main/adapters
- Licencia: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/THIRD_PARTY_NOTICES.txt

# metask-ai/MetaDlm-35B-A3B

## Resumen

MetaDlm-35B-A3B es un modelo de lenguaje multimodal de tipo *diffusion language model* por bloques (block-diffusion), desarrollado por Metask Lab y publicado con licencia Apache-2.0. Se construye sobre el modelo base congelado Qwen/Qwen4-35B-A3B sin modificar sus pesos (0 B de mutación), al que se añade una capa de borrador paralelo de solo lectura de profundidad completa denominada OVERTONE (178,61 M de parámetros adicionales, unos +1,35 GiB en FP8 en tiempo de ejecución). El resultado es un checkpoint unificado con arquitectura MoE, 1.048.576 tokens de contexto nativo (1M), comprensión de imagen y vídeo (hasta 224K) y decodificación paralela de contexto largo.

El modelo resuelve el cuello de botella de latencia de los LLM de difusión en contextos muy largos: en lugar de generar tokens de forma secuencial, combina un modo Exact (verificación total, TV=0) con un modo Auto (borrador paralelo) que alcanza hasta 2,95× de aceleración en modo Auto y 2,04×–2,37× en modo Exact, con 411,4 tok/s a 256K y hasta 3.265,6 tok/s en modo Auto con concurrencia c=32. Es relevante ahora porque demuestra que un modelo de difusión abierto puede igualar o superar en razonamiento a modelos frontera propietarios de su categoría manteniendo pesos abiertos y despliegue en una sola GPU.

La arquitectura combina un backbone MoE de 35,04 B parámetros con 3 B activos, una tabla de embeddings n-gram de 20 B y 2 B de MTP integrado, más los 178,61 M de OVERTONE, para un total exacto de 57.001.870.843 parámetros en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Block-diffusion multimodal sobre MoE (Gated DeltaNet + OVERTONE dual-stream) |
| Parámetros totales | 57,00 B en safetensors (35,04 B de backbone core + 20 B de tabla n-gram + 2 B de MTP + 178,61 M de OVERTONE) |
| Parámetros activos | 3 B (MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) nativo |
| Tipos de cuantización | no disponible (se menciona ejecución en FP8 con +1,35 GiB de VRAM adicional) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

MetaDlm-35B-A3B es un modelo de difusión de lenguaje por bloques (*block-diffusion*) construido sobre Qwen/Qwen4-35B-A3B congelado. La innovación principal es OVERTONE, una arquitectura de doble flujo (*dual-stream*) desacoplada que añade una capa de borrador paralelo de solo lectura a profundidad completa sobre el modelo padre intacto. Esta capa permite generar múltiples tokens en paralelo y verificarlos después, manteniendo la coherencia del modelo base sin reentrenar sus pesos. El backbone emplea capas Gated DeltaNet dentro de un diseño MoE con 3 B de parámetros activos sobre 35,04 B de núcleo.

El checkpoint integra además una tabla de embeddings n-gram de 20 B parámetros y 2 B de MTP (multi-token prediction) incorporado, lo que explica que el total en safetensors ascienda a 57,00 B pese a que el núcleo MoE sea de 35 B. El modelo soporta dos modos de decodificación: Exact (verificación total, TV=0) y Auto (borrador paralelo con verificación selectiva). Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; el informe técnico OVERTONE se publica en arXiv:2612.25785.

## Capacidades

- Generación de texto y razonamiento matemático y científico de alto nivel (AIME 2026 avg@8: 93,75 %; MATH-500: 98,2 %; GPQA Diamond: 84,85 %).
- Comprensión multimodal de imagen y vídeo con 27 capas, hasta 224K de contexto visual.
- Razonamiento sobre contexto largo de hasta 1M tokens (AA-LCR: 77,0 %).
- Decodificación paralela con dos modos: Exact (verificación total) y Auto (borrador paralelo acelerado).
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Despliegue con SGLang (etiqueta sglang) y transformers con custom_code.
- Modo de pensamiento (*thinking*): no disponible explícitamente en la información proporcionada.

## Casos de uso

- Razonamiento matemático y científico asistido: el modelo obtiene 93,75 % en AIME 2026 y 98,2 % en MATH-500 en modo Auto, lo que lo hace adecuado para tutores automáticos, verificación de demostraciones y generación de problemas resueltos con justificación paso a paso.
- Análisis de documentos largos y contratos: con 1M de contexto nativo y 77,0 % en AA-LCR, puede procesar expedientes completos, informes financieros o bases de código extensas en una sola pasada sin troceado agresivo.
- Comprensión de vídeo para análisis de contenido: las 27 capas de visión y el soporte de vídeo hasta 224K permiten resumir grabaciones, extraer eventos y responder preguntas sobre secuencias audiovisuales en pipelines de moderación o archivado.
- Atención al cliente multimodal: conversaciones multi-turno con entrada de imagen (capturas, fotos de producto) y contexto largo para mantener el historial completo de la interacción.
- Generación de código en producción: integrable vía SGLang en pipelines de CI/CD para revisión de código, generación de tests y documentación técnica, aprovechando la decodificación paralela para reducir latencia en repositorios grandes.
- Investigación y evaluación de modelos de difusión: el checkpoint sirve como referencia abierta (Apache-2.0) para estudiar decodificación paralela, verificación exacta y arquitecturas dual-stream en contextos de 1M.
- Despliegue en una sola GPU: con 3 B de parámetros activos y +1,35 GiB de VRAM para OVERTONE en FP8, es viable para entornos con presupuesto de memoria limitado que necesitan contexto de 1M.

## Benchmarks y rendimiento

Resultados declarados por el autor (modo Auto, sin verificación independiente):

| Benchmark | Tarea | Resultado |
|---|---|---|
| AIME 2026 (avg@8) | Razonamiento matemático | 93,75 % |
| MATH-500 | Razonamiento matemático | 98,2 % |
| GPQA Diamond | Razonamiento científico | 84,85 % |
| MMLU-Pro | Conocimiento general | 85,65 % |
| Humanity's Last Exam (solo texto) | Conocimiento frontera | 23,4 % |
| AA-LCR (n=100) | Razonamiento en contexto largo | 77,0 % |

Comparativa de rendimiento declarada por el autor frente a otros modelos de difusión:

| Modelo | Inteligencia core (9 suites) | Throughput pico | Contexto | Modalidades | Licencia |
|---|---:|---|---|---|---|
| MetaDlm-35B-A3B | 72,32 | Hasta 3.265,6 tok/s (auto, c=32); 386,9 (exact, c=1) | 1M | Texto + Imagen + Vídeo (224K) | Apache-2.0 |
| Clover-35B-A3B-Preview | 70,24 | Hasta 1.697,8 tok/s (1×H200) | 256K | Solo texto | Apache-2.0 |
| Mercury 2.5 | 61,04 | Hasta 1.107 tok/s (API) | 260K | Texto / Código / Herramientas | Propietaria (API) |
| DiffusionGemma 26B-A4B | 60,37 | 1.000+ tok/s (H100) | 256K | Texto + Imagen + Vídeo | Pesos abiertos |
| LLaDA2.2-Flash | 46,62 | no disponible | 128K | Texto / Código / Herramientas | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El autor indica +1,35 GiB en FP8 para la capa OVERTONE sobre el modelo padre; el tamaño del repo es de 114,7 GB en safetensors (precisión completa), por lo que la VRAM real dependerá de la cuantización elegida.
- GPU recomendadas: no disponible de forma explícita; el autor menciona despliegue en una sola GPU y compara con 1×H200 en el caso de Clover.
- ¿Cabe en GPU de consumo? No disponible; con 3 B de parámetros activos es plausible en GPUs de gama alta con cuantización, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: SGLang (etiqueta sglang), transformers con custom_code. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 411,4 tok/s a 256K en modo Exact; hasta 3.265,6 tok/s en modo Auto con c=32; 386,9 tok/s en modo Exact con c=1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Inteligencia core | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MetaDlm-35B-A3B | 35B / 3B MoE (57,0B total) | 1M | 72,32 | Apache-2.0 | Pesos abiertos (HF) |
| Clover-35B-A3B-Preview | 35B / 3B MoE | 256K | 70,24 | Apache-2.0 | Pesos abiertos |
| DiffusionGemma 26B-A4B | 25,2B / 3,8B MoE (+0,55B ViT) | 256K | 60,37 | Pesos abiertos | Pesos abiertos |
| Mercury 2.5 | No revelado | 260K | 61,04 | Propietaria | Solo API |

MetaDlm-35B-A3B lidera la comparativa declarada en inteligencia core (72,32), contexto (1M frente a 256K–260K) y throughput pico, además de ser el único con verificación Exact (TV=0) y multimodalidad de vídeo junto a DiffusionGemma.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado tasas de alucinación; el modo Exact (TV=0) reduce el riesgo de tokens no verificados, pero no lo elimina.
- Limitaciones de idioma: solo se declaran inglés (en) y chino (zh); el rendimiento en castellano no está documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; el modelo base Qwen/Qwen4-35B-A3B debe respetarse según su propia licencia.
- Caveats para producción: los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`). El modelo requiere `custom_code` en transformers, lo que implica confiar en código remoto del repositorio. El tamaño del repo (114,7 GB) exige planificación de almacenamiento y ancho de banda. La tabla de embeddings n-gram de 20 B y el MTP de 2 B inflan el total de parámetros frente a los 35 B del núcleo, lo que puede confundir estimaciones de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/metask-ai/MetaDlm-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper OVERTONE (arXiv): https://arxiv.org/abs/2612.25785
- Informe técnico interactivo 3D: https://lab.metask-ai.com/metadlm
- Repositorio GitHub: https://github.com/metask-ai/MetaDlm
- Web de Metask Lab: https://www.metask-ai.com/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

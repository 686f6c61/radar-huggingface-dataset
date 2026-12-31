# Agnes-AI/Agnes-3.1-Flash

## Resumen

Agnes 3.1 Flash es un modelo multimodal de lenguaje de tipo mixture-of-experts (MoE) disperso desarrollado por Agnes AI. Combina un decodificador de texto de ~42B parámetros totales con ~4,4B parámetros activados por token, junto con una tabla de embeddings n-gram de 20B que reside en memoria host en inferencia, un módulo de predicción multi-token (MTP) de 0,9B y un codificador visual de 0,45B. El modelo se distribuye con su implementación propia, tokenizador, chat encoder y procesadores de imagen y vídeo.

El modelo está orientado a razonamiento avanzado, programación agéntica y comprensión visual, con una ventana de contexto configurada de 1.048.576 tokens, modo de pensamiento con esfuerzo de razonamiento seleccionable y tool calling nativo. Su arquitectura híbrida de atención (Gated DeltaNet + atención dispersa con presupuesto de 2.048 tokens por consulta) mantiene el coste de la caché KV bajo incluso en contextos muy largos.

Su relevancia actual radica en los resultados publicados: 73,45 en DeepSWE 1.1 (primero entre cinco modelos comparados), 85,86 en GPQA-Diamond y 23,80 en HLE-Diamond, con licencia Apache 2.0 y un plugin de vLLM incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only híbrido (Gated DeltaNet + Sparse Attention) con MoE disperso |
| Parametros totales | ~42B en el modelo de lenguaje; ~63,6B incluyendo embeddings n-gram (20B), módulo MTP (0,9B) y codificador visual (0,45B) |
| Parametros activos | ~4,4B por token |
| Longitud de contexto | 1.048.576 tokens (límite configurado) |
| Tipos de cuantizacion | No disponible en la model card (pesos publicados en BF16) |
| Idiomas soportados | Inglés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (37 shards con índice), 127,2 GB de payload |
| Capas del decodificador | 48 |
| Expertos MoE | 256 expertos enrutados por bloque, top-8 enrutamiento, 1 experto compartido siempre activo |
| Entradas admitidas | Texto, imágenes y fotogramas de vídeo |
| Implementación | Código custom de Transformers (`trust_remote_code=True`) y plugin de vLLM en `vllm_plugin/` |

## Arquitectura y entrenamiento

Agnes 3.1 Flash emplea un transformer decoder-only con dos innovaciones principales. En primer lugar, atención híbrida: cada grupo de cuatro capas sigue el patrón `3 × (Gated DeltaNet → MoE) → 1 × (Sparse Attention → MoE)`. Las capas de atención lineal mantienen un estado recurrente de tamaño constante, mientras que las capas de atención dispersa usan un indexador (MQA, 4 cabeceras de consulta, 1 cabecera de clave compartida) que selecciona un presupuesto de 2.048 tokens por consulta, manteniendo reducidos tanto la caché KV como el coste de atención en contextos muy largos.

En segundo lugar, el bloque feed-forward es un MoE disperso: cada token se enruta a 8 de 256 expertos más un experto compartido siempre activo, con tamaño intermedio de experto de 512. Se añade además una tabla de embeddings n-gram de 10.000.000 de entradas por capa con 20B parámetros que reside en memoria host en inferencia, y un módulo MTP de 0,9B para predicción multi-token.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El reparto de licencia es Apache 2.0 y los pesos se publican en BF16 en 37 shards Safetensors.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento avanzado con modo de pensamiento y esfuerzo de razonamiento seleccionable.
- Programación y tareas agénticas de desarrollo de software (DeepSWE, Terminal-Bench).
- Comprensión visual: imágenes y fotogramas de vídeo mediante procesadores incluidos.
- Tool calling y function calling nativo.
- Ejecución de agentes con razonamiento multi-paso y uso de terminal.
- Contexto largo de hasta 1.048.576 tokens.
- Predicción multi-token (MTP) para decodificación más rápida.
- Modo de pensamiento con etiquetas think internas.

## Casos de uso

- Agente de programación autónomo en terminal: el modelo puede operar en entornos tipo Terminal-Bench con tool calling nativo y ventana de 1M tokens para mantener el estado de un repositorio completo durante sesiones largas de desarrollo.
- Asistente de ingeniería sobre documentación extensa: con 1.048.576 tokens de contexto puede procesar manuales técnicos, especificaciones y actas completas en una sola pasada sin troceado.
- Atención al cliente multimodal: admite imágenes y vídeo en la entrada, útil para soporte técnico donde el usuario envía capturas de errores junto con texto.
- Revisión de código en pipelines de CI/CD: el soporte de tool calling permite integrarlo en flujos que ejecutan comandos, leen ficheros y aplican parches de forma iterativa.
- Análisis de documentos con OfficeQA Pro: aplicable a extracción razonada sobre documentos ofimáticos, tarea en la que el modelo lidera la comparativa disponible.
- Investigación científica asistida: con 85,86 en GPQA-Diamond, adecuado para preguntas de nivel de posgrado con razonamiento encadenado y pensamiento activado.
- Comprensión de vídeo a nivel de fotogramas: el pipeline image-text-to-text permite describir y razonar sobre secuencias de vídeo enviadas por el usuario.

## Benchmarks y rendimiento

| Benchmark | Agnes 3.1 Flash | GPT-6 Luna | Claude Opus 4.8 | Qwen4-35B-A3B | GLM-5.3 Flash | Rank |
|:--|--:|--:|--:|--:|--:|:-:|
| DeepSWE 1.1 | 73,45 | 66,6 | 59,0 | 61,8 | 63,4 | 1/5 |
| AA-Omniscience v1.1 · Non-hallucination rate | 28,02 | 19,02 | — | 80,00 | 61,79 | 3/4 |
| AA-Omniscience v1.1 · Accuracy | 39,33 | 38,67 | — | 18,33 | 29,33 | 1/4 |
| AA-Omniscience v1.1 · Net score | −4,33 | −11,00 | — | 2,00 | 2,33 | 3/4 |
| Terminal-Bench 4.1 | 27,87 | 12,6 | 21,7 | 21,7 | 32,8 | 2/5 |
| τ³-Banking | 28,90 | 40,2 | 34,2 | — | 47,2 | 4/4 |
| HLE-Diamond | 23,80 | 22,2 | — | 11,1 | 18,2 | 1/4 |
| GPQA-Diamond | 85,86 | — | 92,0 | 86,9 | 91,2 | 4/4 |
| OfficeQA Pro v2 | 34,40 | — | 32,2 / 34,4 | — | — | 1/2 |
| MMMU-Pro (Standard) | 74,05 | 80 | 78,9 | 76 | — | 4/4 |
| Terminal-Bench-Science v0.1.0 | 14,90 | 8,6 | — | 5,2 | 4,8 | 1/4 |

Condiciones de evaluación según la model card: los comparadores GPT-6 Luna, Claude Opus 4.8 y GLM-5.3 Flash son mediciones de Artificial Analysis en el nivel de razonamiento Max; Qwen4-35B-A3B en Xhigh. Agnes 3.1 Flash se ejecutó con harness propio a temperature 1.0, top_p 0.95, top_k 20, reasoning effort xhigh y thinking activado. Snapshot de la comparativa: 2026-12-31. Los guiones indican resultados no reportados.

## Requisitos de hardware

- El repo de pesos ocupa 127,3 GB (37 shards Safetensors en BF16), por lo que la inferencia completa en BF16 requiere varias GPU de 80 GB (A100, H100) o una configuración en memoria host con la tabla de embeddings n-gram de 20B residiendo en RAM del sistema.
- La tabla de embeddings n-gram de 20B se mantiene en memoria host según la model card, lo que reduce la VRAM necesaria pero exige RAM host abundante.
- No se publican requisitos oficiales de VRAM por cuantización; los checkpoints publicados solo en BF16, sin versiones GGUF ni cuantizadas.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en BF16 completo; sería necesaria cuantización, no disponible en el repositorio.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y un plugin general de vLLM incluido en `vllm_plugin/`.
- Latencia y throughput no publicados en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | DeepSWE 1.1 | GPQA-Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Agnes 3.1 Flash | ~42B (LM) / ~4,4B activos (+20B n-gram, 0,9B MTP, 0,45B vision) | 1.048.576 | 73,45 | 85,86 | Apache 2.0 | Pesos abiertos en HF |
| GPT-6 Luna | No disponible | No disponible | 66,6 | — | Propietaria | API |
| Claude Opus 4.8 | No disponible | No disponible | 59,0 | 92,0 | Propietaria | API |
| Qwen4-35B-A3B | 35B / 3B activos (según nomenclatura) | No disponible | 61,8 | 86,9 | No disponible en la información | No disponible en la información |
| GLM-5.3 Flash | No disponible | No disponible | 63,4 | 91,2 | No disponible en la información | No disponible en la información |

## Limitaciones y advertencias

- Idiomas soportados únicamente inglés y chino según metadatos; no se garantiza rendimiento equivalente en español u otros idiomas.
- Riesgo de alucinación: 28,02 % de tasa de no alucinación en AA-Omniscience v1.1 (más del 70 % de alucinación) y net score de −4,33, por detrás de Qwen4-35B-A3B y GLM-5.3 Flash en ese eje.
- Resultado bajo en τ³-Banking (28,90, último de cuatro), lo que sugiere menor fiabilidad en tareas de agentes financieros estructurados.
- El contexto de 1.048.576 tokens es un límite de configuración, no una garantía de rendimiento equivalente en toda esa longitud ni en todas las combinaciones de modalidades.
- Requiere `trust_remote_code=True` con código custom de Transformers, lo que implica ejecución de código del autor en el entorno de inferencia.
- Tamaño de pesos (127,2 GB en BF16) y embeddings n-gram de 20B en memoria host exigen infraestructura de servidor; no hay cuantizaciones publicadas.
- Licencia Apache 2.0 permisiva para uso comercial, pero los datos de entrenamiento no se detallan en la model card.
- Puntuación baja relativa en MMMU-Pro Standard (74,05 frente a 80 de GPT-6 Luna).
- Descargas registradas en el Hub: 0 en el momento de la consulta; proyecto recién publicado, sin historial de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Sitio de Agnes AI: https://www.agnes-ai.com/
- Artificial Analysis (fuente de los comparadores): https://artificialanalysis.ai/

# CueOrb/Cue-Models-GGUF

## Resumen

Cue Models GGUF es una colección de pesos GGUF de un solo archivo publicada por CueOrb para Cue Browser (cueorb.com), un navegador con IA local. Los modelos están ajustados (fine-tuned) para navegación autónoma de navegador, orquestación del escritorio de Windows, esquemas estrictos de herramientas en JSON, privacidad local y recuperación semántica híbrida (RAG) con reranking. La relevancia actual reside en que ofrecen una flota completa de modelos locales (generación, embeddings, reranking y voz) lista para ejecutarse con llama.cpp sin configuración manual de adaptadores.

La familia cubre desde un modelo de 0,8B hasta un MoE de 30B con 3B activos, además de modelos de embedding y reranking de 0,6B y 4B y un modelo de voz de 82M. Todos los pesos se distribuyen en formato GGUF cuantizado (Q4_K_M, Q8_0, F32) y bajo licencia Apache 2.0. Los modelos base proceden de la familia Qwen (Qwen3, Qwen3.5, Qwen3-Embedding, Qwen3-Reranker) con cuantizaciones de Unsloth AI, Qwen y gorse-io, fusionadas mediante llama.cpp.

Los metadatos del Hub indican 30.532.122.624 parámetros de pesos completos y un tamaño de repositorio de 141,0 GB, coherente con la suma de todos los archivos GGUF y proyectores incluidos. La longitud de contexto, los idiomas soportados y los tipos de cuantización completos no están detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelos base Qwen3 / Qwen3.5); MoE en Cue Ultra 30B; modelos dedicados de embedding, reranking y voz |
| Parametros totales | 30.532.122.624 (metadatos del Hub, suma de la familia); por tier: 0,8B, 2B, 9B, 30B, 0,6B, 4B y 82M |
| Parametros activos | 3B en Cue Ultra 30B (MoE A3B); no aplica al resto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F32 (y F16 en proyectores mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file merged), proyectores mmproj en GGUF F16, adaptadores en carpeta adapters/ |

## Arquitectura y entrenamiento

La familia se construye sobre modelos fundacionales abiertos de Qwen (Qwen3, Qwen3.5, Qwen3-Embedding y Qwen3-Reranker) bajo Apache 2.0, con cuantizaciones GGUF de Unsloth AI, Qwen y gorse-io, fusionadas con llama.cpp (llama-export-lora). Cada archivo `.gguf` es un modelo fusionado de un solo archivo, listo para ejecutar, de modo que Cue Browser descarga un archivo por tier sin configurar adaptadores manualmente. Cue Ultra 30B emplea una arquitectura MoE con 3B parámetros activos.

El ajuste fino combina SFT y DPO. Según la model card, los modelos de 0,8B, 2B y 9B se entrenaron con 2.731 muestras SFT y 394 DPO, mientras que el MoE de 30B usó 760 SFT y 160 DPO. Se aplicaron deltas QR-SVD de bajo rango (entre 12,79 MB y 58,21 MB) con métricas reportadas de similitud coseno media (0,9694-0,9871), precisión DPO (71,88%-88,89%) y reducción de perplejidad (por ejemplo, 6,764 a 2,479 en el 0,8B). Los modelos de voz se entrenaron en Kaggle con 2xT4. No se detalla el número total de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional en local mediante llama.cpp.
- Navegación autónoma de navegador y orquestación del escritorio de Windows.
- Cumplimiento de esquemas estrictos de herramientas en JSON (tool calling / function calling).
- Razonamiento multi-paso orientado a agentes.
- Recuperación semántica híbrida (RAG): modelos de embedding de 0,6B y 4B, y modelos de reranking de 0,6B y 4B.
- Capacidades de visión mediante proyectores mmproj (F16) para los tiers de 0,8B, 2B y 9B.
- Síntesis de voz en el modelo Cue Voice 82M con 14 voces Cue y Companion (banco de 68 estilos de voz), verificado con llama-server.exe a 24 kHz.
- Actualización automática de modelos mediante manifest.json con verificación SHA-256 y staging atómico.
- Privacidad local: ejecución soberana sin dependencia de la nube.

## Casos de uso

- Automatización de navegador: los modelos están ajustados específicamente para navegación autónoma y orquestación de escritorio, por lo que pueden ejecutar flujos de clics, formularios y extracción de datos en un navegador real controlado por Cue Browser.
- Agentes con herramientas en JSON: el ajuste en esquemas estrictos permite integrar el modelo en pipelines donde cada acción debe serializarse como JSON válido (por ejemplo, APIs internas o automatización de escritorio).
- RAG local con reranking: la combinación de Cue RAG Embed (0,6B o 4B) y Cue RAG Rerank (0,6B o 4B) permite construir un pipeline de recuperación y reordenación completamente local, con métricas reportadas de Top-1 al 100% en el harness del autor.
- Asistente de escritorio privado: la ejecución local con llama.cpp y la licencia Apache 2.0 permiten desplegar un asistente conversacional en equipos de usuario sin enviar datos a la nube.
- Atención al cliente con contexto documental: los modelos de embedding y reranking pueden alimentar un sistema de preguntas y respuestas sobre documentación interna, con la ventaja de que el reranker mejora la precisión del Top-1.
- Generación de voz para interfaces: Cue Voice 82M (59 MB, RTF ~0,09) puede integrarse en aplicaciones de escritorio para leer respuestas o guiar al usuario en tareas de automatización.
- Prototipado en hardware modesto: Cue Nano 0,8B (510 MB) y Cue Mini 2B (1,20 GB) permiten probar agentes locales en portátiles sin GPU dedicada.

## Benchmarks y rendimiento

La model card reporta evaluaciones internas del autor (harness en vivo y "Pack 0.0.18 8h deep soak"), no benchmarks estándar como MMLU, HumanEval o GSM8K.

| Modelo | Evaluacion del autor | Metricas reportadas |
|---|---|---|
| Cue Nano 0.8B | 24/24 (100%) harness en vivo | DPO acc 86,25%, PPL 6,764 -> 2,479, mean_cos 0,9871 |
| Cue Mini 2B | 24/24 (100%) harness en vivo | DPO acc 87,50%, PPL 5,973 -> 1,993, mean_cos 0,9696 |
| Cue Pro 9B | 24/24 (100%) harness en vivo | DPO acc 88,89%, PPL 4,785 -> 1,519, mean_cos 0,9787 |
| Cue Ultra 30B (MoE A3B) | 24/24 (100%) harness en vivo | DPO acc 71,88%, PPL 44,625 -> 3,671, mean_cos 0,9694 |
| Cue RAG Embed 0.6B | 6/6 (100%) Top-1 en vivo | MRR@5 0,8908, margen +0,5351 (HF PairAcc 100%) |
| Cue RAG Embed 4B | 6/6 (100%) Top-1 en vivo | margen coseno +0,4430 (HF) |
| Cue RAG Rerank 0.6B | 6/6 (100%) Top-1 en vivo | MeanPos 1,0000, MeanPoison 0,1006, margen +0,7480 |
| Cue RAG Rerank 4B | 6/6 (100%) Top-1 en vivo | MeanPos 0,9363, MeanPoison 0,0517, margen +0,8706 |
| Cue Voice 82M | 14/14 voces verificadas | RTF ~0,09 a 24 kHz |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada según el archivo GGUF: Cue Nano 0,8B Q4_K_M (510 MB) cabe en CPU o GPU integrada; Cue Mini 2B Q4_K_M (1,20 GB) cabe en GPUs de 4 GB; Cue Pro 9B Q4_K_M (6,41 GB) requiere ~8 GB de VRAM; Cue Ultra 30B Q4_K_M (17,62 GB) requiere ~20-24 GB de VRAM.
- Modelos RAG: los de 0,6B (610 MB) y 4B (2,33 GB) son ligeros y aptos para GPU de consumo.
- Cue Voice 82M (59 MB) es viable en CPU.
- GPUs recomendadas: los tiers pequeños funcionan en RTX 3060/4060 (8-12 GB); el MoE de 30B encaja en RTX 4090 (24 GB), A100 o H100; los proyectores mmproj F16 añaden VRAM adicional no cuantificada en la información disponible.
- Opciones de despliegue: llama.cpp (llama-server.exe, llama-export-lora) es el runtime de referencia; compatibilidad con endpoints y Ollama no está confirmada explícitamente en la información disponible, aunque el formato GGUF es compatible con llama.cpp.
- Latencia y throughput: no disponibles, salvo el RTF ~0,09 reportado para Cue Voice 82M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cue Models GGUF (familia) | 0,8B a 30B (MoE A3B) + 0,6B/4B RAG + 82M voz | no disponible | Apache 2.0 | GGUF | Ajuste específico para agente de navegador y RAG local |
| Qwen3 (base) | 0,6B a 32B | no disponible en la información | Apache 2.0 | safetensors, GGUF | Modelo fundacional; sin ajuste para agentes de navegador |
| Llama 3.x (Meta) | 1B a 70B | no disponible en la información | Llama Community License | GGUF, safetensors | Licencia no Apache 2.0; sin modelos RAG/voz integrados en el mismo repo |

La comparativa se limita a los datos disponibles; no se han publicado resultados de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks reportados son evaluaciones internas del autor (harness en vivo, "deep soak"), no benchmarks estándar reproducibles; deben interpretarse con cautela.
- La longitud de contexto no está documentada, lo que limita la planificación de despliegues con ventanas largas.
- Los idiomas soportados no están declarados; no se garantiza un rendimiento multilingüe fuera del inglés o del chino de los modelos base Qwen.
- El ajuste está orientado específicamente a Cue Browser y a la orquestación de Windows; su rendimiento fuera de ese contexto de agente no está evaluado.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en los tiers de 0,8B y 2B.
- El MoE de 30B presenta una precisión DPO reportada más baja (71,88%) que los modelos densos (86-89%), lo que puede indicar un ajuste menos refinado.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base Qwen y las cuantizaciones de terceros (Unsloth, gorse-io) tienen sus propias atribuciones que deben respetarse (ver THIRD_PARTY_NOTICES.txt).
- Los proyectores mmproj y el modelo de voz tienen versiones v0.0.1/v0.1.0, menos maduras que los tiers de texto (v0.1.2).
- El mecanismo de actualización automática (manifest.json) descarga pesos desde el repositorio; conviene verificar las firmas SHA-256 en entornos de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CueOrb/Cue-Models-GGUF
- Cue Browser (sitio oficial): https://cueorb.com
- Manifest de actualizaciones: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/manifest.json
- Licencia: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/THIRD_PARTY_NOTICES.txt
- Adaptadores: https://huggingface.co/CueOrb/Cue-Models-GGUF/tree/main/adapters

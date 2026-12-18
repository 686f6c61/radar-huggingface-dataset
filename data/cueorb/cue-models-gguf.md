# CueOrb/Cue-Models-GGUF

## Resumen

Cue Models GGUF es una colección de pesos cuantizados en formato GGUF publicada por CueOrb para Cue Browser (cueorb.com), un navegador con IA local. La flota reúne modelos de generación de texto afinados para navegación autónoma de navegador, orquestación de escritorio en Windows, esquemas de herramientas JSON estrictos, privacidad local y recuperación semántica híbrida (RAG). Cada archivo `.gguf` es un modelo fusionado listo para ejecutar, de modo que el navegador descarga un único archivo por nivel y aplica actualizaciones `0.0.x` mediante `manifest.json`.

La colección cubre cuatro niveles de chat (Cue Nano 0.8B, Mini 2B, Pro 9B y Ultra 30B MoE con 3B activos), dos modelos de embeddings (0.6B y 4B), dos de reranking (0.6B y 4B) y un modelo de voz de 82M parámetros con 14 voces propias más voces companion. Los pesos completos del repositorio suman 30.532.122.624 parámetros (unos 30,5B) y el tamaño total del repo es de 139,7 GB, repartido entre cuantizaciones, proyectores multimodales `mmproj` y adaptadores.

Los modelos derivan de foundation models abiertos de Qwen (Qwen3, Qwen3.5, Qwen3-Embedding, Qwen3-Reranker) bajo Apache 2.0, con cuantizaciones GGUF de Unsloth AI, Qwen y gorse-io, y fusión mediante `llama-export-lora` de llama.cpp. La licencia Apache 2.0 y el soporte nativo de llama.cpp hacen la colección relevante para despliegues locales con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso en Nano/Mini/Pro y Mixture of Experts (MoE) en Ultra 30B; modelos de embedding y reranking derivados de Qwen3-Embedding y Qwen3-Reranker; modelo de voz con decodificador acústico |
| Parametros totales | 30.532.122.624 en el conjunto del repositorio; por modelo: 0.8B, 2B, 9B, 30B (MoE), 0.6B y 4B (embeddings/reranking), 82M (voz) |
| Parametros activos | 3B en Cue Ultra 30B (MoE A3B); no aplica al resto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (Nano, Mini, Pro, Ultra, RAG Embed 4B, RAG Rerank 4B), Q8_0 (RAG Embed 0.6B, RAG Rerank 0.6B), F32 (Voice 82M), F16 (proyectores mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file), más proyectores `mmproj` en F16 y adaptadores en `adapters/` |

## Arquitectura y entrenamiento

La familia se construye sobre modelos base de Qwen (Qwen3, Qwen3.5, Qwen3-Embedding y Qwen3-Reranker) y se adapta mediante fine-tuning con deltas QR-SVD de bajo rango y optimización DPO. La model card reporta, por tier, el tamaño del delta QR-SVD, la similitud coseno media y la precisión DPO: Nano 0.8B con delta de 12,79 MB (mean_cos 0,9817, DPO acc 89,06%, perplejidad 6,54 → 3,466); Mini 2B con 21,84 MB (mean_cos 0,9830, DPO acc 85,16%, PPL 5,645 → 2,749); Pro 9B con 58,21 MB (mean_cos 0,9620, DPO acc 93,89%, PPL 4,328 → 1,551); y Ultra 30B con 26,77 MB (mean_cos 0,9803, DPO acc 84,38%, PPL 25,08 → 3,34).

El entrenamiento incluye un "Pack 0.0.16" de chat casual natural, una cosecha de soak de 6 horas y una "Option A identity". Los modelos RAG se entrenan para recuperación semántica con métricas MRL@512 (Matryoshka Representation Learning a 512 dimensiones) y margen coseno. El modelo de voz 82M se entrenó en Kaggle con 2xT4 y se verificó con llama-server.exe generando WAV a 24 kHz con un RTF aproximado de 0,09. La fusión de adaptadores se realiza con `llama-export-lora` de llama.cpp.

## Capacidades

- Generación de texto conversacional en modo chat, con fine-tuning específico para chat casual natural.
- Navegación autónoma de navegador y orquestación de escritorio en Windows (caso de uso principal de Cue Browser).
- Emisión de esquemas de herramientas JSON estrictos (tool calling / function calling).
- Flujos de agente con razonamiento multi-paso orientados a tareas de navegador.
- Recuperación semántica híbrida mediante modelos de embedding dedicados (0.6B y 4B) con soporte MRL@512.
- Reranking de pasajes recuperados con modelos dedicados (0.6B y 4B).
- Capacidades de visión en Nano 0.8B, Mini 2B y Pro 9B mediante proyectores `mmproj` en F16.
- Síntesis de voz en el modelo Cue Voice 82M con 14 voces Cue y Companion, más un banco de estilos de 68 voces.
- Actualización automática firmada con verificación SHA-256 y staging atómico vía `manifest.json`.

## Casos de uso

- Automatización de navegador: los modelos están afinados para navegación autónoma y orquestación de escritorio, por lo que pueden ejecutar tareas multi-paso en un navegador (rellenar formularios, extraer datos, navegar flujos) emitiendo acciones en JSON estricto que Cue Browser interpreta.
- Agente local con privacidad soberana: al ejecutarse con llama.cpp en local, ningún dato sale del equipo; adecuado para flujos con información sensible donde no se permite enviar contexto a APIs en la nube.
- RAG sobre documentación interna: combinando Cue RAG Embed 0.6B o 4B para indexar y recuperar y Cue RAG Rerank 0.6B o 4B para reordenar, se construye un pipeline de búsqueda semántica local con métricas reportadas de Top-1 del 100% en el harness en vivo y MRR@5 de 0,8908 en el embed 0.6B.
- Asistente de escritorio en Windows: Cue Mini 2B o Cue Pro 9B pueden gestionar conversaciones multi-turno y lanzar acciones sobre el escritorio mediante tool calling, con huella de memoria moderada (1,20 GB y 6,41 GB en Q4_K_M).
- Chat casual de bajo coste en el dispositivo: Cue Nano 0.8B (510 MB en Q4_K_M) cabe en equipos con poca VRAM o incluso en CPU y sirve para respuestas conversacionales y tareas ligeras de agente.
- Tareas de agente complejas con presupuesto de cómputo: Cue Ultra 30B MoE con 3B activos ofrece capacidad de un modelo de 30B manteniendo el coste de inferencia cercano a un 3B, útil para razonamiento multi-paso y planificación de acciones.
- Voz en local para interfaces: Cue Voice 82M (59 MB en F32) permite sintetizar respuestas habladas con voces propias a 24 kHz y RTF aproximado de 0,09, integrable en asistentes de escritorio o navegador.
- Visión aplicada a capturas de pantalla: los proyectores `mmproj` de Nano, Mini y Pro habilitan interpretación de imágenes, útil para agentes que necesitan leer la pantalla o capturas del navegador.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos de evaluación reportados son internos del harness en vivo y métricas de entrenamiento:

| Modelo | Evaluación en vivo | Métricas de entrenamiento |
|---|---|---|
| Cue Nano 0.8B | 24/24 (100%) | mean_cos 0,9817, DPO acc 89,06%, PPL 6,54 → 3,466 |
| Cue Mini 2B | 24/24 (100%) | mean_cos 0,9830, DPO acc 85,16%, PPL 5,645 → 2,749 |
| Cue Pro 9B | 24/24 (100%) | mean_cos 0,9620, DPO acc 93,89%, PPL 4,328 → 1,551 |
| Cue Ultra 30B | 24/24 (100%) | mean_cos 0,9803, DPO acc 84,38%, PPL 25,08 → 3,34 |
| Cue RAG Embed 0.6B | 6/6 Top-1, margen +0,3361, MRL@512 +0,3332 | HF PairAcc 100%, MRR@5 0,8908, margen +0,5351 |
| Cue RAG Embed 4B | 6/6 Top-1, margen +0,2967, MRL@512 +0,2949 | margen coseno HF +0,4430 |
| Cue RAG Rerank 0.6B | 6/6 --reranking Top-1, MeanPos 1,0000, MeanPoison 0,1006, MeanMargin +0,7480 | margen HF +0,9127 |
| Cue RAG Rerank 4B | 6/6 --reranking Top-1, MeanPos 0,9363, MeanPoison 0,0517, MeanMargin +0,8706 | HF PairAcc 100%, margen +0,9499 |
| Cue Voice 82M | 14/14 voces verificadas en llama-server.exe, RTF ~0,09 | entrenado en Kaggle 2xT4 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según tamaño del archivo GGUF: Nano 0.8B ~0,5 GB (Q4_K_M), Mini 2B ~1,2 GB, Pro 9B ~6,4 GB, Ultra 30B ~17,6 GB (Q4_K_M), RAG Embed/Rerank 0.6B ~0,6 GB (Q8_0), RAG Embed/Rerank 4B ~2,3 GB (Q4_K_M), Voice 82M ~59 MB (F32).
- GPU recomendadas: Ultra 30B requiere GPU con 24 GB o más (RTX 3090/4090, A5000, A100 40/80 GB, H100). Pro 9B funciona en RTX 3060 12 GB, RTX 4070, RTX 4090 y superiores. Mini 2B y Nano 0.8B caben en GPUs consumer de gama media y baja (GTX 1660, RTX 3050, RTX 4060).
- Cabe en GPU consumer: sí para Nano, Mini, Pro y todos los modelos RAG; Ultra 30B solo en consumer de 24 GB o más (RTX 3090/4090) o mediante offload a RAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), llama-server.exe (usado en las verificaciones de voz), Ollama, LM Studio y cualquier servidor compatible con GGUF; el repo incluye `manifest.json` para el actualizador de Cue Browser.
- Latencia y throughput: no disponible, salvo el RTF ~0,09 reportado para Cue Voice 82M en llama-server.exe.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Cue Ultra 30B (MoE A3B) | 30B totales, 3B activos | no disponible | Apache 2.0 | GGUF | Hugging Face (CueOrb/Cue-Models-GGUF) |
| Qwen3 30B MoE (base) | 30B totales, 3B activos | no disponible en la información | Apache 2.0 | safetensors, GGUF | Hugging Face (Qwen) |
| Cue Pro 9B | 9B | no disponible | Apache 2.0 | GGUF | Hugging Face (CueOrb/Cue-Models-GGUF) |
| Qwen3 8B (base) | 8B | no disponible en la información | Apache 2.0 | safetensors, GGUF | Hugging Face (Qwen) |

Los modelos Cue son fine-tunes de Qwen3/Qwen3.5 con adaptaciones específicas para navegador y agentes, por lo que la comparación directa con los modelos base de Qwen es la más pertinente. No se dispone de benchmarks estándar que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al derivar de Qwen3, heredan los sesgos de los modelos base.
- Riesgo de alucinación: no se reportan evaluaciones de factualidad; como modelos de ~0.8B a 30B con fine-tuning orientado a agentes, pueden alucinar en tareas abiertas fuera de su dominio de entrenamiento (navegador y herramientas JSON).
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; los idiomas soportados tampoco, aunque los modelos base Qwen son multilingües, el fine-tuning de Cue puede haber reducido el rendimiento en idiomas distintos del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; el repo incluye `THIRD_PARTY_NOTICES.txt` con las atribuciones a Qwen Team/Alibaba Cloud, Unsloth AI, Qwen, gorse-io y llama.cpp.
- Caveats para producción: los modelos están optimizados para Cue Browser y su ecosistema (manifest, adapters, mmproj); fuera de ese contexto, el rendimiento en tool calling y navegación puede diferir. Las evaluaciones reportadas son internas del harness en vivo (24/24 y 6/6) y no equivalen a benchmarks públicos independientes. El tamaño del repo (139,7 GB) implica descargas grandes si se quiere la colección completa; conviene descargar solo los archivos necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/CueOrb/Cue-Models-GGUF
- Cue Browser: https://cueorb.com
- Manifest de actualizaciones: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/manifest.json
- Adaptadores: https://huggingface.co/CueOrb/Cue-Models-GGUF/tree/main/adapters
- Licencia: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/THIRD_PARTY_NOTICES.txt

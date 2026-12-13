# alexpospekhov/Nemotron-3.5-Rerank-1B-Apple-Silicon-ANE

## Resumen

Nemotron-3.5-Rerank-1B-Apple-Silicon-ANE es una conversión nativa al Apple Neural Engine (ANE) del cross-encoder de reranking nvidia/Nemotron-3.5-Rerank-1B-BF16, publicada por el desarrollador independiente alexpospekhov. El modelo original lo desarrolla NVIDIA (equipo Nemotron Retriever) y deriva del backbone Ministral3 de 16 capas, con una cabeza lineal de relevancia (score.weight) que produce un logit de relevancia para un par consulta-pasaje. Esta conversión resuelve el problema de ejecutar un reranker de 1B parámetros íntegramente en hardware de Apple sin usar la GPU Metal, algo relevante para pipelines RAG en local y en dispositivos.

El paquete incluye dos builds compilados: uno en Core ML 9 con paletización 8-bit (LUT8, group size 32) y otro en Core AI FP16. El build LUT8 reduce el cuerpo del transformer de 1.748,3 MB a 878,6 MB y alcanza 47,22 ms de latencia mediana en un M3 Max, manteniendo una paridad coseno de 0,999986 frente a FP32. La tabla de embeddings de 131.072 x 2.048 se externaliza a un sidecar FP16 de 536,9 MB mapeado en memoria para evitar operaciones gather grandes en el ANE.

Es relevante ahora porque permite montar un pipeline de reranking multilingüe de calidad casi FP32 en portátiles y equipos de sobremesa Apple, con 0 % de uso de GPU Metal y 0 % de operaciones en CPU según MLComputePlan, lo que libera la GPU para otras tareas y reduce el consumo energético en inferencia on-device.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder (transformer Ministral3 de 16 capas + cabeza lineal de relevancia score.weight) |
| Parámetros totales | 1B (modelo base Nemotron-3.5-Rerank-1B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (bucket estático fijado en la exportación) |
| Tipos de cuantización | LUT8 (paletización 8-bit, k-means por grupos de canal, group size 32); FP16 (build Core AI) |
| Idiomas soportados | multilingüe |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Core ML (.mlpackage), Core AI (.h15c.aimodelc), sidecar FP16 binario mapeado en memoria, tokenizer JSON |
| Pipeline | text-ranking |
| Librería | coreml |
| Tamaño del repo | 3,2 GB |
| Modelo base | nvidia/Nemotron-3.5-Rerank-1B-BF16 |
| Secuencia estática | 256 tokens |

## Arquitectura y entrenamiento

La arquitectura es un cross-encoder de texto: un backbone transformer Ministral3 de 16 capas procesa conjuntamente la consulta y el pasaje, y una cabeza lineal (score.weight) emite un logit de relevancia. En esta conversión, las 16 capas se reescriben en layout de convolución 1x1 BC1S nativo del ANE, con tablas RoPE precalculadas y longitud de secuencia estática de 256. La tabla de embeddings de 131.072 x 2.048 tokens se externaliza a un sidecar FP16 de 536,9 MB (512 MiB) con mapeo en memoria de copia cero para evitar operaciones gather grandes en el ANE.

El build LUT8 aplica paletización 8-bit con k-means por grupos de canal (group size 32) mediante Core ML 9, verificado como 909 operaciones en ANE, 0 en GPU y 0 en CPU. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF/DPO en la información proporcionada; esos detalles corresponden al modelo base de NVIDIA, no a esta conversión. La innovación técnica destacable es la portabilidad completa al ANE con paridad numérica casi exacta frente a FP32 (coseno 0,999986, SNR 36,86 dB) y una reducción de latencia de 2,21x respecto al build FP16.

## Capacidades

- Reranking de pares consulta-pasaje: produce un logit de relevancia para ordenar documentos en pipelines de recuperación.
- Cross-encoder de texto multilingüe: soporta consultas y pasajes en varios idiomas según el modelo base.
- Ejecución 100 % en Apple Neural Engine: 0 % de uso de GPU Metal y 0 % de operaciones en CPU en el build LUT8.
- Inferencia on-device: apto para equipos Apple Silicon sin depender de servicios en la nube.
- Integración en pipelines RAG: pensado para la fase de reranking tras una recuperación inicial.
- Compatibilidad con Core ML 9 (macOS 15+) y Core AI (macOS 27.3+, target h15c en M3 Max).
- No se documentan capacidades de generación de texto, tool calling, agentes ni visión en esta conversión; la rama exportada es únicamente el cross-encoder de texto.

## Casos de uso

- Reranking en pipelines RAG locales: tras una búsqueda vectorial inicial, el modelo reordena los pasajes recuperados por relevancia usando el logit de la cabeza lineal, todo en el ANE y sin ocupar la GPU.
- Asistentes de documentación offline: aplicaciones de escritorio en macOS que responden sobre corpus privados pueden rerankear fragmentos en el dispositivo, evitando enviar datos a la nube.
- Búsqueda semántica en aplicaciones nativas: integración en apps Swift/Core ML que necesitan ordenar resultados de búsqueda con un cross-encoder de 1B sin latencia de red (47,22 ms medianos por par en M3 Max).
- Procesamiento por lotes en portátiles: con 50,65 ms/pair en pares en vivo, es viable rerankear decenas de pasajes por consulta en un flujo interactivo.
- Privacidad y cumplimiento: al ejecutarse 100 % on-device, encaja en escenarios con requisitos de residencia de datos o RGPD donde no se permite el envío a servicios externos.
- Prototipado e investigación en recuperación de información: permite evaluar variantes de reranking multilingüe en hardware de consumo antes de desplegar en servidores.
- Emparejamiento con Nemotron-3-Embed-1B LUT8: ambos cuerpos compilados ocupan 1,76 GB en disco (2,83 GB con los dos sidecars de tokens), lo que permite montar un pipeline completo de embedding + reranking íntegramente en ANE.

## Benchmarks y rendimiento

Resultados medidos de forma síncrona en Apple M3 Max (48 GB de memoria unificada, macOS 27.3 RC), con coseno FP64 y SNR calculados sobre 48 pares consulta-pasaje deterministas frente a PyTorch FP32:

| Variante | Tamaño del cuerpo (MB) | Latencia standalone (ms) | Coseno FP64 | SNR (dB) |
|---|---:|---:|---:|---:|
| Core ML 9 ANE LUT8 | 878,6 | 47,22 | 0,999986 | 36,86 |
| Core AI ANE FP16 | 1.748,3 | 104,20 | 0,999995 | 50,10 |

Datos adicionales: el build LUT8 reduce el cuerpo un 1,99x; la latencia mediana baja 2,21x (p10 de 46,98 ms); en 48 pares en vivo corre 1,74x más rápido (50,65 ms/pair frente a 88,04 ms/pair del FP16). No se han publicado resultados de benchmarks de calidad de ranking (NDCG, MRR, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Neural Engine de 16 núcleos (medido en M3 Max con 48 GB de memoria unificada).
- VRAM: no aplica; usa memoria unificada. El cuerpo LUT8 ocupa 878,6 MB y el sidecar de tokens 536,9 MB (1,42 GB en total para el build LUT8); el build FP16 ocupa 1.748,3 MB más el sidecar.
- Cabe en equipos Apple Silicon de consumo con macOS 15+ (Core ML 9); el bundle Core AI requiere macOS 27.3+ y target h15c.
- Despliegue: Core ML (coremltools, compute_units=CPU_AND_NE) y Core AI (USE_OS_COREAI=1). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que son formatos compilados para ANE.
- Latencia: 47,22 ms medianos por par (LUT8) y 104,20 ms (FP16) en M3 Max; throughput de 50,65 ms/pair en pares en vivo para LUT8.
- GPU recomendadas: no aplica; el diseño evita deliberadamente la GPU Metal (0 % de uso).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Rerank-1B-Apple-Silicon-ANE (este) | 1B | 256 tokens | Core ML / Core AI | OpenMDW-1.1 | Optimizado para ANE, 47,22 ms en M3 Max |
| nvidia/Nemotron-3.5-Rerank-1B-BF16 | 1B | no disponible | safetensors (BF16) | OpenMDW-1.1 | Modelo base original, pensado para GPU/servidor |
| Nemotron-3-Embed-1B LUT8 (ANE) | 1B | no disponible | Core ML | no disponible | Modelo de embedding complementario del mismo autor; ambos cuerpos suman 1,76 GB |

No se dispone de datos de benchmarks de calidad de ranking para comparar el rendimiento de recuperación frente a alternativas; la comparación disponible se limita a latencia y huella en disco.

## Limitaciones y advertencias

- El uso de add_special_tokens=True (inyectar BOS/EOS) o el separador antiguo v1 question/passage colapsa silenciosamente los logits de relevancia sin lanzar error; hay que usar add_special_tokens=False y el formato `query: {q}\n\npassage: {d}`.
- El bucket de secuencia está fijado a 256 tokens; los documentos más largos requieren troceado o una exportación AOT separada de 512 tokens.
- Solo se exporta la rama de cross-encoder de texto (language_model más score.weight); el reranking multimodal de imágenes requiere los pesos de visión de Rerank-1B correspondientes y no es intercambiable con la torre de visión de Embed-1B sin verificar pesos.
- Licencia OpenMDW-1.1: conviene revisar sus términos antes de uso comercial; el modelo base es de NVIDIA y la conversión es de un tercero.
- Riesgo de alucinación: no aplica directamente porque no genera texto, pero el logit de relevancia puede ser poco fiable fuera de la distribución de entrenamiento del modelo base.
- Sesgos: no documentados en la información disponible; heredables del modelo base de NVIDIA.
- Dependencia de hardware y sistema operativo: Core ML 9 exige macOS 15+; el bundle Core AI exige macOS 27.3+ y está compilado para M3 Max (h15c), por lo que puede no funcionar en otros chips sin recompilación.
- El repositorio no incluye ficheros pickle, solo paquetes compilados, sidecar FP16 y tokenizer JSON.

## Enlaces

- Hugging Face: https://huggingface.co/alexpospekhov/Nemotron-3.5-Rerank-1B-Apple-Silicon-ANE
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-BF16
- Repositorio GitHub (código y scripts): https://github.com/alexpospekhov/nemo-retriever-apple-silicon
- Colección en Hugging Face: https://huggingface.co/collections/alexpospekhov/nvidia-nemotron-retriever-on-apple-neural-engine-6b1e413f1c25be2686605b4d
- Paper: https://huggingface.co/papers/2612.02850 (arXiv:2612.02850)
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/

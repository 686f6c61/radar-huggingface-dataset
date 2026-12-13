# alexpospekhov/Nemotron-3-Embed-1B-Apple-Silicon-ANE

## Resumen

Nemotron-3-Embed-1B-Apple-Silicon-ANE es una conversión nativa para el Apple Neural Engine (ANE) del modelo de embeddings nvidia/Nemotron-3-Embed-1B-BF16, un retriever denso de 1.140 millones de parámetros y 16 capas basado en la arquitectura Ministral3. Lo publica el desarrollador independiente alexpospekhov en formato Core ML, con el objetivo de ejecutar generación de embeddings de texto íntegramente en el motor neuronal de los chips Apple Silicon, sin utilizar la GPU Metal.

El problema que resuelve es concreto: en un flujo RAG local sobre un Mac, la decodificación del LLM generativo y el cálculo de embeddings compiten por los mismos recursos. Esta conversión mueve el cálculo de embeddings al ANE (16 núcleos) y deja la GPU libre para el modelo generativo, de modo que ambos pueden ejecutarse en paralelo. El autor reporta 0 % de uso de GPU y 0 % de operaciones en CPU en el grafo del transformer.

La relevancia actual reside en la combinación de cuantización agresiva (palettización de 8 bits por canal agrupado) con preservación de calidad de recuperación: el cuerpo del modelo pasa de 1.748,3 MB a 878,6 MB manteniendo un Recall@1 del 100 % en consultas en ruso, inglés y español. El repositorio incluye dos variantes (Core ML 9 LUT8 y Core AI FP16) y ocupa 3,2 GB en total.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso Ministral3 bidireccional, 16 capas, adaptado a ANE en layout BC1S 1x1 conv |
| Parámetros totales | 1.140 millones (1,14B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (bucket de secuencia estático usado en la conversión) |
| Tipos de cuantización | Palettización k-means de 8 bits por canal agrupado (group size 32) en Core ML 9 LUT8; FP16 en la variante Core AI |
| Idiomas soportados | Multilingüe (evaluado en ruso, inglés y español) |
| Licencia | OpenMDW-1.1 (openmdw.ai/license/1-1/) |
| Formato de pesos | Core ML `.mlpackage` (LUT8), bundle Core AI `.h15c.aimodelc` (FP16), sidecar binario FP16 para la tabla de embeddings |
| Dimensión de salida | 2048 dimensiones, con truncamiento Matryoshka (1024, 512, 256, 128) |
| Tamaño del cuerpo | 878,6 MB (LUT8) / 1.748,3 MB (FP16) |
| Sidecar de embeddings | 536,9 MB (512 MiB), tabla de 131.072 x 2.048 en FP16 con mmap zero-copy |
| Tamaño total en disco | 1,42 GB (LUT8 + sidecar) / 2,29 GB (FP16 + sidecar) |
| Librería | coreml |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo base es un retriever denso construido sobre Ministral3 con 16 bloques transformer bidireccionales. La conversión reescribe cada bloque en un layout nativo del ANE basado en convoluciones BC1S 1x1, con un bucket de secuencia estático de 256 tokens y tablas RoPE precalculadas. La tabla de embeddings de tokens (131.072 x 2.048) se externaliza a un fichero binario FP16 mapeado en memoria, de forma que el grafo del ANE evita operaciones de gather de gran tamaño. El resultado se verifica con MLComputePlan: 913 operaciones en ANE, 0 en GPU y 0 en CPU.

La innovación técnica principal es la palettización k-means de 8 bits por canal agrupado (group size 32) aplicada con Core ML 9, que reduce a la mitad el tráfico de DRAM del cuerpo del transformer. Sobre el entrenamiento del modelo original (composición del dataset, uso de RLHF/DPO, número de tokens) no se proporciona información en la documentación disponible; solo se referencia el paper arXiv:2612.02850 del modelo base. El autor incluye scripts y código en el repositorio de GitHub para reproducir la conversión.

## Capacidades

- Generación de embeddings de texto para recuperación semántica (feature-extraction), con salida de 2.048 dimensiones.
- Recuperación cross-lingual: evaluado en pares RU→EN, EN→RU, EN→EN y ES→EN.
- Truncamiento Matryoshka: permite reducir el vector a 1.024, 512, 256 o 128 dimensiones y renormalizar en L2, con distinto impacto en Recall@1.
- Ejecución íntegra en el Apple Neural Engine con 0 % de uso de GPU Metal, lo que permite coexistencia con un LLM local en decodificación.
- Dos backends: Core ML 9 (LUT8, macOS 15+) y Core AI (FP16, macOS 27.3+ en M3 Max h15c con `USE_OS_COREAI=1`).
- No soporta tool calling, function calling, agentes ni generación de texto: es exclusivamente un modelo de embeddings.
- No dispone de modo de razonamiento ni de etiquetas think; no procesa visión ni audio.

## Casos de uso

- RAG local en Mac con LLM en paralelo: el cálculo de embeddings se ejecuta en el ANE mientras el LLM generativo ocupa la GPU Metal, evitando contención de recursos en un asistente documental de escritorio.
- Búsqueda semántica multilingüe en aplicaciones nativas macOS: indexación de documentación técnica en ruso, inglés y español con Recall@1 del 100 % en la suite de evaluación del autor.
- Indexación con almacenamiento reducido: el truncamiento Matryoshka a 256 dimensiones reduce el índice vectorial 8 veces con Recall@1 del 95,8 % (LUT8) o 100 % (FP16), adecuado para bases vectoriales en dispositivos con poco espacio.
- Clasificación y deduplicación de documentos: uso de similitud coseno sobre embeddings de 2.048 dimensiones para agrupar textos técnicos sin salir del dispositivo.
- Procesamiento de datos sensibles offline: al ejecutarse 100 % en local sin llamadas a servicios externos, es apto para corpus que no pueden salir del equipo (legal, médico, interno).
- Prototipado rápido de pipelines de recuperación en Apple Silicon: el paquete Core ML se integra con `coremltools` y permite validar calidad de recuperación antes de desplegar en servidor.
- Filtrado previo en sistemas de recomendación de contenido: generación de embeddings de artículos o consultas con latencia mediana de ~47 ms por pasada.

## Benchmarks y rendimiento

Mediciones del autor en un Apple M3 Max (48 GB de memoria unificada, macOS 27.3 RC) sobre una suite propia de 24 consultas de recuperación técnica en ruso, inglés y español, comparadas contra referencias PyTorch FP32 con precisión FP64:

| Variante | Tamaño del cuerpo (MB) | Mediana (ms) | Coseno FP64 | Recall@1 |
|---|---:|---:|---:|---:|
| Core ML 9 ANE LUT8 | 878,6 | 47,23 | 0,999083 | 100,0 % |
| Core AI ANE FP16 | 1.748,3 | 83,13 | 0,999972 | 100,0 % |

En 48 llamadas sobre corpus, la variante LUT8 alcanza 48,85 ms de mediana (47,12 ms p10 en modo standalone) con SNR de 27,37 dB, frente a 99,07 ms de mediana y 42,50 dB de la variante FP16: 1,76x más rápida en standalone y 2,03x en corpus. NDCG@10 de 1,0000 en los cuatro pares de idiomas.

Barrido Matryoshka en Core AI FP16 ANE sobre el mismo corpus:

| Dimensiones de salida | Ahorro de índice | Recall@1 | NDCG@10 |
|---:|---:|---:|---:|
| 2048 | 1,0x | 100,0 % | 1,0000 |
| 1024 | 2,0x | 100,0 % | 1,0000 |
| 512 | 4,0x | 95,8 % | 0,9846 |
| 256 | 8,0x | 100,0 % | 1,0000 |
| 128 | 16,0x | 91,7 % | 0,9692 |

En LUT8, el truncamiento a 256 dimensiones da 23/24 (95,8 %) frente a 24/24 (100 %) a 2.048 dimensiones. No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Neural Engine de 16 núcleos (medido en M3 Max con 48 GB de memoria unificada). No se documentan pruebas en M1, M2, M4 ni en variantes Pro/Max/Ultra.
- Memoria: 1,42 GB en disco para LUT8 + sidecar; 2,29 GB para FP16 + sidecar. El sidecar de 536,9 MB se mapea en memoria (mmap zero-copy).
- No requiere GPU dedicada: el grafo usa 0 % de Metal y 0 % de CPU en el cuerpo del transformer.
- Sistema operativo: macOS 15+ para Core ML 9 LUT8; macOS 27.3+ para el bundle Core AI `.h15c.aimodelc`.
- Despliegue: `coremltools` (`ct.models.MLModel` con `compute_units=ct.ComputeUnit.CPU_AND_NE`) o el runtime Core AI con `USE_OS_COREAI=1`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 47,23 ms de mediana standalone (LUT8), 83,13 ms (FP16). No se reporta throughput en embeddings por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Nemotron-3-Embed-1B-Apple-Silicon-ANE (este) | 1,14B | 256 tokens (bucket) | Core ML / Core AI | OpenMDW-1.1 | Optimizado para ANE, 0 % GPU, Recall@1 100 % en suite RU/EN/ES |
| nvidia/Nemotron-3-Embed-1B-BF16 | 1,14B | no disponible | safetensors BF16 | OpenMDW-1.1 | Modelo base original; requiere PyTorch y GPU/CPU, sin optimización ANE |
| Alternativas de embeddings en Apple Silicon | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparación en la información proporcionada |

## Limitaciones y advertencias

- Contexto limitado a 256 tokens por el bucket estático de la conversión; no sirve para documentos largos sin troceado previo.
- Es exclusivamente un modelo de embeddings: no genera texto, no razona y no soporta tool calling ni agentes.
- Solo funciona en Apple Silicon con macOS 15+ (o 27.3+ para Core AI); no hay soporte para Linux, Windows, CUDA ni GPUs NVIDIA/AMD.
- La evaluación se basa en una suite propia de 24 consultas y tres idiomas; no hay validación independiente con MTEB ni con corpus a gran escala, por lo que los resultados de Recall@1 deben tomarse con cautela.
- La palettización LUT8 introduce pérdida de precisión (coseno 0,999083 frente a 0,999972 en FP16); el SNR baja de 42,50 dB a 27,37 dB.
- Riesgo de sesgo y alucinación heredado del modelo base; no se documentan análisis de sesgo en la información disponible.
- Licencia OpenMDW-1.1: conviene revisar sus términos antes de uso comercial; el autor la etiqueta como `license: other`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni mantenimiento garantizado.
- El bundle Core AI depende de una versión de macOS muy reciente (27.3+) y de hardware concreto (h15c en M3 Max), lo que restringe su portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexpospekhov/Nemotron-3-Embed-1B-Apple-Silicon-ANE
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16
- Paper (arXiv:2612.02850): https://huggingface.co/papers/2612.02850
- Código y scripts (GitHub): https://github.com/alexpospekhov/nemo-retriever-apple-silicon
- Colección HF del autor: https://huggingface.co/collections/alexpospekhov/nvidia-nemotron-retriever-on-apple-neural-engine-6b1e413f1c25be2686605b4d
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/

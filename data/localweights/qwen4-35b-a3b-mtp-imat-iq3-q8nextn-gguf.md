# localweights/Qwen4-35B-A3B-MTP-IMAT-IQ3-Q8nextn-GGUF

## Resumen

Qwen4-35B-A3B-MTP-IMAT-IQ3-Q8nextn-GGUF es una cuantización GGUF de tercera generación (IQ3) del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35 mil millones de parámetros totales con 3 mil millones activos, desarrollado por el equipo Qwen de Alibaba. La cuantización ha sido producida por el usuario localweights con calibración mediante matrices de importancia (imatrix) y un esquema de precisión mixta que preserva los expertos de razonamiento y el cabezal de borrador especulativo (MTP/NextN).

El objetivo declarado de esta release es hacer que un modelo de 35B MoE quepa en una GPU de 16 GB de VRAM con hasta 64k de contexto, algo que las cuantizaciones de 4 bits convencionales no consiguen. Para ello, el shard de GPU ocupa 15,99 GB y el resto del modelo (la tabla de embeddings por capa, PLE, de 41 GB en precisión completa) se descarga a CPU/RAM. El repositorio completo ocupa 46,4 GB.

La relevancia actual radica en que combina tres técnicas poco habituales en cuantizaciones GGUF: matrices de importancia específicas por capa, preservación de todos los expertos de borrador MTP en Q5_K para mantener la decodificación especulativa funcional, y una tabla de embeddings cuantizada de forma independiente. El autor reporta 197-210 tok/s en una RTX 3090 Ti y 96,7% en AIME 2025.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con cabezal de borrador especulativo MTP (NextN) y tabla de embeddings por capa (PLE) |
| Parámetros totales | 35B (modelo base); 99.759.009 parámetros en los metadatos del Hub (posiblemente solo un shard) |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | Hasta 65.536 tokens en 16 GB VRAM con caché KV Q8_0; 131.072 tokens con caché KV cuantizada q4_0 |
| Tipos de cuantización | IQ3_XXS / IQ3_S para el tronco; Q5_K para los 256 expertos de borrador MTP; Q5_0 o IQ4_NL para la tabla PLE |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: `-00001-of-00002.gguf` y `-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parámetros totales y 3B activos por token. Una particularidad notable es que incorpora una tabla de embeddings por capa (PLE, *per-layer embedding*) de 41 GB en BF16, lo que complica enormemente su despliegue en hardware de consumo. Además, el modelo incluye un cabezal de borrador especulativo MTP (*Multi-Token Prediction*, también llamado NextN) que permite generar varios tokens por paso de verificación.

La cuantización de localweights aplica una matriz de importancia (imatrix) para determinar qué pesos reciben mayor precisión. Los expertos que participan en razonamiento y el tronco de atención mantienen mayor precisión, mientras que los 256 expertos de borrador MTP se conservan íntegramente en Q5_K para no degradar la tasa de aceptación de la decodificación especulativa. El autor reporta una tasa de aceptación del 83,86% en `llama.cpp` con `draft-mtp`. La tabla PLE se cuantiza por separado y se descarga a CPU/RAM durante la inferencia.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens o si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto, razonamiento matemático y de sentido común, y programación.
- Decodificación especulativa nativa mediante el cabezal MTP/NextN, con tasa de aceptación del 83,86% en `llama.cpp`.
- Soporte de tool calling / function calling: el autor reporta 100% (24/24) en su evaluación de Tool Calling.
- Razonamiento adaptativo: el modelo ajusta la profundidad de razonamiento según el contexto disponible (32k → 128k).
- Capacidades multilingües: no disponible (los idiomas no están listados en los metadatos).
- Modo de razonamiento extendido con etiquetas think, según la model card del autor.
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- **Asistente de programación en local**: con 49,7% en LiveCodeBench y soporte de tool calling, el modelo puede integrarse en entornos de desarrollo para autocompletado, generación de tests y refactorización sin enviar código a la nube, cabiendo en una GPU de 16 GB.
- **Razonamiento matemático y científico en estación de trabajo**: los resultados de 96,7% en AIME 2025 y 84,3% en GPQA Diamond lo hacen adecuado para resolución de problemas matemáticos y preguntas de nivel doctoral en un único equipo.
- **Agentes multi-paso con contexto largo**: la ventana de 64k tokens en 16 GB permite mantener conversaciones o tareas de agente con historial extenso, útil para automatización de flujos con múltiples llamadas a herramientas.
- **Servidor de inferencia de bajo coste con vLLM**: el autor reporta que en tarjetas de 24 GB con vLLM se alcanzan capacidades de caché KV de 184k-191k tokens en FP8, lo que permite servir múltiples usuarios concurrentes con 321 tok/s agregados en 4 streams.
- **Generación de código en pipelines de CI/CD**: el soporte de tool calling y la tasa de 197-210 tok/s en una RTX 3090 Ti permiten ejecutar revisiones automáticas de código o generación de documentación técnica en integración continua.
- **Evaluación y benchmarking de cuantizaciones**: el repositorio incluye comparativas controladas con Q8_0, UD-Q6_K_XL y UD-IQ3_XXS sobre el mismo shard de embeddings, lo que lo convierte en referencia para investigadores que estudian el impacto de la cuantización en modelos MoE.
- **Despliegue en equipos con 16 GB de VRAM y 20 GB de RAM**: el requisito de descargar la tabla PLE a CPU permite ejecutar el modelo en portátiles o estaciones con GPU de gama media y memoria del sistema suficiente.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y de evaluaciones head-to-head realizadas con el mismo shard de embeddings IQ4_NL (11,52 GB), `llama.cpp`, caché KV Q8_0 y semilla 42.

| Modelo | Shard GPU | Tamaño total | Cabe en 16 GB (64k) | WikiText-2 PPL ↓ | GPQA Diamond ↑ | AIME 2025 (32k → 128k) ↑ | Velocidad RTX 3090 Ti |
|---|---:|---:|:---:|---:|---:|---:|---:|
| Full BF16 | ~113 GB | ~113 GB | No | ~7,52 (ref) | 86,9% (publicado) | ~96,3% (ref) | — |
| Q8_0 | ~36 GB | ~57 GB | No | 7,5171 | — | — | — |
| Unsloth UD-Q6_K_XL | ~28 GB | ~49 GB | No | 7,5058 | — | — | — |
| Unsloth UD-IQ3_XXS | 17,21 GB | 28,74 GB | No (17.090 MiB) | 7,1175 | — | — | — |
| LocalWeights IQ4_XS (v2) | 19,99 GB | 31,51 GB | No (24 GB) | 7,3690 | 87,37% (173/198) | 86,7% → 93,3% | 209,9 (1×) / 328,7 (4×) |
| **LocalWeights IQ3 (este modelo)** | **15,99 GB** | **27,51 GB (IQ4_NL) / 30,07 GB (Q5_0)** | **Sí (16.132 MiB)** | **7,4303** | **84,34% (167/198)** | **86,7% → 96,7%** | **197-210 (1×) / 321 (4×)** |

Resultados adicionales de este modelo reportados por el autor:

| Benchmark | Resultado |
|---|---|
| AIME 2025 (128k, razonamiento adaptativo) | 29/30 (96,67%), 15/15 en Parte II |
| GPQA Diamond | 167/198 (84,34%) |
| LiveCodeBench | 87/175 (49,71%) |
| Tool Calling | 24/24 (100%) |
| IFEval (estricto) | 78,74% / 85,13% |
| Tasa de aceptación MTP | 83,86% |
| Velocidad a 8k-32k contexto | 235-236 tok/s |

El autor indica que no hay diferencia estadísticamente significativa (McNemar) frente a IQ4_XS (v2) en GPQA 128k (p=0,2379), AIME 128k (p=1,0000), LiveCodeBench 128k (p=0,4408) ni IFEval (p=0,5984).

## Requisitos de hardware

- **VRAM para inferencia**: 15,99 GB para el shard de GPU; con caché KV Q8_0 y 64k de contexto el total es de 16.132 MiB. En tarjetas de 24 GB quedan unos 3,8 GB extra (20.167-20.339 MiB en vLLM con caché KV FP8 de 184k-191k tokens).
- **RAM del sistema**: al menos 20 GB para alojar la tabla PLE descargada a CPU.
- **GPU recomendadas**: RTX 3090 Ti (mediciones del autor), RTX 4090, RTX 6000 (un usuario en Reddit reporta ~100 tok/s con cuantización de 8 bits), A100 y H100 para despliegue en servidor.
- **¿Cabe en GPU de consumo?**: sí, en tarjetas de 16 GB (RTX 4080, RTX 4090, RTX 3090 Ti) con 64k de contexto en caché Q8_0. Para 128k de contexto en 16 GB hay que usar caché KV q4_0.
- **Opciones de despliegue**: `llama.cpp` (`llama-server`), vLLM (mencionado por el autor con caché KV FP8), Ollama y TGI (no confirmados explícitamente para esta cuantización).
- **Latencia y throughput**: 197-210 tok/s en un solo stream en RTX 3090 Ti (196,6 tok/s con k=1; 210,1 tok/s con k=2 dinámico); 320,9 tok/s agregados en 4 streams; 235-236 tok/s a 8k-32k de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cabe en 16 GB | Rendimiento destacado |
|---|---|---|---|---|---|
| **Qwen4-35B-A3B IQ3 (este)** | 35B MoE (3B activos) | 64k en 16 GB / 128k con KV q4_0 | Apache 2.0 | Sí (15,99 GB) | AIME 96,7%, GPQA 84,3%, 197-210 tok/s |
| Qwen4-35B-A3B IQ4_XS (v2) | 35B MoE (3B activos) | 128k en 24 GB | Apache 2.0 | No (19,99 GB, requiere 24 GB) | AIME 93,3% a 128k, GPQA 87,4% |
| Unsloth UD-IQ3_XXS | 35B MoE (3B activos) | 4k en 16 GB | Apache 2.0 | No a 32k/64k (17,21 GB) | PPL 7,1175 |
| Qwen4-35B-A3B Q8_0 | 35B MoE (3B activos) | No disponible | Apache 2.0 | No (~36 GB shard) | PPL 7,5171 |

No se dispone de datos comparativos con modelos de otras familias (Llama, DeepSeek, Mistral) en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponibles en la información proporcionada; el modelo hereda los sesgos del Qwen4-35B-A3B base.
- **Riesgo de alucinación**: no se reportan tasas específicas; como todo modelo de 3B parámetros activos, puede alucinar en dominios fuera de su distribución de entrenamiento.
- **Limitación de contexto en 16 GB**: con caché KV Q8_0 el máximo práctico es 64k tokens; a 128k el consumo sube a 17.168 MiB y excede los 16 GB. Para 128k en 16 GB hay que usar `-ctk q4_0 -ctv q4_0`, con la consiguiente pérdida de precisión.
- **Dependencia de la tabla PLE en CPU**: el rendimiento depende de la memoria del sistema (mínimo 20 GB de RAM) y del ancho de banda entre CPU y GPU.
- **Compatibilidad del shard de embeddings**: el repositorio incluye por defecto el shard Q5_0 (14,08 GB); los benchmarks del autor se hicieron con el shard IQ4_NL (11,52 GB) de otro repositorio. Para reproducir los números hay que sustituir el segundo shard.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- **Cuantización agresiva**: IQ3 implica pérdida de calidad frente a cuantizaciones mayores; el autor reporta KLD de 0,1430 en prosa y 0,0643 en código frente a 0,0669/0,0382 en IQ4_XS (v2).
- **Soporte de herramientas**: la cuantización debe cargarse con la versión de `llama.cpp` que soporte `draft-mtp` para aprovechar la decodificación especulativa; sin ella, el rendimiento cae al modo estándar.
- **Idiomas**: no se especifican los idiomas soportados, por lo que no se puede garantizar el rendimiento multilingüe.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/localweights/Qwen4-35B-A3B-MTP-IMAT-IQ3-Q8nextn-GGUF
- Repositorio IQ4_XS (v2) del mismo autor: https://huggingface.co/localweights/Qwen4-35B-A3B-MTP-IMAT-IQ4_XS-Q8nextn-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hilo de Reddit sobre benchmarks de Qwen4-35B-A3B: http://go/v1/AV6wqQnQ3YHWayYQuAGV9Py93WSC0YKhKspz6YwVgihx5R8ibNK2IbmkQ0E75ShIaykiOPyMyS77u-vzNlPnDyxb1j0XU4KT002aGBQL-mfxGksTJohWzDLEedQCba47gnjaidqooT1Ku2A16o9eeimdCI6CJeT1hFGnat3NgiwzfRmWl0AwApjQITHPV-Mtm5BIJsqL6iYafg-tc3CoBmQS_-Rv6l1TNaVirytVhSBTOYrvT4hwdewNyO4SREjDWS8PUw1Na27bSQ4dBXxrZ5Ftuwk

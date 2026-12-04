# Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150

## Resumen

Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150 es un checkpoint experimental derivado de Qwen/Qwen4-35B-A3B, publicado por Lottolabs, orientado especificamente al acelerador Tenstorrent Blackhole P150 con 32 GB de memoria. No se trata de un modelo entrenado desde cero, sino de una cuantizacion y un runtime personalizado que adaptan la arquitectura de Qwen4 a la pila de software tt-metal/ttnn de Tenstorrent. El checkpoint se distribuye con licencia Apache 2.0 y la model card lo declara explicitamente como un trabajo en curso (placeholder): la descarga de pesos, la cuantizacion BFP4/BFP8, la verificacion de calidad en BF16 sobre CPU y los benchmarks de servicio en P150 estan en proceso activo.

El modelo hereda la arquitectura del Qwen4-35B-A3B original: 40 capas (30 de atencion lineal Gated DeltaNet con puerta de salida sigmoide y 10 de atencion completa con puerta), 256 expertos enrutados con top-8 activos mas un experto compartido, tamano oculto 2048 y vocabulario de 248.320 tokens. Incorpora ademas un cabezal de decodificacion especulativa MTP-1 y las denominadas Hyper-Connections de 4 flujos (hc_count=4, hc_lowrank=256), que el autor describe como una de las novedades arquitectonicas de Qwen4.

La relevancia de esta ficha es doble: por un lado documenta una de las primeras adaptaciones comunitarias de Qwen4 a hardware no-GPU (Blackhole P150); por otro, su estado es embrionario (0 descargas, 0 likes, creado el 4 de diciembre de 2026), por lo que debe tratarse como material de evaluacion tecnica y no como un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 capas (30 Gated DeltaNet con atencion lineal y puerta sigmoide + 10 de atencion completa con puerta), 256 expertos enrutados (top-8) + 1 experto compartido, hidden size 2048, vocabulario 248.320, MTP-1 speculative drafter, Hyper-Connections de 4 flujos (hc_count=4, hc_lowrank=256) |
| Parametros totales | 35B (segun el nombre del modelo; no se detalla en la model card) |
| Parametros activos | A3B: aproximadamente 3B activos por token (top-8 de 256 expertos; no se da cifra exacta en la model card) |
| Longitud de contexto | no disponible (la model card menciona QSA Sparse Indexer con budget=2048 y compress_ratio=4 para atencion completa de contexto largo, pero no declara la ventana maxima) |
| Tipos de cuantizacion | Mixta: expertos enrutados en BFP4, proyecciones densas / Hyper-Connections / LM head en BFP8, tabla PLE en BF16 sin perdida en RAM del host |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el checkpoint cuantizado aun no se ha publicado; se anuncia un paquete complementario tt-cli) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer hibrido con mezcla de expertos. La columna vertebral combina 30 capas de atencion lineal Gated DeltaNet (con puerta de salida sigmoide aplicada de forma nativa en L1) y 10 capas de atencion completa con puerta; el MoE consta de 256 expertos enrutados con activacion top-8 mas un experto compartido, sobre un hidden size de 2048 y un vocabulario de 248.320 tokens. Se anade un cabezal MTP-1 de decodificacion especulativa y las Hyper-Connections de 4 flujos, que el autor implementa como reshape 1D-multicast zero-copy sobre 110 nucleos con ruta de decodificacion fused-sigmoid.

La aportacion de Lottolabs no es el entrenamiento, sino la adaptacion al hardware: un plan de precision mixta (expertos enrutados en BFP4, densas y LM head en BFP8), un indexador disperso QSA con budget=2048 y compress_ratio=4 para atencion completa de contexto largo, y una tabla PLE (Per-Layer N-gram Embedding) de 41 GB en 128 shards mantenida en BF16 sobre RAM del host mediante mmap zero-copy, con solo 4 KB por token de subida H2D y proyeccion con puerta mas conv1d depthwise dilatada (k=4, d=3, state_len=9) en dispositivo. El autor reporta verificacion en silicio P150 con PCC de 0.999977 (mixed) y 0.999986 (combine) para las Hyper-Connections, y PCC de 0.9928-0.9959 en un prefill/decode E2E sintetico de 4 capas para el kernel GDN fusionado. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF/DPO.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation; el modelo es text-only segun la model card.
- Razonamiento y codigo: se heredan las capacidades del Qwen4-35B-A3B base, aunque no se documentan evaluaciones especificas en esta publicacion.
- Decodificacion especulativa: incluye un drafter MTP-1 integrado en el runtime para acelerar la generacion.
- Contexto largo: el QSA Sparse Indexer (budget=2048, compress_ratio=4) esta disenado para indexacion causal dispersa en atencion completa de contexto largo.
- Tool calling / function calling: no disponible (no se menciona en la model card).
- Agentes y razonamiento multi-paso: no disponible.
- Multilingue: no disponible.
- Capacidades especiales: soporte nativo de Hyper-Connections de 4 flujos, kernel GDN fusionado con puerta sigmoide en L1 y tabla PLE en RAM del host con mmap zero-copy.

## Casos de uso

- Evaluacion de hardware Tenstorrent Blackhole P150: el checkpoint y su runtime tt-cli permiten medir en silicio el rendimiento de un MoE de 35B con cuantizacion mixta BFP4/BFP8 en un unico acelerador de 32 GB, un escenario de interes para equipos que evaluan alternativas a GPU.
- Investigacion en cuantizacion de precisión mixta: la combinacion BFP4 para expertos enrutados y BFP8 para densas es un caso de estudio reproducible para analizar el impacto de la precision por modulo en modelos MoE.
- Prototipado de decodificacion especulativa en hardware no-GPU: el drafter MTP-1 integrado permite experimentar con aceleracion de inferencia fuera del ecosistema CUDA.
- Despliegue de inferencia de texto en entornos con RAM de host abundante: la tabla PLE de 41 GB en BF16 fuera de la DRAM del acelerador (0 B de overhead) demuestra un patron de offload que puede replicarse en otros modelos con embeddings por capa.
- Benchmarking de atencion lineal hibrida: las 30 capas Gated DeltaNet con puerta sigmoide y las 10 de atencion completa ofrecen un banco de pruebas para comparar latencia y calidad frente a transformers densos.
- Validacion de kernels fusionados: los resultados PCC reportados (0.999977 en Hyper-Connections, 0.9928-0.9959 en GDN E2E) sirven como referencia para verificar implementaciones propias de tt-metal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las tablas completas de rendimiento en P150 se publicaran a medida que se completen los hitos de descarga de pesos, cuantizacion y verificacion de calidad en CPU BF16.

## Requisitos de hardware

- VRAM/DRAM: el objetivo declarado es un unico Tenstorrent Blackhole P150 con 32 GB de DRAM. La tabla PLE se mantiene en RAM del host (41 GB en BF16, 128 shards) con mmap zero-copy y solo 4 KB por token de subida H2D.
- GPU: no aplica; el runtime es especifico de tt-metal/ttnn para Blackhole. No se documenta soporte para A100, H100 ni RTX 4090.
- Consumer GPU: no disponible; el checkpoint esta disenado para el acelerador P150, no para GPUs de consumo.
- Opciones de despliegue: runtime propio de Tenstorrent (tt-metal/ttnn) mas el paquete complementario tt-cli (Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model, aun placeholder). No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se reporta una medida parcial de las Hyper-Connections (113,1 µs por llamada trazada en silicio P150). No hay cifras de tokens por segundo ni de latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150 (este) | 35B totales, ~3B activos | no disponible | Apache 2.0 | Checkpoint placeholder, 0 descargas | Runtime especifico para Blackhole P150 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Apache 2.0 | Publicado en Hugging Face | Modelo original, orientado a GPU |
| Qwen3.6-35B-A3B (runtime previo de Lottolabs) | 35B totales, ~3B activos | no disponible | no disponible | Runtime single-P150 previo | Base sobre la que se construyo este runtime |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Estado placeholder: la model card indica explicitamente "Work in Progress"; los pesos cuantizados y los benchmarks completos aun no se han publicado, por lo que el checkpoint no es utilizable en produccion en este momento.
- Disponibilidad practica nula: 0 descargas y 0 likes en el momento de la ficha; el paquete tt-cli complementario tambien es un placeholder.
- Dependencia de hardware: el runtime es especifico de Tenstorrent Blackhole P150; no hay soporte documentado para GPU ni para otros aceleradores, lo que limita su portabilidad.
- Requisito de RAM del host: la tabla PLE ocupa 41 GB en BF16 sobre memoria del sistema, ademas de los 32 GB del acelerador; el despliegue exige una maquina con RAM abundante.
- Idiomas: no se declaran idiomas soportados; el modelo es text-only.
- Riesgo de alucinacion y sesgos: no documentados en la model card; se heredan los del Qwen4-35B-A3B base, sin evaluacion publicada en esta publicacion.
- Licencia: Apache 2.0 permite uso comercial, pero al tratarse de un artefacto experimental sin verificacion de calidad completa, no se recomienda su uso en produccion sin una validacion propia.
- Sin datos de benchmarks: no es posible comparar su calidad frente al modelo base ni frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150
- Paquete tt-cli complementario (placeholder): https://huggingface.co/Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

# kusuriya-labs/NemoChonk-Nano-95B-A7B-Preview-EXL3-INT8

## Resumen

NemoChonk-Nano-95B-A7B-Preview-EXL3-INT8 es una cuantización EXL3-INT8 del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario kusuriya-labs. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de 95B parámetros totales con 7B parámetros activos, orientado a tareas de image-text-to-text, con soporte para inglés y japonés. La cuantización reduce el peso original a 39,96 GiB distribuidos en 6 shards, con una receta mixta (`w1=3.0 / w2=3.5`, tronco a `6.0`, embeddings y LM head en `int8_w32`, latentes y DSA en BF16, y MTP preservado).

El interés de esta ficha radica en que el formato EXL3-INT8 (`mul1 = 0x00DCD12D`) es específico del runtime `kusuriya-labs/shelf` y no es cargable por Transformers estándar, vLLM ni ExLlamaV3 upstream. El modelo base pertenece a la familia Mistral y se distribuye bajo la Mistral 5 Ecosystem Open-Weight License, con restricciones comerciales para MaaS y para organizaciones con ingresos agregados superiores a 1.000 millones de dólares en 12 meses consecutivos.

La validación Oracle frente a la referencia BF16 reporta una Mean KLD de 0,007221 y una Top-1 Agreement del 95,31%, con perplejidades por idioma muy cercanas a la referencia (EN 6,062 frente a 5,993; JA 5,626 frente a 5,745; Python 4,554 frente a 4,637).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer multimodal image-text-to-text |
| Parametros totales | 95B (según nombre del modelo) |
| Parametros activos | 7B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 (`mul1 = 0x00DCD12D`), receta mixta `w1=3.0 / w2=3.5`, tronco `6.0`, `int8_w32` en Embed y LM Head, BF16 en Latent/DSA |
| Idiomas soportados | en, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other` en HF) |
| Formato de pesos | EXL3-INT8, 6 shards, 39,96 GiB en la rama `3.25bpw` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Mistral con 95B parámetros totales y 7B activos, orientado a entrada image-text-to-text. La cuantización preserva 29.959 tensores EXL3 y 4.142 tensores MTP, manteniendo los latentes y las capas DSA en BF16 para evitar degradación en las partes sensibles del modelo. La receta de cuantización emplea precisión mixta: `w1=3.0` y `w2=3.5` para los pesos de los expertos, `6.0` bits para el tronco y `int8_w32` para los embeddings y el LM head.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones concretas del modelo base más allá de la propia arquitectura MoE y el pipeline multimodal. La cuantización EXL3-INT8 se distribuye como ramas separadas del repositorio (la rama `main` solo contiene documentación y licencia) y requiere el runtime `kusuriya-labs/shelf` para su carga.

## Capacidades

- Generación de texto en inglés y japonés.
- Procesamiento multimodal image-text-to-text (entrada de imágenes junto con texto).
- Razonamiento y generación de código (la validación incluye perplejidad en Python).
- Arquitectura MoE con 7B parámetros activos, lo que reduce el coste de inferencia frente a un modelo denso de 95B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y japonés según los metadatos.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en inglés y japonés: el modelo acepta pares imagen-texto, lo que permite tareas de descripción de imágenes, VQA o extracción de información de documentos escaneados en ambos idiomas.
- Despliegue en entornos con VRAM limitada: al ser un MoE con 7B parámetros activos y pesos cuantizados a 3,25 bits por peso, el modelo reduce drásticamente los requisitos de memoria frente al BF16 original, facilitando su ejecución en GPUs de gama alta consumer o profesional.
- Evaluación de cuantizaciones: la rama `3.25bpw` incluye métricas Oracle (KLD, Top-1 Agreement, perplejidades) frente a la referencia BF16, lo que la convierte en un caso de estudio para investigar el impacto de la cuantización EXL3-INT8 en modelos MoE multimodales.
- Investigación en runtimes alternativos: al requerir `kusuriya-labs/shelf` y no ser compatible con vLLM ni ExLlamaV3 upstream, sirve como banco de pruebas para desarrolladores que trabajan en motores de inferencia personalizados.
- Generación de código asistida en entornos con restricciones de memoria: la perplejidad en Python (4,554) es ligeramente inferior a la referencia BF16 (4,637), lo que sugiere que la cuantización no degrada la modelización de código.
- Procesamiento de documentos técnicos bilingües (EN/JA): la combinación de contexto multimodal y soporte de japonés permite extraer y resumir información de documentación técnica en ambos idiomas.

## Benchmarks y rendimiento

| Benchmark / Métrica | BF16 Reference | EXL3-INT8 `3.25bpw` |
|---|---:|---:|
| Mean KLD (Overall) | — | 0,007221 |
| Mean KLD (EN) | — | 0,006054 |
| Mean KLD (JA) | — | 0,008389 |
| Top-1 Agreement | — | 95,31% |
| Top-5 Overlap | — | 94,06% |
| Ref Top-1 in Quant Top-5 | — | 100,0% |
| EN Perplexity | 5,993 | 6,062 |
| JA Perplexity | 5,745 | 5,626 |
| Python Perplexity | 4,637 | 4,554 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores corresponden a la validación Oracle de la cuantización frente a la referencia BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40 GiB para los pesos cuantizados en la rama `3.25bpw` (39,96 GiB en 6 shards), más el overhead de KV cache y activaciones, que no está cuantificado en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de los pesos, se requiere una GPU con al menos 48 GB de VRAM (A6000, A100 80GB, H100) para cargar el modelo completo en una sola unidad.
- Cabe en consumer GPU: no en GPUs de 24 GB (RTX 4090) con los pesos completos; sería necesario sharding entre varias GPUs o un runtime con offloading, no documentado.
- Opciones de despliegue: exclusivamente `kusuriya-labs/shelf`. No es cargable por Transformers estándar, vLLM ni ExLlamaV3 upstream.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-EXL3-INT8 (`3.25bpw`) | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | Rama cuantizada en HF, runtime `shelf` |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (BF16) | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | HF, Transformers/vLLM |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | no disponible en la información proporcionada |

No se dispone de datos sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos EXL3-INT8 (`mul1 = 0x00DCD12D`) solo son cargables por `kusuriya-labs/shelf`; no funcionan con Transformers, vLLM ni ExLlamaV3 upstream.
- La rama `main` del repositorio solo contiene documentación y licencia; los pesos están en ramas separadas y requieren `--revision`.
- Idiomas limitados a inglés y japonés; no hay soporte declarado para castellano ni otros idiomas.
- Restricción comercial (Sección 2 de la licencia): operar el modelo como servicio (MaaS) o su uso por organizaciones con ingresos agregados con afiliadas superiores a 1.000 millones de USD en 12 meses consecutivos requiere licencia comercial separada de Mistral.
- Riesgo de alucinación: no evaluado en la información proporcionada; se desconoce el comportamiento del modelo base en tareas generativas abiertas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Longitud de contexto: no disponible; no se puede evaluar su idoneidad para tareas de contexto largo.
- La cuantización introduce una degradación medible (Mean KLD 0,007221, Top-1 Agreement 95,31%), aceptable para muchas tareas pero no despreciable en aplicaciones sensibles.
- El modelo base es una versión "Preview", lo que implica que puede no ser la versión final ni estar respaldada por garantías de estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/kusuriya-labs/NemoChonk-Nano-95B-A7B-Preview-EXL3-INT8
- Rama cuantizada `3.25bpw`: https://huggingface.co/kusuriya-labs/NemoChonk-Nano-95B-A7B-Preview-EXL3-INT8/tree/3.25bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime `shelf`: https://github.com/kusuriya-labs/shelf
- Contacto licencia comercial Mistral: https://mistral.ai/contact/

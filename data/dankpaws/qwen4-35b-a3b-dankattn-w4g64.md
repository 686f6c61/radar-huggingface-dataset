# Dankpaws/Qwen4-35B-A3B-DankAttn-w4g64

## Resumen

Qwen4-35B-A3B-DankAttn-w4g64 es un paquete de pesos pre-cuantizados del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen Team, publicado por Dankpaws para su motor de inferencia DankAttn sobre Apple Silicon con Metal 4. No es un modelo entrenado desde cero, sino una redistribución cuantizada en precisión mixta (W4-g64 para expertos MoE y W8-g128 para proyecciones densas) calibrada con búsqueda de clips ponderada por importancia, pensada para que el modelo completo junto con los borradores de decodificación especulativa quepa en 32 GB de memoria unificada.

El modelo base es un transformer híbrido MoE de 40 capas que combina 30 capas de atención lineal Gated DeltaNet con 10 capas de Qwen Sparse Attention (`kv8`), Hyper-Connections de 4 flujos, 256 expertos con top-8 y un experto compartido, además de una tabla de embeddings n-gram PLE de unos 20.5B parámetros en la capa 2. El pack incluye visión nativa (torre W8-g64 de 471 MB), drafter MTP, drafter DFlash2 y un sub-draft head W4 de 32K tokens.

Su relevancia radica en hacer viable un modelo de 35B con contexto nativo de hasta 1M tokens en un MacBook Pro de 32 GB, con decodificación especulativa que alcanza 237.8 tok/s en un M5 Ultra y salidas idénticas token a token respecto a la decodificación plana.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated DeltaNet de atención lineal + 10 Qwen Sparse Attention `kv8`), Hyper-Connections de 4 flujos, 256 expertos top-8 + experto compartido |
| Parametros totales | No disponible como cifra explícita; el nombre indica 35B (A3B activos) y la tabla PLE suma ~20.5B adicionales |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | Hasta 1,048,576 tokens nativos (1M) con 4 carriles de 32K en 96 GB; ~64K–128K en 32 GB |
| Tipos de cuantizacion | W4-g64 (expertos MoE enrutados), W8-g128 (proyecciones densas, `hc.up` en g64), W4-g32 affine (tabla PLE n-gram), BF16/f32 (embeddings y normas), W8-g64 (torre de visión), W4 (sub-draft head) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (motor DankAttn: MIT) |
| Formato de pesos | Pack propio de DankAttn (`pack-mtp-00.bin`, `pack-dh-00.bin`, `pack-df2-00.bin`, `ngram.bin`, `manifest.json`, `tokenizer.json`, `chat_template.jinja`); no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base, Qwen4-35B-A3B, emplea una arquitectura híbrida que alterna 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de Qwen Sparse Attention con caché `kv8` (10.75 KB/token en las capas QSA), lo que reduce drásticamente el coste de memoria en contextos largos. Sobre esa columna se aplican Hyper-Connections de 4 flujos y un bloque MoE con 256 expertos enrutados top-8 más un experto compartido, con `moe_inter=512`. La capa 2 incorpora una tabla de embeddings n-gram PLE de aproximadamente 20.5B parámetros, almacenada en 4 bits g32 affine (11.9 GiB en SSD, mapeada con una caché de filas en RAM de 128 MB sin memoria GPU cableada).

La cuantización del pack se calibró con búsqueda de clips ponderada por importancia sobre `calib-2048.pt`, y se midió frente a la referencia PyTorch f32/BF16: KL media de 0.065 en 5 documentos de 512 tokens con código (peor caso 2.3–2.9 frente a 8.3 sin calibrar), acuerdo top-1 del 90.7%, y en el test completo de wikitext-2 (24 × 512) KL media de 0.0986 con top-1 del 87.4%. La bit-exactitud se verificó con `vtest` (64/64 con diferencia máxima de logits 0.000e+00) y decodificación especulativa idéntica token a token. No se dispone de información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Procesamiento multimodal imagen-texto a texto mediante torre de visión nativa W8-g64 (27 bloques, dimensión de salida 2048, 471 MB).
- Decodificación especulativa con dos drafters: MTP nativo y DFlash2 (hasta 8 tokens por pasada de 5 capas), más un sub-draft head W4 de 32K tokens y una tabla de búsqueda n-gram de 3-gramos.
- Contexto largo nativo de hasta 1M tokens con caché KV `kv8` en las capas QSA.
- Capacidad de razonamiento y código implícita en el modelo base (no se detallan capacidades específicas de tool calling, agentes o matemáticas en la información disponible).
- Idiomas: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local en MacBook Pro de 32 GB: el pack cabe en ~21.7 GB de pesos mapeados más ~2 GB de estado GPU a 64K–128K de contexto, permitiendo un asistente multimodal privado sin conexión a la nube.
- Análisis de documentos largos y repositorios de código: con contexto nativo de hasta 1M tokens en Mac Studio de 96 GB, se pueden procesar libros completos o bases de código extensas en una sola pasada sin troceado.
- Atención al cliente automatizada multi-turno: la plantilla de chat y el soporte de contexto largo permiten mantener conversaciones extensas con historial completo; la decodificación especulativa a 237.8 tok/s reduce la latencia percibida.
- Procesamiento de imágenes con consulta textual: la torre de visión integrada permite describir, clasificar o extraer información de imágenes en pipelines de documentación o accesibilidad.
- Servidor OpenAI-compatible en red local: DankAttn expone un servidor compatible con la API de OpenAI (`dankattn run qwen4-35b`), útil para integrar el modelo en herramientas de desarrollo internas.
- Generación de código asistida en el editor: el modelo base Qwen4-35B-A3B está orientado a código y la inferencia local con baja latencia (~124 tok/s en decodificación plana) permite autocompletado y revisión de código sin enviar datos a terceros.
- Investigación en cuantización y decodificación especulativa: el pack incluye métricas de determinismo y bit-exactitud, y los drafters configurables (`DANKATTN_DRAFTER=auto|dflash2|mtp|none`) permiten experimentar con estrategias de especulación.

## Benchmarks y rendimiento

Medidos en M5 Ultra 96 GB, protocolo v0.3, medianas sobre 110 prompts de SPEED-Bench a T=1.0, una petición a la vez:

| Carga de trabajo | Resultado | Notas |
|---|---|---|
| Decodificación especulativa (DFlash2 + lookup 3-gram) | 237.8 tok/s | 2.75 tokens por ronda de verificación; 110/110 idénticos a decodificación plana |
| Decodificación plana | 123.8 tok/s | 122.5 a 1K de contexto, 112.0 a 100K |
| Prefill 8K / 32K / 100K | 8,193 / 7,993 / 7,518 tok/s | |
| 2 / 4 / 8 flujos concurrentes (agregado) | 225.8 / 220.4 / 211.9 tok/s | Un solo slot de decodificación; los flujos se encolan |
| Contexto nativo 1M (`cap=1,048,576` + 4 × 32K lanes) | ~48 GiB cableados totales | `DANKATTN_KV8=1`; ~38 GiB libres en Mac Studio de 96 GB |

Calidad frente a referencia BF16: KL media 0.065 en 5 × 512 tokens de documentos y código (acuerdo top-1 90.7%); KL media 0.0986 y top-1 87.4% en wikitext-2 completo (24 × 512).

## Requisitos de hardware

- Memoria unificada: ~21.7 GB de pesos mapeados más ~2 GB de estado GPU a 64K–128K de contexto; cabe en un MacBook Pro de 32 GB con `wired_limit_mb=0`.
- Contexto de 1M nativo: ~48.3 GiB cableados totales en un Mac Studio de 96 GB con 4 carriles de 32K.
- Almacenamiento: ~33.0 GB en SSD local (~20.6 GB de tronco + MTP + draft head + DFlash2 + 471 MB de visión + 11.9 GiB de `ngram.bin`).
- GPU: exclusivamente Apple Silicon con Metal 4 / `MetalPerformancePrimitives` (probado en M5 MacBook Pro 32 GB y M5 Ultra Mac Studio 96 GB). No hay soporte documentado para GPUs NVIDIA ni AMD.
- Despliegue: motor DankAttn v2026.12.06+ (`dankattn pull qwen4-35b`, `dankattn run qwen4-35b`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (237.8 tok/s con especulación, prefill de ~8K tok/s).
- Alternativa para 64/96 GB: existe el pack W8 (`Dankpaws/Qwen4-35B-A3B-DankAttn-w8`, 37.8 GB mapeados) con KL 2.6× menor (0.0254, top-1 93.4%).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DankAttn-w4g64 (este) | 35B totales / 3B activos (MoE) | Hasta 1M en 96 GB; 64K–128K en 32 GB | KL 0.065 (docs+código), 237.8 tok/s especulativo en M5 Ultra | Apache 2.0 | Pack DankAttn para Apple Silicon |
| Qwen4-35B-A3B-DankAttn-w8 | 35B totales / 3B activos | Igual que w4g64 | KL 0.0254, top-1 93.4% (2.6× mejor que w4g64) | Apache 2.0 | 37.8 GB mapeados; requiere 64/96 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Referencia f32/BF16 | Apache 2.0 | Pesos originales; requiere mucha más memoria |

No se dispone de datos de benchmarks del modelo base ni de otros packs comparables en la información proporcionada.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon con Metal 4: no funciona en GPUs NVIDIA, AMD ni CPU genéricas; requiere DankAttn v2026.12.06+ (las versiones anteriores ignoran `vision/` y solo procesan texto).
- La cuantización W4 introduce degradación medible: KL media 0.065–0.0986 y top-1 del 87.4–90.7% frente a BF16; para tareas sensibles a precisión se recomienda el pack W8.
- El pack W4 está calibrado para caber en 32 GB; en contextos superiores a ~128K se necesita hardware de 64/96 GB.
- Riesgo de alucinación y sesgos del modelo base no documentados en la información disponible.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe más allá de la del modelo base.
- Licencia Apache 2.0 heredada del modelo base; el motor DankAttn es MIT. No se documentan restricciones adicionales de uso comercial.
- La tabla PLE de 20.5B parámetros reside en SSD (11.9 GiB) con caché en RAM; el rendimiento puede degradarse con almacenamiento lento.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta: es un pack reciente con poca validación comunitaria.
- No se documentan capacidades de tool calling, agentes o matemáticas, por lo que su idoneidad en esos escenarios no está verificada.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/Dankpaws/Qwen4-35B-A3B-DankAttn-w4g64
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack W8 alternativo: https://huggingface.co/Dankpaws/Qwen4-35B-A3B-DankAttn-w8
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor DankAttn (GitHub): https://github.com/Dankpaws/DankAttn
- Benchmarks con logs crudos: https://bench.dankpaws.com/

# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.87bpw

## Resumen

NemoChonk Nano 95B GSQ-RCO EXL3 1.87 bpw es una cuantización de precisión mixta del modelo mixto MoE NemoChonk Nano 95B de Mistral, publicada por abliter8-ai el 24 de diciembre de 2026. El modelo base dispone de 95.200 millones de parámetros totales, de los que se activan aproximadamente 6.700 millones por token, y combina entrada de texto e imagen con una ventana de contexto de 1.048.576 tokens (1 M).

La cuantización utiliza el formato EXL3 de ExLlamaV3 y aplica un pase de sensibilidad GSQ-RCO con tasas de bits no uniformes: cola de expertos enrutados a 1,0 y 1,5 bpw, tronco denso protegido a 4-6 bpw, cabeza `lm_head` a 6,0 bpw y embeddings en BF16 sin cuantizar, con una media global de 1,8747 bpw. El repositorio ocupa 25,13 GiB repartidos en 11 archivos grandes, lo que lo hace viable en GPUs NVIDIA de 16 y 24 GiB de VRAM.

Su relevancia radica en que permite ejecutar un modelo de 95B con 512 expertos enrutados por capa (10 seleccionados por token más un experto compartido) en consumo, incorporando además una cabeza MTP propia (`s125`, overlay BF16 de 147,04 MiB) para decodificación especulativa. La evaluación en vivo (perplejidad, KLD de logits, código, tool calling y throughput) está pendiente: el autor marca el repositorio como `STAGED_UNEVALUATED`, con solo verificaciones estructurales y de integridad superadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas Mamba-2 y sparse attention; 512 expertos enrutados por capa (10 por token) + 1 experto compartido |
| Parametros totales | 95.200 millones (95B) |
| Parametros activos | aproximadamente 6.700 millones (A7B) por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 con GSQ-RCO de precisión mixta: media 1,8747 bpw; cola de expertos enrutados a 1,0/1,5 bpw, tronco denso a 4-6 bpw, `lm_head` a 6,0 bpw, embeddings en BF16 |
| Idiomas soportados | en, fr, de, zh (en la model card figuran también ar y tags de idioma) |
| Licencia | Mistral, `mistral-5-ecosystem-open-weight-license` |
| Formato de pesos | safetensors (EXL3), 11 archivos grandes, 25,13 GiB en total (26.987.327.180 bytes); overlay MTP BF16 incluido |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido de Mistral con 95.200 millones de parámetros y activación de unos 6.700 millones por token. Cada capa de expertos contiene 512 expertos enrutados, de los que se seleccionan 10 por token más un experto compartido. Además de proyecciones de atención dispersa y FFN densas, incorpora capas Mamba-2 y proyecciones latentes; el modelo acepta texto e imagen como entrada. El checkpoint original de Mistral incluye su propia cabeza de predicción multi-token (MTP) que borra 3 tokens por delante.

Esta cuantización se compila desde cero a partir del checkpoint BF16/MXFP4 `mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF`, derivado a su vez de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Mediante un pase de sensibilidad GSQ-RCO que combina importancia de enrutamiento entre dominios con profundidad de capa, se asignan tasas de bits por tensor: las 28.984 matrices presupuestadas pasan la verificación de bitrate, el 14% más frío de expertos enrutados baja a 1,0 bpw (16 palabras de trellis por tile), el 86% superior queda idéntico a la variante de 1,94 bpw, las 312 proyecciones densas del tronco se mantienen a 4-6 bpw y `lm_head` a 6,0 bpw. Se incluye una cabeza MTP propia, `s125`, entrenada para borrar hasta 5 tokens, en un overlay BF16 de 147,04 MiB; alternativamente puede usarse el drafter independiente DFlash2. No hay datos sobre dataset de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto e inferencia multimodal de imagen y texto.
- Razonamiento, código y matemáticas en el modelo base (sin mediciones publicadas en esta cuantización).
- Soporte de decodificación especulativa mediante cabeza MTP integrada (`s125`, hasta 5 tokens) y drafter opcional DFlash2.
- Capacidad multilingüe en inglés, francés, alemán y chino, más árabe según los tags.
- Contexto largo de 1.048.576 tokens, adecuado para documentos extensos y conversaciones de muchas vueltas.
- Tool calling y uso en agentes: la model card remite a `AGENTS.md` para la configuración; no se han verificado mediciones de tool calling para esta variante.

## Casos de uso

- Despliegue local en GPU de consumo: con 25,13 GiB de pesos cuantizados a 1,87 bpw, el modelo puede cargarse en GPUs de 24 GiB (por ejemplo, RTX 4090 con margen para el contexto) y acercarse a GPUs de 16 GiB con contextos cortos, usando ExLlamaV3.
- Procesamiento de documentos extensos: la ventana de 1 M tokens permite analizar contratos, informes o bases de código completas sin trocear, con perplejidad pendiente de medir.
- Atención al cliente multi-turno: conversaciones largas con historial extenso aprovechando el contexto de un millón de tokens y el bajo coste de memoria del MoE activando 6,7B parámetros.
- Procesamiento de imágenes y texto combinados: transcripción de documentos escaneados, descripción de capturas o extracción de datos de formularios mediante el pipeline `image-text-to-text`.
- Generación y revisión de código asistida: integración en IDE o pipelines de revisión si las mediciones futuras de coding confirman calidad; la cabeza MTP reduce la latencia por token.
- Servidores con GPU AMD ROCm: los tags incluyen `amd-rocm` y `gufo`, aunque ExLlamaV3 está orientado a NVIDIA; la compatibilidad debe verificarse.
- Evaluación comparativa de cuantizaciones: sirve como caso experimental del límite inferior de EXL3 (1,0 bpw en la cola de expertos) frente a las variantes de 1,94, 2,18 y 3,16 bpw.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente el estado `STAGED_UNEVALUATED`: las verificaciones estructurales, de bitrate por tensor (28.984/28.984 matrices), del codebook `mul1`, del overlay `s125` y de `SHA256SUMS` han pasado, pero la perplejidad en vivo, el KLD de logits, las pruebas de código, tool calling y throughput frente a las variantes de 2,18 bpw y 1,94 bpw están pendientes.

## Requisitos de hardware

- Pesos: 25,13 GiB en 11 archivos; embebidos en BF16 y `lm_head` a 6,0 bpw suman 0,563 GiB solo la cabeza.
- VRAM estimada: alrededor de 25-26 GiB de pesos; con caché KV para contexto corto encaja en 32 GiB. Los tags del repositorio apuntan a 24 GiB y 16 GiB de VRAM como objetivos, pero no hay mediciones registradas.
- GPU recomendadas: NVIDIA con ExLlamaV3; RTX 4090 (24 GiB) como objetivo principal, A100/H100 para contexto largo sin penalizaciones de memoria.
- Cabe en GPU de consumo: sí, con matices; en 24 GiB con contextos moderados y en 16 GiB solo con contexto reducido (no confirmado por mediciones).
- Opciones de despliegue: ExLlamaV3/EXL3 (formato nativo), TabbyAPI y otros servidores que soporten EXLlamaV3; llama.cpp y Ollama no soportan EXL3 directamente; los tags mencionan `gufo` y `amd-rocm` como vías alternativas no detalladas.
- Latencia y throughput: sin datos; la decodificación especulativa con `s125` (hasta 5 tokens) o DFlash2 debería reducirlas, pendiente de medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B GSQ-RCO EXL3 1.87 bpw | 95B totales / 6,7B activos | 1.048.576 | EXL3 1,8747 bpw | Mistral ecosystem open weight | `STAGED_UNEVALUATED` |
| NemoChonk Nano 95B A7B GSQ-RCO EXL3 1.94 bpw | 95B / 6,7B | 1.048.576 | EXL3 1,94 bpw | Mistral ecosystem open weight | Benchmarkeado en pasada anterior |
| NemoChonk Nano 95B A7B GSQ-RCO EXL3 2.18 bpw | 95B / 6,7B | 1.048.576 | EXL3 2,18 bpw | Mistral ecosystem open weight | Recomendado por el autor como build benchmarkeado |
| NemoChonk Nano 95B A7B GSQ-RCO EXL3 3.16 bpw | 95B / 6,7B | 1.048.576 | EXL3 3,16 bpw | Mistral ecosystem open weight | Disponible, más memoria |
| NemoChonk Nano 95B A7B DFlash2 EXL3 8 bpw | 95B / 6,7B + drafter | 1.048.576 | EXL3 8 bpw + DFlash2 | Mistral ecosystem open weight | Disponible |
| Modelo base `mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF` | 95B / 6,7B | 1.048.576 | BF16/MXFP4 | Según modelo base | No disponible |

No se han proporcionado datos de rendimiento comparativo entre variantes.

## Limitaciones y advertencias

- Estado `STAGED_UNEVALUATED`: no hay perplejidad, KLD, pruebas de código, tool calling ni throughput medidos para esta variante; las capacidades se heredan de la model card anterior.
- La cuantización a 1,0 bpw en el 14% más frío de expertos puede degradar la calidad en dominios raros; el propio autor recomienda empezar por 2,18 bpw si se necesita un build benchmarkeado.
- Riesgo de alucinación presente como en cualquier LLM, probablemente incrementado por la cuantización extrema; no hay mediciones de calibración.
- Sesgos: no hay información sobre sesgos evaluados; los datos de entrenamiento del modelo base no están documentados aquí.
- Idiomas: la model card lista en, fr, de, zh y los tags incluyen ar, pero la cobertura efectiva y la calidad multilingüe no están verificadas.
- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia "other", no estándar; revisar `LICENSE.md` antes de uso comercial y respetar las condiciones del ecosistema Mistral.
- El recuento de parámetros no está verificado, y las cifras de VRAM de los tags (16/24 GiB) son objetivos del autor, no mediciones.
- Dependencia fuerte de ExLlamaV3/EXL3: no es portable a motores GGUF o llama.cpp sin reconversión.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.87bpw
- Modelo base derivado: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Modelo original Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revisión específica del original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0
- Variante 1.94 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.94bpw
- Variante 2.18 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Variante 3.16 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw
- Variante DFlash2 8 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Drafter DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Repositorio GitHub de cuantización y script MTP: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Árbol de archivos de esta revisión: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.87bpw/tree/6ffec1f5684c52ced30f85cfa96281e684d9d9e0
- Referencias arXiv citadas en los tags: arxiv:2406.11235, arxiv:2604.18556, arxiv:2605.00649 (contenido no analizado en esta ficha)

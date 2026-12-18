# mrsirg97-rgb/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview (GGUF for `libosmos`) es una conversión a GGUF v3 sin pérdida del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario `mrsirg97-rgb`. El modelo base es un Mixture-of-Experts (MoE) de 95.000 millones de parámetros totales y 7.000 millones activos, con arquitectura `mistral5`, ventana de contexto de 1M de tokens y capacidad de visión mediante un proyector Pixtral de 30 capas. Esta conversión añade un overlay opcional `Q8_0` para las capas densas y un proyector multimodal (`mmproj`) en BF16, pensados para el runtime `libosmos` v0.32.0 o superior.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 95B con contexto de 1M y visión en hardware de consumo de gama alta (AMD Strix Halo de 128 GB) manteniendo residencia completa en GPU. El repositorio ocupa 65,0 GB y se distribuye en cuatro shards GGUF de 54,50 GiB más dos ficheros auxiliares. La licencia es `mistral-5-ecosystem-open-weight-license`, que impone restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`general.architecture = "mistral5"`) |
| Parametros totales | 95B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | 7B (según el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (atención y compartidos), BF16 (GDP, densas, latentes, `lm_head`); overlay opcional `Q8_0` para 219 tensores densos |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiqueta `license: other`) |
| Formato de pesos | GGUF v3 (4 shards) + overlay `Q8_0` + `mmproj` BF16 |
| Tokenizer | Tekken v15 |
| Vision | Proyector Pixtral 30L nativo (`mmproj-m5-nano-bf16.gguf`, 3,11 GiB) |
| Drafter MTP | Incluido en línea (MoE MTP drafter) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE de tipo transformer con 95B de parámetros totales y 7B activos por token, bajo la arquitectura identificada como `mistral5`. Los expertos enrutados se almacenan en MXFP4 y las capas de atención y compartidas en MXFP8, mientras que las capas GDP (gated dense projection), densas, latentes y `lm_head` permanecen en BF16. La conversión GGUF v3 es sin pérdida respecto a los pesos originales e incluye un drafter MTP (multi-token prediction) de tipo MoE embebido, lo que habilita decodificación especulativa nativa. El tokenizer es Tekken v15.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable de esta distribución es el overlay opcional `Q8_0` sobre 219 tensores densos (embeddings de tokens, routers, indexadores DSA, convoluciones GDP y `lm_head`), que reduce el VRAM a 1M de contexto en 3,71 GiB y mejora la decodificación un 38% en modo plano y entre un 18% y un 28% en modo drafted, manteniendo los norms, biases y gates en precisión completa. El proyector de visión es un Pixtral de 30 capas en BF16.

## Capacidades

- Generación de texto y razonamiento con ventana de contexto de 1M de tokens.
- Generación de código: 160/164 en HumanEval-164 con overlay `Q8_0` y 158/164 sin él.
- Razonamiento matemático: 97/100 en GSM8K-100 en ambas variantes.
- Visión: soporte multimodal mediante el proyector Pixtral 30L (`--vision` en `libosmos`).
- Decodificación especulativa nativa mediante drafter MTP MoE embebido.
- Modo drafted con escalado de streams (`S=1/2/4/8`), alcanzando 124,7 tok/s con `S=8` en Strix Halo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados.

## Casos de uso

- Análisis de repositorios completos: con 1M de tokens de contexto, el modelo puede ingerir un codebase entero y responder preguntas de arquitectura o refactorización sin trocear el contexto. Adecuado por la ventana de 1M y el rendimiento en HumanEval (97,6%).
- Asistente de código en IDE local: integrado vía `libosmos` en una estación con Strix Halo de 128 GB, ofrece 53,5 tok/s en modo drafted y 32,4 tok/s en plano, suficiente para autocompletado y chat interactivo sin depender de la nube.
- Procesamiento de documentos extensos con visión: el proyector Pixtral permite extraer información de PDFs escaneados, informes o planos junto con texto largo en una sola pasada de hasta 1M de tokens.
- Razonamiento matemático y verificación de cálculos: con 97/100 en GSM8K-100, es utilizable para tutoría o validación de problemas aritméticos en pipelines internos.
- Investigación sobre decodificación especulativa: el drafter MTP embebido y el escalado de streams (`S=1..8`) lo convierten en banco de pruebas para estudiar el trade-off entre throughput y calidad (0 diferencias de tokens entre plano y drafted).
- Despliegue on-premise con requisitos de privacidad: al caber completamente en GPU con el overlay `Q8_0` (60,27 GiB), permite ejecutar un MoE de 95B sin salida de datos a servicios externos.
- Evaluación comparativa de cuantizaciones: el par lossless vs. overlay `Q8_0` permite medir el impacto de la cuantización densa en calidad (160 vs. 158 en HumanEval) y en rendimiento.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en AMD Strix Halo 128 GB (`gfx1151`, `libosmos v0.32.0`), con residencia completa a 1M de contexto (60,27 GiB con overlay `Q8_0`, 63,98 GiB lossless, 0 diferencias de tokens entre plano y drafted):

| Variante | HumanEval-164 | GSM8K-100 | Decode sesión (drafted / plano) | Decode `S=1/2/4/8` drafted | Prefill 4K / 128K / 512K / 1M | Decode plano 4K / 128K / 512K / 1M |
|---|---:|---:|---:|---:|---:|---:|
| Lossless + overlay `Q8_0` | 160/164 (97,6%) | 97/100 (97,0%) | 53,5 / 32,4 tok/s | 46,7 / 74,6 / 95,3 / 124,7 tok/s | 1.361 / 1.208 / 886 / 650 tok/s | 32,7 / 30,5 / 27,6 / 24,6 tok/s |
| Lossless | 158/164 (96,3%) | 97/100 (97,0%) | 44,8 / 23,6 tok/s | 36,6 / 58,5 / 83,1 / 106,1 tok/s | 1.318 / 1.178 / 872 tok/s | 23,6 / 22,5 / 20,9 tok/s |

No se han publicado resultados de benchmarks adicionales (MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 63,98 GiB en modo lossless a 1M de contexto; 60,27 GiB con overlay `Q8_0` (ahorro de 3,71 GiB). El repositorio completo ocupa 65,0 GB.
- GPU recomendadas: AMD Strix Halo con 128 GB de memoria unificada es la plataforma de referencia medida. No hay datos publicados para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer convencionales; requiere hardware con al menos ~64 GB de memoria accesible por GPU, como Strix Halo 128 GB o configuraciones multi-GPU.
- Despliegue: runtime `libosmos` v0.32.0 o superior, con soporte para `--overlay` (`--q8-dense`) y `--vision`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.361 tok/s a 4K y 650 tok/s a 1M (con overlay); decode plano de 32,7 tok/s a 4K y 24,6 tok/s a 1M; decode drafted de 46,7 tok/s (`S=1`) a 124,7 tok/s (`S=8`).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base pertenece a la familia `mistral5` de Mistral AI, pero no se han facilitado especificaciones ni benchmarks de alternativas de la misma categoría (MoE ~95B con contexto de 1M y visión).

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license`: restringe el uso comercial; es necesario revisar `LICENSE.md` antes de desplegar en producción.
- El recuento de parámetros (95B totales / 7B activos) procede del nombre del modelo y no está verificado; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- Los benchmarks publicados se limitan a HumanEval-164 y GSM8K-100 en una única plataforma (AMD Strix Halo); no hay datos de MMLU, razonamiento multilingüe ni evaluación de visión.
- Los idiomas soportados no están declarados; no se garantiza cobertura multilingüe.
- El soporte de tool calling y de agentes no está documentado en la información disponible.
- Riesgo de alucinación y sesgos: no hay información publicada al respecto.
- La distribución depende del runtime `libosmos` (v0.32.0+); no se documenta compatibilidad con otros motores de inferencia GGUF.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente y sin validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mrsirg97-rgb/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime `libosmos`: https://github.com/mrsirg97-rgb/libosmos
- Script de conversión: https://github.com/mrsirg97-rgb/libosmos/blob/main/tools/convert/m5_gguf.py
- Licencia: `LICENSE.md` en el repositorio del modelo base

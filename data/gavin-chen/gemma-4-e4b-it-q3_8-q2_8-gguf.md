# Gavin-chen/gemma-4-E4B-it-Q3_8-Q2_8-GGUF

## Resumen

`Gavin-chen/gemma-4-E4B-it-Q3_8-Q2_8-GGUF` es un repositorio de checkpoints GGUF pre-cuantizados de Gemma 4 E4B Instruct, derivados directamente del BF16 nativo de `unsloth/gemma-4-E4B-it-GGUF` (14,02 GiB) usando la matriz de importancia de Unsloth (`imatrix_unsloth.gguf_file`). El autor, Gavin-chen, aplica una familia propia de cuantización asimétrica de microbloques con espejo de codebook (nomenclatura `Q3_8`, `Q3_16`, `Q2_8`, `Q2_16`, con `QK = 256` y diseño 2x SoA alineado a 2 bytes), sin dependencias de kernels `IQ`.

El interés práctico de esta publicación es la reducción agresiva de tamaño: el variant más pequeño (`Q2_16`) ocupa 3,46 GiB, frente a los 14,02 GiB del BF16 original, permitiendo inferencia en GPU de consumo de 8 GB como una RTX 4060. Según los datos de la model card, el formato `Q3_16` logra en esa GPU 4.465,3 t/s en prefill (`pp512`) y 72,43 t/s en decode (`tg128`), cifras superiores a la referencia `UD-Q3_K_XL` de Unsloth (3.734,5 / 57,61 t/s) con un tamaño casi idéntico.

El repositorio incluye 7.518.069.290 parámetros en los metadatos del Hub y un tamaño total de 16,9 GB, y requiere un fork específico de `llama.cpp` (`Gavin0725/llama.cpp-q3_8`) para cargar los formatos `Q3_8`/`Q3_16`/`Q2_8`/`Q2_16`, ya que el `llama.cpp` upstream todavía no los soporta de forma nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Per-Layer Embeddings (PLE) de Gemma 4 E4B (derivado de la familia Gemma 4); cuantizacion micro-bloque asimetrica con codebook espejo (`QK = 256`, 2x SoA) |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_8, Q3_16, Q2_8, Q2_16 (cuantizacion propia del autor); referencia comparada con Q6_K, UD-Q3_K_XL, UD-Q2_K_XL y UD-IQ2_M de Unsloth |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con fork `llama.cpp-q3_8`; etiquetado como `endpoints_compatible`) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 E4B Instruct, un transformer de la familia Gemma 4 con una característica distintiva: bloques de Per-Layer Embeddings (PLE) de gran tamaño, donde `per_layer_token_embd.weight` ocupa 2.205 MiB y `token_embd.weight` 525 MiB en BF16. La model card indica que estos dos tensores representan aproximadamente el 60% del tamaño del fichero cuando se cuantiza con `llama-quantize` por defecto y se mantienen en `Q6_K`, dejando solo 1.548 MiB para los 308 pesos del núcleo Transformer.

El proceso de cuantización de Gavin-chen parte de BF16 nativo y aplica una matriz de importancia de Unsloth (`imatrix_unsloth.gguf_file`) sobre una familia de cuatro niveles (`Q3_8`, `Q3_16`, `Q2_8`, `Q2_16`) definida como cuantización de micro-bloques asimétrica con codebook espejo y sesgo cero, con `QK = 256`, layout 2x SoA alineado a 2 bytes y precisión mixta estática por defecto, sin dependencias de kernels `IQ`. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO: esos detalles corresponden al modelo base y no aparecen en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés: la model card describe el modelo como `conversational` y el smoke test del autor se ejecuta con `llama-cli -cnv`.
- Inferencia sobre el modelo base Gemma 4 E4B Instruct: razonamiento, código, matemáticas y multimodalidad dependen de las capacidades del modelo base, que no están documentadas en esta información y por tanto no se pueden confirmar aquí.
- Ejecución con cuantización muy agresiva (Q3/Q2) manteniendo alineación Top-1 con `Q6_K` de entre el 55,50% y el 77,50% según el variant (datos del autor).
- Compatibilidad con endpoints: el repositorio está etiquetado como `endpoints_compatible`.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, visión ni audio en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: con 4,42 GiB (`Q3_8`) o 3,56 GiB (`Q2_8`) cabe en una RTX 4060 de 8 GB y deja margen para el contexto KV, permitiendo ejecutar un modelo de ~7,5B parámetros en hardware doméstico.
- Prototipado de asistentes conversacionales en local: el formato está orientado a chat (`-cnv`) y la licencia Apache 2.0 facilita pruebas sin restricciones de uso comercial derivadas de la cuantización.
- Evaluación comparativa de esquemas de cuantización: el repositorio incluye métricas de RMS Δp y Top-1 frente a `Q6_K`, útil para investigadores que quieran estudiar el impacto de la compresión en modelos con PLE grandes.
- Despliegue en entornos sin soporte de kernels `IQ`: al no depender de kernels `IQ`, los formatos son adecuados para backends o hardware donde esos kernels no están disponibles o son lentos.
- Servicio en CPU o GPU modestas: las cifras de `pp512` y `tg128` en RTX 4060 (entre 4.046 y 4.502 t/s en prefill y 64,6 a 75,5 t/s en decode) orientan el dimensionamiento para aplicaciones de baja latencia por petición.
- Integración con `llama.cpp` en pipelines de CI: el repositorio incluye `BENCHMARK_REPORT.md` y un script reproducible de compilación con CMake/Ninja, útil para validar regresiones de precisión tras cambios en la cuantización.

## Benchmarks y rendimiento

Datos de la model card, evaluados en RTX 4060 de 8 GB sobre WikiText-2 alineado a chat (30c), comparados con `gemma-4-E4B-it-Q6_K.gguf` (6,59 GiB, PPL alineada = 56,95):

| Variante | Tamaño | RMS Δp vs Q6_K | Same Top-1 vs Q6_K | pp512 (t/s) | tg128 (t/s) | Smoke test |
|---|---:|---:|---:|---:|---:|---|
| `gemma-4-E4B-it-Q3_8.gguf` | 4,42 GiB | 14,44% | 77,50% | 4.114,5 | 66,92 | PASS |
| `gemma-4-E4B-it-Q3_16.gguf` | 4,28 GiB | 15,91% | 73,74% | 4.465,3 | 72,43 | PASS |
| Unsloth `UD-Q3_K_XL` (referencia) | 4,26 GiB | 11,25% | 81,83% | 3.734,5 | 57,61 | no disponible |
| `gemma-4-E4B-it-Q2_8.gguf` | 3,56 GiB | 24,17% | 60,01% | 4.046,6 | 75,54 | PASS |
| Unsloth `UD-Q2_K_XL` (referencia) | 3,48 GiB | 19,61% | 68,38% | 3.729,4 | 63,36 | no disponible |
| `gemma-4-E4B-it-Q2_16.gguf` | 3,46 GiB | 27,18% | 55,50% | 4.502,8 | 64,63 | ver nota |
| Unsloth `UD-IQ2_M` (referencia) | 3,29 GiB | 20,82% | 65,97% | 3.393,0 | 59,53 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor señala que el smoke test de `Q2_16` tiene una nota asociada que no se detalla en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 4,42 GiB (`Q3_8`), 4,28 GiB (`Q3_16`), 3,56 GiB (`Q2_8`) y 3,46 GiB (`Q2_16`) solo para pesos; hay que añadir la caché KV del contexto elegido.
- GPU recomendadas: las pruebas del autor se realizan en una RTX 4060 de 8 GB, donde los cuatro formatos caben con margen para contexto. No hay mediciones publicadas en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: sí, al menos en RTX 4060 de 8 GB; por tamaño de pesos, también en tarjetas de 6 GB y superiores, aunque no se documenta su comportamiento exacto.
- Opciones de despliegue: requiere el fork `Gavin0725/llama.cpp-q3_8` compilado con CMake/Ninja (`-DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=native -DGGML_NATIVE=ON`); el repositorio está etiquetado como `endpoints_compatible`. No se confirma compatibilidad con vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: en RTX 4060, entre 4.046,6 y 4.502,8 t/s en prefill (`pp512`) y entre 64,63 y 75,54 t/s en decode (`tg128`) según el variant.

## Comparativa con modelos similares

| Modelo | Tamaño | Licencia | Rendimiento relativo (Top-1 vs Q6_K) | Confirmación de funcionamiento |
|---|---:|---|---:|---|
| `Q3_8` (este repo) | 4,42 GiB | apache-2.0 | 77,50% | Sí (smoke test PASS) |
| `Q3_16` (este repo) | 4,28 GiB | apache-2.0 | 73,74% | Sí (smoke test PASS) |
| `Q2_8` (este repo) | 3,56 GiB | apache-2.0 | 60,01% | Sí (smoke test PASS) |
| `Q2_16` (este repo) | 3,46 GiB | apache-2.0 | 55,50% | Nota no detallada |
| Unsloth `UD-Q3_K_XL` | 4,26 GiB | apache-2.0 (heredada) | 81,83% | no disponible |
| Unsloth `UD-Q2_K_XL` | 3,48 GiB | apache-2.0 (heredada) | 68,38% | no disponible |
| Unsloth `UD-IQ2_M` | 3,29 GiB | apache-2.0 (heredada) | 65,97% | no disponible |

No se dispone de datos para comparar con otros modelos base de tamaño similar fuera de la familia Gemma 4 E4B.

## Limitaciones y advertencias

- Compatibilidad restringida: los formatos `Q3_8`, `Q3_16`, `Q2_8` y `Q2_16` solo se cargan con el fork `Gavin0725/llama.cpp-q3_8`; el `llama.cpp` upstream no los soporta de forma nativa (RFC y PR abiertos pero no mergeados según la model card).
- Pérdida de calidad significativa frente a `Q6_K`: entre 14,44% y 27,18% de RMS Δp y entre 22,5% y 44,5% de desacuerdo Top-1 según el variant. Los formatos Q2 son especialmente agresivos y no se recomiendan para tareas sensibles a la fidelidad.
- La cuantización con `llama-quantize` por defecto mantiene los embeddings PLE (60% del fichero) en `Q6_K`, dejando poco presupuesto para los pesos del núcleo Transformer; las referencias `UD-*` de Unsloth comprimen mejor esa parte y por eso obtienen mayor Top-1 a tamaño similar.
- No se documenta el datacard de seguridad, mitigaciones de sesgo ni tasas de alucinación; el modelo hereda las limitaciones del Instruct original sin información adicional.
- El modelo base pertenece a la familia Gemma de Google y puede estar sujeto a términos adicionales no reflejados en la licencia Apache 2.0 declarada en el repositorio; conviene verificar antes de un uso comercial.
- No se especifican idiomas soportados ni longitud de contexto; no se debe asumir cobertura multilingüe más allá de la del modelo base.
- No hay mediciones fuera de una RTX 4060 de 8 GB; el rendimiento en otras arquitecturas de GPU o en CPU no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Gavin-chen/gemma-4-E4B-it-Q3_8-Q2_8-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Fork de llama.cpp: https://github.com/Gavin0725/llama.cpp-q3_8
- Informe de benchmarks: https://github.com/Gavin0725/llama.cpp-q3_8/blob/master/BENCHMARK_REPORT.md
- RFC upstream: https://github.com/ggml-org/llama.cpp/discussions/35883
- PR upstream: https://github.com/ggml-org/llama.cpp/pull/35964

# jdendres93/SphereLUT-Qwen2.5

## Resumen

SphereLUT-Qwen2.5 es un conjunto de checkpoints pre-cuantizados en formato `.slm` v1 para el runtime SphereLUT, una implementación de inferencia de LLM nativa de retícula (lattice-native) que elimina la fase de dequantización tradicional. El autor es Jordan D. Endres (jdendres93), y los pesos derivan de los checkpoints base Qwen2.5-7B y Qwen2.5-3B (Qwen Team, Apache-2.0), nunca de las variantes Instruct. El proyecto no es un modelo nuevo entrenado desde cero, sino un pipeline de cuantización vectorial basado en retículas Kerdock K(4) y Dual-Bent, con un runtime en C++20 que se apoya en CUDA `sm_89` y AVX-512 de Zen 5, con fallback escalar portable.

El problema que aborda es el coste de memoria y el cuello de botella de dequantización en inferencia de LLM: en lugar de almacenar pesos en baja precisión y expandirlos en cada multiplicación, SphereLUT opera directamente sobre índices de codebook (lookup table), lo que reduce el ancho de banda de memoria y permite ejecutar un Qwen2.5-7B en unos 3,3-4,1 GiB de pesos. Los cinco checkpoints incluidos cubren un rango de 1,5625 a 2,5625 bits por dimensión (bpd) sobre el cuerpo del modelo, con codebooks `3x K(4)`, `4x K(4)`, `5x K(4)` y `8D-MS-128`.

La relevancia actual es doble: por un lado, demuestra cuantización extrema (por debajo de 3 bits por peso) manteniendo una identidad codiciosa exacta del 100% frente a FP32 en 128 de 128 tokens; por otro, introduce verificación SHA-256 embebida en cada fichero y pruebas formales en Lean 4.36.0, lo que aporta garantías de integridad poco habituales en el ecosistema de cuantización. El repositorio ocupa 2,0 GB y la licencia es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con cuantización vectorial por retícula Kerdock K(4) / Dual-Bent y runtime de dequantización nativa |
| Parámetros totales | 7B (Qwen2.5-7B) y 3B (Qwen2.5-3B) según checkpoint |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5; el runtime soporta `S=0` y `S=4096` en benchmarks) |
| Tipos de cuantización | `.slm` v1 con codebooks `3x K(4)` (1,5625 bpd), `4x K(4)` (2,0625 bpd), `5x K(4)` (2,5625 bpd) y `8D-MS-128` (2,0625 bpd); KV en fp16; head en `mips10` |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | `.slm` v1 (binario propio con cabecera SHA-256 embebida); no safetensors ni GGUF |

## Arquitectura y entrenamiento

Los checkpoints son Qwen2.5 (transformer decoder-only) cuantizados mediante un esquema de cuantización vectorial por retícula. El cuerpo del modelo se representa con codebooks Kerdock K(4) (retícula Nordstrom-Robinson) apilados en 3, 4 o 5 etapas, o con un codebook `8D-MS-128` de 8 dimensiones y 128 entradas. La cuantización se entrena con LDLQ-Anchored Direct E2E Group STE QAT sobre 4,19 millones de tokens con fuga cero (0 solapamientos de 32 tokens con el test de WikiText-2, la validación de C4 y `S=4096`). El `lm_head` usa índices MIPS `OptLR32 1.0b` y el KV lleva metadatos de histograma de codebook `kvhist20`.

La innovación técnica principal es la ausencia de dequantización: el runtime opera directamente sobre índices de lookup table, lo que evita expandir pesos a FP16/BF16 en cada multiplicación. El runtime está escrito en C++20 sin dependencia de Python en tiempo de ejecución (solo un wrapper fino para tokenización), con kernels CUDA para `sm_89` y rutas AVX-512 (`VPERMI2W`) para Zen 5, más un fallback escalar. Cada fichero incluye verificación SHA-256 de archivo completo, y el proyecto acompaña pruebas formales en Lean 4.36.0. La verificación reportada es de identidad codiciosa exacta 128/128 (100%) frente a PyTorch FP32 en vivo, con coseno 1,00000000 en CUDA `sm_89`.

## Capacidades

- Generación de texto autoregresiva por IDs de token o mediante wrapper de tokenizador (Qwen2.5-7B / 3B base).
- Razonamiento y conocimiento general heredados del checkpoint base Qwen2.5, sujetos a la degradación propia de la cuantización (Zero-Shot Avg entre 60,91% y 74,54% según checkpoint).
- Inferencia sin dequantización sobre índices de codebook, con verificación de integridad SHA-256 por fichero.
- Ejecución en CUDA `sm_89` (RTX 40xx, L4, L40S) y en CPU Zen 5 con AVX-512, más fallback escalar C++20.
- Modos de KV configurables (`fp16`) y head `mips10`; benchmarks con `S=0` y `S=4096`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidad multilingüe limitada a `en` según la model card, aunque el checkpoint base Qwen2.5 es multilingüe.

## Casos de uso

- Despliegue de un Qwen2.5-7B en GPUs de consumo: con 3,29-4,05 GiB de pesos, un checkpoint `4x K(4)` (3,67 GiB) cabe en una RTX 4070 Ti SUPER de 16 GB junto con KV en fp16 y deja margen para contexto; útil para prototipos locales sin servidor dedicado.
- Inferencia de alto throughput en servidores con L4/L40S (`sm_89`): los benchmarks reportan 249,24 tok/s a `S=0` y 201,16 tok/s a `S=4096` para el 7B `4x K(4)`, adecuado para servicios de generación con latencia ajustada.
- Evaluación de cuantización extrema en investigación: el conjunto de cinco checkpoints con distintos bpd (1,5625 a 2,5625) permite estudiar la curva calidad-compresión (WT2 Half de 11,09 a 7,23; ZS Avg de 60,91% a 74,54%) sobre un mismo modelo base.
- Verificación de integridad en pipelines regulados: la cabecera SHA-256 embebida y `SHA256SUMS.txt` permiten validar artefactos antes de cargarlos en producción, con `--verify-sha256` en el CLI.
- Ejecución en CPU Zen 5 sin GPU: con AVX-512 y 8 hilos, el 3B `8D-MS-128` alcanza 72,59 tok/s a `S=0` y 50,31 tok/s a `S=4096`, suficiente para asistentes locales en estaciones de trabajo.
- Investigación en runtimes alternativos: al ser un runtime C++20 sin dependencia de Python en ejecución, sirve como banco de pruebas para comparar kernels CUDA, AVX-512 y escalares sobre el mismo modelo cuantizado.
- Reproducibilidad de experimentos: los checkpoints están anclados a un DOI de Zenodo (`10.5281/zenodo.25168961`) y a pruebas Lean 4.36.0, lo que facilita la replicación en publicaciones.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (RTX 4070 Ti SUPER, 504 GB/s; Ryzen 7 9800X3D, 8T AVX-512; `--kv-mode fp16 --head-mode mips10`):

| Checkpoint | Base | Codebook | bpd | Tamaño | WT2 Half (c=2048) | ZS Avg | GPU tok/s (S=0 / 4K) | CPU 8T tok/s (S=0 / 4K) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `qwen25_7b_k4_3st_1.56b_qat.slm` | 7B | 3x K(4) | 1,5625 | 3,29 GiB | 11,0937 | 60,91% | 304,87 / 232,61 | 39,72 / 29,50 |
| `qwen25_7b_k4_4st_2.06b_qat.slm` | 7B | 4x K(4) | 2,0625 | 3,67 GiB | 8,2628 | 71,79% | 249,24 / 201,16 | 31,35 / 24,83 |
| `qwen25_7b_ms8d_2.06b_qat.slm` | 7B | 8D-MS-128 | 2,0625 | 3,67 GiB | 8,1449 | 71,71% | 238,77 / 193,32 | 32,25 / 25,35 |
| `qwen25_7b_k4_5st_2.56b_qat.slm` | 7B | 5x K(4) | 2,5625 | 4,05 GiB | 7,2325 | 74,54% | 215,21 / 178,02 | 25,94 / 21,34 |
| `qwen25_3b_ms8d_2.06b_qat.slm` | 3B | 8D-MS-128 | 2,0625 | 1,87 GiB | 10,6559 | 63,43% | 374,49 / 260,55 | 72,59 / 50,31 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible; la verificación de fidelidad reportada es de identidad codiciosa 128/128 (100%) frente a FP32 en CUDA `sm_89` con coseno 1,00000000.

## Requisitos de hardware

- VRAM estimada: entre 1,87 GiB (3B `8D-MS-128`) y 4,05 GiB (7B `5x K(4)`) solo para pesos; añadir KV en fp16 y buffers del runtime (no cuantificados en la información disponible).
- GPU recomendadas: cualquier `sm_89` (RTX 4070 Ti SUPER, RTX 4080/4090, L4, L40S). Los benchmarks se tomaron en una RTX 4070 Ti SUPER con 504 GB/s.
- Cabe en GPU de consumo: sí, todas las variantes caben en tarjetas de 8-16 GB; el 3B (`1,87 GiB`) cabe incluso en GPUs de 6-8 GB con contexto moderado.
- CPU: Zen 5 con AVX-512 (`VPERMI2W`) para la ruta rápida; fallback escalar C++20 portable en cualquier arquitectura.
- Opciones de despliegue: runtime propio `spherelut-cli` (C++20, CMake, sin Python en ejecución) y wrapper `scripts/run_prompt.py` para tokenización; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el 7B `4x K(4)` rinde 249,24 tok/s en GPU a `S=0` y 201,16 tok/s a `S=4096`; el 3B `8D-MS-128` alcanza 374,49 tok/s en GPU y 72,59 tok/s en CPU de 8 hilos a `S=0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SphereLUT-Qwen2.5 (este) | 3B / 7B | no disponible | `.slm` v1, 1,56-2,56 bpd, runtime propio | Apache-2.0 | Hugging Face + GitHub + Zenodo |
| Qwen2.5-7B (original) | 7B | 128K (según Qwen Team) | safetensors BF16 | Apache-2.0 | Hugging Face |
| Qwen2.5-3B (original) | 3B | 32K (según Qwen Team) | safetensors BF16 | Apache-2.0 | Hugging Face |
| Alternativas GGUF de Qwen2.5 (p. ej. Q4_K_M) | 3B / 7B | heredado | GGUF, ~4-5 bits/peso | Apache-2.0 | Hugging Face |

La comparación directa con alternativas GGUF no está disponible en la información proporcionada; los datos de contexto de Qwen2.5 original se citan de conocimiento general y deben verificarse en la model card de Qwen.

## Limitaciones y advertencias

- Solo se distribuyen checkpoints base, nunca Instruct: no están alineados para instrucciones ni diálogo; requieren fine-tuning o prompting adecuado.
- Idioma declarado `en`; el multilingüismo del Qwen2.5 base puede degradarse con la cuantización y no está evaluado.
- Degradación medible según bpd: el checkpoint de 1,5625 bpd baja a 60,91% Zero-Shot Avg frente a 74,54% del de 2,5625 bpd; elegir el checkpoint según la tolerancia a pérdida de calidad.
- Riesgo de alucinación inherente al modelo base; la cuantización extrema puede amplificarlo en dominios de baja frecuencia.
- El runtime es específico (C++20, CUDA `sm_89`, AVX-512): no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita la integración en stacks existentes.
- La licencia Apache-2.0 permite uso comercial, pero obliga a atribuir a Qwen Team y a citar el repositorio SphereLUT y el informe técnico `arXiv:2412.15115`.
- Los benchmarks son del autor y se tomaron en un único hardware (RTX 4070 Ti SUPER, Ryzen 7 9800X3D); no hay validación independiente en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la madurez y el soporte de la comunidad no están contrastados.

## Enlaces

- Hugging Face: https://huggingface.co/jdendres93/SphereLUT-Qwen2.5
- Repositorio del runtime: https://github.com/inSeas0n/SphereLUT
- DOI Zenodo v1.0.0: https://doi.org/10.5281/zenodo.25168961
- DOI Zenodo concepto: https://doi.org/10.5281/zenodo.25168960
- Benchmarks interactivos: https://jordanendres.com/spherelut
- ORCID del autor: https://orcid.org/0009-0007-1081-324X
- Informe técnico Qwen2.5: https://arxiv.org/abs/2412.15115
- Modelo base Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B

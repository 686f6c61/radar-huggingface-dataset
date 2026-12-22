# BobClawblaw/Qwen4-35B-A3B-FITQ2-3bpw-mixed

## Resumen

Qwen4-35B-A3B-FITQ2-3bpw-mixed es una cuantizacion de precision mixta del modelo oficial Qwen/Qwen4-35B-A3B, publicada por el usuario BobClawblaw. El checkpoint emplea el formato FITQ 2.0 (version `2.0-dev`), una retícula de 16 códigos (`fq1` a `fq8`) con tiles de 16x16 rotados mediante Hadamard, escalas de fila en FP32 y `a8_block_size = 128`. Los expertos enrutados se cuantizan a una media efectiva de 3,00 bits por peso (bpw), mientras que las proyecciones densas y `lm_head` se mantienen en `fq6` (6,00 bpw), lo que reduce el peso residente en GPU a 13,48 GiB en modo texto.

El modelo base es un MoE de 40 capas (30 Gated DeltaNet y 10 Qwen Sparse Attention) con 256 expertos enrutados y top-8 activos, experto compartido, hyper-connections, cabeza MTP en BF16 y una torre de visión Qwen-VL de 27 capas. El checkpoint está pensado para servir de forma nativa en TensorFold sobre Apple Silicon Metal (macOS arm64) y como banco de pruebas de cuantizacion mixta de seis códigos. Su principal atractivo es la huella de memoria reducida, aunque el rendimiento en decodificacion es muy bajo con el kernel de referencia actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), 256 expertos enrutados top-8, experto compartido, hyper-connections, torre de vision Qwen-VL de 27 capas |
| Parametros totales | 26.109.671.979 (segun metadatos del Hub) |
| Parametros activos | No disponible de forma explicita; el checkpoint menciona 1,86B en pesos densos + `lm_head` 100% activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 (`2.0-dev`): `fq2`, `fq2p5`, `fq3`, `fq3p5`, `fq4` en expertos enrutados (3,00 bpw efectivos) y `fq6` en proyecciones densas y `lm_head`; componentes no cuantizados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (16 shards + manifest, 59.112.707.853 bytes) |

## Arquitectura y entrenamiento

El modelo base combina capas Gated DeltaNet (una variante de atencion lineal/SSM) con capas Qwen Sparse Attention, dentro de un diseno MoE de 256 expertos enrutados con top-8 activos, experto compartido, hyper-connections y una cabeza MTP en BF16. La torre de vision Qwen-VL tiene 27 capas y las Per-Layer Embeddings (PLE) se mantienen en BF16 mapeadas desde el host. La cuantizacion FITQ 2.0 usa tiles de 16x16 con rotacion de Hadamard, escalas de fila FP32 y `a8_block_size = 128`.

Los 20.480 tensores de expertos enrutados se asignaron a cinco codigos FITQ (`fq2: 361`, `fq2p5: 3.474`, `fq3: 10.567`, `fq3p5: 5.126`, `fq4: 952`) mediante asignacion por Hessian, con busqueda LDLQ nativa en GPU Metal (`keep = 128`) sobre Hessians BF16 de SDPA causal en streaming, usando 64 x 512 = 32.768 tokens de calibracion multidominio con encogimiento Empirical Bayes. Las proyecciones densas (atencion, GDN, experto compartido y `lm_head`) se cuantizaron a `fq6`. Normas, routers, escalares de hyper-connection, `embed_tokens`, MTP, torre de vision y PLE permanecen en BF16. El SQNR medio por capa es de 18,21 dB en `down_proj` y 15,31 dB en `gate_up_proj`.

## Capacidades

- Generacion de texto conversacional en modo texto.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante la torre de vision Qwen-VL incluida en BF16.
- Razonamiento multietapa y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Cabeza MTP (multi-token prediction) incluida en BF16, orientada a decodificacion especulativa.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio local en Apple Silicon: el checkpoint esta disenado para servirse con TensorFold en macOS arm64 via Metal, exponiendo una API compatible con OpenAI; es adecuado para entornos de desarrollo y pruebas en equipos Apple con memoria unificada amplia.
- Validacion de cuantizacion mixta: sirve como banco de pruebas para evaluar el impacto de seis codigos FITQ (`fq2` a `fq6`) frente a BF16 y EXL3 4bpw en tareas de lenguaje y codigo.
- Investigacion sobre kernels Metal: al activar el kernel escalar `tf_metal_fitq2_dense_bf16`, permite medir el cuello de botella de las proyecciones densas cuantizadas y guiar optimizaciones SIMD o Metal 4 NAX.
- Evaluacion de modelos MoE con atencion hibrida: util para estudiar el comportamiento de Gated DeltaNet combinada con Qwen Sparse Attention en regimen de baja precision.
- Prototipado de pipelines multimodal en local: la torre de vision BF16 permite probar tareas image-text-to-text sin depender de servicios en la nube, siempre que se active `--vision`.
- Analisis de degradacion por cuantizacion: los datos de KL, Top-1/Top-5 y dPPL permiten comparar configuraciones de precision en dominios como codigo (`code_1024`) o matematicas (`gsm8k_1024`).

## Benchmarks y rendimiento

Evaluacion held-out en Apple M5 Ultra frente a referencia BF16 con SDPA causal en streaming, sobre cuatro suites (`multi_2048`, `wiki_2048`, `code_1024`, `gsm8k_1024`):

| Modelo | Pesos en GPU | Prefill | Decode | Avg KL | Avg Top-1 | Avg Top-5 | Avg dPPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 Reference | - | - | - | 0,00000 | 100,00% | 100,00% | 0,0000 |
| EXL3 4bpw (`v4b`) | 19,59 GiB | 209,98 tok/s | 30,63 tok/s | 0,03094 | 94,91% | 99,79% | -0,0165 |
| FITQ 2.0 4,0 bpw | 19,45 GiB | 345,29 tok/s | 28,78 tok/s | 0,03242 | 95,21% | 99,77% | -0,0095 |
| FITQ 2.0 3,0 bpw mixed (este repo) | 13,48 GiB | 24,85 tok/s | 1,62 tok/s | 0,06385 | 92,96% | 99,66% | +0,0241 |

Desglose por benchmark del checkpoint 3,0 bpw mixed:

| Benchmark | BF16 PPL | FITQ 2.0 PPL | dPPL | Forward KL | Reverse KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `multi_2048` | 5,6071 | 5,5452 | -0,0619 | 0,07353 | 0,07393 | 89,89% | 99,66% |
| `wiki_2048` | 5,6464 | 5,7383 | +0,0919 | 0,08492 | 0,08817 | 89,75% | 99,37% |
| `code_1024` | 2,3864 | 2,4112 | +0,0249 | 0,03642 | 0,03575 | 94,73% | 99,80% |
| `gsm8k_1024` | 1,3422 | 1,3838 | +0,0416 | 0,06054 | 0,05677 | 97,46% | 99,80% |

## Requisitos de hardware

- VRAM/peso residente en GPU en modo texto: 13,48 GiB (medido con `tf-qwen4-eval`).
- Huella en disco: 55,05 GiB (16 shards + manifest); el repositorio ocupa 59,1 GB.
- Componentes por tamano: expertos 11,38 GiB, core 1,34 GiB, nativo BF16 3,30 GiB, vision BF16 0,83 GiB, PLE BF16 38,15 GiB (mapeado desde el host).
- GPU recomendadas: Apple Silicon con Metal (macOS arm64), probado en Apple M5 Ultra. No se especifican GPUs NVIDIA o AMD en la informacion disponible.
- Cabe en GPU de consumo: no hay datos para RTX 4090 u otras; requiere memoria unificada suficiente para los 13,48 GiB residentes mas el PLE mapeado (38,15 GiB).
- Despliegue: TensorFold (rama `feat/fitq2-full-stack`) con `tensorfold-native serve`, API compatible con OpenAI. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill 24,85 tok/s y decode 1,62 tok/s con el kernel escalar `tf_metal_fitq2_dense_bf16` en M5 Ultra. El checkpoint hermano FITQ2-4bpw alcanza 345,29 tok/s de prefill y 28,78 tok/s de decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos en GPU | Prefill | Decode | Avg Top-1 | Licencia |
|---|---|---|---|---|---|---|---|
| FITQ 2.0 3,0 bpw mixed (este repo) | 26,1B (MoE) | No disponible | 13,48 GiB | 24,85 tok/s | 1,62 tok/s | 92,96% | apache-2.0 |
| FITQ 2.0 4,0 bpw (hermano) | 26,1B (MoE) | No disponible | 19,45 GiB | 345,29 tok/s | 28,78 tok/s | 95,21% | apache-2.0 |
| EXL3 4bpw (`v4b`, hermano) | 26,1B (MoE) | No disponible | 19,59 GiB | 209,98 tok/s | 30,63 tok/s | 94,91% | apache-2.0 |
| Qwen/Qwen4-35B-A3B (base BF16) | 26,1B (MoE) | No disponible | No disponible | No disponible | No disponible | 100,00% (referencia) | apache-2.0 |

## Limitaciones y advertencias

- Rendimiento muy bajo en decodificacion (1,62 tok/s) por el kernel escalar de referencia para proyecciones densas `fq6`; no es apto para serving interactivo en su estado actual.
- Mayor degradacion que las variantes de 4 bpw: Avg KL 0,06385 frente a 0,03242, y Avg Top-1 92,96% frente a 95,21%.
- Requiere TensorFold en una rama concreta (`feat/fitq2-full-stack`) y Apple Silicon Metal; no hay soporte documentado para otros backends.
- El PLE en BF16 ocupa 38,15 GiB mapeados desde el host, lo que exige memoria unificada amplia aunque no se cuente como peso residente en GPU.
- El checkpoint es experimental (version `2.0-dev`) y tiene 0 descargas y 0 likes en el Hub; no ha sido validado por terceros.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas; hereda los del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las herramientas de cuantizacion pueden tener condiciones adicionales no detalladas en la informacion disponible.
- La torre de vision solo se carga si se activa `--vision`; sin ella, el pipeline multimodal no funciona.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-FITQ2-3bpw-mixed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint hermano FITQ2-4bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-FITQ2-4bpw
- Checkpoint hermano EXL3-4bpw-v2: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2
- TensorFold (rama full stack): https://github.com/cantkow/TensorFold/tree/feat/fitq2-full-stack
- TensorFold (repositorio): https://github.com/cantkow/TensorFold

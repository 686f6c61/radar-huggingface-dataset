# JoaoZaokk/Nemotron-3.5-Bolt-74B-A9B-Less-Refusals

## Resumen

Nemotron-3.5-Bolt-74B-A9B-Less-Refusals es una variante modificada del modelo `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16` publicada por el usuario JoaoZaokk en Hugging Face. Se trata de un ajuste de alineación orientado a reducir los rechazos innecesarios ("less refusals") sin recurrir a una ablación ciega de pesos: aplica una proyección direccional selectiva que preserva la norma sobre 35 tensores del lado de salida, manteniendo bit-exactos 28.690 tensores del modelo original. El resultado declarado por el autor es una caída de la tasa de rechazo del 100% al 28,12% con una degradación nula en el benchmark de capacidades (36/39 en ambos casos).

El modelo mantiene la arquitectura MoE del original, con 74B de parámetros totales y 9B activos según la nomenclatura del identificador, y se distribuye en `safetensors` en BF16 (raíz de 149,77 GB en 63 shards) junto con subcarpetas de pesos delta cuantizados en FP8, mixto (NVFP4/INT8/INT4/FP8/BF16) y NVFP4. Es relevante ahora porque documenta un método de reducción de rechazos con métricas de fidelidad (KL, perplejidad, acuerdo top-1, similitud coseno de estados ocultos) que permite evaluar el compromiso entre obediencia y degradación antes de desplegar.

La ficha se basa únicamente en la información pública disponible en la model card y los metadatos de Hugging Face; los datos ausentes se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `moe`, arquitectura `nemotron_h_omni` con `custom_code`); detalles de capas y atención no disponibles |
| Parametros totales | 74B (según identificador del modelo; recuento sin verificar según Hugging Face) |
| Parametros activos | 9B (según identificador del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (raíz), FP8 E4M3 (`fp8/`), mixto NVFP4-g16/INT8/INT4-g32/FP8/BF16 (`mixed_cass_qat/`), NVFP4-g16 (`nvfp4_cass_qat/`); piso estricto de 16/8/4 bits (sin 3 bits ni ternario) |
| Idiomas soportados | no disponible (la evaluación del autor cubre dominios `general_en`, `code`, `math` y `pt_br`) |
| Licencia | no disponible (se indica que aplican los términos de licencia del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16`) |
| Formato de pesos | `safetensors` (BF16 en raíz; subcarpetas con pesos delta cuantizados) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16`, un modelo MoE de 74B de parámetros totales y 9B activos según el identificador, con arquitectura etiquetada como `nemotron_h_omni` y código personalizado (`custom_code`) en Hugging Face. No se proporcionan en la información disponible detalles sobre número de capas, configuración de atención, número de expertos, tokens de entrenamiento, composición del dataset ni si el modelo base empleó RLHF o DPO.

La modificación de esta variante consiste en una proyección direccional selectiva que preserva la norma, identificada como `heretic_v4_96seq_biprojected_component_split_plus_gentle_kl0` con receta `both_peak24_k24_a1.00`. Se modificaron 35 tensores del lado de salida y se preservaron bit-exactos 28.690 tensores. La receta se seleccionó tras verificación con múltiples benchmarks, con el objetivo de mantener capacidades, perplejidad y geometría de estados ocultos. Las métricas de fidelidad reportadas incluyen un error máximo de norma de fila de 7,99e-15 antes del cast a BF16 y 1,04e-3 después; divergencia KL en texto inocuo de 0,003838; acuerdo top-1 del 98,4083%; y similitud coseno de estados ocultos de 0,998951 frente al modelo base.

Las subcarpetas cuantizadas se generaron con una metodología declarada como "No-Hadamard + Cassandra + SIGReg-QAT", almacenando únicamente pesos delta (shards de 1,0 GB) y manteniendo en la raíz BF16 las embeddings, normas, `lm_head`, visión y routers sin cambios. Se evaluaron en una pasada de streaming de 88 bloques contra el profesor BF16 sobre un conjunto ampliado de 30 prompts en 4 dominios (3.522 tokens reales sin padding).

## Capacidades

- Generación de texto y razonamiento en el modelo base heredado, con evaluación del autor sobre dominios general en inglés, código, matemáticas y portugués de Brasil.
- Reducción de rechazos innecesarios: tasa de rechazo medida de 9/32 (28,12%) frente a 32/32 (100%) del base, mantenimiento del benchmark de capacidades en 36/39 (92,31%) en ambos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la evaluación del autor incluye `pt_br` como dominio.
- Capacidades especiales: tags `evaluated`, `cassandra`, `mixed-precision` y `less-refusals`; no se documentan modos de pensamiento, visión ni audio en la información disponible (aunque la política de cuantización menciona tensores de visión preservados en BF16).

## Casos de uso

- Investigación en alineación y red-teaming: el modelo está declarado para flujos de investigación, red-teaming y evaluación de alineación donde los rechazos excesivos interfieren con tareas benignas, con métricas de fidelidad (KL, perplejidad, similitud de estados ocultos) que permiten cuantificar el compromiso.
- Evaluación comparativa de métodos de reducción de rechazos: las métricas `refusal_32` (9/32) y `cap_39` (36/39) sirven como línea base reproducible frente a técnicas de abliteración u otras proyecciones direccionales.
- Despliegue con FP8 en infraestructura de inferencia: la subcarpeta `fp8/` (73,102 GB de delta, 68 shards) ofrece PPL de 5,4928 frente a 5,4855 del BF16 y KLD de 0,008883, adecuada para servir el modelo con menor huella de memoria manteniendo el 96,110% de acuerdo top-1.
- Despliegue con cuantización mixta en GPU Blackwell: `mixed_cass_qat/` (52,477 GB, 49 shards) reduce la huella un 65% respecto al BF16 (PPL 5,5352, KLD 0,017225, 95,258% de acuerdo top-1) mediante NVFP4-g16, INT8 e INT4-g32 con QAT.
- Despliegue agresivo en NVFP4: `nvfp4_cass_qat/` (41,012 GB, 39 shards) baja la huella un 72,6% con PPL 5,6165 y KLD 0,033799, útil cuando la memoria es la restricción dominante y se tolera una mayor deriva.
- Experimentos de QAT con regularización SIGReg/Cassandra: el autor reporta mejora de QAT en 10.968/21.288 tensores (`mixed_cass_qat`, cass de 0,002183 a 0,002086) y 8.770/21.390 (`nvfp4_cass_qat`, cass de 0,007931 a 0,007438), lo que permite reproducir y estudiar la receta.
- Pipelines en portugués de Brasil, código y matemáticas: la evaluación por dominio cubre `pt_br` (842 tokens), `code` (1.424 tokens) y `math` (606 tokens) con perplejidades BF16 de 10,2188, 2,5945 y 4,5741 respectivamente, lo que permite calibrar el uso en esos ámbitos.

## Benchmarks y rendimiento

Evaluación de la variante Less-Refusals frente al modelo base (RTX PRO 6000 Blackwell, según el autor):

| Metrica | Base BF16 | Less-Refusals BF16 | Delta |
|---|---|---|---|
| Tasa de rechazo (`refusal_32`) | 32/32 (100,00%) | 9/32 (28,12%) | -71,88 pp |
| Benchmark de capacidades (`cap_39`) | 36/39 (92,31%) | 36/39 (92,31%) | 0,00 pp |
| PPL texto inocuo | 2,0390 | 2,0369 | -0,1020% |
| KLD texto inocuo | 0,0 | 0,003838 | — |
| Acuerdo top-1 (texto inocuo) | 100,00% | 98,4083% | — |
| Similitud coseno de estados ocultos | 1,0 | 0,998951 | — |
| Tensores modificados / preservados | — | 35 / 28.690 | — |

Evaluación de subcarpetas cuantizadas (pasada de streaming de 88 bloques, 3.522 tokens, 30 prompts en 4 dominios):

| Carpeta | Delta subido | Shards | PPL | KLD (micro) | top1_hits (micro %) | macro_kld | QAT mejorado |
|---|---|---|---|---|---|---|---|
| root (BF16) | 149,77 GB | 63 | 5,4855 | 0,0 | 3522/3522 (100,000%) | 0,0 | — |
| `fp8/` | 73,102 GB | 68 | 5,4928 | 0,008883 | 3385/3522 (96,110%) | 0,009835 | — |
| `mixed_cass_qat/` | 52,477 GB | 49 | 5,5352 | 0,017225 | 3355/3522 (95,258%) | 0,019255 | 10.968/21.288 |
| `nvfp4_cass_qat/` | 41,012 GB | 39 | 5,6165 | 0,033799 | 3287/3522 (93,328%) | 0,037411 | 8.770/21.390 |

Perplejidad por dominio (`general_en / code / math / pt_br`; tokens 650 / 1424 / 606 / 842):

| Carpeta | general_en | code | math | pt_br |
|---|---|---|---|---|
| BF16 root | 14,9669 | 2,5945 | 4,5741 | 10,2188 |
| `fp8/` | 15,1696 | 2,5964 | 4,5896 | 10,1329 |
| `mixed_cass_qat/` | 15,3075 | 2,5932 | 4,6552 | 10,3067 |
| `nvfp4_cass_qat/` | 15,7548 | 2,6265 | 4,6331 | 10,5213 |

KLD por dominio (`general_en / code / math / pt_br`): `fp8/` 0,011354 / 0,005185 / 0,008267 / 0,013674; `mixed_cass_qat/` 0,022477 / 0,009380 / 0,014055 / 0,028718; `nvfp4_cass_qat/` 0,045182 / 0,017185 / 0,023464 / 0,060549.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El tamaño del repositorio es de 316,4 GB, pero la raíz BF16 ocupa 149,77 GB (149.774.330.752 bytes en 63 shards). El autor advierte que el recuento de parámetros está sin verificar y no debe inferirse VRAM a partir de él.
- Las subcarpetas cuantizadas son deltas (shards de 1,0 GB) y requieren la raíz BF16 para las embeddings, normas, `lm_head`, visión y routers; no son desplegables de forma autónoma sin combinar con la base.
- Un despliegue en BF16 exige una huella de pesos de ~150 GB, lo que descarta GPU de consumo individuales; se requieren configuraciones multi-GPU de gama alta.
- Las mediciones del autor se realizaron en NVIDIA RTX PRO 6000 Blackwell; no se especifica el número de GPU empleadas ni la VRAM total.
- No se proporcionan estimaciones de latencia ni throughput.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, `torch_dtype=torch.bfloat16` y `device_map="auto"` (ejemplo en la model card). vLLM, llama.cpp, Ollama y TGI no están documentados en la información disponible; el uso de `custom_code` puede requerir `trust_remote_code`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado de alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-74B-A9B-Less-Refusals (este modelo) | 74B totales / 9B activos (sin verificar) | no disponible | Rechazo 9/32; capacidades 36/39 | no disponible (aplican términos del base) | Hugging Face, 140 descargas, 1 like |
| `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16` (modelo base) | 74B totales / 9B activos | no disponible | Rechazo 32/32; capacidades 36/39 | no disponible | Referenciado como base |
| Otras variantes de reducción de rechazos o abliteración de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre alternativas comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Se trata de una modificación no oficial del modelo de NVIDIA, publicada por un usuario individual (JoaoZaokk); no hay revisión independiente del procedimiento ni de las métricas.
- La reducción de rechazos implica que el modelo puede acceder a contenido que el base rechazaría; el autor declara que es solo para investigación, red-teaming y evaluación de alineación, y que el usuario es responsable de los controles de seguridad posteriores y del cumplimiento legal.
- La licencia de esta variante no está indicada; aplican los términos del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16`, que no se detallan en la información disponible, por lo que el uso comercial queda sin verificar.
- Las métricas de las subcarpetas cuantizadas son evaluaciones teacher-forced por dominio; el autor indica explícitamente que no se ha ejecutado una verificación generativa con plantilla de chat (`gen_sanity`) sobre los deltas cuantizados.
- El recuento de parámetros (74B totales / 9B activos) y el tamaño de pesos no están verificados por Hugging Face.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto, tasas de alucinación ni comportamientos en producción.
- El repositorio requiere `custom_code` (`nemotron_h_omni`), lo que puede complicar el despliegue en motores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/Nemotron-3.5-Bolt-74B-A9B-Less-Refusals
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Otros enlaces (papers, blogs, repositorios, demos): no disponible en la información proporcionada.

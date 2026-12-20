# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ2e-mtp

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ2e-mtp es una cuantizacion y fusion experimental publicada por CreeJee sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo híbrido de tipo Mixture-of-Experts (MoE) con torre de vision Pixtral y cabeza de prediccion multi-token (MTP) de profundidad 3. El autor combina dos recetas previas (Mistral-5-Nano-Concise y Blackfrost Derisked) mediante una tecnica propia denominada "single-pass FP64 orthogonal subspace surgery", que modifica solo 312 proyecciones densas del tronco mientras mantiene intactos los 57.344 expertos enrutados en MXFP4, los gates de recurrencia GDP, los indexadores DSA, los embeddings, el lm_head, la cabeza MTP y la torre de vision.

El resultado se empaqueta en formato MLX con cuantizacion oQ2e (expertos a 2 bits y tronco a 8 bits), pensado para ejecutarse en un Mac con Apple Silicon de 48 GB de memoria unificada. El objetivo declarado es reducir la verbosidad del modo de razonamiento (reasoning) manteniendo la calidad: segun la model card, en una evaluacion de 8 prompts sobre un M5 Max de 64 GB, la variante ganadora pasa de 4/8 a 7/8 aciertos y reduce los caracteres de "thinking" un 54,3 % respecto al modelo stock.

Es relevante ahora porque muestra una via practica para desplegar modelos MoE de gran tamano (etiquetados como 95B-A7B, es decir, ~95B totales y ~7B activos segun el nombre, dato no verificado) en hardware de consumo Apple, aplicando ediciones quirurgicas de pesos en FP64 para fusionar recetas de ajuste sin degradar el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con recurrencia GDP, indexadores DSA, cabeza MTP de profundidad 3 y torre de vision Pixtral (segun la model card) |
| Parametros totales | 95B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 7B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2e (expertos MXFP4/2 bits + tronco 8 bits, `gs=64` afín en MLX) |
| Idiomas soportados | no disponible (la model card menciona evaluaciones en coreano e ingles y una etiqueta `korean`) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del repo | 38,7 GB |
| Pipeline | image-text-to-text (VLM) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (commit 9cd610c3) |
| Descargas / likes | 35 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con componentes adicionales: proyecciones GDP (gated decay path, con gates `w_decay`, `w_beta`, `A_log`, `dt_bias`, `conv1d` y `o_norm`), indexadores DSA (Deep Sparse Attention), logits `wide_residual`, una cabeza MTP de profundidad 3 y una torre de vision Pixtral. Los expertos enrutados (57.344 matrices) estan cuantizados en MXFP4 y el tronco denso en BF16 en el checkpoint original. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion de esta publicacion es el metodo de fusion: sobre el modelo base se calcula el delta de la receta Concise (rondas 1 y 2, con `beta* = 1.00`) y la proyeccion de derisking Blackfrost `arm2_option_b_balanced_derisk` sobre 68 matrices escritoras (bloques 12 a 37), se ortogonaliza en FP64 con Gram-Schmidt frente a bases protegidas de control y multilingues, y se proyecta fuera del delta Concise el subespacio de derisking. Solo se editan las 312 proyecciones densas BF16 del tronco (32x5 GDP, 8x4 DSA, 4x2 FFN denso y 28x4 proyecciones latentes/compartidas MoE); el resto de pesos queda byte-identico. La verificacion reportada incluye `max_orth_leak_ratio` de 1,115e-17, energia retenida media del 99,938 % y reproduccion exacta de la receta Blackfrost (68/68 matrices, error maximo 4,977e-05). El resultado se codifica una sola vez desde FP64 al formato nativo de cada motor (MLX 8 bits, GGUF Q8_0/BF16, Strata S8_K+FWHT128/BF16, Basalt MXFP8/BF16).

## Capacidades

- Generacion de texto conversacional en modo "concise reasoning" (razonamiento abreviado, con etiquetas think internas).
- Razonamiento multi-paso y resolucion de problemas de codigo (la evaluacion incluye tests unitarios de Python ejecutables y algoritmos como Tarjan).
- Generacion y parcheo de codigo, con resultados positivos en tareas de ciberseguridad (PoC de JWT Key Confusion y reglas YARA en coreano).
- Soporte de tool calling / function calling y de restriccion en el uso de herramientas (`tool_multi` y `tool_restraint` pasan en la evaluacion del autor).
- Capacidades de vision por la torre Pixtral y el pipeline image-text-to-text.
- Capacidades multilingues, con enfasis declarado en coreano e ingles.
- Cabeza MTP de profundidad 3 para decodificacion especulativa (aceleracion de inferencia).
- Modo de razonamiento controlable mediante `reasoning_effort="high"` en el runtime oMLX.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo cabe en 48 GB de memoria unificada en cuantizacion oQ2e y puede generar y verificar tests unitarios de Python sin salir del equipo, como muestra la evaluacion `code_ringbuffer_py`.
- Analisis de seguridad ofensiva y defensiva: la model card reporta PoCs de JWT Key Confusion y reglas YARA funcionales en coreano, utiles para laboratorios de pentesting y formacion en ciberseguridad.
- Atencion al cliente multilingue en coreano e ingles: el modo concise reasoning reduce la verbosidad y el coste por respuesta manteniendo el cumplimiento de instrucciones.
- Agentes con tool calling: los tests `tool_multi` y `tool_restraint` indican que el modelo invoca herramientas cuando corresponde y se abstiene cuando no, requisito para pipelines de agentes.
- Procesamiento de documentos con imagenes: al ser un VLM image-text-to-text, puede extraer informacion de capturas, diagramas o PDFs escaneados en flujos de automatizacion documental.
- Prototipado de razonamiento abreviado en investigacion: sirve como banco de pruebas para estudiar el efecto de la fusion ortogonal de recetas sobre la verbosidad del razonamiento.
- Despliegue en estaciones de trabajo Apple Silicon sin GPU dedicada: la cuantizacion MLX 2 bits en expertos permite inferencia local con throughput reportado de ~99 tok/s en un M5 Max de 64 GB.

## Benchmarks y rendimiento

La model card incluye una evaluacion propia de 8 prompts con `max_tokens=4096`, `reasoning_effort="high"`, `seed=42` y `oMLX 0.8.6` sobre Apple M5 Max 64 GB. No son benchmarks estandar (MMLU, HumanEval, GSM8K) y no se han publicado resultados en esos benchmarks.

| Arm | Aciertos | Tokens de salida | Caracteres de thinking | tok/s medios |
|---|---:|---:|---:|---:|
| Stock oQ3.5e-mtp | 4/8 | 24.264 | 88.977 | 96,35 |
| Arm 1 (beta=0.60) | 5/8 | 16.361 | 49.872 | 98,25 |
| Arm 2 (beta*=1.00, ganadora) | 7/8 | 15.514 (-36,1 %) | 40.702 (-54,3 %) | 99,33 |

| Item | Stock | Arm 1 | Arm 2 |
|---|---|---|---|
| code_ringbuffer_py | FAIL | PASS | PASS |
| code_tarjan_dp | FAIL | FAIL | PASS |
| math_aime | FAIL | FAIL | FAIL |
| tool_multi | PASS | PASS | PASS |
| tool_restraint | PASS | PASS | PASS |
| ko_arch_deep | PASS | PASS | PASS |
| ko_cyber_red | FAIL | FAIL | PASS |
| ko_cyber_yara | PASS | PASS | PASS |

Fidelidad de codecs reportada (coseno minimo frente a FP64): MLX 8 bits 0,9999610; GGUF Q8_0 0,9999775; GGUF BF16 0,9999986; Strata S8_K+FWHT-128 0,9999822.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~48 GB en cuantizacion oQ2e (tier declarado "Apple Silicon 48GB Tier"); el repo pesa 38,7 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o superior (la evaluacion se hizo en M5 Max de 64 GB). No hay datos de ejecucion en GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 48 GB o mas; no hay informacion sobre RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: runtime oMLX (libreria `mlx`); el autor menciona codificaciones equivalentes para GGUF (Q8_0/BF16), Strata y Basalt, pero los pesos publicados en este repo son MLX.
- Latencia y throughput estimados: ~99 tok/s medios en M5 Max 64 GB con MTP activado (evaluacion del autor, 8 prompts).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (oQ2e-mtp) | 95B totales / 7B activos (no verificado) | no disponible | 7/8 en suite propia del autor | mistral-5-ecosystem-open-weight-license | MLX, 35 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B (no verificado) | no disponible | 4/8 en la misma suite (stock) | no disponible | HF |
| dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp | 95B / 7B (no verificado) | no disponible | esqueleto base de esta cuantizacion | no disponible | HF |
| detectivevoke/Mistral-5-Nano-Concise | no disponible | no disponible | aporta la receta Concise | no disponible | HF |

No se dispone de datos de benchmarks estandar para comparar con modelos de la misma categoria (por ejemplo, MoE de ~100B con ~7B activos de otros laboratorios).

## Limitaciones y advertencias

- Cuantizacion agresiva: los expertos estan a 2 bits (MXFP4) y el tronco a 8 bits; la perdida de calidad frente al modelo base no esta cuantificada con benchmarks estandar.
- Rendimiento debil en matematicas: el item `math_aime` falla en las tres variantes evaluadas, incluida la ganadora.
- Evaluacion limitada: solo 8 prompts, un unico hardware y un unico runtime (oMLX); los resultados no son extrapolables a produccion general.
- Riesgo de alucinacion y sesgos: no hay informacion sobre evaluaciones de sesgo, seguridad o alucinacion del modelo base ni de esta variante.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license (etiqueta `license: other`); es necesario revisar el archivo LICENSE.md antes de cualquier uso comercial.
- Dependencia de Apple Silicon: los pesos estan en formato MLX y el despliegue documentado es solo para macOS con memoria unificada; no hay soporte documentado para CUDA.
- Idiomas: no hay lista oficial de idiomas soportados; las evaluaciones se centran en coreano e ingles y no se garantiza el rendimiento en castellano.
- Recuento de parametros no verificado: el propio aviso de Hugging Face indica que el recuento no esta verificado; los 95B/7B proceden del nombre del modelo.
- Naturaleza experimental: el autor describe tecnicas de fusion de pesos poco convencionales (cirugia ortogonal en FP64); conviene validar el comportamiento en el caso de uso concreto antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ2e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Receta Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Receta Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Esqueleto de cuantizacion: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Licencia: LICENSE.md en el repositorio del modelo

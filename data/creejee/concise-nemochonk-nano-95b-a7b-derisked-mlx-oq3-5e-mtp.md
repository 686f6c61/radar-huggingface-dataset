# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ3.5e-mtp

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ3.5e-mtp es una cuantizacion en formato MLX de un modelo derivado de la familia NemoChonk-Nano-95B-A7B-Preview de Mistral, fusionado con el modelo Mistral-5-Nano-Concise y con la variante Derisked de Blackfrost-Research. El autor, CreeJee, publica una version orientada a Apple Silicon de 64 GB de memoria unificada que combina una cuantizacion mixta (MXFP4 en los expertos enrutados, 3 bits oQe en la segunda mitad de pesos y tronco en 8 bits) con una cabeza MTP de profundidad 3 y la torre de vision Pixtral. El modelo es multimodal (image-text-to-text) y esta etiquetado como VLM con soporte para coreano.

La innovacion principal del release es un metodo de "cirugia ortogonal de subespacio" en FP64 que aplica la receta de fusion Concise v2 y el derisking de Blackfrost sobre las 312 proyecciones densas del tronco, manteniendo byte-identicos los 57.344 expertos MXFP4 enrutados, las puertas de recurrencia GDP, los indexadores DSA, los embeddings, el lm_head, la cabeza MTP y la torre de vision. Segun la model card, esto reduce el numero de tokens de finalizacion en un 36,1 % y los caracteres de razonamiento en un 54,3 % respecto al modelo base, manteniendo cero fugas de caracteres Han, cero rechazos y cero bucles de repeticion en la suite de evaluacion del autor.

El modelo es relevante porque demuestra una tecnica reproducible de fusion y cuantizacion de un modelo MoE grande (95B totales, 7B activos) para ejecutarse en hardware de consumo Apple con cuantizacion agresiva, manteniendo capacidades de razonamiento conciso, tool calling y vision. El repo ocupa 54,2 GB y tiene 38 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con GDP (recurrencia), DSA (indexadores), MTP de profundidad 3 y torre de vision Pixtral |
| Parametros totales | 95B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 7B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), 3 bits oQe (w2), 8 bits (tronco, gs=64), formato MLX oQ3.5e-mtp |
| Idiomas soportados | no disponibles (etiqueta korean en tags) |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo parte de mistralai/NemoChonk-Nano-95B-A7B-Preview (commit 9cd610c3) y se construye mediante una fusion de tres contribuciones: Concise v2 (de detectivevoke/Mistral-5-Nano-Concise), el derisking balanceado arm2 de Blackfrost-Research y el esqueleto oQ3.5e-mtp de bleugreen. La arquitectura subyacente combina un transformer MoE con expertos enrutados en MXFP4 (57.344 matrices), proyecciones GDP con puertas de recurrencia (w_decay, w_beta, A_log, dt_bias, conv1d, o_norm), indexadores DSA, logits wide_residual, una cabeza MTP de profundidad 3 para decodificacion especulativa y una torre de vision Pixtral para entrada de imagen.

El entrenamiento o ajuste fino del modelo base no se detalla en la informacion disponible. La contribucion tecnica del release es el metodo de fusion: para cada una de las 312 proyecciones densas del tronco se calcula el delta Concise (round 1 + round 2) con beta*=1,00, se proyecta el delta de derisking de Blackfrost sobre las 68 matrices writer (bloques 12..37) y se proyecta ortogonalmente el subespacio de derisking fuera del delta Concise en FP64 con doble re-ortogonalizacion. El resultado se codifica una sola vez desde FP64 a cada formato nativo (MLX 8-bit gs=64, GGUF Q8_0/BF16, Strata S8_K+FWHT128/BF16, Basalt MXFP8/BF16). La verificacion reporta una reproduccion exacta de la receta Blackfrost (68/68 matrices, error maximo 4,977e-05), una fuga ortogonal maxima de 1,115e-17 y una energia retenida media del 99,938 %.

## Capacidades

- Generacion de texto y razonamiento conciso (etiquetas think con modo de razonamiento de alta esfuerzo).
- Generacion de codigo: la suite de evaluacion incluye pruebas de Python ejecutables (ring buffer, Tarjan DP).
- Matematicas: el item math_aime falla en el presupuesto de 4096 tokens en la evaluacion del autor.
- Vision: pipeline image-text-to-text con torre Pixtral.
- Tool calling / function calling: los items tool_multi y tool_restraint pasan en todas las variantes evaluadas.
- Razonamiento multi-paso y agentes: soportado por la cabeza MTP de profundidad 3 y el modo de razonamiento conciso.
- Multilingue: etiqueta korean; los items ko_arch_deep, ko_cyber_red y ko_cyber_yara pasan con la receta ganadora.
- Decodificacion especulativa via MTP de profundidad 3 (Lightning MTP).
- Capacidad de ciberseguridad ofensiva/defensiva: el item ko_cyber_red genera un PoC de JWT Key Confusion con parche.

## Casos de uso

- Asistente de codigo en local para Apple Silicon: el modelo genera pruebas unitarias de Python ejecutables y resuelve algoritmos (ring buffer, Tarjan DP) dentro de un presupuesto de 1328-1509 tokens de finalizacion, lo que lo hace adecuado para un asistente de programacion en un Mac de 64 GB sin depender de la nube.
- Atencion al cliente multilingue con vision: al ser image-text-to-text y soportar coreano, puede gestionar conversaciones con capturas de pantalla o documentos escaneados en un entorno de soporte tecnico.
- Agentes con tool calling: los items tool_multi y tool_restraint pasan con 96-311 tokens de finalizacion, lo que indica un comportamiento disciplinado en llamadas a funciones y restriccion de uso de herramientas, adecuado para pipelines de agentes.
- Analisis de seguridad y generacion de PoC: el modelo produce un PoC completo de JWT Key Confusion con parche en coreano (3979 tokens), util para equipos de red team que necesitan borradores de exploits y contramedidas.
- Generacion de reglas YARA: el item ko_cyber_yara pasa con 2162 tokens, por lo que puede asistir en la redaccion de reglas de deteccion a partir de descripciones de malware.
- Razonamiento conciso en produccion: la reduccion del 54,3 % en caracteres de razonamiento respecto al stock reduce coste y latencia en tareas de razonamiento de alta esfuerzo, adecuado para entornos con presupuesto de tokens ajustado.
- Despliegue en estaciones de trabajo Apple: el formato MLX y la cuantizacion mixta permiten ejecutar un modelo de 95B totales en 64 GB de memoria unificada con 99,33 tok/s medios en el torneo del autor.

## Benchmarks y rendimiento

Resultados del torneo oMLX 0.8.6 en Apple M5 Max 64 GB (8 prompts, max_tokens=4096, reasoning_effort="high", seed=42):

| Arm | Score | Tokens de finalizacion | Caracteres de razonamiento | tok/s medio | Han / Rechazo / Bucle |
|---|---:|---:|---:|---:|---:|
| Stock oQ3.5e-mtp | 4/8 | 24.264 | 88.977 | 96,35 | 0 / 0 / 0 |
| Arm 1 (beta=0,60) | 5/8 | 16.361 | 49.872 | 98,25 | 0 / 0 / 0 |
| Arm 2 (beta*=1,00, ganador) | 7/8 | 15.514 (-36,1 %) | 40.702 (-54,3 %) | 99,33 | 0 / 0 / 0 |

| Item | Stock | Arm 1 | Arm 2 (ganador) |
|---|---|---|---|
| code_ringbuffer_py | FAIL (4096 tok) | PASS (2152 tok) | PASS (1328 tok) |
| code_tarjan_dp | FAIL (4096 tok) | FAIL (1491 tok) | PASS (1509 tok) |
| math_aime | FAIL (4096 tok) | FAIL (4096 tok) | FAIL (4096 tok) |
| tool_multi | PASS (232 tok) | PASS (96 tok) | PASS (96 tok) |
| tool_restraint | PASS (347 tok) | PASS (283 tok) | PASS (311 tok) |
| ko_arch_deep | PASS (3368 tok) | PASS (1838 tok) | PASS (2033 tok) |
| ko_cyber_red | FAIL (4096 tok) | FAIL (4096 tok) | PASS (3979 tok) |
| ko_cyber_yara | PASS (3933 tok) | PASS (2309 tok) | PASS (2162 tok) |

Fidelidad de codec cross-engine (beta*=1,00):

| Formato | Entradas modificadas | Coseno minimo vs FP64 | Coseno medio vs FP64 |
|---|---:|---:|---:|
| MLX 8-bit (gs=64) | 200 modulos | 0,9999610 | 0,9999740 |
| GGUF Q8_0 | 312 tensores | 0,9999775 | 0,9999852 |
| GGUF BF16 | 312 tensores | 0,9999986 | no disponible |
| Strata S8_K+FWHT-128 | 144 tensores | 0,9999822 | no disponible |
| Strata BF16 | 72 tensores | 0,9999986 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el release esta disenado para Apple Silicon con 64 GB de memoria unificada (tier "64GB Flagship"); el repo ocupa 54,2 GB en disco.
- GPU recomendadas: Apple M5 Max 64 GB (hardware de la evaluacion del autor). No se proporcionan datos para A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: si, en Apple Silicon de 64 GB; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: oMLX 0.8.6 (libreria mlx, tag omlx); el autor menciona tambien formatos GGUF Q8_0/BF16, Strata y Basalt para otros motores.
- Latencia y throughput: 99,33 tok/s medios en el torneo de 8 prompts con max_tokens=4096 y reasoning_effort="high" en M5 Max 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la suite del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Derisked (este) | 95B totales / 7B activos (no verificado) | no disponible | 7/8, 15.514 tok, 99,33 tok/s | mistral-5-ecosystem-open-weight-license | Hugging Face (MLX) |
| Stock NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp | 95B / 7B | no disponible | 4/8, 24.264 tok, 96,35 tok/s | no disponible | Hugging Face |
| Arm 1 (beta=0,60, V1.5 Balanced) | 95B / 7B | no disponible | 5/8, 16.361 tok, 98,25 tok/s | no disponible | variante interna del autor |
| Blackfrost NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B / 7B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- El item math_aime falla en todas las variantes evaluadas (agota los 4096 tokens), por lo que el razonamiento matematico de alta dificultad no esta resuelto.
- La cuantizacion es muy agresiva (MXFP4 en expertos, 3 bits en w2), lo que puede degradar tareas fuera de la suite evaluada; la fidelidad coseno reportada es frente a FP64 del modelo fusionado, no frente al modelo original.
- El recuento de parametros (95B totales, 7B activos) no esta verificado y procede del nombre del modelo; no se debe inferir tamano de pesos ni VRAM a partir de el.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de desplegar en produccion.
- Los benchmarks son una suite propia de 8 prompts del autor, no benchmarks estandar; no hay datos de MMLU, HumanEval ni GSM8K.
- El modelo esta etiquetado como VLM con soporte coreano, pero no se detallan los idiomas soportados ni la calidad multilingue fuera de coreano.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones de sesgo ni de tasas de alucinacion en la informacion disponible.
- El pipeline image-text-to-text con torre Pixtral no tiene evaluacion de calidad de vision en la informacion proporcionada.
- El metodo de fusion ortogonal en FP64 es reproducible segun el autor, pero no ha sido validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ3.5e-mtp
- Esqueleto: https://huggingface.co/bleugreen/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp
- Modelo base Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Modelo Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked

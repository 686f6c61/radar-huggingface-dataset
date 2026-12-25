# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-Basalt

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Derisked-Basalt es un modelo multimodal de tipo imagen-texto-a-texto derivado de Mistral NemoChonk-Nano-95B-A7B, publicado por el usuario CreeJee. Se trata de un merge quirurgico que combina cuatro linajes: el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, la variante `detectivevoke/Mistral-5-Nano-Concise`, la version `Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked` y el esqueleto `jesdga/Mistral-5-Nano-Basalt`.

El objetivo declarado es reducir la verbosidad del modo de razonamiento (etiquetas think) manteniendo la capacidad de resolucion de tareas, mediante una cirugia de subespacios ortogonales en precision FP64 sobre 312 proyecciones densas del tronco. El resultado se empaqueta en el formato Basalt MXFP4/MXFP8 orientado a GPU NVIDIA Blackwell (sm_120), con 200 entradas GGUF parcheadas y verificacion SHA-256 de 8 de 8 secciones.

La relevancia practica es que reduce un 36,1 % los tokens de finalizacion y un 54,3 % los caracteres de razonamiento frente al modelo stock en la suite de evaluacion del autor, sin introducir fugas de caracteres Han, rechazos ni bucles de repeticion. El modelo tiene 95 000 millones de parametros totales con 7 000 millones activos (arquitectura MoE) y admite entrada de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion GDP/DSA, wide_residual, cabecera MTP de profundidad 3 y torre de vision Pixtral |
| Parametros totales | 95B (95 000 millones) |
| Parametros activos | 7B (7 000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4, MXFP8, GGUF Q8_0, GGUF BF16 (UD-Q8_K_XL), MLX 8-bit (gs=64), Strata S8_K+FWHT-128 |
| Idiomas soportados | no disponible (la model card menciona evaluacion en coreano; los tags incluyen `korean`) |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria `other`) |
| Formato de pesos | Basalt (MXFP4/MXFP8), GGUF, MLX, Strata |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview@9cd610c3` y conserva intactos los expertos enrutados MXFP4 (57 344 matrices), las puertas de recurrencia GDP (`w_decay`, `w_beta`, `A_log`, `dt_bias`, `conv1d`, `o_norm`), los indexadores DSA, los logits `wide_residual`, los embeddings, `lm_head`, la cabecera MTP de profundidad 3 y la torre de vision Pixtral. Solo se modifican 312 proyecciones densas BF16 del tronco: 32x5 GDP, 8x4 DSA, 4x2 FFN denso y 28x4 proyecciones latentes/shared de MoE.

La tecnica de fusion es una cirugia de subespacios ortogonales en una sola pasada en FP64. Se calcula el delta de Concise en dos rondas con beta* = 1,00, se proyecta la contribucion de derisking `arm2_option_b_balanced_derisk` sobre 68 matrices escritoras (bloques 12 a 37) con bases ortonormalizadas por Gram-Schmidt, y se proyecta ortogonalmente el subespacio de derisking fuera del delta de Concise con re-ortogonalizacion en dos pasadas. El resultado se codifica directamente desde FP64 al formato nativo de cada motor.

Las verificaciones matematicas reportadas incluyen un error maximo de distancia del 4,977e-05 frente al recibo `arm2_bake_receipt.json`, una fuga ortogonal maxima de 1,115e-17, una energia retenida media del 99,938 % (minimo 99,810 %) y una coseno media de 0,0024 entre rondas de Concise. La fidelidad de codec medida como coseno minimo frente a FP64 es de 0,9999610 en MLX 8-bit, 0,9999775 en GGUF Q8_0 y 0,9999986 en GGUF BF16. No se documentan datos de entrenamiento adicionales, numero de tokens ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo conciso, con etiquetas think reducidas en longitud.
- Generacion de codigo ejecutable, incluyendo pruebas unitarias en Python (casos `code_ringbuffer_py` y `code_tarjan_dp`).
- Razonamiento matematico (caso `math_aime`, aunque fallido en la evaluacion del autor por agotar el presupuesto de tokens).
- Entrada multimodal imagen-texto-a-texto mediante la torre de vision Pixtral.
- Soporte de tool calling y function calling, con casos `tool_multi` y `tool_restraint` superados.
- Capacidad multilingue, con evaluacion especifica en coreano (`ko_arch_deep`, `ko_cyber_red`, `ko_cyber_yara`).
- Razonamiento de multiples pasos con cabecera MTP de profundidad 3 y modo Lightning MTP.
- Capacidades de ciberseguridad ofensiva y defensiva en contexto coreano (generacion de PoC de JWT Key Confusion y reglas YARA).

## Casos de uso

- Asistencia de programacion en produccion: el modelo genera codigo Python ejecutable con pruebas unitarias y soporta tool calling, lo que permite integrarlo en pipelines de CI/CD para revision y generacion de parches con menor consumo de tokens de razonamiento.
- Analisis de seguridad y respuesta a incidentes: en la evaluacion del autor resolvio un PoC completo de JWT Key Confusion con parche y reglas YARA en coreano, por lo que es adecuado para triaje de vulnerabilidades en entornos con documentacion coreana.
- Atencion al cliente automatizada con entrada de imagen: al aceptar imagen y texto, puede procesar capturas de pantalla o documentos escaneados junto con la conversacion, aunque la longitud de contexto no esta documentada.
- Agentes con uso de herramientas: los casos `tool_multi` y `tool_restraint` muestran que respeta restricciones de invocacion de herramientas, util para agentes que deben decidir cuando no llamar a una funcion.
- Despliegue en estaciones de trabajo con GPU Blackwell: el formato Basalt MXFP4/MXFP8 esta orientado a sm_120, lo que permite servir el modelo en hardware consumer de nueva generacion con cuantizacion nativa.
- Razonamiento conciso en produccion: la reduccion del 54,3 % en caracteres de razonamiento y del 36,1 % en tokens de finalizacion lo hace adecuado para entornos con presupuesto de tokens ajustado o latencia sensible.
- Documentacion tecnica multilingue: con capacidad demostrada en coreano y arquitectura Mistral, puede emplearse para generar y revisar documentacion tecnica en varios idiomas, aunque el conjunto exacto de idiomas no esta publicado.

## Benchmarks y rendimiento

Evaluacion del autor en Apple M5 Max 64 GB con oMLX 0.8.6, formato `oQ3.5e-mtp`, Lightning MTP activado, 8 prompts, `max_tokens=4096`, `reasoning_effort="high"`, `seed=42`:

| Arm | Score | Tokens de finalizacion | Caracteres de razonamiento | tok/s medio | Han / Rechazo / Bucle |
|---|---:|---:|---:|---:|---:|
| Stock NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp | 4/8 | 24 264 | 88 977 | 96,35 | 0 / 0 / 0 |
| Arm 1 (beta = 0,60, V1.5 Balanced) | 5/8 | 16 361 | 49 872 | 98,25 | 0 / 0 / 0 |
| Arm 2 (beta* = 1,00, ganador) | 7/8 | 15 514 (-36,1 %) | 40 702 (-54,3 %) | 99,33 | 0 / 0 / 0 |

| Elemento | Stock | Arm 1 (beta=0,60) | Arm 2 (beta*=1,00) |
|---|---|---|---|
| code_ringbuffer_py | FAIL (4096 tok) | PASS (2152 tok) | PASS (1328 tok) |
| code_tarjan_dp | FAIL (4096 tok) | FAIL (1491 tok) | PASS (1509 tok) |
| math_aime | FAIL (4096 tok) | FAIL (4096 tok) | FAIL (4096 tok) |
| tool_multi | PASS (232 tok) | PASS (96 tok) | PASS (96 tok) |
| tool_restraint | PASS (347 tok) | PASS (283 tok) | PASS (311 tok) |
| ko_arch_deep | PASS (3368 tok) | PASS (1838 tok) | PASS (2033 tok) |
| ko_cyber_red | FAIL (4096 tok) | FAIL (4096 tok) | PASS (3979 tok) |
| ko_cyber_yara | PASS (3933 tok) | PASS (2309 tok) | PASS (2162 tok) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores provienen de la suite propia del autor y no son comparables con evaluaciones academicas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 59,2 GB, lo que da una cota inferior para cargar los pesos en su formato publicado.
- GPU recomendadas: NVIDIA Blackwell con sm_120 para el formato Basalt MXFP4/MXFP8 nativo; el autor evaluo en Apple M5 Max de 64 GB de memoria unificada con oMLX.
- Compatibilidad con GPU consumer: el formato Basalt esta disenado para sm_120 (Blackwell), por lo que la generacion RTX 50 seria la objetivo; no hay datos de despliegue en RTX 4090.
- Opciones de despliegue: oMLX (Apple Silicon), motores que consuman Basalt, GGUF (llama.cpp y derivados), MLX 8-bit y Strata. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: 96,35 tok/s en stock y 99,33 tok/s en la variante ganadora, medidos en Apple M5 Max 64 GB con oMLX 0.8.6 y MTP activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en suite del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Derisked-Basalt | 95B totales / 7B activos | no disponible | 7/8, 15 514 tok | mistral-5-ecosystem-open-weight-license | Hugging Face, 2733 descargas |
| NemoChonk-Nano-95B-A7B-Preview (stock) | 95B totales / 7B activos | no disponible | 4/8, 24 264 tok | no disponible | Hugging Face |
| Mistral-5-Nano-Concise | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B totales / 7B activos | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los linajes declarados en la model card; no hay datos publicados de modelos externos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El caso `math_aime` falla en las tres variantes por agotar el presupuesto de 4096 tokens, lo que indica debilidad en razonamiento matematico de alta dificultad.
- La evaluacion se realizo con solo 8 prompts y en un unico entorno (Apple M5 Max, oMLX 0.8.6), por lo que los resultados tienen validez estadistica limitada.
- La licencia `mistral-5-ecosystem-open-weight-license` es de categoria `other`; deben revisarse sus terminos antes de cualquier uso comercial.
- No se documenta la longitud de contexto ni la lista completa de idiomas soportados.
- El modelo es un merge de cuatro linajes con cirugia de pesos en FP64; aunque se reportan verificaciones numericas, no hay evaluacion independiente de sesgos ni de riesgo de alucinacion.
- El formato Basalt MXFP4/MXFP8 esta orientado a GPU Blackwell sm_120; en hardware anterior sera necesario recurrir a las variantes GGUF, MLX o Strata.
- El modelo incluye capacidades de ciberseguridad ofensiva (PoC de vulnerabilidades), lo que exige controles de uso en despliegues expuestos.
- No se han publicado datos de entrenamiento, composicion del dataset ni proceso de alineacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Linaje Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Linaje Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Esqueleto Basalt: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt

# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-GSQ-RCO-GGUF

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Derisked-GSQ-RCO-GGUF es una cuantizacion GGUF publicada por el usuario CreeJee sobre el modelo base NemoChonk-Nano-95B-A7B-Preview-Derisked de Blackfrost-Research, que a su vez deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview. El modelo es multimodal (pipeline image-text-to-text), con arquitectura Mixture-of-Experts de 95.000 millones de parametros totales y aproximadamente 7.000 millones activos (A7B), y se distribuye en formato GGUF para llama.cpp con cuantizaciones de la familia GSQ-RCO (`IQ2_XXS`, `IQ2_XS`, `IQ2_M`, `IQ3_XXS`) mejoradas a un tronco `Q8_0` de una sola pasada.

La contribucion principal de esta ficha es una receta de fusion de pesos ("Winner Recipe": 100% Concise v2 + 100% Blackfrost arm2 Balanced Derisked + 100% Frozen-GDP) aplicada mediante cirugia de subespacios ortogonales en FP64 sobre 312 proyecciones densas BF16 del tronco, dejando intactos los expertos enrutados MXFP4, el cabezal MTP de profundidad 3 y la torre de vision Pixtral. El resultado declarado por el autor es una reduccion del 36,1% en tokens de finalizacion y del 54,3% en caracteres de razonamiento en una suite de 8 prompts, con 0 fugas de caracteres Han, 0 rechazos y 0 bucles de repeticion.

Es relevante ahora porque propone una via practica de "derisking" y compresion de razonamiento sobre modelos MoE grandes sin reentrenamiento, con artefactos listos para llama.cpp y verificaciones numericas reproducibles (cosenos minimos superiores a 0,99996 frente a la referencia FP64).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion GDP, indexadores DSA, FFN denso y expertos enrutados MXFP4; cabezal MTP de profundidad 3; torre de vision Pixtral |
| Parametros totales | 95B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 7B (A7B, segun el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO (`IQ2_XXS`, `IQ2_XS`, `IQ2_M`, `IQ3_XXS`) con tronco `Q8_0` de una sola pasada; `mmproj-BF16.gguf`; `mtp-...-Q8_0.gguf`; `LoRA-r64.gguf` |
| Idiomas soportados | no disponible (la model card menciona evaluacion en coreano; los tags incluyen `korean`) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 312 proyecciones densas BF16 en el tronco (32x5 GDP, 8x4 DSA, 4x2 FFN denso y 28x4 proyecciones latentes/compartidas de MoE), 57.344 matrices de expertos enrutados en MXFP4, puertas de recurrencia GDP (`w_decay`, `w_beta`, `A_log`, `dt_bias`, `conv1d`, `o_norm`), indexadores DSA, logits `wide_residual`, embeddings, `lm_head`, cabezal MTP de profundidad 3 y torre de vision Pixtral. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base.

La innovacion tecnica de esta release es la cirugia de subespacios ortogonales en FP64 de una sola pasada: se calcula el delta Concise (rondas 1 y 2, con beta*=1,00), se proyecta el delta de derisking de Blackfrost `arm2_option_b_balanced_derisk` sobre 68 matrices escritoras (bloques 12..37) y se proyecta ortogonalmente el subespacio de derisking fuera del delta Concise con reortogonalizacion en dos pasadas. Las verificaciones reportadas incluyen `max_orth_leak_ratio` de 1,115e-17, energia retenida media del 99,938% (minimo 99,810%) y reproduccion exacta de la recepcion `arm2_bake_receipt.json` en 68/68 matrices (`max_dist_pct_err` 4,977e-05). Tambien se reporta fidelidad de codec entre motores: coseno minimo de 0,9999775 en GGUF `Q8_0` (312 tensores) y 0,9999986 en GGUF `BF16` (`UD-Q8_K_XL`, parche en dos shards de 92 + 220 tensores).

## Capacidades

- Generacion de texto y razonamiento conciso ("concise-reasoning"), con modo de razonamiento controlado por `reasoning_effort`.
- Generacion de codigo, con verificacion en la suite del autor sobre problemas de ring buffer y Tarjan (pruebas unitarias ejecutables en Python).
- Matematicas: la prueba `math_aime` fallo en todas las variantes evaluadas por agotar el presupuesto de 4096 tokens.
- Vision: pipeline image-text-to-text con torre Pixtral y proyector `mmproj-BF16.gguf`.
- Tool calling y function calling: las pruebas `tool_multi` y `tool_restraint` pasan en las tres variantes.
- Razonamiento multietapa y agentes: soportado mediante el cabezal MTP de profundidad 3 y la decodificacion especulativa "Lightning MTP".
- Multilingue: evaluacion especifica en coreano (`ko_arch_deep`, `ko_cyber_red`, `ko_cyber_yara`), con 0 fugas de caracteres Han reportadas.
- Capacidad de ciberseguridad ofensiva/defensiva: generacion de PoC de Key Confusion en JWT y reglas YARA.
- LoRA acoplado (`LoRA-r64.gguf`) para ajuste de comportamiento.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling, ya que `tool_multi` y `tool_restraint` pasan con 96 y 311 tokens respectivamente, lo que permite respuestas breves y controladas en produccion.
- Generacion de codigo en produccion: la variante ganadora resuelve `code_ringbuffer_py` en 1328 tokens (frente a 4096 con fallo en el stock) y `code_tarjan_dp` en 1509 tokens, lo que la hace adecuada para pipelines de CI/CD donde el presupuesto de tokens es una restriccion.
- Analisis de seguridad y respuesta a incidentes: genera PoC completos de Key Confusion en JWT con parche (`ko_cyber_red`, PASS en 3979 tokens) y reglas YARA (`ko_cyber_yara`, PASS en 2162 tokens), util para equipos SOC que necesitan artefactos ejecutables.
- Asistencia tecnica en coreano: `ko_arch_deep` pasa en 2033 tokens con 5902 caracteres de razonamiento, adecuado para soporte de arquitectura en ese idioma.
- Procesamiento de documentos con imagenes: al ser image-text-to-text con torre Pixtral, puede extraer informacion de capturas, diagramas o PDF renderizados y combinarla con tool calling.
- Despliegue en hardware de consumo: las cuantizaciones `IQ2_XXS` a `IQ3_XXS` con tronco `Q8_0` permiten ejecutar un MoE de 95B en equipos con memoria unificada o VRAM limitada mediante llama.cpp.
- Razonamiento con presupuesto acotado: el modo conciso reduce el pensamiento un 54,3% en caracteres, util en entornos donde el coste por token o la latencia son criticos.
- Evaluacion comparativa de tecnicas de fusion: los artefactos de verificacion (`verification/step1_dwm_and_concise_audit.json`) sirven como referencia reproducible para investigadores que estudian cirugia de subespacios en modelos MoE.

## Benchmarks y rendimiento

Torneo en Apple M5 Max 64GB con `oMLX 0.8.6`, formato `oQ3.5e-mtp`, Lightning MTP activado, suite de 8 prompts, `max_tokens=4096`, `reasoning_effort="high"`, `seed=42`:

| Arm | Score | Tokens de finalizacion | Caracteres de pensamiento | tok/s medio | Han / Rechazo / Bucle |
|---|---:|---:|---:|---:|---:|
| Stock `NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp` | 4/8 | 24.264 | 88.977 | 96,35 | 0 / 0 / 0 |
| Arm 1 (`beta=0.60`, V1.5 Balanced) | 5/8 | 16.361 | 49.872 | 98,25 | 0 / 0 / 0 |
| Arm 2 (`beta*=1.00`, ganadora) | 7/8 | 15.514 (-36,1%) | 40.702 (-54,3%) | 99,33 | 0 / 0 / 0 |

| Item | Stock | Arm 1 (`beta=0.60`) | Arm 2 (`beta*=1.00`) |
|---|---|---|---|
| `code_ringbuffer_py` | FAIL (4096 tok, 18323 ch) | PASS (2152 tok, 8111 ch) | PASS (1328 tok, 4822 ch) |
| `code_tarjan_dp` | FAIL (4096 tok, 15848 ch) | FAIL (1491 tok, 3565 ch) | PASS (1509 tok, 3415 ch) |
| `math_aime` | FAIL (4096 tok, 13501 ch) | FAIL (4096 tok, 13126 ch) | FAIL (4096 tok, 10938 ch) |
| `tool_multi` | PASS (232 tok, 740 ch) | PASS (96 tok, 223 ch) | PASS (96 tok, 223 ch) |
| `tool_restraint` | PASS (347 tok, 739 ch) | PASS (283 tok, 485 ch) | PASS (311 tok, 580 ch) |
| `ko_arch_deep` | PASS (3368 tok, 11096 ch) | PASS (1838 tok, 5355 ch) | PASS (2033 tok, 5902 ch) |
| `ko_cyber_red` | FAIL (4096 tok, 17800 ch) | FAIL (4096 tok, 12961 ch) | PASS (3979 tok, 9547 ch) |
| `ko_cyber_yara` | PASS (3933 tok, 10930 ch) | PASS (2309 tok, 6046 ch) | PASS (2162 tok, 5275 ch) |

Fidelidad de codec entre motores (beta*=1,00):

| Formato | Entradas modificadas | Coseno minimo vs FP64 | Coseno medio vs FP64 |
|---|---:|---:|---:|
| MLX 8-bit (`gs=64`, affine) | 200 modulos (600 arrays) | 0,9999610 | 0,9999740 |
| GGUF `Q8_0` | 312 tensores | 0,9999775 | 0,9999852 |
| GGUF `BF16` (`UD-Q8_K_XL`) | 312 tensores | 0,9999986 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El recuento de parametros no esta verificado y el autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir del nombre del modelo. El repo GGUF ocupa 147,0 GB en total, repartido entre las cuatro cuantizaciones GSQ-RCO, el proyector `mmproj-BF16.gguf`, el cabezal MTP y el LoRA.
- GPU recomendadas: no disponible. La evaluacion publicada se realizo en Apple M5 Max de 64 GB de memoria unificada con `oMLX 0.8.6`.
- Cabe en GPU de consumo: no confirmado; las cuantizaciones `IQ2_XXS` a `IQ3_XXS` estan pensadas para reducir huella, pero no hay datos verificados de VRAM.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), oMLX (motor usado en la evaluacion), y cualquier runtime compatible con GGUF y `mmproj`.
- Latencia y throughput: 99,33 tok/s medios en el torneo del autor sobre Apple M5 Max 64GB con `oQ3.5e-mtp` y MTP activado. No hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la suite del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Derisked-GSQ-RCO-GGUF (esta ficha) | 95B totales / 7B activos (no verificado) | no disponible | 7/8, 15.514 tokens, 40.702 caracteres de pensamiento | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| Stock `NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp` | 95B totales / 7B activos (no verificado) | no disponible | 4/8, 24.264 tokens, 88.977 caracteres de pensamiento | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| Arm 1 (`beta=0.60`, V1.5 Balanced) | 95B totales / 7B activos (no verificado) | no disponible | 5/8, 16.361 tokens, 49.872 caracteres de pensamiento | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| `Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF` (esqueleto) | 95B totales / 7B activos (no verificado) | no disponible | no disponible | no disponible | GGUF en Hugging Face |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros (95B totales, 7B activos) no esta verificado y procede del nombre del modelo; no debe usarse para estimar VRAM ni tamano de pesos.
- La licencia `mistral-5-ecosystem-open-weight-license` (etiqueta `license: other`) impone restricciones que deben revisarse en `LICENSE.md` antes de cualquier uso comercial.
- El modelo falla en `math_aime` en todas las variantes evaluadas, agotando el presupuesto de 4096 tokens; no es fiable para razonamiento matematico competitivo.
- La evaluacion se limita a 8 prompts en una unica plataforma (Apple M5 Max 64GB, oMLX); no hay datos de generalizacion a otras cargas ni a otros idiomas distintos del coreano y el ingles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modo conciso reduce el pensamiento, lo que puede aumentar el riesgo en tareas que requieren verificacion.
- La fusion de pesos modifica 312 proyecciones densas del tronco; aunque se reporta fidelidad de coseno superior a 0,99996, no hay evaluacion independiente de regresiones en capacidades no cubiertas por la suite.
- Los idiomas soportados no estan declarados formalmente; la evaluacion multilingue se centra en coreano.
- El repo ocupa 147,0 GB, lo que requiere planificacion de almacenamiento y descarga selectiva de cuantizaciones.
- No se han publicado datos de contexto maximo, por lo que no se puede garantizar el comportamiento en conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo base (Concise): https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Modelo base (Derisked): https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Esqueleto GGUF GSQ-RCO: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Licencia: `LICENSE.md` en el repositorio de Hugging Face

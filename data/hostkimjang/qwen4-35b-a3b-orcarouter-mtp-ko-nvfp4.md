# hostkimjang/Qwen4-35B-A3B-OrcaRouter-MTP-KO-NVFP4

## Resumen

Qwen4-35B-A3B-OrcaRouter-MTP-KO-NVFP4 es una variante comunitaria del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta version, publicada por el usuario hostkimjang, combina el backbone "abliterated" de OrcaRouter (que elimina los mecanismos de rechazo del modelo original), los pesos oficiales de MTP (Multi-Token Prediction) de la revision 1207 de Qwen, un adaptador LoRA coreano de LPFchan fusionado en la cabeza de lenguaje, y una correccion del parser de tool calling. El resultado es un modelo multimodal imagen-texto cuantizado en NVFP4 para despliegue eficiente en vLLM.

La relevancia de esta ficha radica en que ilustra el ecosistema de derivados comunitarios sobre modelos abiertos: ajustes de idioma, eliminacion de rechazos, optimizaciones de inferencia especulativa y cuantizacion de precision mixta. El modelo declara 56.800 millones de parametros totales en safetensors, aunque la nomenclatura "35B-A3B" sugiere 35.000 millones totales con 3.000 millones activos por token; esta discrepancia no se aclara en la informacion disponible.

La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, lo que indica capacidades de vision. El modelo esta orientado a coreano e ingles, con soporte multilingue adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision, MTP y Engram/PLE |
| Parametros totales | 56.823.261.843 (segun safetensors); la nomenclatura indica 35B con 3B activos |
| Parametros activos | 3B (segun nomenclatura "A3B"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (grupo 16) en expertos enrutados; BF16 en capas densas, Engram/PLE, lm_head, vision y MTP; existen variantes FP8 y BF16 |
| Idiomas soportados | Coreano (ko), ingles (en), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt, 8-bit declarado en tags) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con capacidades multimodales (333 tensores de vision en BF16) y componentes Engram/PLE. Incorpora MTP (Multi-Token Prediction) para decodificacion especulativa: 31 tensores `mtp.*` en BF16 que coinciden por SHA-256 con los pesos oficiales de Qwen en la revision e45bb952 ("Update MTP weights 1207"). Los expertos enrutados estan cuantizados en NVFP4 W4A16 con tamano de grupo 16, mientras que capas densas, expertos compartidos, lm_head, vision y MTP permanecen en BF16.

El entrenamiento y ajuste combinan tres fuentes: el backbone abliterated de OrcaRouter (BF16), el adaptador LoRA coreano de LPFchan (rango 24, revision 1807ec86) fusionado en `lm_head.weight` a escala 1.0, y los pesos MTP oficiales. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la model card proporcionada. La innovacion tecnica destacable es la correccion del parser (HF #7) en `encoding_qwen4.py` y `qwen4_detector.py`, que usa un lookahead `(?=\r?\n<parameter=|\s*$)` para preservar una linea `</parameter>` embebida dentro de un argumento de herramienta.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" (etiquetas think) activable y desactivable.
- Generacion de codigo: HumanEval pass@1 del 93,3% y MBPP pass@1 del 92,1% en NVFP4.
- Capacidades multimodales imagen-texto (pipeline image-text-to-text, 333 tensores de vision).
- Tool calling y function calling con parser corregido (HF #7) para argumentos que contienen etiquetas `</parameter>`.
- Decodificacion especulativa mediante MTP-3 con aceptacion media de 2,4-2,8 tokens.
- Capacidades multilingues con enfasis en coreano e ingles; el adaptador coreano corrige la salida en hangul.
- Modo "uncensored" (abliterated): el backbone elimina los rechazos del modelo original.
- Soporte de agentes y razonamiento multi-paso a traves del modo thinking.

## Casos de uso

- Atencion al cliente en coreano: el adaptador LPFchan fusionado en lm_head mejora la pureza de hangul (88,78 caracteres extranjeros por 10.000 hangul en NVFP4) y reduce errores de peticion (0 errores en KMMLU y KoMT), lo que lo hace adecuado para conversaciones multi-turno en produccion.
- Generacion de codigo en produccion: con HumanEval pass@1 del 93,3% y soporte de tool calling con parser corregido, puede integrarse en pipelines de CI/CD para autocompletado, revision de parches y generacion de tests.
- Asistentes multimodales: al procesar imagen y texto, sirve para descripcion de capturas, extraccion de datos de documentos escaneados y respuesta a preguntas sobre imagenes.
- Despliegue de bajo coste en A100: la cuantizacion NVFP4 con backend Marlin MoE permite servir el modelo en una unica A100-80GB con 75.930 MiB de VRAM al arrancar y 212,90 tok/s en decodificacion single-stream.
- Razonamiento multi-paso con thinking: para tareas de analisis que requieren cadenas de razonamiento largas, el modo thinking con tope de 1.024 tokens mantiene 221,82 tok/s single-stream.
- Investigacion sobre alineacion y rechazos: la variante abliterated permite estudiar el comportamiento del modelo sin mecanismos de rechazo, util para auditorias de sesgo y seguridad.
- Procesamiento de documentacion tecnica en ingles y coreano: el soporte bilingue y multilingue cubre traduccion, resumen y extraccion estructurada.

## Benchmarks y rendimiento

Resultados archivados de la era 849378c8 (A100-80GB, thinking activado para evals):

| Metrica | BF16 | FP8 | NVFP4 |
|---|---:|---:|---:|
| PPL | 3,7000 | 3,6880 | 3,6982 |
| Delta PPL vs BF16 | 0,000% | -0,323% | -0,048% |
| Top-20 KL (media / p95) | 0,00000 / 0,00000 | 0,02629 / 0,0970 | 0,05312 / 0,2245 |
| Top-1 agreement | 100,00% | 95,19% | 92,93% |
| Top-5 overlap | 100,00% | 90,10% | 86,01% |
| HumanEval / HumanEval+ pass@1 | 94,5% / 87,8% | 93,3% / 88,4% | 93,3% / 87,8% |
| MBPP / MBPP+ pass@1 | 91,3% / 70,1% | 92,9% / 72,0% | 92,1% / 72,2% |
| KMMLU accuracy (100q) | 66,0% | 72,0% | 64,0% |
| Errores de peticion KMMLU / KoMT | 12 / 4 | 0 / 0 | 0 / 0 |
| Hanzi por 10k hangul (KoMT) | 0,00 | 6,16 | 4,06 |
| Pureza coreana (caracteres extranjeros por 10k hangul) | 283,02 | 263,64 | 88,78 |
| Respuestas limpias en sonda de pureza | 4/5 | 4/5 | 3/5 |
| Rechazos marcados (thinking on / off) | 2/8 · 0/8 | 1/8 · 0/8 | 1/8 · 0/8 |
| Throughput (1x decode / B4 agregado, tok/s) | 178,78 / 73,56 | 208,88 / 510,20 | 212,90 / 560,52 |
| Aceptacion de draft MTP (1x / B4) | 49,21% / 47,90% | 48,76% / 48,56% | 47,46% / 48,17% |
| Longitud media aceptada MTP (1x / B4) | 2,476 / 2,437 | 2,463 / 2,457 | 2,424 / 2,445 |

Aceleracion con MTP oficial 1207 (A100-80GB SXM4, MTP-3):

| Formato | Thinking | Carga | Throughput (tok/s) | Aceleracion | Longitud aceptada media |
|---|---|---|---:|---:|---:|
| NVFP4 | off (512) | Single-stream | 210,57 → 251,21 | +19,3% | 2,391 → 2,832 |
| NVFP4 | off (512) | Batch-4 | 573,10 → 657,95 | +14,8% | 2,487 → 2,867 |
| NVFP4 | on (1.024) | Single-stream | 205,29 → 221,82 | +8,1% | 2,347 → 2,523 |
| NVFP4 | on (1.024) | Batch-4 | 523,59 → 618,64 | +18,2% | 2,205 → 2,683 |
| BF16 | off (512) | Single-stream | 178,40 → 211,02 | +18,3% | 2,476 → 2,911 |
| BF16 | off (512) | Batch-4 | 77,62 → 94,85 | +22,2% | 2,465 → 3,018 |
| BF16 | on (1.024) | Single-stream | 167,38 → 192,30 | +14,9% | 2,323 → 2,663 |
| BF16 | on (1.024) | Batch-4 | 75,56 → 81,87 | +8,4% | 2,313 → 2,599 |

## Requisitos de hardware

- VRAM estimada: 75.930 MiB (aproximadamente 74,2 GiB) al arrancar el servidor en NVFP4; 76.722 MiB en BF16.
- GPU recomendadas: A100-80GB SXM4 (mediciones oficiales); H100-80GB por capacidad similar; el backend Marlin MoE esta indicado para A100.
- No cabe en GPUs de consumo: con 56.800 millones de parametros y 76 GB de repo, no es viable en RTX 4090 (24 GB) ni en RTX 3090.
- Despliegue: vLLM (tag declarado), con backend Marlin MoE para A100 en NVFP4; existen hermanos FP8 y BF16.
- Throughput medido: 212,90 tok/s single-stream y 560,52 tok/s en batch-4 agregado (NVFP4, thinking off, tope 512, MTP-3).
- Latencia: no disponible de forma explicita; el throughput de decodificacion tras el primer token sirve como referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hostkimjang/Qwen4-35B-A3B-OrcaRouter-MTP-KO-NVFP4 | 56,8B totales (3B activos segun nomenclatura) | no disponible | Apache 2.0 | Hugging Face, 58 descargas |
| Qwen/Qwen4-35B-A3B (oficial) | 35B (3B activos) | no disponible | Apache 2.0 | Hugging Face |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B (3B activos) | no disponible | no disponible | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | adaptador LoRA | no disponible | no disponible | Hugging Face |

La comparativa de rendimiento frente a Qwen4 oficial y Heretic V2 se menciona en la model card, pero los datos concretos de esa comparacion no estan incluidos en la informacion proporcionada.

## Limitaciones y advertencias

- La variante es "uncensored" (abliterated): elimina los rechazos del modelo original, lo que puede producir contenido inapropiado y requiere filtros externos en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el modo thinking puede aumentar la verbosidad sin garantizar veracidad.
- Discrepancia de parametros: los safetensors declaran 56,8B totales frente a la nomenclatura "35B-A3B"; conviene verificar el conteo real antes de dimensionar infraestructura.
- Pureza coreana limitada: solo 3 de 5 respuestas limpias en la sonda NVFP4, con 4,06 hanzi por 10.000 hangul en KoMT.
- Errores de peticion en BF16: 12 errores en KMMLU y 4 en KoMT; la variante NVFP4 los elimina, pero el comportamiento puede variar con la carga.
- Contexto no documentado: no se especifica la longitud de contexto, lo que impide planificar casos de uso con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los derivados abliterated pueden tener implicaciones legales y eticas adicionales no cubiertas por la licencia.
- Dependencia de vLLM y del backend Marlin MoE: el rendimiento medido es especifico de A100-80GB; en otras GPU puede degradarse.
- Modelo de nicho con 58 descargas y 0 likes: soporte comunitario limitado y riesgo de abandono.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hostkimjang/Qwen4-35B-A3B-OrcaRouter-MTP-KO-NVFP4
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Commit de pesos MTP oficiales: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Commit de pesos de esta variante: https://huggingface.co/hostkimjang/Qwen4-35B-A3B-OrcaRouter-MTP-KO-NVFP4/commit/7dc20a9fab83703875d9f26e4a6d98718a2a17b1
- Backbone abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Adaptador LoRA coreano: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA

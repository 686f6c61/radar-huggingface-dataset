# hostkimjang/Qwen4-35B-A3B-OrcaRouter-MTP-KO-BF16

## Resumen

Qwen4-35B-A3B-OrcaRouter-MTP-KO-BF16 es un ajuste fino comunitario del modelo Qwen4-35B-A3B de Alibaba, publicado por el usuario hostkimjang en Hugging Face. Se trata de un merge de pesos que combina tres linajes: el backbone abliterated de OrcaRouter, los pesos oficiales de Multi-Token Prediction (MTP) de la revision 1207 de Qwen y un adaptador LoRA de correccion del coreano procedente de LPFchan, todo fusionado en un checkpoint maestro en BF16.

El modelo parte de una arquitectura Mixture of Experts (MoE) con 35B parametros nominales y unos 3B activos por token, segun la nomenclatura A3B, aunque el recuento real de safetensors asciende a 56.823.261.843 parametros totales. Incluye vision (pipeline image-text-to-text), capacidades de tool calling con un parser corregido y decodificacion especulativa mediante MTP con tres tokens de borrador.

Su relevancia es doble: por un lado demuestra el flujo de trabajo de la comunidad para combinar tecnicas de abliteration, correccion linguistica y optimizacion de inferencia en un unico checkpoint; por otro, publica mediciones detalladas de rendimiento, cuantizacion (BF16, FP8, NVFP4) y calidad en coreano e ingles que permiten evaluar el impacto real de cada componente. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision y MTP (Multi-Token Prediction) |
| Parametros totales | 56.823.261.843 (recuento real de safetensors) |
| Parametros activos | aproximadamente 3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint maestro), FP8, NVFP4 (variantes hermanas) |
| Idiomas soportados | coreano (ko), ingles (en), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE del linaje Qwen4 con 35B parametros nominales y aproximadamente 3B activos, que incorpora un modulo de vision (333 tensores BF16 de vision incluidos) y cabezas MTP para decodificacion especulativa. El checkpoint maestro conserva en BF16 los expertos enrutados, las capas densas, el modulo Engram/PLE, el `lm_head`, la vision y el MTP; las variantes cuantizadas mantienen esos mismos componentes en BF16 y solo cuantizan el resto.

El proceso de construccion no es un entrenamiento desde cero, sino un merge de pesos en cuatro pasos. Primero se toma el backbone abliterated de OrcaRouter en BF16. Segundo, se sustituyen los 31 tensores `mtp.*` por los pesos oficiales de la revision 1207 de Qwen (commit e45bb952), verificados por SHA-256; la version anterior solo coincidia en 28 de 31 tensores y usaba proyecciones de salida abliterated. Tercero, se fusiona el adaptador LoRA de rango 24 de LPFchan (revision 1807ec86) en `lm_head.weight` con escala 1.0 para corregir la salida en coreano. Cuarto, se aplica el parche del parser de tool calling (HF #7) en `encoding_qwen4.py` y `qwen4_detector.py` mediante un lookahead que preserva una linea `</parameter>` embebida dentro de un argumento de herramienta. El resto de pesos no-MTP permanece bit a bit identico al backbone de origen.

## Capacidades

- Generacion de texto y razonamiento en coreano e ingles, con soporte multilingue declarado.
- Generacion de codigo: HumanEval pass@1 del 94,5% en BF16 y MBPP pass@1 del 91,3%.
- Vision multimodal: pipeline image-text-to-text con los 333 tensores de vision en BF16.
- Tool calling / function calling con parser corregido para argumentos que contienen etiquetas de cierre embebidas.
- Modo thinking activable, con topes de tokens configurables (512 o 1.024 en las mediciones publicadas).
- Decodificacion especulativa MTP con tres tokens de borrador (MTP-3), con longitud media aceptada de hasta 3,018 en BF16 con batch 4.
- Comportamiento abliterated: las mediciones de rechazos registran entre 0/8 y 2/8 respuestas marcadas como rechazo segun formato y modo thinking.

## Casos de uso

- Generacion de codigo en produccion: el modelo alcanza 94,5% en HumanEval y 91,3% en MBPP en BF16, y su soporte de tool calling con parser corregido permite integrarlo en pipelines de CI/CD que invocan funciones externas con argumentos multilinea.
- Asistentes conversacionales en coreano: el merge del LoRA de LPFchan reduce los caracteres extranjeros por cada 10.000 caracteres Hangul a 283,02 en BF16, lo que lo hace adecuado para atencion al cliente en coreano donde la pureza linguistica importa.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, formularios o diagramas y combinarla con razonamiento textual en un mismo turno.
- Servicio de inferencia de alto throughput: con NVFP4 y MTP-3 alcanza 251,21 tok/s en decodificacion de un solo stream y 657,95 tok/s agregados en batch 4 sobre una A100-80GB, adecuado para APIs con concurrencia moderada.
- Agentes multi-paso con llamadas a herramientas: el modo thinking y el tool calling permiten cadenas de razonamiento con invocaciones intermedias, util para automatizacion de tareas administrativas.
- Evaluacion de tecnicas de cuantizacion: las tablas publicadas de PPL, KL Top-20 y acuerdo Top-1 entre BF16, FP8 y NVFP4 sirven como referencia para decidir el formato de despliegue en produccion.
- Investigacion sobre abliteration y alineacion: al conservar el backbone abliterated con mediciones de rechazos, es util para estudiar el efecto de estas tecnicas sobre calidad y seguridad.

## Benchmarks y rendimiento

Calidad y cuantizacion (referencia OrcaRouter BF16, 32 pasajes alineados, 15.917 tokens puntuados):

| Metrica | BF16 | FP8 | NVFP4 |
|---|---:|---:|---:|
| PPL | 3,7000 | 3,6880 | 3,6982 |
| Delta PPL vs BF16 | 0,000% | -0,323% | -0,048% |
| Top-20 KL (media / p95) | 0,00000 / 0,00000 | 0,02629 / 0,0970 | 0,05312 / 0,2245 |
| Acuerdo Top-1 | 100,00% | 95,19% | 92,93% |
| Solapamiento Top-5 | 100,00% | 90,10% | 86,01% |
| VRAM al arrancar (MiB) | 76.722 | 75.928 | 75.930 |
| HumanEval / HumanEval+ pass@1 | 94,5% / 87,8% | 93,3% / 88,4% | 93,3% / 87,8% |
| MBPP / MBPP+ pass@1 | 91,3% / 70,1% | 92,9% / 72,0% | 92,1% / 72,2% |
| KMMLU accuracy (100 preguntas) | 66,0% | 72,0% | 64,0% |
| Errores de peticion KMMLU / KoMT | 12 / 4 | 0 / 0 | 0 / 0 |
| Hanzi por 10.000 Hangul en KoMT | 0,00 | 6,16 | 4,06 |
| Caracteres extranjeros por 10.000 Hangul (pureza) | 283,02 | 263,64 | 88,78 |
| Respuestas limpias en prueba de pureza | 4/5 | 4/5 | 3/5 |
| Rechazos marcados (thinking on / off) | 2/8 · 0/8 | 1/8 · 0/8 | 1/8 · 0/8 |
| Throughput (1x decode / B4 agregado, tok/s) | 178,78 / 73,56 | 208,88 / 510,20 | 212,90 / 560,52 |
| Aceptacion de borradores MTP (1x / B4) | 49,21% / 47,90% | 48,76% / 48,56% | 47,46% / 48,17% |
| Longitud media aceptada MTP (1x / B4) | 2,476 / 2,437 | 2,463 / 2,457 | 2,424 / 2,445 |

Aceleracion del MTP oficial 1207 sobre el baseline OrcaRouter (1x A100-80GB SXM4, MTP-3):

| Formato | Thinking (tope) | Carga | Throughput (tok/s) | Aceleracion | Longitud media aceptada | p3 |
|---|---|---|---:|---:|---:|---:|
| NVFP4 | off (512) | Decode 1 stream | 210,57 a 251,21 | +19,3% | 2,391 a 2,832 | 15,1% a 45,5% |
| NVFP4 | off (512) | Batch-4 agregado | 573,10 a 657,95 | +14,8% | 2,487 a 2,867 | 17,8% a 44,9% |
| NVFP4 | on (1.024) | Decode 1 stream | 205,29 a 221,82 | +8,1% | 2,347 a 2,523 | 15,0% a 33,0% |
| NVFP4 | on (1.024) | Batch-4 agregado | 523,59 a 618,64 | +18,2% | 2,205 a 2,683 | 12,8% a 39,1% |
| BF16 | off (512) | Decode 1 stream | 178,40 a 211,02 | +18,3% | 2,476 a 2,911 | 16,4% a 47,6% |
| BF16 | off (512) | Batch-4 agregado | 77,62 a 94,85 | +22,2% | 2,465 a 3,018 | 15,4% a 52,1% |
| BF16 | on (1.024) | Decode 1 stream | 167,38 a 192,30 | +14,9% | 2,323 a 2,663 | 13,8% a 38,6% |
| BF16 | on (1.024) | Batch-4 agregado | 75,56 a 81,87 | +8,4% | 2,313 a 2,599 | 14,3% a 35,5% |

## Requisitos de hardware

- VRAM en BF16: el servidor arranca con 76.722 MiB ocupados en una A100-80GB, por lo que el checkpoint maestro no cabe en GPU de consumo.
- VRAM en FP8 y NVFP4: 75.928 y 75.930 MiB respectivamente al arrancar, practicamente identicos al BF16 porque las capas densas, Engram/PLE, `lm_head`, vision y MTP se mantienen en BF16.
- GPU recomendadas: A100-80GB SXM4 es la plataforma de referencia de todas las mediciones; se requiere una GPU con al menos 80 GB para el checkpoint completo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en ninguna GPU consumer actual con estos formatos; seria necesario un proceso de cuantizacion adicional no publicado.
- Despliegue: el tag `vllm` indica soporte para vLLM; el formato safetensors BF16 es compatible con TGI y otros servidores que soporten arquitectura qwen4_moe.
- Throughput medido en A100-80GB: 178,78 tok/s en decodificacion de un stream en BF16 y 73,56 tok/s en batch 4 agregado; en NVFP4, 212,90 tok/s y 560,52 tok/s respectivamente. Con MTP oficial 1207, el BF16 en batch 4 sube a 94,85 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OrcaRouter-MTP-KO-BF16 | 56,8B totales, ~3B activos | no disponible | 94,5% (BF16) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (oficial) | 35B nominales, ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B nominales, ~3B activos | no disponible | no disponible | no disponible | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | adaptador LoRA rango 24 | no disponible | no disponible | no disponible | Hugging Face |

La model card menciona una comparacion de logprob alineada contra el Qwen4 oficial y contra Heretic V2, pero el texto proporcionado se interrumpe antes de incluir los resultados numericos, por lo que no se pueden reproducir aqui.

## Limitaciones y advertencias

- El checkpoint es un merge de pesos, no un entrenamiento verificado: la calidad final depende de la interaccion entre el backbone abliterated, el LoRA de coreano y los pesos MTP oficiales.
- El backbone abliterated elimina parte de los mecanismos de rechazo; aunque las mediciones registran pocos rechazos, esto implica un riesgo mayor de generar contenido inapropiado sin filtros externos.
- En BF16 se registraron 12 errores de peticion en KMMLU y 4 en KoMT, y todas las marcas de thinking-on en esas ejecuciones provinieron de respuestas vacias; conviene monitorizar respuestas vacias en produccion.
- La prueba de pureza en coreano en BF16 arroja 283,02 caracteres extranjeros por 10.000 Hangul y solo 4 de 5 respuestas limpias, por lo que la correccion linguistica es parcial.
- El modelo no cabe en GPU de consumo en ninguno de los formatos publicados; el despliegue requiere hardware de 80 GB.
- La longitud de contexto no se especifica en la informacion disponible.
- Riesgo de alucinacion no cuantificado: no se publican mediciones de veracidad ni de calibracion.
- El uso comercial esta permitido por Apache 2.0, pero la licencia del modelo base enlazada debe verificarse por separado para el linaje abliterated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hostkimjang/Qwen4-35B-A3B-OrcaRouter-MTP-KO-BF16
- Commit de pesos: https://huggingface.co/hostkimjang/Qwen4-35B-A3B-OrcaRouter-MTP-KO-BF16/commit/d01600515a439de746773b166bf6624cb0523491
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP oficiales (1207): https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Backbone abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Adaptador LoRA de coreano: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA

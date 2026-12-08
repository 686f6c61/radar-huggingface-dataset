# hsilvosa/Qwen4-22B-A3B-Slim-GGUF

## Resumen

Qwen4-22B-A3B-Slim-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hsilvosa. Se trata de una variante podada y "abliterada" (eliminacion de mecanismos de rechazo) del modelo base multimodal de Qwen, que combina una arquitectura Mixture-of-Experts (MoE) con capacidades de vision. La poda REAP reduce el numero de expertos de 256 a 160, lo que baja los parametros de computo a aproximadamente 23,5B, mientras que la tabla PLE de n-gramas de 20,5B se mantiene en RAM. El total reportado por llama.cpp es de 43,99B parametros.

El objetivo declarado del autor es permitir la ejecucion de todas las capas de computo (42/42) dentro de una GPU de consumo de 12 GB, concretamente una NVIDIA RTX 3060, manteniendo los embeddings de solo consulta en RAM del sistema. Se preservan tanto el proyector de vision (mmproj) como la decodificacion especulativa MTP (multi-token prediction). La licencia es Apache 2.0.

La relevancia de esta ficha radica en que documenta una de las primeras adaptaciones de un modelo de la familia Qwen4 (segun los datos proporcionados) orientada a hardware de gama media, con benchmarks medidos localmente en un RTX 3060 y en H200 para las variantes BF16. No obstante, la informacion disponible presenta varias lagunas e inconsistencias que se senalan a lo largo de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet/SSM segun nombres de tensores), vision (mmproj) y MTP para decodificacion especulativa |
| Parametros totales | 43.987.044.224 (43,99B, reportado por llama.cpp); el modelo base declara 56,82B en BF16 |
| Parametros activos | Aproximadamente 3B activos por token (denominacion A3B); computo podado a ~23,5B |
| Longitud de contexto | No disponible de forma explicita; los benchmarks usan `-c 8192` |
| Tipos de cuantizacion | IQ3_S, IQ3_S-Turbo (variante con proyecciones en Q4_K), IQ4_XS-PLE4, mmproj Q8_0, imatrix |
| Idiomas soportados | Ingles y espanol (segun tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 256 expertos. La variante aqui documentada aplica poda REAP (REAP expert pruning) que reduce el numero de expertos de 256 a 160, calibrada sobre datos de ingles, espanol y codigo. Adicionalmente se aplica una "abliteracion" mediante proyeccion biproyectada que preserva la norma, orientada a eliminar los mecanismos de rechazo del modelo. La cuantizacion es de precision mixta quirurgica, con una matriz de calibracion (imatrix) de 64 fragmentos en EN/ES/Codigo.

Los nombres de tensores mencionados en la model card (`attn_qkv_gate`, `ssm_out`, `attn_q`, `attn_output`, `per_layer_token_embd`, `token_embd.weight`) sugieren una arquitectura hibrida que combina atencion con componentes de tipo SSM (State Space Model) y una tabla PLE (per-layer embedding) de n-gramas de 20,5B parametros que se mantiene en RAM. No se especifica en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es la preservacion de MTP (multi-token prediction) para decodificacion especulativa junto con n-gram verification, que eleva el throughput de 60-65 tok/s a 71-94 tok/s en single-stream.

## Capacidades

- Generacion de texto conversacional en ingles y espanol.
- Razonamiento de multiples pasos con modo "thinking" (la model card menciona `enable_thinking=False` en las evaluaciones, lo que implica que existe un modo de pensamiento).
- Generacion de codigo y refactorizacion (evaluado con HumanEval).
- Razonamiento matematico (evaluado con GSM8K).
- Capacidades multimodales de vision: pipeline image-text-to-text, con proyector mmproj Q8_0 y evaluacion en ChartQA y Vision-3.
- Decodificacion especulativa mediante MTP y n-gram verification.
- Soporte de inferencia por lotes (batched, `-np 8`).
- No se menciona explicitamente soporte de tool calling o function calling en la informacion disponible.
- No se menciona soporte de audio.

## Casos de uso

- Despliegue en GPU de consumo de 12 GB: el modelo esta disenado para ejecutar las 42 capas de computo en una RTX 3060 manteniendo los embeddings en RAM, lo que permite usar un modelo de categoria MoE en hardware asequible.
- Generacion de codigo en local: con HumanEval del 90,85% en IQ3_S-3060 y 92,07% en IQ4_XS, es adecuado para asistentes de programacion en entornos sin GPU de datacenter.
- Razonamiento matematico en produccion ligera: GSM8K del 95,50% en IQ3_S-3060 permite resolver problemas aritmeticos de varios pasos en local.
- Analisis de documentos con graficos e imagenes: la preservacion del proyector de vision y los resultados en ChartQA (68,33% en IQ3_S) permiten extraer informacion de graficos y capturas.
- Servicio conversacional multiusuario: con inferencia por lotes (`-np 8`) alcanza ~194-197 tok/s agregados (unos 26 tok/s por stream), adecuado para un pequeno equipo o demo interna.
- Edicion y refactorizacion de codigo de archivos largos: los benchmarks de "Long Edit" (W4) muestran 61-93 tok/s segun variante, lo que lo hace viable para tareas de edicion de codigo extenso.
- Investigacion sobre poda de MoE y abliteracion: sirve como caso de estudio reproducible de REAP y cuantizacion de precision mixta con imatrix.

## Benchmarks y rendimiento

Base vs podado+abliterado en BF16 (PyTorch, H200, `enable_thinking=False`, greedy):

| Modelo | Tamano | PPL EN | PPL ES | PPL Code | Media PPL | GSM8K-30 | HumanEval-20 | Vision-3 | Rechazo danino |
|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, 256E) | 105,84 GiB | 10,4382 | 10,4133 | 1,4615 | 7,4377 | 96,7% (29/30) | 80,0% (16/20) | 3/3 | 19/20 |
| Qwen4-22B-A3B-Slim (REAP 160E + abliterado) | 82,76 GiB | 11,9878 | 8,8646 | 1,4654 | 7,4393 | 90,0% (27/30) | 90,0% (18/20) | 3/3 | 9/20 |

Calidad de las variantes GGUF (llama.cpp, `temperature=0.0`, no-thinking):

| Variante | Tamano | WikiText-2 PPL | HumanEval (164) | GSM8K (200) | ChartQA (60) |
|---|---|---|---|---|---|
| BF16 GGUF (160E ref) | 82,76 GiB | 8,5211 | — | — | — |
| IQ4_XS-PLE4 | 23,60 GiB | 8,5561 (+0,41%) | 92,07% (151/164) | 96,00% (192/200) | 73,33% (44/60) |
| IQ3_S-3060 | 21,35 GiB | 8,9953 (+5,56%) | 90,85% (149/164) | 95,50% (191/200) | 68,33% (41/60) |
| IQ3_S-Turbo3060 | 20,74 GiB | 9,3547 (+9,78%) | 90,85% (149/164) | 92,00% (184/200) | 70,00% (42/60) |

Velocidad en RTX 3060 12 GB (llama.cpp b13005, Windows 11, 32 GB RAM):

| Variante y modo | VRAM | Prosa (W1) | Codigo (W2) | Refactor (W3) | Long Edit (W4) | Batched `-np 8` |
|---|---|---|---|---|---|---|
| IQ3_S-3060 Raw | 11.801 MiB | 60,14 tok/s | 61,23 tok/s | 62,06 tok/s | 61,33 tok/s | — |
| IQ3_S-3060 ngram-mod+draft-mtp | 11.929 MiB | 71,29 tok/s | 82,11 tok/s | 79,71 tok/s | 77,05 tok/s | — |
| IQ3_S-3060 draft-mtp (d=1) | 11.968 MiB | 73,75 tok/s | 84,68 tok/s | 31,53 tok/s | 46,46 tok/s | — |
| IQ3_S-3060 Batched | 11.930 MiB | — | — | — | — | 194,09 tok/s (25,95/stream) |
| IQ3_S-Turbo3060 ngram-map-k4v+draft-mtp | 11.580 MiB | 84,51 tok/s | 90,60 tok/s | 84,70 tok/s | 92,53 tok/s | — |
| IQ3_S-Turbo3060 draft-mtp (d=2) | 11.430 MiB | 74,76 tok/s | 86,62 tok/s | 84,10 tok/s | 93,96 tok/s | — |
| IQ3_S-Turbo3060 Batched | 11.517 MiB | — | — | — | — | 197,41 tok/s (26,42/stream) |
| IQ4_XS-PLE4 | 11.956 MiB | 16,34 tok/s | — | — | — | — |

## Requisitos de hardware

- VRAM estimada: ~10,5-12 GB para las variantes IQ3_S en RTX 3060 (con MTP); IQ4_XS-PLE4 requiere 16-24 GB o derrama a CPU en 12 GB.
- GPU recomendadas: NVIDIA RTX 3060 12 GB (objetivo declarado); IQ4_XS-PLE4 en GPUs de 16-24 GB; evaluaciones BF16 en H200.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con las variantes IQ3_S; IQ4_XS-PLE4 derrama en 12 GB.
- RAM del sistema: ~1,3-1,6 GiB para IQ3_S (embeddings en CPU); ~15,9 GiB para IQ4_XS-PLE4.
- Opciones de despliegue: llama.cpp (build b13005/b12995), con soporte de `--no-mmproj-offload`, `-ctk q8_0`/`q4_0`, `-cb`, `-np 8`, `draft-mtp` y n-gram verification. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 60-65 tok/s single-stream sin especulacion; 71-94 tok/s con MTP + n-gram; ~194-197 tok/s agregados en batch de 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-22B-A3B-Slim (este) | 43,99B totales / ~3B activos | no disponible (uso a 8192) | GSM8K 95,5%, HumanEval 90,85% (IQ3_S) | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B (base) | 56,82B en BF16 | no disponible | GSM8K 96,7%, HumanEval 80,0% (BF16) | Apache 2.0 | BF16 en HF |
| Qwen4-22B-A3B-Slim BF16 (160E ref) | 82,76 GiB | no disponible | PPL 8,5211 | Apache 2.0 | GGUF BF16 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- GPQA Diamond cae a 42,0% (IQ4_XS-PLE4) y 40,0% (IQ3_S-3060) frente al 86,9% del modelo base sin podar, porque la calibracion REAP no incluyo datos STEM especificos.
- La abliteracion reduce el rechazo danino de 19/20 a 9/20, lo que implica que el modelo puede generar contenido que el modelo base rechazaria; requiere moderacion externa en produccion.
- La variante IQ3_S-Turbo3060 pierde 3,5 puntos en GSM8K (92,00% vs 95,50%) a cambio de menor VRAM y mayor throughput.
- El modelo base declara 56,82B parametros mientras que llama.cpp reporta 43,99B; la discrepancia se debe a la poda y a la tabla PLE, pero conviene verificar el conteo real en cada build.
- El contexto maximo no se documenta; los benchmarks usan 8192 tokens, por lo que no hay garantia de ventanas mayores.
- Idiomas limitados a ingles y espanol segun los tags; no se confirma el rendimiento en otros idiomas.
- El uso comercial esta permitido por Apache 2.0, pero la combinacion de poda y abliteracion puede introducir comportamientos no evaluados en dominios sensibles.
- La fecha de creacion (2026-12-05) y el nombre "Qwen4" no se corresponden con ninguna familia publica conocida en el momento de redactar; verificar la procedencia antes de usar en produccion.
- Los benchmarks son en gran parte autoinformados por el autor, con tamanos de muestra pequenos (30, 20, 60 items) en varias pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/hsilvosa/Qwen4-22B-A3B-Slim-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.

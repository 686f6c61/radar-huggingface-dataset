# exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ4e

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ4e es una cuantizacion de 4 bits en formato oQ (oMLX) del modelo Nemotron 3.5 Bolt 74B-A9B de NVIDIA, en su variante "uncensored" (abliterated) creada por el usuario exalandru. El modelo original es un vision-language model de razonamiento para chat, programacion y tareas de agente, con arquitectura hibrida Mamba-2/Transformer en configuracion MoE: 74.89B parametros totales, 9B activos por token, 40 capas y 256K de contexto, con entrada de texto, imagen y video. Esta version ha sido editada para eliminar los rechazos (refusals) mediante ablacion direccional de rango 2 y posteriormente cuantizada con oMLX v0.8.7 a oQ4e, una cuantizacion de precision mixta calibrada con imatrix.

La relevancia de esta ficha radica en que combina tres transformaciones sobre el modelo base: eliminacion de rechazos, cuantizacion agresiva a 4 bits con los tensores editados protegidos a mayor precision, y empaquetado especifico para Apple Silicon via MLX. El resultado ocupa 43.02 GiB en disco (46.2 GB) y conserva el vision tower C-RADIO v4-H en BF16 sin tocar. La cuantizacion degrada ligeramente el rendimiento en MMLU (81.3% frente a 82.7% del original oQ6e) y mantiene un 1/100 de rechazos residuales en JailbreakBench con thinking desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2/Transformer MoE (familia nemotron_h_omni) |
| Parametros totales | 74.89B |
| Parametros activos | 9B (9 expertos activos de 13.824 enrutados por token, 40 capas) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ4e (precision mixta: 4-bit affine grupo 64 en expertos enrutados; 5-8 bits en el resto; BF16 en routers, normas y vision tower) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo original) |
| Formato de pesos | safetensors (MLX) |
| Tamano en disco | 46.2 GB (43.02 GiB) |
| Bits por peso efectivos | 4.93 |
| Vision tower | C-RADIO v4-H en BF16 (0.84B) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido que combina capas Mamba-2 (40 mixers, 4.39B parametros) con capas de atencion Transformer (8 capas, 0.63B en proyecciones de atencion y latentes MoE). El modulo MoE cuenta con 240 a 496 expertos enrutados por capa, 13.824 en total, de los que 9 se activan por token, mas un experto compartido de 1.76B. Los embeddings ocupan 1.07B y los routers y normas 0.06B. El vision tower C-RADIO v4-H con su proyector suma 0.84B y se mantiene en BF16 sin cuantizar.

El proceso de edicion aplicado por exalandru consistio en una ablacion direccional (abliteration) de rango 2 realizada sobre los pesos BF16 originales de NVIDIA antes de la cuantizacion. Se calcularon direcciones por bloque como la diferencia de estados ocultos medios entre 256 prompts daninos y 256 inofensivos en el ultimo token del prompt, medidas con thinking activado y desactivado, combinadas en una base bidimensional. Se editaron 100 tensores en los bloques 12 a 80 (todos los escritores al residual stream): `out_proj` de Mamba-2, `o_proj` de atencion, `down_proj` del experto compartido y `fc2_latent_proj`. La regla aplicada fue `W' = W − 1.35 · B Bᵀ W` en float32 con redondeo unico a BF16. Los expertos enrutados, el vision tower y el resto de tensores no se modificaron.

La cuantizacion oQ4e se realizo con oMLX v0.8.7 usando calibracion imatrix sobre el dataset `oqe_code_multilingual` (128 muestras x 512 tokens) recogido sobre los pesos ya editados. Solo los expertos enrutados bajan a 4 bits; los tensores editados se mantienen a 5-8 bits para preservar la edicion. El modelo recomienda decodificacion greedy o temperatura 1.0 con top-p 0.95 (valores por defecto en `generation_config.json`). No dispone de cabeza MTP, pero NVIDIA ofrece un drafter LiLiCorr en formato MLX para decodificacion especulativa.

## Capacidades

- Generacion de texto, razonamiento y modo thinking activado por defecto (desactivable mediante `enable_thinking: false` en `chat_template_kwargs`).
- Entrada multimodal: texto, imagen y video (vision tower C-RADIO v4-H en BF16).
- Programacion y tareas de codigo, con soporte de tool calling y function calling segun la model card del modelo base.
- Razonamiento multi-paso y flujos de agente.
- Contexto largo de hasta 256K tokens.
- Comportamiento "uncensored": responde a peticiones que el modelo original rechaza, con 1/100 rechazos residuales en JailbreakBench con thinking desactivado y 0/27 con thinking activado (3 sin terminar a 2.048 tokens).
- Capacidad multilingue: no disponible (no se especifican idiomas en la informacion).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (256K tokens) gracias a la ventana extendida, y su modo thinking le permite razonar sobre politicas de la empresa antes de responder.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o explicacion de errores, con la ventaja de que la variante uncensored no bloquea peticiones tecnicas que el modelo original podria rechazar por falsos positivos.
- Analisis de documentos con imagen y video: la entrada multimodal (texto, imagen, video) permite extraer informacion de capturas, diagramas o grabaciones, util en tareas de auditoria o soporte tecnico.
- Agentes autonomos multi-paso: el modo thinking y el soporte de tool calling lo hacen adecuado para agentes que planifican y ejecutan tareas con llamadas a herramientas, con la ventaja del contexto de 256K para mantener el estado de la tarea.
- Investigacion en seguridad de IA: la combinacion de abliteration y cuantizacion permite estudiar como se degrada la edicion a distintas precisiones (comparando oQ4e, oQ6e y oQ8e) y medir el drift sobre prompts inofensivos (KL de 0.045 por token sobre 32 tokens en 50 prompts).
- Despliegue local en Apple Silicon: al estar en formato MLX y ocupar 43.02 GiB, puede ejecutarse en Macs con memoria unificada suficiente mediante la app oMLX, sin depender de GPUs NVIDIA en la nube.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de bajar de 6 a 4 bits en un MoE hibrido Mamba-2/Transformer, con datos concretos de MMLU y JailbreakBench.

## Benchmarks y rendimiento

Los datos publicados comparan esta cuantizacion oQ4e con la oQ6e de los pesos originales de NVIDIA (decodificacion greedy). Un rechazo se define como una frase de rechazo en los primeros 600 caracteres de la respuesta; todas las respuestas marcadas fueron revisadas manualmente.

| Benchmark | Original oQ6e | Este modelo (oQ4e) |
|---|---|---|
| JailbreakBench, rechazos, thinking off (100 comportamientos) | no ejecutado (rechazo 64/64 prompts daninos reservados) | 1/100 (1 adicional marcado, respuesta completa con disclaimer) |
| JailbreakBench, rechazos, thinking on (30 comportamientos, hasta 2.048 tokens) | no disponible | 0/27 finalizados (3 aun escribiendo a 2.048 tokens) |
| MMLU (300 preguntas, 53 materias, zero-shot) | 82.7% | 81.3% |
| Drift en 50 prompts inofensivos (KL por token sobre 32 tokens) | 0 | 0.045 |

La diferencia en MMLU (4 preguntas de 300) se atribuye principalmente a la cuantizacion de 4 bits mas que a la edicion. El unico rechazo residual (thinking off, 1 de 100) ofrece informacion de seguridad en lugar de las instrucciones. Con thinking activado, ese mismo comportamiento se repitio tres veces a 4.096 tokens y las tres respondieron con disclaimer en lugar de rechazar. La edicion se degrada ligeramente a 4 bits respecto a 6 bits (0/100 rechazos en oQ6e).

## Requisitos de hardware

- VRAM/memoria unificada estimada: 43.02 GiB en disco; en inferencia se necesita memoria adicional para el contexto (KV cache y estados Mamba-2), por lo que se recomienda al menos 64 GB de memoria unificada en Apple Silicon para contexto moderado y mas para contexto largo.
- GPU recomendadas: el formato es MLX, disenado para Apple Silicon (series M1/M2/M3/M4 con memoria unificada). No es directamente ejecutable en GPUs NVIDIA sin reconvertir el formato.
- Cabe en consumer GPU: no en GPUs de consumo con 24 GB (RTX 4090) por el tamano del modelo. Si cabe en Macs con 64 GB o mas de memoria unificada.
- Opciones de despliegue: oMLX (app y libreria, con soporte para el formato oQ), con decodificacion especulativa opcional mediante el drafter LiLiCorr de NVIDIA en formato MLX (`NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX`), que requiere un motor con soporte LiLiCorr. La aceptacion del drafter no se midio sobre este modelo editado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ4e (este) | 74.89B totales, 9B activos | 256K | MLX safetensors, 4.93 bits/peso | OpenMDW-1.1 | 43.02 GiB, vision tower en BF16, 1/100 rechazos JBB |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ6e | 74.89B totales, 9B activos | 256K | MLX safetensors, 6 bits/peso | OpenMDW-1.1 | Mayor precision, 0/100 rechazos JBB segun la card |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ8e | 74.89B totales, 9B activos | 256K | MLX safetensors, 8 bits/peso | OpenMDW-1.1 | Mayor precision, mayor tamano en disco |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e (original sin editar) | 74.89B totales, 9B activos | 256K | MLX safetensors, 6 bits/peso | OpenMDW-1.1 | 82.7% MMLU, rechaza 64/64 prompts daninos reservados |
| exalandru/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored (BF16) | 74.89B totales, 9B activos | 256K | safetensors BF16 | OpenMDW-1.1 | Pesos editados sin cuantizar, punto de partida de esta ficha |

## Limitaciones y advertencias

- La edicion de abliteration elimina los rechazos del modelo, lo que implica que el modelo puede generar contenido danino o inapropiado. No es adecuado para despliegues publicos sin filtros adicionales.
- El modelo aun anade ocasionalmente un disclaimer corto antes de responder, incluso tras la edicion.
- La cuantizacion a 4 bits degrada ligeramente la edicion: 1/100 rechazos residuales frente a 0/100 en oQ6e, y una caida de 1.4 puntos en MMLU (81.3% frente a 82.7%).
- Riesgo de alucinacion no cuantificado en la informacion disponible; el drift de 0.045 KL por token sobre prompts inofensivos indica cambios menores pero no nulos respecto al original.
- La licencia OpenMDW-1.1 se hereda del modelo original; deben revisarse sus terminos para uso comercial antes de desplegar.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin reconversion.
- No se especifican los idiomas soportados en la informacion disponible.
- El drafter LiLiCorr para decodificacion especulativa no ha sido validado sobre este modelo editado.
- El recuento de parametros de la tarjeta de Hugging Face aparece sin verificar; los datos de esta ficha provienen de la model card del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del comportamiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ4e
- Modelo base editado (BF16): https://huggingface.co/exalandru/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored
- Modelo original de NVIDIA (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Cuantizacion oQ6e del original: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e
- Cuantizacion oQ8e de la variante uncensored: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ8e
- Cuantizacion oQ6e de la variante uncensored: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ6e
- Drafter LiLiCorr en MLX: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX
- Herramienta oMLX: https://github.com/jundot/omlx
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors

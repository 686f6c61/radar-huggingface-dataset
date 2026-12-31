# azhu050/Agent-Venus-35BA3B-Radiance-IQ4R-V4-DFlash2

## Resumen

Agent-Venus-35BA3B-Radiance-IQ4R-V4-DFlash2 es una cuantizacion comunitaria en formato Radiance (`.rad`) del modelo inclusionAI/Agent-Venus-35BA3B, un fine-tune agentico de la familia Qwen4-35B-A3B con arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos. La publica el usuario azhu050 y anade al modelo base la torre de vision, el drafter especulativo incoai/Qwen4-35B-A3B-DFlash2 y una tabla de embeddings n-gram por capa (`ple_ngram`) de 19,07 GiB en `fp8_e4m3`.

El paquete se distribuye en dos escalones de cuantizacion: IQ4R (40,52 GiB) e IQ3R (37,95 GiB). La relevancia de esta ficha radica en que permite ejecutar un MoE agentico de 35B con vision y decodificacion especulativa en GPUs de consumo de 16-24 GB de VRAM, algo que el modelo original en BF16 no permite. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B) con atencion, SSM, hyper-connections, router y capa PLE n-gram |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Verificada hasta 204,8K tokens en IQ4R y 131K en IQ3R |
| Tipos de cuantizacion | IQ4R (u4 + TCQ 16, trunk i8 calibrado) e IQ3R (u3/u4/u5 + TCQ 16); PLE en `fp8_e4m3`; drafter en `fp4_e2m1` + `u2`; embeddings, vision y super-outliers en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Radiance (`.rad`), con `.recipe` y `.rad.sha256` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B totales con 3B activos por token, con atencion, capas SSM, hyper-connections y router, mas una tabla de embeddings n-gram por capa (`ple_ngram`, 160.003.584 x 128 en `fp8_e4m3`) que ocupa 19,07 GiB, aproximadamente la mitad de cada fichero. La cuantizacion se genero con el motor `stilldeadcode/radiance:2.13.0` (`rad-convert`, `libquant.so`), partiendo de las recetas `qwen4-35b-a3b-iqr-v4-df2` e `iq3r-v4-df2` de StillDeadcode y recalibrando sobre Agent-Venus-35BA3B.

La calibracion uso un forward pass en BF16 nativo + E4M3 sobre la capa PLE, con 448 documentos y 1.338.165 tokens (`calib_v3_768k` + `calib_train_512k`), capturando Hessianos nativos `RADGRAM2` en las 40 capas. Se protegieron en BF16 los 32 expertos super-outlier de mayor energia (top-4 en las 8 capas de mayor energia). El escalon IQ3R se construyo con `--reuse` sobre IQ4R, de modo que 12.457 pesos (29,99 GiB: PLE, vision, `output.weight`, `shexp`, `attn_k/v/output`, `ssm_out`, super-expertos BF16 y DFlash2) son identicos byte a byte en ambos escalones. El drafter DFlash2 anade 5 capas de borrador para decodificacion especulativa.

## Capacidades

- Generacion de texto con modo de razonamiento opcional (etiquetas think; en la prueba de humo se desactivo con `enable_thinking: false`).
- Tool calling / function calling nativo: la prueba de humo con `get_weather` devolvio `finish=tool_calls` limpio.
- Comportamiento agentico y razonamiento multi-paso, propio del fine-tune Agent-Venus.
- Vision: torre de vision BF16 con 27 bloques y merger; la prueba con una PNG roja de 16x16 devolvio `'red'`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa integrada mediante el drafter DFlash2 (5 capas).

## Casos de uso

- Agentes de tool calling en produccion: el modelo emite `finish=tool_calls` limpio y soporta contexto de hasta 131K-204,8K tokens, adecuado para orquestadores que encadenan varias llamadas a APIs en una sola sesion.
- Asistentes con vision en GPU de consumo: la torre de vision BF16 (0,83 GiB) permite tareas de descripcion de imagenes y extraccion de informacion en equipos de 16-24 GB de VRAM.
- Atencion al cliente multi-turno: la ventana verificada de 131K tokens en IQ3R (con 1,47 GiB de KV en `i8`) permite mantener historiales largos sin truncar.
- Generacion de codigo asistida por herramientas: el soporte nativo de function calling y el modo de razonamiento permiten integrarlo en pipelines de CI/CD como agente que consulta repositorios o ejecuta pruebas.
- Despliegue local en estaciones de trabajo: con IQ3R cabe 100% en VRAM en una RX 7900 XT de 20 GiB a 131K de contexto (15,78 GiB de pesos + 1,47 GiB de KV), con 1,14 GiB de margen.
- Investigacion sobre cuantizacion: los dos escalones (IQ4R e IQ3R) con componentes compartidos byte a byte permiten medir el impacto de la cuantizacion de expertos enrutados de forma aislada (~2,3 GiB de diferencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se incluyen mediciones de prueba de humo en RX 7900 XT 20 GiB (`gfx1100`, 64 GiB RAM, `stilldeadcode/radiance:2.13.0`):

| Prueba | Escalon | TTFT | Throughput | Notas |
|---|---|---|---|---|
| Texto (`enable_thinking: false`) | IQ3R | 0,14 s | 128,6 tok/s | Carga en 11,1 s, 0 warnings |
| Tool calling (`get_weather`) | IQ3R | 0,20 s | 391,6 tok/s | `finish=tool_calls` limpio |
| Vision (PNG roja 16x16) | IQ3R | 0,21 s | no disponible | Respuesta `'red'` |
| Carga a 131K | IQ4R | no disponible | no disponible | 16,46 GiB VRAM + 1,90 GiB expertos en RAM |
| Carga a 204,8K | IQ4R | no disponible | no disponible | 15,50 GiB VRAM + 2,85 GiB expertos en RAM |

## Requisitos de hardware

- VRAM estimada: IQ4R ~16,5 GiB a 131K con 1,90 GiB de expertos en RAM del host; IQ3R 15,78 GiB de pesos + 1,47 GiB de KV a 131K, todo en VRAM.
- GPU recomendadas: 24 GB o mas para IQ4R en modo `all_vram`; 16-20 GB para IQ3R en modo `expert_tiered`.
- Cabe en GPU de consumo: si, verificado en RX 7900 XT de 20 GiB (`gfx1100`); no hay datos de verificacion en GPUs NVIDIA.
- Opciones de despliegue: motor Radiance `stilldeadcode/radiance:2.13.0` (`rad-convert`, `libquant.so`, `rad-info -v`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,14-0,21 s y 128,6-391,6 tok/s en IQ3R sobre RX 7900 XT, segun la prueba de humo.
- RAM del host: 64 GiB en la configuracion verificada; la tabla PLE de 19,07 GiB se mapea desde disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-Radiance-IQ4R-V4-DFlash2 (esta ficha) | 35B totales / 3B activos | 204,8K verificado | Apache-2.0 | Radiance `.rad` | Hugging Face, 1.489 descargas |
| inclusionAI/Agent-Venus-35BA3B (base) | 35B totales / 3B activos | No disponible | Apache-2.0 | No disponible | Hugging Face |
| StillDeadcode/qwen4-35b-a3b-iqr-v4 (recetas) | 35B totales / 3B activos | No disponible | No disponible | Recetas Radiance | Hugging Face |
| incoai/Qwen4-35B-A3B-DFlash2 (drafter) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; el modo de razonamiento (etiquetas think) puede aumentar el consumo de tokens si no se desactiva.
- Limitaciones de contexto o idioma: el contexto verificado es de 131K en IQ3R y 204,8K en IQ4R; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache-2.0 heredada del modelo base, con el `LICENSE` original incluido; no se documentan restricciones adicionales.
- La verificacion se realizo unicamente en una RX 7900 XT (`gfx1100`) con el motor Radiance 2.13.0; no hay datos de compatibilidad con otras GPUs ni con otros motores de inferencia.
- El escalon IQ3R cuantiza los expertos enrutados a u3 en la mayoria de capas (error relativo medio 1,439e-01 en 9.188 pesos), lo que puede degradar la calidad frente a IQ4R.
- La tabla PLE de 19,07 GiB domina el tamano del fichero y se mapea desde disco; el rendimiento depende del almacenamiento.
- El modelo es una cuantizacion comunitaria no oficial del modelo base; no hay garantia de soporte ni de actualizaciones.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/azhu050/Agent-Venus-35BA3B-Radiance-IQ4R-V4-DFlash2
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Recetas Radiance IQR-V4: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Drafter especulativo: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Motor Radiance: https://radiance.stilldeadco.de/
- Perfil del autor de las recetas: https://huggingface.co/StillDeadcode

# fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF

## Resumen

Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF es una cuantizacion GGUF en formato IQ3_M del modelo Inkling-2-Mini, un modelo de arquitectura MoE de aproximadamente 26.070 millones de parametros totales, publicado por el usuario fritskarl sobre el checkpoint base de thinkingmachines/Inkling-2-Mini. La ficha corresponde a una receta concreta que combina varias modificaciones: la variante Unbound v3 de nokeepai (que elimina los rechazos del modelo), el ajuste "Fast" de Lucebox (que reduce aproximadamente a la mitad los tokens de razonamiento), y el adaptador final "pi" de harness-hub, entrenado por RL para el agente de programacion pi con esfuerzo de razonamiento alto. El resultado es un modelo de 12,0 GiB de peso en disco orientado a inferencia local en GPU de 16 GB.

La relevancia de esta publicacion radica en que empaqueta un agente de programacion local en un unico archivo GGUF de 12 GiB, con soporte de contexto de 64K en una tarjeta NVIDIA de 16 GB con configuracion especifica (`-ub 128`), y con un drafter MTP oficial (DSpark) para decodificacion especulativa. El modelo es de tipo texto unicamente y esta pensado para su uso con llama.cpp, LM Studio y Splash.

La licencia declarada es Apache 2.0. Los idiomas soportados no estan documentados en la informacion disponible. El modelo se distribuye como cuantizacion de terceros (no es un modelo oficial de Thinking Machines) y el autor advierte explicitamente de que se trata de un modelo sin censura que sigue instrucciones daninas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (layout `inkling2_loop`); expertos originales NVFP4/MXFP8 con el add-on Prime fusionado, atencion BF16; 24 capas |
| Parametros totales | 26.070.385.152 (26,07 B, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K en GPU NVIDIA de 16 GB con `-ub 128`; hasta 128K en Splash (Mac) |
| Tipos de cuantizacion | IQ3_M con imatrix (este repo); existe tambien build oQ4e MLX del mismo checkpoint |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (12,0 GiB); incluye `mtp.safetensors` (606 MiB, drafter DSpark oficial) e `imatrix-v3-fast-pi-final.gguf` (86 MiB) |

Otros datos del repo: tamano total del repositorio 13,6 GB; descargas 10.400; likes 1; creado el 2026-11-30 y actualizado el 2026-12-16; pipeline text-generation; libreria gguf.

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 24 capas y atencion BF16, derivado de thinkingmachines/Inkling-2-Mini. El checkpoint de partida es nokeepai/Inkling-2-Mini-Unbound v3 (revision `14d5c3e`), que conserva el layout original de Thinking Machines con expertos NVFP4/MXFP8 y el add-on Prime fusionado. Sobre esa base se aplican dos modificaciones adicionales: primero, el adaptador LoRA final de harness-hub (rank 32, alpha 64, fichero `Inkling-2-Mini-pi-adapted-lora-F16.gguf`, revision `610e917`), fusionado como `W + (alpha/r)·B·A` en los 96 tensores de atencion q/k/v/o; segundo, el delta "Fast" de Lucebox sobre `attn.wo_ud`, aplicado a las 24 capas, que reduce el numero de tokens de razonamiento aproximadamente a la mitad.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el modelo base. Si se documenta que el adaptador pi fue entrenado con RL para el agente pi con esfuerzo de razonamiento `high`, y que harness-hub midio +12,7 puntos en Terminal-Bench 2.1 bajo un limite de 1 hora y entre un 38 % y un 40 % menos de tokens de salida por tarea resuelta. La cuantizacion IQ3_M se construyo con imatrix y se valido con `--kl-divergence` de llama.cpp sobre 60 x 512 tokens de codigo y documentacion reservados: KL medio 0,0231, percentil 99 de 0,285, 96,3 % de coincidencia en top-1 y +0,78 % de perplejidad frente al GGUF BF16 de origen. El repo incluye un drafter MTP oficial (`mtp.safetensors`, DSpark) para runtimes que lo soporten.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno.
- Razonamiento con modo de pensamiento configurable (`reasoning_effort`, recomendado `high`), con etiquetas think en la plantilla de chat.
- Generacion de codigo y uso como agente de programacion en el harness pi.
- Tool calling / function calling; el autor reporta 10/10 llamadas bien formadas en la comprobacion del checkpoint con adaptador final.
- Razonamiento multi-paso y bucles de uso de herramientas (el test de "photo-gallery loop" completo 10/10 en dos ejecuciones, con 38 y 40 llamadas a herramientas).
- Salida concisa: el ajuste Fast reduce el gasto de tokens de pensamiento aproximadamente a la mitad.
- Sin censura por diseno: elimina rechazos y sigue instrucciones, incluidas las daninas (ver limitaciones).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no en esta build GGUF (texto unicamente); la build oQ4e MLX del mismo checkpoint anade vision en Apple Silicon.

## Casos de uso

- Agente de programacion local en estacion de trabajo: ejecutar pi contra un servidor llama.cpp local con `api: openai-completions` y `contextWindow` igual al `-c` del servidor, de modo que el agente compacte a tiempo; el adaptador pi esta entrenado especificamente para este flujo y reduce tokens de salida por tarea.
- Automatizacion de tareas de terminal (Terminal-Bench 2.1): el adaptador final reporta +12,7 puntos frente al checkpoint previo bajo limite de 1 hora, lo que lo hace adecuado para agentes que ejecutan comandos y editan ficheros en bucle.
- Asistente de codigo en GPU de 16 GB: con IQ3_M (12,0 GiB) y `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 -ub 128 -b 512 -c 65536 -np 1` cabe en una tarjeta NVIDIA de 16 GB headless y ofrece 64K de contexto.
- Generacion de codigo y documentacion en pipelines internos: la cuantizacion conserva el 96,3 % de coincidencia top-1 frente al BF16, suficiente para tareas de autocompletado y refactorizacion con verificacion posterior.
- Despliegue en Mac con decodificacion especulativa: mediante Splash con `--draft-model incoai/Inkling-2-Mini-DFlash2` y `--max-context 128K`, usando el drafter MTP incluido en el repo.
- Prototipado de agentes con tool calling: el modelo emite llamadas bien formadas de forma consistente (10/10 en la prueba del autor) y soporta plantilla Jinja con `chat_template_kwargs` para fijar el esfuerzo de razonamiento por peticion.
- Evaluacion de modelos sin censura en entornos de investigacion controlados: util para estudiar comportamiento de rechazo y alineacion, siempre con filtrado propio en la aplicacion.

## Benchmarks y rendimiento

| Metrica | Este IQ3_M (pi final) | IQ3_M previo (pi preview) |
|---|---:|---:|
| Tamano | 12,0 GiB | 12,0 GiB |
| KL medio (vs BF16) | 0,0231 | 0,0227 |
| KL percentil 99 | 0,285 | 0,307 |
| Coincidencia top-1 | 96,3 % | 96,4 % |
| Perplejidad vs origen | +0,78 % | +0,83 % |

Medicion con `llama.cpp --kl-divergence` sobre 60 x 512 tokens de codigo y documentacion reservados, cada build contra el GGUF BF16 de su propio checkpoint.

Resultados reportados por harness-hub para el adaptador pi final: +12,7 puntos en Terminal-Bench 2.1 con limite de 1 hora y 38-40 % menos tokens de salida por tarea resuelta. Pruebas del checkpoint con adaptador final en build oQ4e sobre M3 Max: test de bucle de galeria de fotos 10/10 en dos ejecuciones (38 y 40 llamadas a herramientas, 2,7 y 2,4 minutos, frente a 3,3 y 3,7 minutos del build previo); comprobacion de tool call 10/10.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,0 GiB de pesos; con cache KV cuantizada (`-ctk q8_0 -ctv q8_0`) y `-ub 128` cabe en una GPU NVIDIA de 16 GB con 64K de contexto. Con el valor por defecto `-ub 512` el modelo se sale de VRAM.
- GPU recomendadas: NVIDIA de 16 GB (el autor etiqueta el repo como `16gb-vram`); en Mac, Apple Silicon (probado en M3 Max con la build oQ4e MLX).
- Cabe en GPU de consumo: si, en tarjetas NVIDIA de 16 GB con la configuracion indicada.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), LM Studio, Splash (Mac) y runtimes que lean el layout `inkling2_loop`; el drafter `mtp.safetensors` se usa en runtimes con soporte de decodificacion especulativa.
- Ajustes recomendados: `temperature 0.6`, `top_p 1.0`; no usar `temperature 0` (nokeep reporta bucles de pensamiento a 0). Esfuerzo de razonamiento `high` via `"chat_template_kwargs": {"reasoning_effort": "high"}`.
- Latencia y throughput: no disponibles de forma numerica; el test de agente reporta 2,7 y 2,4 minutos por ejecucion completa en M3 Max con build oQ4e.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este IQ3_M (pi final) | 26,07 B totales (MoE) | 64K en 16 GB / 128K en Splash | KL 0,0231 vs BF16; +12,7 pts Terminal-Bench 2.1 (adaptador) | apache-2.0 | GGUF en HF |
| Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M (preview) | 26,07 B totales (MoE) | igual | KL 0,0227; mismas pruebas de agente con tiempos mayores (3,3 y 3,7 min) | apache-2.0 | GGUF en HF |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e (MLX) | 26,07 B totales (MoE) | igual | mismas pruebas de agente; anade vision en Apple Silicon | apache-2.0 | MLX en HF |
| thinkingmachines/Inkling-2-Mini (base) | 26,07 B totales (MoE) | no disponible | no disponible | no disponible | HF |

No se dispone de datos de benchmarks comparativos frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: Unbound elimina los rechazos y sigue instrucciones daninas; la responsabilidad de uso y del filtrado en la aplicacion recae en el desplegador.
- Pruebas limitadas: el GGUF solo se ha validado en calidad de cuantizacion (KL y perplejidad); las pruebas de agente y API se ejecutaron sobre la build oQ4e MLX del mismo checkpoint, no sobre este GGUF.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de 26 B cuantizado a 3 bits, la fidelidad frente al BF16 es del 96,3 % en top-1, con un 3,7 % de discrepancias.
- Bucles de pensamiento: el autor advierte de bucles con `temperature 0`; usar `temperature 0.6` y `top_p 1.0`.
- Contexto: 64K requiere `-ub 128` en GPU de 16 GB; con el valor por defecto el modelo no cabe en VRAM.
- Compatibilidad de API: el adaptador pi no se entreno con la Responses API; usar `api: openai-completions` en pi.
- Idiomas: no documentados; no se puede asumir soporte multilingue.
- Vision: ausente en esta build GGUF (solo texto).
- Licencia Apache 2.0 declarada en el repo, pero el modelo base y los adaptadores tienen sus propias condiciones; verificar antes de uso comercial en produccion.
- Es una cuantizacion de terceros (fritskarl), no una publicacion oficial de Thinking Machines.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Build previa IQ3_M (pi preview): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF
- Build oQ4e MLX del mismo checkpoint: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Modelo base Unbound v3: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Ajuste Fast de Lucebox: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Adaptador pi de harness-hub: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Adaptador pi en GGUF: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-GGUF
- Modelo base de Thinking Machines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Agente pi: https://github.com/earendil-works/pi
- Herramienta pi-warm-compact: https://github.com/fritskarl/pi-warm-compact

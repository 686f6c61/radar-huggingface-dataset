# Mario12355/nexarm_lora_chess_v2_so101_5k

## Resumen

`nexarm_lora_chess_v2_so101_5k` es un adaptador LoRA de PEFT publicado por Mario12355 sobre el modelo base `black-forest-labs/flux-3-action-so101`, un modelo de accion visomotora de Black Forest Labs orientado a robotica. El adaptador se ha entrenado con LeRobot sobre el dataset `Mario12355/nexarm_chess_v2_so101` para ejecutar tres movimientos de apertura de peon blanco (`d2→d4`, `e2→e4`, `f2→f4`) con un brazo robotico Hiwonder NexArm de 6 grados de libertad, condicionados por instrucciones en lenguaje natural.

Tecnicamente es un LoRA de rango 32 (`lora_alpha=32`, `lora_dropout=0.0`) en precisión bfloat16, con cabezas de embedding y salida de accion entrenadas por completo (`dit.emb_in.{action,action_cond}` y `dit.final_layer.{action,action_cond}`). El checkpoint corresponde al paso 5000 (unos 0,42 epochs sobre 90 episodios y 29 833 frames a 30 Hz) y se distribuye junto con pesos EMA y estado de entrenamiento reanudable.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de ajuste fino de un modelo de politica visomotora con LoRA sobre hardware de consumo medio (una A100 de 40 GB) y documenta de forma explícita la conversión de coordenadas entre las convenciones nativas del NexArm y las del SO-101, un detalle crítico para desplegar el adaptador en un brazo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base de accion visomotora `black-forest-labs/flux-3-action-so101` con adaptador PEFT LoRA (DiT con atencion y capas MLP adaptadas) |
| Parametros totales | No disponible (solo se informa del tamano del adaptador: `adapter_model.safetensors` de 472 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; la politica usa `n_obs_steps=8`, `chunk_size=42` y `n_action_steps=32` |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible (las instrucciones de tarea estan en ingles) |
| Licencia | `flux-kommunity-license` (licencia "other" en Hugging Face), sujeta tambien a la BFL Acceptable Use Policy |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors`, `adapter_config.json`, `config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `black-forest-labs/flux-3-action-so101` (revision `e2584b2698e3b88368854976e354af87ec9893c6`), que a su vez depende de los encoders de `black-forest-labs/flux-3-action-base` (`video_vae.safetensors` y `text_encoder`). El ajuste fino usa LoRA con `r=32`, `lora_alpha=32` y `lora_dropout=0.0` sobre los modulos `q_proj`, `k_proj`, `v_proj`, `attn_out`, `mlp_in` y `mlp_out`, y entrena por completo las cabezas `dit.emb_in.{action,action_cond}` y `dit.final_layer.{action,action_cond}`. El entrenamiento se hizo en bfloat16 con `gradient_checkpointing=true`.

Los datos provienen de `Mario12355/nexarm_chess_v2_so101`: 90 episodios, 29 833 frames a 30 Hz, con `eval_split=0.2` (71 episodios de entrenamiento y 19 reservados) repartidos entre las tres tareas. Se ejecutaron 5000 microsteps con batch efectivo de 8 (microbatch 2 × acumulacion 4), optimizador AdamW con `lr=1e-4` constante, `optimizer_lr_heads_multiplier=5.0`, `weight_decay=0.0` y `grad_clip_norm=1.0`. En la ventana 4001-5000 se alcanzo `loss=0.176` (minimo 0.145), `action_mse=0.081`, `video_mse=0.123` y `grad_norm=0.53`. El entrenamiento completo costo unas 2 h 35 min en una A100-SXM4-40GB con 29,68 GB de VRAM pico y 1,84 s/step. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de acciones de robot condicionadas por instrucciones en lenguaje natural para tres tareas concretas de apertura de peon blanco: `d2→d4`, `e2→e4` y `f2→f4`.
- Politica visomotora multimodal: consume dos camaras (`observation.images.scene` con vista fija del tablero y `observation.images.wrist` de muneca) a 640×480 y 30 Hz, con `camera_layout=side_by_side`.
- Prediccion de chunks de accion (`chunk_size=42`, `n_action_steps=32`, `n_obs_steps=8`), adecuada para control a 30 Hz.
- Control de un brazo Hiwonder NexArm de 6 DoF mediante mapeo de coordenadas SO-101 (`q_so101 = s * k * q_nexarm + o`), con calibracion en `calib/nexarm_to_so101.json`.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, tool calling, agentes multi-paso, audio ni vision general fuera del bucle de control robotico.

## Casos de uso

- Automatizacion de aperturas de peon en un tablero fisico: el adaptador ejecuta los movimientos `d2→d4`, `e2→e4` y `f2→f4` sobre un NexArm real cuando se le pasa la instruccion textual correspondiente, usando las dos camaras para localizar piezas y estado del tablero.
- Banco de pruebas para ajuste fino con LoRA en robotica: sirve como referencia reproducible para validar pipelines de LeRobot con PEFT, pesos EMA y reanudacion desde `training_state/` en el paso 5000.
- Integracion en demos de investigacion de politicas visomotoras: permite comparar el comportamiento de un adaptador LoRA de rango 32 frente al modelo base en una tarea de manipulacion acotada.
- Validacion de calibracion SO-101 ↔ NexArm: el adaptador es util para probar el mapeo `q_so101 = s * k * q_nexarm + o` y la inversion con clamp a los limites del brazo antes de enviar comandos.
- Prototipado de control por chunks a 30 Hz: con `chunk_size=42` y `n_action_steps=32`, se puede medir latencia de inferencia y estabilidad del lazo de control en hardware real.
- Reproduccion de experimentos de entrenamiento: el repositorio incluye el log completo (`chess_v2_so101_5k.log`), configuracion de entrenamiento y estado del optimizador, lo que permite auditar la curva de perdida y los hiperparametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las metricas de entrenamiento del propio adaptador:

| Ventana de pasos | Loss media (min) | `action_mse` | `video_mse` | `grad_norm` |
|---:|---:|---:|---:|---:|
| 1 – 200 | 0.451 (0.253) | 0.366 | 0.152 | 2.00 |
| 201 – 1.000 | 0.230 (0.186) | 0.127 | 0.141 | 0.79 |
| 1.001 – 2.000 | 0.202 (0.165) | 0.104 | 0.136 | 0.70 |
| 2.001 – 3.000 | 0.184 (0.153) | 0.087 | 0.130 | 0.57 |
| 3.001 – 4.000 | 0.181 (0.153) | 0.086 | 0.127 | 0.53 |
| 4.001 – 5.000 | 0.176 (0.145) | 0.081 | 0.123 | 0.53 |

No se reportan metricas de exito de tarea (tasa de movimientos completados) ni evaluaciones en el split reservado de 19 episodios.

## Requisitos de hardware

- VRAM de entrenamiento documentada: 29,68 GB pico en PyTorch con una NVIDIA A100-SXM4-40GB, a 1,84 s/step durante 5000 microsteps (unas 2 h 35 min).
- VRAM de inferencia: no disponible de forma explicita; el adaptador pesa 472 MB, pero el modelo base `flux-3-action-so101` y sus encoders (`video_vae.safetensors` y `text_encoder`) dominan el consumo y no se detalla su huella.
- GPU recomendadas: A100-40GB es la unica configuracion verificada en la documentacion. No hay datos para H100, RTX 4090 ni otras consumer GPU.
- Cabe en consumer GPU: no disponible; no se documenta ninguna prueba en GPU de consumo.
- Opciones de despliegue: carga mediante LeRobot (pin `2f05d8f64d62a865c368a9fdf0ba3d8423e28035`) con el adaptador PEFT cargado sobre `black-forest-labs/flux-3-action-so101`; descarga con `hf download Mario12355/nexarm_lora_chess_v2_so101_5k --local-dir outputs/lora/chess_v2_so101_5k`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; solo se conoce el tiempo de entrenamiento (1,84 s/step con batch efectivo 8).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros del modelo base, ni metricas de tarea, ni alternativas evaluadas). La unica referencia disponible es el propio modelo base sin adaptar:

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nexarm_lora_chess_v2_so101_5k` | Adaptador LoRA sobre `flux-3-action-so101` | No disponible (adaptador de 472 MB) | `n_obs_steps=8`, `chunk_size=42`, `n_action_steps=32` | `flux-kommunity-license` | Hugging Face, 0 descargas, 0 likes |
| `black-forest-labs/flux-3-action-so101` | Modelo base de accion visomotora | No disponible | No disponible | `flux-kommunity-license` | Hugging Face (revision `e2584b2698e3b88368854976e354af87ec9893c6`) |

## Limitaciones y advertencias

- Alcance muy restringido: solo tres tareas de apertura de peon blanco (`d2→d4`, `e2→e4`, `f2→f4`) sobre un NexArm concreto; no generaliza a otras piezas, posiciones ni brazos.
- Requiere mapeo de coordenadas SO-101 obligatorio en inferencia: transformar los estados medidos del NexArm a espacio SO-101 antes del preprocesador e invertir y limitar las acciones predichas con `calib/nexarm_to_so101.json` antes de enviarlas al brazo. Omitir este paso invalida el control.
- Entrenamiento muy corto: 5000 microsteps equivalen a unos 0,42 epochs sobre 90 episodios, por lo que el adaptador puede estar infraajustado.
- No se reportan metricas de exito en el split reservado de 19 episodios, solo perdidas de entrenamiento; el riesgo de fallo en ejecucion real no esta cuantificado.
- Licencia `flux-kommunity-license` con BFL Acceptable Use Policy: hay que revisar las restricciones de uso comercial antes de desplegar en produccion.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; en un modelo de accion el riesgo equivalente es la prediccion de trayectorias no validas, sin evaluacion publicada.
- Idiomas: no disponible; las instrucciones de tarea estan en ingles y no se documenta soporte multilingue.
- Repositorio de 25,9 GB: incluye pesos EMA y estado de entrenamiento completo, lo que exige espacio en disco considerable.
- Sin descargas ni likes en Hugging Face en el momento de la consulta: no hay evidencia de uso externo ni validacion por terceros.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Mario12355/nexarm_lora_chess_v2_so101_5k
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-action-so101
- Licencia del modelo base: https://huggingface.co/black-forest-labs/flux-3-action-so101/blob/main/LICENSE.md
- Dataset de entrenamiento: https://huggingface.co/datasets/Mario12355/nexarm_chess_v2_so101

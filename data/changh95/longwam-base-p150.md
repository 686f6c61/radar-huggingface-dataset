# changh95/longwam-base-p150

## Resumen

`changh95/longwam-base-p150` es un paquete de megakernel persistente y modular para ejecutar Long-WAM (World-Action Model con IDM) sobre hardware Tenstorrent Blackhole, concretamente las tarjetas `p150` y el QuietBox 2 `p300c`. No contiene pesos: es un artefacto de compilación que descarga en tiempo de ejecución los pesos de `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot` desde el Hub y los ejecuta con programas de dispositivo `ttnn.generic_op` reproducidos desde trazas de Metal.

El pipeline se divide en cuatro etapas: codificador VAE 3D causal de Wan2.2 (`LW_VAE_ENC`), prefill en dispositivo con DiT de vídeo Wan2.2-5B de 30 capas (`LW_CLEAN_PREFILL`), bucle de imaginación de fotogramas latentes futuros (`LW_VIDEO_IMAGINE`) y bucle de acción del ActionExpert de 30 capas (`LW_ACTION_LOOP`). Todo se ejecuta sobre un chip Blackhole con una rejilla de trabajadores `11 × 10` y produce una latencia de política de mediana 281,06 ms en el caso cerrado de LIBERO-Spatial.

Es relevante porque demuestra inferencia de un modelo acción-mundo de robótica de varios miles de millones de parámetros con flujo de matching y denoising de Euler en aceleradores Tenstorrent, con parámetros de tiempo de ejecución (pasos de acción, pasos de imaginación, sigma, flow shift, semilla) ajustables sin recompilar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-Action Model (WAM) híbrido: VAE 3D causal Wan2.2 + Video DiT Wan2.2-5B de 30 capas + ActionExpert de 30 capas (D=1024, FFN=4096), con cross-attention vídeo/acción y flow matching de Euler |
| Parametros totales | no disponible (el DiT de vídeo se describe como Wan2.2-5B; el ActionExpert y el VAE no declaran total global) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 160 buckets de contexto (128 tokens UMT5 de texto + 1 de propriocepción = 129 válidos); historia de 48 ticks a stride 4 equivalente a 13 fotogramas RGB → 4 latentes limpios (392 tokens); 2 latentes futuros (196 tokens); horizonte de acción de 80 tokens |
| Tipos de cuantizacion | Arenas de dispositivo en `bfloat8_b` y `bfloat16`; residuales fp32 residentes en L1 (`CB_XRES`) |
| Idiomas soportados | no disponibles (el texto de tarea se codifica con UMT5, pero la model card no enumera idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica al repositorio de kernel (0.0 GB, sin seguridad); los pesos se descargan en tiempo de ejecución del repositorio base `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot` |

## Arquitectura y entrenamiento

El paquete implementa cuatro etapas compiladas como programas persistentes de dispositivo. La etapa `LW_VAE_ENC` es un codificador VAE 3D causal exacto de Wan2.2 con `T=13`, convolución causal `3x3x3` + downsampler temporal `3x1x1` a stride 2 + `AvgDown3D` + MidBlock SDPA de 4 fotogramas y 392 tokens, con `quant_conv` plegado algebraicamente y `(mu-mean)/std`, seguido de `patch_embedding`, que produce 392 tokens limpios en 40,73 ms con PCC 1,0000. La etapa `LW_CLEAN_PREFILL` añade el codificador de propriocepción en dispositivo (`8→4096`), el `text_embedder` de vídeo/acción y un prefill K/V de cross-attention de 30 capas, ejecutando el DiT de vídeo Wan2.2-5B sobre 4 fotogramas limpios con `M_T=13` (empaquetado en 2 filas en `y=0..6`), RoPE 3D con medio split EO, máscara bloque-causal exacta y FFN.2 con `K_t=448` (caso B), en 45,21 ms con PCC 0,9993–1,0000.

La etapa `LW_VIDEO_IMAGINE` reutiliza la misma arena de 4,61 GB del DiT de vídeo y ejecuta un bucle de denoising Euler de `imagine_steps` (0–8, por defecto 4) sobre 2 fotogramas latentes futuros (196 tokens, `M_T=7`), con un pase final de caché KV con `imagine_sigma=0,9` que rellena las ranuras 13..19 de `K_v_all/V_v_all`, en 140,88 ms con PCC 0,9986–0,99999. La etapa `LW_ACTION_LOOP` ejecuta el ActionExpert de 30 capas con `D=1024`, `FFN=4096`, 24 cabezas de 128 dimensiones y `action_horizon=80` (`M_T=3` tiles), con residual fp32 `CB_XRES` residente al 100 % en L1, arena L1 unificada de 1088 KB, self-attention mixta de 23 tiles sobre 588 tokens de vídeo + 80 de acción, y `num_steps` de Euler (1–16, por defecto 10) mediante `CTRL_BUF` de dirección fija (52,34 ms con N=10, PCC 0,9998). El digest del código del kernel es `855bac08798b2c46`. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de acciones robóticas de horizonte 80 a partir de observaciones visuales (2 cámaras RGB de 224×224 → 224×448) y estado de 8 dimensiones.
- Acondicionamiento por instrucción de tarea en lenguaje natural mediante UMT5 (128 tokens de texto en un bucket de contexto de 160).
- Modelado de mundo: imaginación de fotogramas latentes futuros con flow matching y pasos de Euler configurables (`imagine_steps` 0–8, `imagine_sigma` en (0, 1], `flow_shift` > 0).
- Política de flujo: bucle de denoising de acción con `num_steps` ajustable entre 1 y 16 sin recompilar ni recapturar trazas.
- Inferencia determinista con semilla configurable para ruido futuro y de acción.
- Decodificación con cuantización de bajo rango en dispositivo (`bfloat8_b`/`bfloat16`) con residuales fp32 en L1.
- Soporte de tool calling, agentes multi-paso y capacidades de visión/audio generalistas: no disponibles en este artefacto, orientado exclusivamente a robótica.

## Casos de uso

- Evaluación de políticas robóticas en simulación LIBERO-Spatial: el paquete ejecuta el cierre completo de observación → imaginación → acción sobre un chip Blackhole en 281,06 ms de mediana, lo que permite cerrar bucles de evaluación con MuJoCo (`MUJOCO_GL=egl`) sin GPU.
- Despliegue embebido en robótica de manipulación: con latencia p90 de 281,35 ms y p10 de 280,77 ms la variabilidad es inferior a 1 ms, lo que hace viable control reactivo a 3–4 Hz sobre hardware Tenstorrent de bajo consumo.
- Control de brazos de 8 grados de libertad con instrucciones en lenguaje: el `text_embedder` y el ActionExpert consumen 129 tokens válidos de contexto (128 de texto + 1 de propriocepción) y generan 80 acciones por inferencia.
- Investigación en modelos de mundo vídeo-acción: la separación en etapas (`LW_VIDEO_IMAGINE` con `imagine_steps` y `imagine_sigma` ajustables) permite estudiar el efecto de la imaginación latente en el éxito de la tarea sin recompilar el kernel.
- Prototipado con presets de latencia: los presets `idm_v0_a10` (165,90 ms), `idm_v2_a4` (191,22 ms), `idm_v4_a1` (232,14 ms), `idm_v4_a4` (247,67 ms) e `idm_v4_a10` (279,11 ms) permiten elegir compromiso entre coste computacional y calidad de acción según el presupuesto del bucle de control.
- Servicio HTTP de inferencia robótica: el servidor FastAPI (`python code/server/app.py`) expone `POST /predict` con imágenes, estado, prompt, semilla y parámetros de runtime, adecuado para integrar la política en un pipeline de orquestación externo.
- Integración en plataformas de entrenamiento/evaluación LeRobot: el port `changh95/tt-lerobot` reutiliza pesos de `Long-WAM-LIBERO-IDM-LeRobot`, lo que permite comparar la misma política en GPU y en Blackhole.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de exito en LIBERO-Spatial (caso cerrado) | 19/20 (95,0 %), IC de Wilson al 95 % [76,4 %, 99,1 %] |
| Latencia de politica (mediana) | 281,06 ms (p10 280,77 ms, p90 281,35 ms; 248 llamadas en bucle cerrado) |
| Latencia extremo a extremo real (mediana) | 286,85 ms (p10 286,01 ms, p90 287,45 ms) |
| Preset `idm_v0_a10` | 165,90 ms (p10 165,60, p90 166,15) |
| Preset `idm_v2_a4` | 191,22 ms (p10 190,95, p90 191,40) |
| Preset `idm_v4_a1` | 232,14 ms (p10 231,99, p90 232,73) |
| Preset `idm_v4_a4` | 247,67 ms (p10 247,53, p90 247,98) |
| Preset `idm_v4_a10` | 279,11 ms (p10 278,89, p90 279,39) |
| Fidelidad numérica por etapa (PCC) | VAE 1,0000; prefill 0,9993–1,0000; imaginación 0,9986–0,99999; acción 0,9998 |
| Latencia por etapa | VAE 40,73 ms; prefill 45,21 ms; imaginación 140,88 ms; acción 52,34 ms (N=10) |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni equivalentes en la información disponible. La métrica de éxito de LIBERO-Spatial corresponde a la política Long-WAM subyacente ejecutada mediante este kernel, no a una evaluación independiente del paquete.

## Requisitos de hardware

- Acelerador: 1 chip Tenstorrent Blackhole (`p150`) o QuietBox 2 (`p300c`). No es ejecutable en GPU NVIDIA/AMD ni en CPU con este repositorio.
- Memoria de dispositivo: la etapa de imaginación comparte una arena de 4,61 GB para el DiT de vídeo de 30 capas; el ActionExpert usa una arena L1 unificada de 1088 KB más residuales fp32 en L1. La VRAM equivalente no está declarada.
- Rejilla de trabajadores compilada: `11 × 10` (escalable tensix) o `12 × 10` (ethernet).
- Cabe en GPU de consumo: no aplica; el artefacto es específico de Tenstorrent Blackhole. No se indica compatibilidad con RTX 4090, A100 ni H100.
- Opciones de despliegue: servidor FastAPI incluido en `changh95/tt-lerobot` (`python code/server/app.py`) con endpoint `POST /predict`, entorno `scripts/tt_env.sh 1chip 0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 281,06 ms por llamada en bucle cerrado (aproximadamente 3,5 llamadas por segundo en un solo chip con la configuración evaluada); la latencia es prácticamente constante entre percentiles (variación inferior a 1 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/longwam-base-p150` (este) | DiT de vídeo Wan2.2-5B + ActionExpert + VAE (total no disponible) | Contexto 160 con 129 válidos; horizonte de acción 80; 13 fotogramas RGB de historia | 95,0 % en LIBERO-Spatial (19/20); 281,06 ms de mediana en 1 chip Blackhole | Apache 2.0 | Paquete de kernel en HF (0 GB); pesos aparte |
| `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot` | Los mismos pesos base | Los mismos | La política de referencia del caso cerrado | no disponible en la información proporcionada | Repositorio de pesos en HF |
| `changh95/tt-lerobot` (port) | No aplica (código de despliegue) | No aplica | Ejecuta el modelo anterior en Tenstorrent | no disponible en la información proporcionada | Repositorio GitHub |

No se dispone de datos de otros modelos acción-mundo comparables (parámetros, contexto, benchmarks o licencia) en la información proporcionada; por tanto, la comparativa se limita a los artefactos del mismo ecosistema.

## Limitaciones y advertencias

- El repositorio tiene un tamaño de 0,0 GB: no incluye los pesos y depende de descargarlos en tiempo de ejecución desde `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot`. Sin acceso al Hub o sin caché local el modelo no arranca.
- Vinculación estricta a hardware Tenstorrent Blackhole (`p150`/`p300c`): el kernel se compila para una rejilla fija `11 × 10` o `12 × 10`, y cambiarla exige recompilar.
- Aunque los pasos de acción e imaginación son ajustables en runtime, otros parámetros son estáticos tras la compilación: número de cámaras (2), fotogramas de entrada (13), tokens futuros (196), bucket de contexto (160), horizonte de acción (80) y fidelidad `mm_fidelity`/`att_fidelity` (HiFi2/HiFi3).
- El texto de tarea se codifica con UMT5 y está limitado a 128 tokens de un bucket de 160; no hay soporte declarado de instrucciones largas ni de diálogo multi-turno.
- Los idiomas soportados no están declarados; no hay garantía de comportamiento correcto en castellano ni en otros idiomas distintos del inglés.
- Riesgo de alucinación y sesgos: no hay documentación sobre sesgos, datos de entrenamiento ni tasas de alucinación.
- La única métrica de éxito disponible es de simulación (LIBERO-Spatial, MuJoCo) con 20 episodios; un intervalo de Wilson [76,4 %, 99,1 %] indica una muestra pequeña y no extiende la validez a robots físicos.
- El BOM de `bfloat8_b` introduce error numérico, acotado por los PCC reportados (mínimo 0,9986 en la etapa de imaginación), pero no se documentan métricas de tarea end-to-end frente a la versión en punto flotante.
- La licencia es Apache 2.0 para este paquete de kernel, pero no se declara la licencia del modelo base `Long-WAM-LIBERO-IDM-LeRobot`, lo que debe verificarse antes de uso comercial con los pesos descargados.
- Un digest de kernel (`855bac08798b2c46`) fija la versión binaria; actualizaciones del repositorio o del firmware de Blackhole pueden romper la reproducibilidad de las trazas.
- Sin resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K): el modelo no está orientado a tareas de texto o código.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/changh95/longwam-base-p150
- Pesos base: https://huggingface.co/Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot
- Paper: https://arxiv.org/abs/2603.16666
- Port y código de despliegue: https://github.com/changh95/tt-lerobot
- Demo en vídeo: https://huggingface.co/changh95/longwam-base-p150/resolve/main/demo/longwam_libero_spatial.mp4
- Póster del demo: https://huggingface.co/changh95/longwam-base-p150/resolve/main/demo/longwam_libero_spatial_poster.png
- Métricas por episodio: https://huggingface.co/changh95/longwam-base-p150/blob/main/demo/manifest.json
- Notas del demo: https://huggingface.co/changh95/longwam-base-p150/blob/main/demo/README.md

# changh95/longwam-base-p150

## Resumen
`changh95/longwam-base-p150` es un paquete de megakernel persistente y modular para Tenstorrent Blackhole (`p150` / QuietBox 2 `p300c`) que ejecuta el modelo Long-WAM (IDM) de robótica, un world-action model basado en el Video DiT de Wan2.2-5B y en flow matching para generar futuros latentes y comandos de acción. Lo publica el usuario `changh95` como port (repositorio `changh95/tt-lerobot`) del modelo base `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot`, orientado al benchmark simulado LIBERO-Spatial.

El paquete no contiene pesos: apunta al Hub y descarga el checkpoint en tiempo de ejecución. El repositorio ocupa 1,0 GB y expone una API de inferencia (`POST /predict`) con dos cámaras RGB de 224x224, un vector de estado de 8 dimensiones y un prompt de tarea, devolviendo acciones para un horizonte de 80 pasos y latentes futuros. La relevancia actual radica en que demuestra una ejecución cerrada (world model + política) sobre aceleradores Tenstorrent con latencias de política de 281,06 ms de mediana y una tasa de éxito de 19/20 (95,0 %) en `libero_spatial`.

La arquitectura combina un VAE causal 3D de Wan2.2, un Video DiT de 30 capas (4,61 GB en arena `bfloat8_b`) y un ActionExpert de 30 capas con residuo fp32 residente en L1; todo se despliega como trazas Metal reutilizables con dos niveles de fidelidad (`HiFi2`/`HiFi3`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model multimodal: VAE causal 3D Wan2.2 + Video DiT de 30 capas (Wan2.2-5B) + ActionExpert de 30 capas con flow matching; megakernel persistente en grafos de `ttnn.generic_op` |
| Parametros totales | no disponible (el modelo base es Wan2.2-5B; el ActionExpert usa D=1024 y FFN=4096) |
| Parametros activos | no disponible (no se documenta naturaleza MoE) |
| Longitud de contexto | no disponible como ventana textual; en flujo se procesan 160 posiciones (128 tokens UMT5 + 1 proprio + relleno), 392 tokens de vídeo (4 latentes limpios) y 196 tokens futuros |
| Tipos de cuantizacion | `bfloat8_b` y `bfloat16` en arenas de 8 bancos; residuo fp32 en L1 |
| Idiomas soportados | no disponible (prompts de tarea procesados por texto UMT5) |
| Licencia | Apache 2.0 |
| Formato de pesos | Apunta al Hub (sin pesos empaquetados); paquete de kernels/trazas; el checkpoint se descarga en tiempo de ejecución |

## Arquitectura y entrenamiento
El modelo se organiza en cuatro etapas de dispositivo (stage) con trazas Metal reutilizables. La etapa 1 (`LW_VAE_ENC`) es un codificador VAE 3D causal exacto de Wan2.2 sobre T=13 cuadros RGB (48 ticks de historial a stride 4) que produce 4 latentes limpios mediante Conv3d causal 3x3x3, downsampler temporal stride-2, `AvgDown3D` y un MidBlock SDPA de 392 tokens sobre 4 cuadros; a continuación aplica `quant_conv` plegado algebraicamente, normalización `(mu-mean)/std` y `patch_embedding` para obtener 392 tokens. La etapa 2 (`LW_CLEAN_PREFILL`) ejecuta el codificador de propriocepción (8→4096), el `text_embedder` de vídeo/acción y el prefijado K/V cross-attention de 30 capas, además del prefijo causal de un DiT Wan2.2-5B sobre 4 cuadros limpios (392 tokens, M_T=13 mediante empaquetado de 2 filas en y=0..6, RoPE 3D con partición EO y máscara block-causal exacta; FFN.2 con K_t=448, caso B).

La etapa 3 (`LW_VIDEO_IMAGINE`) reutiliza la misma arena DiT de 4,61 GB para un bucle Euler de denoising sobre 2 cuadros latentes futuros (196 tokens, M_T=7) con `imagine_steps` ajustable (0..8, por defecto 4) y una pasada final con `imagine_sigma=0.9` que rellena K/V slots 13..19. La etapa 4 (`LW_ACTION_LOOP`) ejecuta un ActionExpert de 30 capas (D=1024, FFN=4096, 24 cabezas x 128) con horizonte de 80 tokens (M_T=3), un residuo fp32 `CB_XRES` residente al 100 % en L1, arena unificada de 1088 KB y auto-atención mixta de 23 tiles sobre 588 tokens de vídeo más 80 de acción; el bucle Euler admite `num_steps` de 1 a 16 (por defecto 10) mediante un búfer `CTRL_BUF` de dirección fija.

Los detalles de entrenamiento del modelo base Long-WAM (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; el repositorio solo documenta el proceso de port y compilación. Destacan como innovaciones técnicas el empaquetado perseguidor de trazas y megakernels sin recompilación, la reutilización de una única arena DiT entre imagine y acción, el uso de K/V precalculadas (slots 13..19) y la posibilidad de variar en tiempo de ejecución `num_steps`, `imagine_steps`, `imagine_sigma`, `flow_shift` y `seed` sin recapturar trazas.

## Capacidades
- Generación de acciones robóticas continuas (horizonte de 80 pasos) a partir de dos cámaras RGB de 224x224, un vector de estado de 8 dimensiones y un prompt de tarea.
- Modelado de mundo visual: predicción de hasta 2 cuadros latentes futuros mediante un bucle Euler con `imagine_steps` configurable.
- Prefijado multimodal conjunto de texto (UMT5), propriocepción y vídeo en un DiT de 30 capas con RoPE 3D y máscara block-causal.
- Control en línea (closed-loop) con latencias de política deterministas y baja dispersión (p10 280,77 ms, p90 281,35 ms).
- Parámetros ajustables por petición sin recompilar: `num_steps` (1..16), `imagine_steps` (0..8), `imagine_sigma` en (0, 1], `flow_shift` y `seed`.
- Fidelidad de cómputo seleccionable en compilación (`HiFi2` / `HiFi3` para MM y atención).
- No se documentan capacidades multilingües, tool calling ni razonamiento genérico de texto: el modelo es específico de robótica y control.

## Casos de uso
- Manipulación robótica simulada en LIBERO: el paquete reproduce el benchmark `libero_spatial` en MuJoCo (GL=egl) con 19/20 de éxito, lo que permite validar políticas antes de transferir a hardware real.
- Bucle de control en tiempo real en hardware Tenstorrent: sirve como servicio `POST /predict` que recibe dos imágenes RGB, estado y prompt, y devuelve acciones; la latencia mediana de 286,85 ms extremo a extremo es suficiente para los ciclos de control del benchmark.
- Investigación en world-action models: permite conmutar `imagine_steps`, `imagine_sigma` y `flow_shift` para estudiar el efecto del modelado de mundo visual en la calidad de las acciones sin recompilar el megakernel.
- Evaluación de portabilidad a Tenstorrent: el repositorio `changh95/tt-lerobot` sirve como plantilla para portar modelos Wan2.2/DiT a Blackhole con trazas Metal y arenas `bfloat8_b`.
- Generación de datos sintéticos de trayectoria: los futuros latentes simulados (etapa 3) y las acciones generadas (etapa 4) pueden registrarse para entrenamiento o depuración de políticas en el simulador.
- Prototipado de interfaz de texto sobre robótica: permite conectar prompts en texto UMT5 a la política y evaluar sensibilidad a instrucciones de tarea en el banco LIBERO.
- Análisis de compromisos de precisión: la selección `HiFi2`/`HiFi3` y el uso de `bfloat8_b` permiten medir el impacto de la fidelidad numérica en la tasa de éxito directamente en el dispositivo.

## Benchmarks y rendimiento
| Metrica | Valor |
|---|---|
| LIBERO-Spatial (éxito) | 19/20 (95,0 %), CI Wilson 95 % [76,4 %, 99,1 %] |
| Latencia de política (mediana) | 281,06 ms (p10 280,77 ms, p90 281,35 ms; 248 llamadas en bucle cerrado) |
| Latencia extremo a extremo (mediana) | 286,85 ms (p10 286,01 ms, p90 287,45 ms) |
| Stage 1 `LW_VAE_ENC` | 40,73 ms, PCC 1,0000 |
| Stage 2 `LW_CLEAN_PREFILL` | 45,21 ms, PCC 0,9993–1,0000 |
| Stage 3 `LW_VIDEO_IMAGINE` | 140,88 ms, PCC 0,9986–0,99999 |
| Stage 4 `LW_ACTION_LOOP` (N=10) | 52,34 ms, PCC 0,9998 |
| Preset `idm_v4_a1` | 232,14 ms mediana (p10 231,99 / p90 232,73 ms) |
| Preset `idm_v4_a4` | 247,67 ms mediana (p10 247,53 / p90 247,98 ms) |
| Preset `idm_v4_a10` | 279,11 ms mediana (p10 278,89 / p90 279,39 ms) |
| Preset `idm_v2_a4` | 191,22 ms mediana (p10 190,95 / p90 191,40 ms) |
| Preset `idm_v0_a10` | 165,90 ms mediana (p10 165,60 / p90 166,15 ms) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible; las métricas anteriores corresponden a la implementación del port y al banco LIBERO-Spatial.

## Requisitos de hardware
- Acelerador objetivo: 1 chip Tenstorrent Blackhole (`p150`) o QuietBox 2 (`p300c`), con malla escalable `11 × 10` (alternativa `12 × 10` con interfaz ethernet).
- VRAM/on-chip: no disponible en VRAM de GPU; se documentan arenas en dispositivo de 4,61 GB para el DiT y una arena L1 unificada de 1088 KB para el ActionExpert, además de un residuo fp32 residente en L1.
- GPU consumer (RTX 4090, etc.): no compatible con este paquete; no está soportado en hardware NVIDIA.
- Despliegue: contenedor OCI `tt-model/longwam-base-p150:9edf72820ee8` (digest compartido en la card; la descripción queda truncada en la información disponible) y servidor propio con API `POST /predict`.
- Dependencias de ejecución: `ttnn`, `tt-metal`, `wan2.2`, descarga de pesos desde `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot` en el arranque.
- Latencia y throughput: medianas de 165,90–279,11 ms según preset y 286,85 ms extremo a extremo en bucle cerrado; no se publica throughput expresado en peticiones por segundo.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto / horizonte | Rendimiento en LIBERO-Spatial | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `changh95/longwam-base-p150` | Port/megakernel Tenstorrent de Long-WAM (IDM) | no disponible (base Wan2.2-5B) | Contexto de 160 posiciones; horizonte de acción 80; 2 cuadros futuros | 19/20 (95,0 %) en simulación MuJoCo | Apache 2.0 | Hugging Face `changh95/longwam-base-p150` |
| `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot` | Modelo base Long-WAM (IDM) para robótica | no disponible | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face |
| Otros world-action models (p. ej. modelos DiT de robótica tipo Wan2.2 o π0) | no disponible en la información proporcionada | no disponible | no disponible | no disponible en la información proporcionada | no disponible | no disponible |

La comparativa se limita al modelo base y al presente port porque la información disponible no incluye resultados de terceros. No se dispone de cifras comparativas directas para otros modelos de la misma categoría.

## Limitaciones y advertencias
- Es un port específico de hardware Tenstorrent Blackhole: no se puede ejecutar en GPU NVIDIA/AMD ni en CPU sin desarrollo adicional.
- Los pesos no están incluidos en el repositorio: se descargan del Hub en tiempo de ejecución y, por tanto, requieren conectividad y validación de integridad.
- Los parámetros marcados como compilados (`worker_grid`, `num_cameras`, `vae_in_frames`, `future_tokens`, `context_bucket`, `action_horizon`, `mm_fidelity`, `att_fidelity`) están fijados en el binario/traza y exigen recompilación para cambiarlos.
- El paquete está validado en simulación (`libero_spatial` en MuJoCo); no hay evidencia en la información disponible de transferencia a robots físicos.
- La evaluación se limita a 20 episodios, con un intervalo de confianza de Wilson [76,4 %, 99,1 %]: la tasa de 95 % tiene incertidumbre estadística apreciable.
- El texto de la model card está truncado en la sección de contenedor OCI y no se documenta el dataset de entrenamiento ni el uso de RLHF/DPO, por lo que no se pueden evaluar sesgos ni alucinaciones de la política.
- Licencia Apache 2.0 del paquete: conviene verificar por separado las condiciones del modelo base y de terceros (Wan2.2, UMT5, LIBERO, MuJoCo) antes de un uso comercial.
- El modelo trabaja con prompts de tarea en texto UMT5 precalculados en consola; no se documenta soporte multilingüe ni de idiomas distintos del inglés.

## Enlaces
- Hugging Face: https://huggingface.co/changh95/longwam-base-p150
- Modelo base: https://huggingface.co/Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot
- Paper: https://arxiv.org/abs/2603.16666
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Demo en vídeo: https://huggingface.co/changh95/longwam-base-p150/resolve/main/demo/longwam_libero_spatial.mp4
- Métricas de la demo: `demo/manifest.json` y `demo/README.md` dentro del repositorio del modelo
- Imagen OCI: `tt-model/longwam-base-p150:9edf72820ee8` (`sha256:9edf72820ee8c20d9cc4e46329e5d3223143afc059c844d4d7b35195d083c5f8`)

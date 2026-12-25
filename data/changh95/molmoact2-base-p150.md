# changh95/molmoact2-base-p150

## Resumen

`changh95/molmoact2-base-p150` es un paquete de inferencia, no un modelo con pesos propios: empaqueta megakernels persistentes de bajo nivel para ejecutar MolmoAct2 (un modelo de vision-lenguaje-accion, VLA, para robotica de AllenAI) sobre aceleradores Tenstorrent Blackhole (`p150` y QuietBox 2 `p300c`). El repositorio contiene trazas y programas `ttnn.generic_op` que se reproducen sobre Metal; los pesos se descargan en tiempo de ejecucion desde `allenai/MolmoAct2` (y, para la demo, desde `allenai/MolmoAct2-LIBERO-LeRobot`) y nunca se incluyen en el repo.

La relevancia es de plataforma: demuestra que un pipeline VLA completo (codificador visual SigLIP, prefijo multimodal Qwen3-4B y cabecera de acciones DiT con flow matching y AdaLN-Zero) puede ejecutarse de forma persistente y de extremo a extremo en una sola tarjeta Blackhole, sin recapturar trazas. En el demo cerrado de LIBERO-Spatial sobre MuJoCo obtiene 19/20 (95,0 %, IC Wilson del 95 % [76,4 %, 99,1 %]) con una latencia de politica de 52,20 ms de mediana.

El paquete fija en compilacion el grid de trabajadores (`11x10` tensix o `12x10` eth), el numero de camaras (1-3), los buckets de prompt (`512/576/640` tokens totales de prefijo), el bucket de fila de accion (`32`, con `chunk_size=10`) y la fidelidad matematica (`HiFi2`/`HiFi3`). En ejecucion solo varian los pasos Euler (`num_steps`, 1..16), `dt`, el bucket de prompt, las imagenes, el prompt, el estado del robot (8D) y la semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA modular: SigLIP-1152 (25 capas, vision) + Qwen3-4B (VLM, 36 capas) + DiT de 36 capas con AdaLN-Zero y flow matching (cabecera de acciones) |
| Parametros totales | no disponible (el repo no publica el recuento; el VLM es Qwen3-4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el prefijo multimodal se procesa en buckets de 512, 576 o 640 tokens totales |
| Tipos de cuantizacion | no disponible; el paquete usa formatos internos `bfp8` para KV, pesos en anillo y tensores auxiliares, y los pesos base llegan en precision nativa del modelo de AllenAI |
| Idiomas soportados | no disponible (prompt UTF-8 segun plantilla control/state de MolmoAct2) |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica: el repo no contiene pesos (tamano 0,0 GB); los pesos se descargan de `allenai/MolmoAct2` en tiempo de ejecucion |

## Arquitectura y entrenamiento

El paquete se organiza en tres etapas ejecutadas como programas de dispositivo persistentes mediante `ttnn.generic_op`, reproducidos desde trazas de Metal:

- **Etapa 1 (`MOLMO_VISION`)**: SigLIP-1152 de 25 capas sobre dos camaras en lote, `378x378` en una sola pasada, con alimentador `trid` de profundidad 8, FlashAttn 96 nucleos en `ROW_MOP` bloqueado a 4 filas y GELU por Horner de grado 6. Incluye pooling de atencion `bfp8` 2x2 y proyector SwiGLU. Tiempo medido: 13,49 ms.
- **Etapa 2 (`MOLMO_PREFIX`)**: embedding intercalado de vision y tokens mas el VLM Qwen3-4B de 36 capas sobre 99 nucleos activos (`NB=9`), con `W_VQKV+QK-Norm+RoPE` fusionados en la FPU, multicast KV 1D por fila en `bfp8` y `W_VATTN` en `ROW_MOP` a 2 filas. Tiempo medido: 24,03 ms en `p512`.
- **Etapa 3 (`MOLMO_EXPERT`)**: DiT de 36 capas con AdaLN-Zero y cuatro bandas disjuntas sin barrera global, multi-hub enlazado. Fusiona `PreCtx` de 2 filas en `CB_KV_L1` distribuido y persistente en L1 (formato `bfp8`), anillo de pesos `trid` de profundidad 8, `VEC`/`MOD_TAB` compactos en L1 con `CB_ROPE96` fijado y atencion cruzada con split-K en 3 vias sobre 24 nucleos. Tiempo medido: 13,09 ms con `N=8`, con un ancho de banda de 274,6 GB/s. El numero de pasos Euler se lee dentro de la traza (64 bytes de DRAM `ctrl`), de modo que `num_steps` varia sin recaptura.

El entrenamiento propiamente dicho no se describe en la informacion disponible: el repositorio es un port de inferencia del modelo base de AllenAI (`allenai/MolmoAct2`, articulo arXiv:2508.07917). Digest de fuente de kernels: `d970f30e26c5017f`.

## Capacidades

- Generacion de acciones robotizadas condicionada por imagenes de camara, instruccion en texto y estado del robot de 8 dimensiones, con normalizacion de cuantiles enmascarada a 256 bins discretos.
- Percepcion visual bicamara (hasta 3 camaras) con SigLIP-1152 a resolucion 378x378 con redimensionado bilineal automatico.
- Codificacion de instrucciones en lenguaje natural mediante Qwen3-4B y plantilla de prompt de MolmoAct2 (setup/control/state).
- Planificacion de acciones por flow matching con `num_steps` configurable entre 1 y 16 pasos Euler y semilla RNG opcional para ruido gaussiano N(0, 1).
- Generacion de chunks de accion: `action_row_bucket` de 32 filas con `chunk_size=10`.
- Inferencia persistente sin recaptura de trazas para cambiar `num_steps`, `dt`, bucket de prompt, imagenes, prompt y estado.
- Servicio HTTP con FastAPI (`/health`, `/info`, `/predict`) para integracion en bucles de control.
- No se declara en la informacion disponible soporte de tool calling, agentes, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- **Evaluacion cerrada de politicas VLA en simulacion**: tal como en el demo LIBERO-Spatial, se despliega el servidor FastAPI y se consulta en bucle cerrado con MuJoCo (EGL); el modelo es adecuado porque la latencia mediana es de 52,20 ms por paso de politica y la varianza es baja (p10 51,94 ms, p90 52,56 ms en 237 llamadas).
- **Manipulacion robotica de dos camaras en el borde**: un brazo con camara de muneca y camara frontal envia ambas imagenes a `POST /predict`; el paquete redimensiona a 378x378 y ejecuta las tres etapas en un solo chip Blackhole sin host intermedio en el grafo.
- **Control de robots con estado proprioceptivo de 8 dimensiones**: el campo `state` acepta el vector del robot, se normaliza por cuantiles y se discretiza en 256 bins; encaja en tareas de posicion y agarre donde el estado articular condiciona la accion.
- **Despliegue en hardware de bajo consumo para prototipos**: al caber en una unica tarjeta Blackhole (grid escalable `11x10`), sirve para estaciones de investigacion sin GPU NVIDIA y para demos en QuietBox 2 `p300c`.
- **Ajuste fino del compromiso latencia-calidad en produccion**: los presets precompilados permiten elegir entre 39,44 ms (`c2_p512_s32_n1`) y 58,32 ms (`c2_p640_s32_n10`) segun tolerancia de control; el bucket de prompt lo determina automaticamente el menor bucket que cubre `seq_len`.
- **Reproduccion de investigacion sobre megakernels**: el paquete sirve como referencia de fusion de operadores en `ttnn.generic_op` (QKV, QK-Norm y RoPE fusionados; admitancia de horizonte en L1) para quien porten otros VLA o VLM a Tenstorrent.
- **Validacion de integracion con LeRobot**: al estar construido sobre el port `changh95/tt-lerobot`, se puede conectar a politicas y conjuntos de datos del ecosistema LeRobot para evaluar tareas nuevas sin reescribir el backend.

## Benchmarks y rendimiento

No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible. Los datos medidos son de latencia por preset y de exito en simulacion:

| Preset (chunk 32) | Mediana | p10 | p90 |
|---|---:|---:|---:|
| `c2_p512_s32_n1` | 39,44 ms | 39,40 ms | 39,57 ms |
| `c2_p512_s32_n4` | 43,91 ms | 43,83 ms | 44,03 ms |
| `c2_p512_s32_n8` | 49,91 ms | 49,71 ms | 50,06 ms |
| `c2_p512_s32_n10` | 52,80 ms | 52,71 ms | 52,91 ms |
| `c2_p576_s32_n1` | 40,84 ms | 40,73 ms | 40,97 ms |
| `c2_p576_s32_n4` | 45,32 ms | 45,25 ms | 45,38 ms |
| `c2_p576_s32_n8` | 51,30 ms | 51,21 ms | 51,39 ms |
| `c2_p576_s32_n10` | 54,32 ms | 54,20 ms | 54,39 ms |
| `c2_p640_s32_n1` | 44,70 ms | 44,63 ms | 44,82 ms |
| `c2_p640_s32_n4` | 49,23 ms | 49,09 ms | 49,35 ms |
| `c2_p640_s32_n8` | 55,31 ms | 55,21 ms | 55,47 ms |
| `c2_p640_s32_n10` | 58,32 ms | 58,23 ms | 58,48 ms |

Desglose por etapas (1 chip Blackhole, `11x10`): vision 13,49 ms, prefijo 24,03 ms (`p512`), experto 13,09 ms (`N=8`, 274,6 GB/s).

| Metrica de tarea | Resultado |
|---|---|
| LIBERO-Spatial cerrado (MuJoCo) | 19/20 = 95,0 % (IC Wilson 95 % [76,4 %, 99,1 %]) |
| Llamadas de politica en el demo | 237 |

## Requisitos de hardware

- **Hardware objetivo**: una tarjeta Tenstorrent Blackhole (`p150`) o QuietBox 2 (`p300c`). No es un paquete para GPU NVIDIA ni para CPU: los kernels son programas `ttnn.generic_op` sobre Metal y requieren el entorno Tenstorrent.
- **VRAM**: no disponible como cifra de VRAM convencional; la inferencia usa una SRAM L1 distribuida entre 99-100 nucleos (etapas 2 y 3) y DRAM del chip para el anillo de pesos `trid` y 64 B de control. Consumo exacto de memoria del chip: no disponible.
- **GPU recomendadas**: no aplica; alternativa de pruebas fuera de Tenstorrent: ejecutar el modelo base `allenai/MolmoAct2` con su stack original (requisitos no disponibles en esta informacion).
- **Cabida en GPU de consumo**: no aplica a este paquete; el Qwen3-4B base cabria en GPU de consumo en cuantizacion de 8 o 4 bits, pero los kernels aportados no las soportan.
- **Opciones de despliegue**: servidor FastAPI incluido en `tt-lerobot` (`python code/server/app.py --weights ... --port 20000`) y entorno `scripts/tt_env.sh 1chip 0`; no se contempla vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 39,44-58,32 ms por llamada segun preset (1 chip, grid `11x10`), con jitter de decimas de milisegundo entre p10 y p90; throughput en acciones por segundo no se reporta de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Plataforma |
|---|---|---|---|---|---|
| `changh95/molmoact2-base-p150` (este) | no disponible (VLM Qwen3-4B) | buckets de 512/576/640 tokens de prefijo | LIBERO-Spatial 95,0 % (19/20); 39,44-58,32 ms/preset | Apache 2.0 | Tenstorrent Blackhole |
| `allenai/MolmoAct2` (base) | no disponible | no disponible | no disponible | no disponible | Stack original de AllenAI |
| `allenai/MolmoAct2-LIBERO-LeRobot` | no disponible | no disponible | no disponible (es el checkpoint usado en el demo) | no disponible | Stack LeRobot |

No se dispone de datos comparativos frente a otras familias VLA (por ejemplo, pi0 o RT-2) en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio esta vacio de pesos (0,0 GB): su ejecucion depende de descargar `allenai/MolmoAct2` o `allenai/MolmoAct2-LIBERO-LeRobot` desde Hugging Face, con la disponibilidad y licencia de esos repositorios.
- Los parametros de compilacion (grid de trabajadores, numero de camaras, buckets de prompt 512/576/640, bucket de fila 32, fidelidad `HiFi2`/`HiFi3`) estan fijados en la traza: cambiarlos exige recompilar. No admite prompts de longitud arbitraria fuera de los buckets.
- La accion se genera en un bucket fijo de 32 filas con `chunk_size=10`; no es un modelo de proposito general de texto, razonamiento libre ni matematica, y no se documenta comportamiento conversacional ni capacidades de agente.
- La unica evaluacion publicada es un demo de simulacion (LIBERO-Spatial, 20 episodios): el intervalo de confianza es amplio y no hay evidencia de generalizacion a robot real, a otras tareas ni a otras camaras o resoluciones.
- Sesgos y riesgo de alucinacion en la salida de acciones: no evaluados en la informacion disponible; en robotica la salida no verificada puede provocar comandos inseguros, por lo que conviene limiter de seguridad en el cliente.
- Idiomas soportados no declarados; el prompt se construye con la plantilla especifica de MolmoAct2 (setup/control/state) y debe respetarse.
- Dependencia de software muy concreto (`ttnn`, `tt-metal`, `tt-lerobot`): sin el entorno Tenstorrent no hay ejecucion posible.
- La licencia Apache 2.0 se declara para este paquete de kernels; las condiciones de uso comercial de los pesos base y del checkpoint LIBERO no constan en la informacion disponible y deben verificarse antes de usarlo en produccion.
- El autor es una cuenta personal (`changh95`, 0 descargas y 0 likes en el momento de la consulta): no hay garantia de mantenimiento, versionado ni soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/changh95/molmoact2-base-p150
- Modelo base: https://huggingface.co/allenai/MolmoAct2
- Checkpoint del demo LIBERO: https://huggingface.co/allenai/MolmoAct2-LIBERO-LeRobot
- Articulo: https://arxiv.org/abs/2508.07917
- Port de referencia: https://github.com/changh95/tt-lerobot
- Demo (video): https://huggingface.co/changh95/molmoact2-base-p150/resolve/main/demo/molmoact2_libero_spatial.mp4
- Poster del demo: https://huggingface.co/changh95/molmoact2-base-p150/resolve/main/demo/molmoact2_libero_spatial_poster.png

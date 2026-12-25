# changh95/smolvla-base-p150

## Resumen
SmolVLA es un modelo de vision-language-action (VLA) para robotica encubierta, desarrollado originalmente por LeRobot (Hugging Face) y publicado en arXiv:2506.01844. `smolvla-base-p150` es un port optimizado de SmolVLA para aceleradores Tenstorrent Blackhole (P150 y QuietBox 2 P300C), implementado como un megakernel persistente con tres etapas ejecutadas integramente en dispositivo mediante `ttnn.generic_op` y trazas Metal.

El paquete no contiene pesos: descarga `lerobot/smolvla_base` o `lerobot/smolvla_libero` desde Hugging Face Hub en tiempo de ejecucion. El objetivo es servir inferencia de bajo bucle cerrado para politicas roboticas con latencia mediana de 11,75 ms por paso en una sola chip Blackhole, lo que permite control en tiempo real (objetivo habitual de 10-20 Hz) sin recompilar el binario entre peticiones.

Es relevante porque demuestra que un VLA completo (vision SigLIP-768 de 12 capas, backbone SmolVLM2 Llama de 16 capas y Action Expert de 16 capas con flow matching) puede ejecutarse de forma persistente en hardware no GPU con decodificacion de multiples pasos Euler mediante un pequeno buffer de control en DRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA modular en tres etapas: vision SigLIP-768 (12 capas, 512x512, 2x1024 patches), backbone SmolVLM2 Llama (16 capas, H=960, H_Q=15, H_KV=5, HD=64) y Action Expert (16 capas, H=720 a 736) con flow matching; megakernel persistente en Tenstorrent Blackhole |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b`, `bfp8` (8 bancos); residual L1 en fp32 para el Action Expert |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible en este repo (los pesos se descargan de `lerobot/smolvla_base` / `lerobot/smolvla_libero` en tiempo de ejecucion; el repo tiene 0.0 GB) |

## Arquitectura y entrenamiento
La inferencia se organiza en tres etapas persistentes sobre un grid escalable de 11 x 10 nucleos Tensix (configurable a 12 x 10 para Ethernet) en una unica chip Blackhole:

- **SMOL_VISION**: SigLIP-768 de 12 capas procesando dos camaras en batch (512x512, 2x1024 patches), con `bfloat8_b` en 8 bancos y FlashAttention bloqueada en filas (`ROW_MOP`), GELU por Horner reubicado, pixel-shuffle `4x4` sobre `trid` y un conector lineal `bfp8` en 44 nucleos (12288 a 960). Coste: 5,49 ms.
- **SMOL_PREFIX**: embedding de lenguaje en dispositivo (escalado `sqrt(960)`), proyeccion de estado, Llama de 16 capas de SmolVLM2 con multicast KV 1D por filas, SiLU por Horner y preproyeccion K/V de cross-attention del Expert en capas impares. Coste: 1,81 ms.
- **SMOL_EXPERT**: Action Expert de 16 capas (H=720 a 736) en profundidad 4 con bancos `trid` y sin barreras globales, residual L1 fp32 permanente, cache KV `bfp8` residente en L1 y `K_QKV` paralelo en dos vias. Coste: 4,18 ms con N=10 y 307,8 GB/s de ancho de banda efectivo.

El bucle de integracion de flujo (Euler) se controla desde un `ctrl_buf` de 64 B en DRAM que permite variar `num_steps` entre 1 y 16 y `dt` sin recapturar la traza. Los parametros de compilacion (grid, numero de camaras 1-3, buckets de prompt 32/64/128, bucket de filas de accion 32/64 y fidelidad de matriz/atencion HiFi2/HiFi3) se fijan en la traza. No se informa del numero de tokens de entrenamiento ni del proceso de ajuste (RLHF, DPO u otros) en la informacion disponible; el modelo hereda el entrenamiento de `lerobot/smolvla_base` y, para la demo, de `lerobot/smolvla_libero`.

## Capacidades
- Prediccion de acciones roboticas a partir de imagenes RGB, instruccion en lenguaje natural y estado del robot (hasta 32 dimensiones) mediante flow matching.
- Entrada multimodal de hasta tres camaras configuradas en compilacion (por defecto dos).
- Generacion de trayectorias de accion en un bucle cerrado con control de latencia por paso.
- Integracion de flujo configurable en ejecucion: `num_steps` de 1 a 16 y `dt` ajustable sin recompilar.
- Servidor HTTP basado en FastAPI con endpoints `/health`, `/info` y `/predict`.
- Modo de fidelidad numerica conmutable entre HiFi2 y HiFi3 para multiplicacion matricial y atencion.
- No soporta tool calling, agentes multi-paso, vision general fuera del flujo VLA ni audio segun la informacion disponible.
- Idiomas soportados: no disponibles.

## Casos de uso
- Manipulacion robotica en simulacion con LIBERO-Spatial: la demo incluida ejecuta politicas de `lerobot/smolvla_libero` en MuJoCo con 18/20 episodios correctos (90,0%) y latencia mediana de 11,75 ms por llamada cerrada, adecuada para evaluacion reproducible.
- Control de brazo robotico en tiempo real: con latencias de 7,8-12,2 ms por paso segun preset, el bucle cerrado a 50-100 Hz es viable en una unica chip Blackhole.
- Clasificacion y agarre basado en vision estereo: la etapa SMOL_VISION procesa dos camaras en un solo pase, lo que permite politicas que reaccionen a la posicion de ambos objetos.
- Tareas guiadas por instruccion en lenguaje natural: el prompt se tokeniza y proyecta en dispositivo, habilitando robos de pick-and-place descritos verbalmente.
- Implantacion en servidores Tenstorrent de bajo consumo: el megakernel puede desplegarse en QuietBox 2 (P300C) con la misma traza compilada para P150 y un grid escalable de 11 x 10 o 12 x 10 nucleos.
- Prototipado rapido de variantes de flow matching: cambiar `num_steps` (1-16) y `dt` sin recapturar la traza permite evaluar el compromiso calidad-latencia en produccion.
- Benchmark de hardware para VLA: permite medir coste por etapa (vision, prefijo y expert) y ancho de banda efectivo (307,8 GB/s) para comparar con implementaciones en GPU.

## Benchmarks y rendimiento
En la informacion disponible solo consta una evaluacion de bucle cerrado en LIBERO-Spatial con `lerobot/smolvla_libero`:

| Metrica | Valor |
|---|---|
| Tasa de exito LIBERO-Spatial | 18/20 (90,0%), IC 95% Wilson [69,9%, 97,2%] |
| Llamadas evaluadas | 239 |
| Latencia mediana de politica | 11,75 ms (p10 11,64 ms, p90 11,81 ms) |
| Latencia E2E mediana | 15,09 ms (p10 14,36 ms, p90 16,29 ms) |
| Hardware | 1 chip Blackhole, grid 11 x 10 |

Latencia por preset (mediana, p10, p90):

| Preset | Mediana | p10 | p90 |
|---|---|---|---|
| `c2_l32_s64_n1` | 7,80 ms | 7,72 ms | 8,30 ms |
| `c2_l64_s64_n1` | 7,88 ms | 7,84 ms | 8,20 ms |
| `c2_l128_s64_n1` | 8,11 ms | 8,07 ms | 8,18 ms |
| `c2_l32_s64_n5` | 9,45 ms | 9,39 ms | 10,41 ms |
| `c2_l64_s64_n5` | 9,54 ms | 9,51 ms | 9,63 ms |
| `c2_l128_s64_n5` | 9,96 ms | 9,90 ms | 11,10 ms |
| `c2_l32_s64_n10` | 11,54 ms | 11,50 ms | 11,60 ms |
| `c2_l64_s64_n10` | 11,62 ms | 11,56 ms | 11,89 ms |
| `c2_l128_s64_n10` | 12,19 ms | 12,09 ms | 12,65 ms |

No se han publicado MMLU, HumanEval, GSM8K ni otras metricas de lenguaje; el modelo es de accion y vision.

## Requisitos de hardware
- **Acelerador requerido**: Tenstorrent Blackhole P150 o QuietBox 2 P300C (una chip sirve para la inferencia indicada). No se ha validado en GPU en la informacion disponible.
- **VRAM**: no aplica; el megakernel usa memoria en chip del Tensix, con caches KV residentes en L1 y un pequeno buffer de control en DRAM.
- **GPU consumer**: no compatible; el codigo usa `ttnn.generic_op`, `tt-metal` y trazas Metal.
- **Despliegue**: servidor FastAPI incluido en `changh95/tt-lerobot`; arranque con `source scripts/tt_env.sh 1chip 0` y `python code/server/app.py --weights lerobot/smolvla_libero --port 20000`.
- **Latencia**: 7,80 ms (N=1, prompt 32) a 12,19 ms (N=10, prompt 128) medianas por paso en el grid 11 x 10.
- **Ancho de banda**: 307,8 GB/s medidos en el Action Expert con N=10.

## Comparativa con modelos similares

| Modelo | Hardware | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `smolvla-base-p150` (este) | Tenstorrent Blackhole | VLA robotica | no disponible | apache-2.0 | HF + repo `tt-lerobot` |
| `lerobot/smolvla_base` | GPU (PyTorch) | VLA robotica | no disponible | apache-2.0 | Hugging Face |
| `lerobot/smolvla_libero` | GPU (PyTorch) | VLA LIBERO-Spatial | no disponible | apache-2.0 | Hugging Face |

No se dispone en la informacion de comparativas con otros VLA (por ejemplo OpenVLA o pi0) ni de sus metricas bajo este mismo protocolo.

## Limitaciones y advertencias
- El repositorio no contiene pesos; requiere acceso a `lerobot/smolvla_base` o `lerobot/smolvla_libero` en tiempo de ejecucion, lo que anade dependencia de red y de version del modelo base.
- El megakernel esta compilado para parametros fijos: grid 11 x 10 (o 12 x 10), numero de camaras 1-3, buckets de prompt 32/64/128 y bucket de filas 32/64; cambiar alguno exige recompilar.
- Cambiar `num_steps` (1-16) y `dt` se hace en ejecucion, pero afecta calidad y latencia; los valores fuera de rango requieren recompilar la traza.
- Solo se ha validado en Tenstorrent Blackhole (P150 y P300C); no hay resultados publicados en GPU ni en CPU.
- La tasa de exito de la demo (90,0%) se ha medido en LIBERO-Spatial con 20 episodios (IC 95% amplio [69,9%, 97,2%]); no es evidencia de robustez general.
- Los idiomas soportados no estan documentados; el manejo de instrucciones en castellano no ha sido validado.
- Riesgo de alucinacion y sesgos del modelo base: no hay analisis publicado en la informacion disponible.
- La licencia apache-2.0 permite uso comercial, pero el codigo propietario de Tenstorrent (`tt-metal`, `ttnn`) tiene sus propias condiciones de uso que deben revisarse.
- Requiere un entorno `tt-lerobot` y drivers de Tenstorrent instalados; no hay imagen Docker ni wheel publica indicada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/changh95/smolvla-base-p150
- Repo de port: https://github.com/changh95/tt-lerobot
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Modelo para demo LIBERO: https://huggingface.co/lerobot/smolvla_libero
- Paper: https://arxiv.org/abs/2506.01844
- Demo LIBERO-Spatial: https://huggingface.co/changh95/smolvla-base-p150/resolve/main/demo/smolvla_libero_spatial.mp4
- Poster de la demo: https://huggingface.co/changh95/smolvla-base-p150/resolve/main/demo/smolvla_libero_spatial_poster.png
- Manifiesto de metricas: `demo/manifest.json` (en el repo de Hugging Face)
- Documentacion de servicio: `SERVING.md` y `PERF_PRESETS.md` (en el repo de Hugging Face)

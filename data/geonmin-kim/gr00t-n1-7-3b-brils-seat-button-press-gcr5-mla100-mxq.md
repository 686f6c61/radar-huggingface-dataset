# geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5-mla100-mxq

## Resumen

GR00T-N1.7-3B-brils-seat-button-press-gcr5-mla100-mxq es un paquete de pesos cuantizados en formato MXQ del modelo de robotica GR00T-N1.7-3B, afinado para la tarea "brils-seat-button-press-gcr5" (pulsacion de boton de asiento) y compilado especificamente para el acelerador Mobilint MLA100 (plataforma ARIES, target `aries-rb`). Lo publica el usuario geonmin-kim sobre el modelo base `geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5` (revision `4e4fc89`), que a su vez deriva de nvidia/GR00T-N1.7-3B, un modelo de vision-lenguaje-accion (VLA) de 3.000 millones de parametros orientado a control de robots.

El interes practico de este repositorio no es el modelo en si, sino el pipeline de compilacion: se ha usado qbcompiler 1.4.1 sobre una GPU RTX 3090 para generar cuatro bloques MXQ (vision, language, encode y denoise_step) con sus datos de calibracion y scripts de verificacion para ejecutar inferencia en un MLA100. El estado declarado por el autor es **Part 1 only, no verificado todavia en hardware MLA100** (`verified: false` en el manifiesto), por lo que estos ficheros no deben darse por validados en produccion sin ejecutar la Parte 2 en el servidor MLA100.

El repositorio ocupa 22,2 GB e incluye un tarball de 19,5 GB con los artefactos de compilacion, los cuatro ficheros MXQ desempaquetados, scripts de shell para la verificacion en NPU y registros de compilacion. La licencia aplicable es la NVIDIA Open Model License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) GR00T-N1.7; bloques separados vision, language, encode y denoise_step |
| Parametros totales | 3.000 millones (segun nombre del modelo base GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (longitudes de token observadas en calibracion: 194 y 195) |
| Tipos de cuantizacion | MXQ (formato propietario Mobilint, generado con qbcompiler 1.4.1); rotacion aplicada al bloque language |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | MXQ (4 ficheros); artefactos de compilacion en tar + sha256 |

## Arquitectura y entrenamiento

El modelo base GR00T-N1.7-3B es un modelo de vision-lenguaje-accion de 3.000 millones de parametros disenado para tareas roboticas: recibe observaciones visuales e instrucciones en lenguaje natural y genera acciones de control. En este repositorio el modelo se ha dividido en cuatro bloques compilados de forma independiente para el acelerador MLA100: `vision` (418 MB), `language` (820 MB, con rotacion de pesos), `encode` (205 MB) y `denoise_step` (1.222 MB). El bloque `denoise_step` sugiere un esquema de generacion de acciones por difusion o denoising iterativo, coherente con la familia GR00T.

El afinado corresponde a la tarea "brils-seat-button-press-gcr5", entrenada sobre el dataset `geonmin-kim/brils-seat-button-press-gcr5` (5 instrucciones, 64 muestras por instruccion en la calibracion). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. La compilacion se realizo en una RTX 3090 con qbcompiler 1.4.1: `encode` 3m45s (pico 10.395 MiB), `language` 16m20s (pico 10.717 MiB), `denoise_step` 54m17s (pico 18.843 MiB) y `vision` 20m08s (pico 23.825 MiB). Se documento una incompatibilidad de checkpoint: el codigo GR00T incluido es mas antiguo que el usado en entrenamiento y rechaza la clave `strict_action_padding_mask`, que se elimina mediante `processor_config.compat.json` sin alterar los pesos (paridad verificada: coseno minimo 0,99997, MAE medio 4,4e-04 rad).

## Capacidades

- Control robotico guiado por vision y lenguaje (VLA): genera acciones a partir de imagenes e instrucciones.
- Tarea especifica de pulsacion de boton de asiento ("brils-seat-button-press-gcr5"), con 5 instrucciones de entrenamiento.
- Generacion de acciones por denoising iterativo (bloque `denoise_step`).
- Inferencia cuantizada en acelerador NPU Mobilint MLA100 mediante el runtime y los scripts del repositorio `xpu-vla-for-mla100`.
- Verificacion de paridad numerica bloque a bloque frente a la politica de referencia en GPU (coseno minimo >= 0,9 exigido por el script de verificacion).
- No se documentan capacidades de tool calling, agentes, multilingue ni modos de razonamiento.

## Casos de uso

- Despliegue de un VLA afinado en hardware NPU Mobilint MLA100: el paquete MXQ permite ejecutar la politica en el acelerador ARIES sin recompilar, siguiendo los scripts `part2_*.sh` del repositorio `xpu-vla-for-mla100`.
- Automatizacion de una tarea robotica concreta de pulsacion de boton en simulacion Isaac Sim: el modelo esta afinado para esa tarea y el autor indica que el simulador asociado es Isaac Sim (no LIBERO).
- Validacion de pipelines de cuantizacion: los artefactos incluyen entradas de calibracion (320 frames del dataset de entrenamiento), salidas de referencia y scripts de comparacion de acciones CPU vs NPU (`part2_action_compare_brils.sh`), utiles para medir deriva numerica tras cuantizar.
- Benchmark de latencia en NPU: el script `part2_latency.sh` permite medir latencia de inferencia del modelo compilado en MLA100.
- Reproducibilidad de compilacion: los logs de compilacion (tiempos, pico de VRAM, sha256 por bloque) sirven como referencia para reproducir el build en otra RTX 3090.
- Integracion en un bucle de control de robot de bajo nivel: el bloque `denoise_step` de 1,2 GB es el mas pesado y determina el coste por paso de accion; conocer su tamano ayuda a presupuestar el ciclo de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos de rendimiento son de compilacion y paridad: tiempos de compilacion por bloque, pico de VRAM en RTX 3090 y paridad de checkpoint (coseno minimo 0,99997, MAE medio 4,4e-04 rad, error absoluto maximo 0,082 rad, 10 de 320 muestras por encima de 0,01 rad). No hay metricas de exito de tarea ni de latencia en MLA100.

## Requisitos de hardware

- Compilacion (Part 1): RTX 3090 de 24 GB; pico de VRAM 23.825 MiB en el bloque `vision`, 18.843 MiB en `denoise_step`, 10.717 MiB en `language` y 10.395 MiB en `encode`.
- Inferencia (Part 2): acelerador Mobilint MLA100 (ARIES, target `aries-rb`); no se documenta VRAM ni memoria del dispositivo.
- No cabe en GPU consumer para inferencia: el destino es la NPU MLA100, no una GPU.
- Despliegue: runtime y scripts del repositorio `nota-github/xpu-vla-for-mla100` (Part 2: `check_npu.sh`, `setup_env.sh npu`, `part2_unpack.sh`, `setup_brils_model.sh`, `part2_verify_brils.sh`, `part2_action_compare_brils.sh`, `part2_latency.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el script `part2_latency.sh` esta pensado para medirlos en MLA100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GR00T-N1.7-3B-brils-seat-button-press-gcr5-mla100-mxq (este) | 3.000 M | no disponible | NVIDIA Open Model License | Hugging Face, MXQ para MLA100, sin verificar |
| nvidia/GR00T-N1.7-3B | 3.000 M | no disponible | NVIDIA Open Model License | Hugging Face |
| geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5 | 3.000 M | no disponible | NVIDIA Open Model License | Hugging Face (modelo base del afinado) |

No se dispone de datos de rendimiento para comparar frente a otros VLA (por ejemplo, familias LIBERO u OpenVLA) en la informacion proporcionada.

## Limitaciones y advertencias

- Estado no verificado: el manifiesto declara `verified: false`; los ficheros son solo Parte 1 y deben validarse en un MLA100 antes de usarse.
- Licencia NVIDIA Open Model License: revisar las condiciones antes de uso comercial; el repositorio incluye una nota de confidencialidad de Nota Inc. que puede restringir la redistribucion.
- Modelo muy especializado: afinado para una unica tarea (pulsacion de boton de asiento) con 5 instrucciones; no es un modelo generalista.
- Riesgo de alucinacion y de acciones erroneas en robotica: no hay metricas de exito de tarea publicadas.
- Contexto e idiomas no documentados; las longitudes de token de calibracion (194/195) sugieren entradas cortas.
- Dependencia de codigo y runtime propietarios (qbcompiler, runtime Mobilint, scripts de `xpu-vla-for-mla100`); el codigo GR00T incluido es mas antiguo que el de entrenamiento y requiere `processor_config.compat.json`.
- El paquete ocupa 22,2 GB; el tarball de artefactos 19,5 GB.
- Sin descargas ni likes en el momento de la consulta; soporte de la comunidad inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5-mla100-mxq
- Modelo base del afinado: https://huggingface.co/geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5
- Dataset de calibracion: https://huggingface.co/datasets/geonmin-kim/brils-seat-button-press-gcr5
- Modelo original NVIDIA: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Repositorio de inferencia: https://github.com/nota-github/xpu-vla-for-mla100
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

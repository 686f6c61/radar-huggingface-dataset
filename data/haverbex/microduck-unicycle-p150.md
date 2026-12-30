# Haverbex/microduck-unicycle-P150

## Resumen

`Haverbex/microduck-unicycle-P150` es un artefacto de conversion de una politica de control robotico: toma el grafo ONNX de la politica `bluepanda/microduck-unicycle` (un modelo diminuto de 61.383 bytes y 400 nodos, pensado para un vehiculo monorrueda simulado) y lo recompila como grafo ejecutable TTNN para el acelerador Tenstorrent Blackhole P150. El mantenimiento corre a cargo del usuario Haverbex, en un proyecto independiente no afiliado a Tenstorrent, Pollen Robotics ni bluepanda.

No es un modelo de lenguaje: es una politica de robotica (pipeline `robotics`) que mapea observaciones de sensores, comandos y memoria interna a consignas de control, nueva memoria y estimaciones de estado. Su relevancia ahora es practica: demuestra como portar un grafo ONNX de precision float64 a FP32 sobre `ttnn 0.85.0` sin fallback a host, con optimizaciones concretas de precision y de grafo que reducen el error maximo a 1,17e-06 rad.

El paquete incluye codigo de conversion, runtimes TTNN (por estado y por lotes), scripts de verificacion y recibos de paridad frente a una referencia float64 de ONNX Runtime ejecutada en el simulador oficial `tenstorrent/ttsim`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo de politica neuronal en ONNX (400 nodos originales, 346 tras fusionar 54 patrones `Add/Sub(Mul(...))` en `ttnn.addcmul`) convertido a grafo TTNN |
| Parametros totales | No disponible (el artefacto upstream `policy.onnx` ocupa 61.383 bytes; no se indican recuentos de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; la interfaz es por paso: `sensors[36]`, `command[3]`, `memory[7]` como entradas y `targets[15]`, `next_memory[7]`, `estimates[3]` como salidas |
| Tipos de cuantizacion | No es cuantizacion: conversion de float64 a FP32 (float32) con todas las operaciones en dispositivo; evita el redondeo clase BF16 de las MatMul pequeñas usando multiplicacion broadcast y suma FP32 |
| Idiomas soportados | No disponible como idioma de lenguaje; la model card declara `en` en metadatos |
| Licencia | Apache-2.0 (el upstream `policy.onnx` es redistribuible bajo Apache-2.0; los mallados STL 3D upstream son CC-BY-NC-SA-4.0 y no se incluyen) |
| Formato de pesos | Grafo TTNN: `model/policy.ttnn.json` y `model/policy.ttnn.npz` (constantes y matrices de seleccion en FP32); el upstream incluye `policy.onnx` |

## Arquitectura y entrenamiento

La politica original es una red neuronal pequena en forma de grafo ONNX con estructura recurrente acotada: recibe una memoria de 7 valores, un vector de sensores de 36 y un comando de 3, y devuelve 15 consignas de control, la memoria siguiente (7) y 3 estimaciones. El paquete no modifica el contrato de entradas/salidas ni los pesos aprendidos de la politica: solo traduce la ejecucion al backend TTNN de Tenstorrent.

Las innovaciones tecnicas del port son de ingenieria de compilacion y precision. Primero, `Gather` se implemento mediante `matmul` en TTNN, lo que degradaba la precision interna a ~BF16 en Blackhole y producia errores de consigna de hasta ~0,004 rad; sustituirlo por una mascara one-hot exacta en FP32 mas una reduccion bajo el error maximo a 1,17e-06 rad. Segundo, se fusionaron 54 patrones `Add/Sub(Mul(...))` en `ttnn.addcmul`, pasando de 400 a 346 nodos (-13,5%). Tercero, las MatMul pequeñas evitan el redondeo BF16 del matmul de TTNN mediante multiplicacion broadcast y suma FP32. No hay datos sobre el entrenamiento original de la politica (tokens, dataset, RLHF/DPO), por lo que ese apartado queda como no disponible.

## Capacidades

- Politica de control para robot monorrueda: genera consignas `targets[15]` a partir de sensores, comando y memoria.
- Mantenimiento de estado interno mediante `next_memory[7]`, que habilita comportamiento recurrente paso a paso.
- Estimacion de magnitudes de estado (`estimates[3]`) junto con la accion.
- Ejecucion en dispositivo en TTNN `0.85.0` sin dependencia externa de ONNX en tiempo de inferencia.
- Runtime por lotes (`code/ttnn_batched_runtime.py`) para verificar trayectorias completas, y runtime de un solo estado (`code/ttnn_graph_runtime.py`).
- Verificacion de paridad frente a referencia float64 de ONNX Runtime en el simulador oficial `tenstorrent/ttsim` (rejilla Blackhole P150 12x10).
- No dispone de capacidades de lenguaje, vision, audio, tool calling ni agentes: no es un modelo generativo de texto.
- Determinismo verificado: diferencia 0.0 al repetir la trayectoria completa.

## Casos de uso

- Portabilidad de politicas ONNX a aceleradores Tenstorrent: servir como plantilla reproducible para convertir grafos pequeños float64 a TTNN FP32 con reglas de precision documentadas.
- Validacion en simulador antes de comprar hardware: ejecutar el verificador `verify_ttsim.py` en `ttsim` para comprobar paridad numerica sin disponer de silicio P150.
- Control simulado en MuJoCo de la politica monorrueda: reproducir la trayectoria de 1250 pasos usada como registro de referencia para evaluar cambios en el runtime.
- Investigacion de precision numerica: usar el paquete como caso de estudio de como `Gather` implementado como matmul introduce error BF16 y como la mascara one-hot en FP32 lo corrige (de ~0,004 rad a 1,17e-06 rad).
- Optimizacion de grafos de control: aplicar la fusion de patrones `Add/Sub(Mul(...))` en `ttnn.addcmul` como receta para reducir conteo de nodos en grafos TTNN pequeños.
- Integracion en pipelines de control en tiempo real sobre Blackhole: emplear los runtimes TTNN por estado o por lotes como base para ejecutar la politica sin pila ONNX en el host.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K u otros), al no tratarse de un modelo de lenguaje. Los unicos datos numericos son de paridad en el simulador oficial `ttsim` (Blackhole 12x10) frente a referencia float64 de ONNX Runtime.

Muestreo de 13 estados de una trayectoria MuJoCo de 1250 pasos, 25 salidas comparadas (15+7+3):

| Salida | Tolerancia | Error max. abs. | Error medio abs. | Estado |
|---|---:|---:|---:|---|
| `targets` (15) | 1e-04 rad | 1.166e-06 | 1.242e-07 | PASS |
| `next_memory` (7) | 5e-05 | 8.908e-06 | 3.279e-07 | PASS |
| `estimates` (3) | 1e-04 | 3.894e-07 | 3.977e-08 | PASS |

Resultado global: `all_pass = True`, generado en `2026-12-27T08:27:50.531955+00:00`. Tiempo mediano tibio en ttsim: 3.77 s/estado (simulador de despacho lento). Verificacion en silicio P150 fisico: no realizada.

Trayectoria completa por lotes (1250/1250 pasos, `batch_size=64`, 20 trozos):

| Salida | Tolerancia | Error max. abs. | Error medio abs. | RMSE | Estado |
|---|---:|---:|---:|---:|---|
| `targets` | 1e-04 | 2.067e-06 | 1.071e-07 | 2.244e-07 | PASS |
| `next_memory` | 5e-05 | 8.994e-06 | 3.066e-07 | 9.971e-07 | PASS |
| `estimates` | 1e-04 | 5.653e-07 | 4.623e-08 | 8.920e-08 | PASS |

Tiempo total: 256.8 s en `ttsim`; mediana por trozo 5.87 s; media 199.8 ms/paso. Son tiempos de simulador y no deben citarse como FPS ni latencia de silicio.

## Requisitos de hardware

- Silicio objetivo: Tenstorrent Blackhole P150 (rejilla 12x10). No hay mediciones en silicio fisico; todo se valido en el simulador `tenstorrent/ttsim`.
- VRAM: no aplica GPU convencional. El artefacto es un grafo TTNN pequeno (346 nodos, constantes FP32 en un `.npz`) derivado de un ONNX de 61.383 bytes; el repo ocupa 0.0 GB.
- GPU domesticas: no procede; no es un modelo desplegable en RTX 4090 ni similares mediante CUDA (el origen se puede seguir ejecutando como ONNX en CPU/GPU, pero el paquete apunta a TTNN).
- Opciones de despliegue: TTNN `0.85.0` con `tt-metal` sobre Blackhole P150; ejecucion en simulador con `scripts/ttsim_run.sh` sobre Docker `colima-ttsim` (montaje de solo lectura del paquete) y variable `TT_TRANSLATE_TTSIM_DIR` si la biblioteca del simulador esta en otra ruta.
- Latencia y rendimiento: solo se conocen tiempos de simulador, 3.77 s/estado en ttsim y 199.8 ms/paso en la verificacion por lotes de la trayectoria completa; no hay throughput ni latencia medidos en hardware real.
- Reproduccion: `./scripts/ttsim_run.sh code/verify_ttsim.py` (salida en `$HOME/.cache/tt-translate/ttsim-out/ttsim_parity_rerun.json`; codigo 2 para indices fuera de rango o muestra vacia, codigo 3 en fallo de paridad) y `./scripts/ttsim_run.sh code/verify_ttsim_full.py --out /out/ttsim_full_trajectory_rerun.json`.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / interfaz | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Haverbex/microduck-unicycle-P150` (esta ficha) | Politica de robotica convertida a grafo TTNN FP32 | Por paso: `sensors[36]`, `command[3]`, `memory[7]` -> `targets[15]`, `next_memory[7]`, `estimates[3]` | Paridad en ttsim: error max. 2,067e-06 en `targets` en 1250/1250 pasos; sin mediciones en silicio | Apache-2.0 | Hugging Face, 32 descargas, 0 likes (creado 2026-12-27) |
| `bluepanda/microduck-unicycle` (upstream) | Politica de robotica en ONNX (float64) | Mismo contrato de E/S; `policy.onnx` de 61.383 bytes y 400 nodos | Referencia golden float64 frente a la que se evalua la conversion; rendimiento en silicio no disponible | Apache-2.0 (mallados STL CC-BY-NC-SA-4.0) | Hugging Face, revision `858d1ffc17d8d3f595f3dad4fb0a2bfb8ca3165f` |
| Otros modelos TTNN para Blackhole P150 | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Validacion solo en simulador: no hay mediciones en silicio P150 fisico. Los tiempos publicados (3.77 s/estado; 199.8 ms/paso) son de `ttsim` y no representan FPS ni latencia reales.
- Ambito reducido: es una politica de control de un monorrueda simulado, no un modelo general; no sirve para generacion de texto, codigo ni vision.
- Precisión dependiente del backend: cualquier implementacion de `Gather` como matmul en TTNN puede degradar a ~BF16 en Blackhole y provocar errores de hasta ~0,004 rad en `targets`, lo que podria ser inaceptable en control real.
- Dependencia de version: los runtimes se escribieron para `ttnn 0.85.0`; cambios de API en versiones posteriores pueden romper la ejecucion sin fallback a host.
- Restricciones de licencia: el paquete y el `policy.onnx` upstream son Apache-2.0 y conservan las obligaciones de aviso; los mallados STL 3D upstream (Pollen Robotics) son CC-BY-NC-SA-4.0 y no se incluyen, asi que no se pueden reutilizar comercialmente desde este repo.
- Sin afiliacion ni respaldo: proyecto independiente, no afiliado, patrocinado ni respaldado por Tenstorrent, Pollen Robotics o bluepanda.
- Estado de adopcion minimo: 32 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en produccion.
- Datos ausentes: no se publican recuento de parametros, dataset ni metodo de entrenamiento, composicion del dataset ni evaluaciones en hardware real; los idiomas declarados se limitan a `en` en metadatos, sin detalle funcional.
- Integridad del modelo base: la verificacion de paridad se hizo frente a ONNX Runtime float64 sobre estados muestreados de una unica trayectoria MuJoCo; no cubre condiciones de operacion fuera de ese registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Haverbex/microduck-unicycle-P150
- Modelo base upstream: https://huggingface.co/bluepanda/microduck-unicycle (revision `858d1ffc17d8d3f595f3dad4fb0a2bfb8ca3165f`)
- Simulador oficial: `tenstorrent/ttsim` (repositorio de Tenstorrent, sin URL en la informacion disponible)
- TTNN / tt-metal: sin URL en la informacion disponible
- Licencia Apache-2.0: sin URL en la informacion disponible
- Licencia de mallados STL upstream (CC-BY-NC-SA-4.0, Pollen Robotics, `LICENSE-MODELS.md`): sin URL en la informacion disponible

# Haverbex/microduck-bicycle-P150

## Resumen

Haverbex/microduck-bicycle-P150 es una conversión del grafo de política ONNX de bluepanda/microduck-bicycle a un artefacto ejecutable TTNN para el acelerador Tenstorrent Blackhole P150 (rejilla 12x10). El modelo original es una política de control robótico muy pequeña (grafo de 289 nodos, 70.192 bytes en `policy.onnx`) que recibe observaciones `sensors[36]`, `command[3]` y `memory[7]`, y devuelve `targets[15]`, `next_memory[7]` y `estimates[3]`.

La conversión mantiene el contrato de entradas/salidas y los pesos aprendidos, y sustituye las operaciones del grafo por implementaciones TTNN nativas en FP32 sin dependencia de ONNX en tiempo de ejecución. Se han aplicado optimizaciones de precisión y de grafo (fusión de patrones `Add/Sub(Mul(...))` en `ttnn.addcmul`, reducción de 289 a 283 nodos) para evitar redondeos de clase BF16 en Blackhole.

Es relevante porque demuestra una vía de portado de políticas robóticas pequeñas a hardware Tenstorrent con verificación numérica frente a una referencia float64 de ONNX Runtime, aunque toda la validación se ha hecho únicamente en el simulador oficial `tenstorrent/ttsim`, no en silicio P150 físico.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de política (289 nodos originales, 283 tras fusión), convertido a grafo TTNN ejecutable |
| Parametros totales | No disponible (el grafo ONNX ocupa 70.192 bytes en FP64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; memoria recurrente de 7 componentes) |
| Tipos de cuantizacion | FP32 (artefactos TTNN); grafo original en float64 ONNX |
| Idiomas soportados | Ingles (`language: en`); no es un modelo de generacion de texto |
| Licencia | Apache-2.0 (activos 3D STL upstream excluidos, CC-BY-NC-SA-4.0) |
| Formato de pesos | TTNN (`.ttnn.json` + `.ttnn.npz`); ONNX upstream incluido en `upstream/` |

## Arquitectura y entrenamiento

El artefacto es la translación de un grafo de política ONNX de 289 nodos (reduce a 283 tras optimización) hacia operaciones TTNN. Las entradas son tensores `sensors[36]`, `command[3]` y `memory[7]`, y las salidas `targets[15]`, `next_memory[7]` y `estimates[3]`, con memoria recurrente explícita de 7 componentes que actúa como estado interno entre pasos. Todos los operadores se ejecutan en dispositivo en FP32, sin fallback a host.

La conversión introduce dos optimizaciones relevantes. Primero, `Gather` se reemplaza por una máscara one-hot en FP32 más reducción (y los MatMul pequeños por multiplicación broadcast con suma FP32) para evitar la precisión de clase BF16 de `matmul` en Blackhole, que provocaba errores de hasta ~0,004 rad en `targets`; el error máximo baja a 8,90e-07 rad en verificación muestreada. Segundo, se fusionan seis patrones `Add/Sub(Mul(...))` en `ttnn.addcmul`, eliminando 6 nodos (-2,1 %).

No se dispone de información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO). La verificación se ha realizado contra una referencia golden de ONNX Runtime en float64 sobre una trayectoria MuJoCo de 1200 pasos.

## Capacidades

- Control robótico de política: dada una observación sensorial de 36 dimensiones, un comando de 3 y estado de memoria de 7, emite 15 targets, nueva memoria y 3 estimaciones.
- Memoria recurrente explícita: el estado `memory[7]` se realimenta paso a paso, lo que permite comportamiento dependiente de historia sin contexto de lenguaje.
- Ejecución determinista: la verificación repetida en ttsim con `batch_size=64` reporta diferencia de repetibilidad 0.0.
- Runtime en TTNN 0.85.0 con versiones escalar y batched (`ttnn_graph_runtime.py`, `ttnn_batched_runtime.py`).
- Herramientas de conversión y verificación: `onnx_to_ttnn.py`, `verify_ttsim.py` (muestreo) y `verify_ttsim_full.py` (1200 pasos completos).
- No soporta generación de texto, tool calling, agentes, visión ni audio; no es un modelo de lenguaje.

## Casos de uso

- Validación de portado a Tenstorrent: usar `verify_ttsim.py` y `verify_ttsim_full.py` para comprobar que un grafo convertido mantiene tolerancias (<1e-4 rad en `targets`) frente a la referencia ONNX Runtime float64 antes de invertir en hardware físico.
- Control de bucle cerrado en simulador MuJoCo: ejecutar la política batched sobre trayectorias de 1200 pasos con `batch_size=64` y chunks de 19 para reproducir demos completas de la bicicleta/robot microduck.
- Integración en pipelines de CI: el runtime TTNN no depende de ONNX en ejecución y la conversión es reproducible mediante `scripts/ttsim_run.sh`, lo que permite incluir verificaciones de paridad numérica como test de regresión en un repositorio de robótica.
- Referencia de precisión en hardware Tenstorrent: usar el reemplazo de `Gather` con máscara one-hot FP32 y la fusión `addcmul` como patrón documentado para evitar degradaciones BF16 en políticas pequeñas.
- Investigación en control con memoria explícita: analizar el efecto del estado `memory[7]` y de las estimaciones `estimates[3]` en el comportamiento del agente sin reentrenar el modelo.
- Despliegue en contenedor aislado: el wrapper `ttsim_run.sh` monta el paquete en solo lectura sobre `colima-ttsim`, adecuado para entornos de evaluación con resultados escritos en un directorio de salida del host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La verificación de paridad numérica reportada en la model card es la siguiente.

Verificación muestreada (13 estados de una trayectoria MuJoCo de 1200 pasos, comparada contra ONNX Runtime float64):

| Salida | Tolerancia | Error abs. máx. | Error abs. medio | Estado |
|---|---:|---:|---:|---|
| `targets` (15) | 1e-04 rad | 8.901e-07 | 1.111e-07 | PASS |
| `next_memory` (7) | 5e-05 | 1.245e-07 | 1.192e-08 | PASS |
| `estimates` (3) | 1e-04 | 3.529e-07 | 5.859e-08 | PASS |

Verificación de trayectoria completa (1200/1200 pasos, `batch_size=64`, 19 chunks):

| Salida | Tolerancia | Error abs. máx. | Error abs. medio | RMSE | Estado |
|---|---:|---:|---:|---:|---|
| `targets` | 1e-04 | 1.424e-06 | 1.008e-07 | 2.096e-07 | PASS |
| `next_memory` | 5e-05 | 2.371e-07 | 1.350e-08 | 2.655e-08 | PASS |
| `estimates` | 1e-04 | 5.205e-07 | 5.558e-08 | 8.711e-08 | PASS |

Tiempos medidos en el simulador (no en silicio): mediana en caliente de 3,45 s/estado en modo escalar; 133,4 s totales en la trayectoria completa, mediana de chunk de 6,59 s y media de 105,4 ms/paso. El resultado global es `all_pass = True` con diferencia de repetibilidad 0.0.

## Requisitos de hardware

- Inferencia en dispositivo Tenstorrent Blackhole P150 (rejilla 12x10) mediante TTNN 0.85.0; no hay datos de VRAM/consumo porque el destino no es GPU.
- Verificación sin hardware: simulador oficial `tenstorrent/ttsim` (los tiempos citados son de simulación y no deben interpretarse como FPS o latencia real).
- No cabe en GPU convencional (CUDA/ROCm) con este paquete, ya que los artefactos son TTNN y los runtimes importan `ttnn`; para GPU sería necesario partir del `policy.onnx` upstream con ONNX Runtime u otro runtime compatible.
- Despliegue: `ttnn_graph_runtime.py` (escalar) y `ttnn_batched_runtime.py` (trayectorias por lotes); wrapper Docker `scripts/ttsim_run.sh` sobre `colima-ttsim` con montaje en solo lectura.
- Latencia y throughput en silicio P150: no disponibles; no se ha realizado verificación física. En simulador, 105,4 ms/paso de media para la trayectoria completa batched.

## Comparativa con modelos similares

No se dispone de comparativa con alternativas equivalentes en la información proporcionada. El modelo base bluepanda/microduck-bicycle es el único referente directo y esta ficha describe únicamente su conversión a TTNN.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haverbex/microduck-bicycle-P150 | No disponible (grafo de 283 nodos, 70.192 B ONNX) | No aplica | Parity <=1.424e-06 en `targets` (simulador) | Apache-2.0 | Hugging Face, TTNN |
| bluepanda/microduck-bicycle | No disponible (289 nodos) | No aplica | No disponible | Apache-2.0 | Hugging Face, ONNX |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Validación solo en simulador: no existe medición en silicio P150 físico; los tiempos publicados son de `ttsim` y no representan FPS o latencia reales.
- Dependencia de TTNN 0.85.0 y de hardware/runtime Tenstorrent; no es portable directamente a GPU con este paquete.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento simbólico, tool calling ni multilingüismo en el sentido habitual.
- Riesgo de alucinación no aplica, pero sí hay riesgo de error numérico si se sustituyen las optimizaciones (el `Gather` con `matmul` BF16 provocó errores de hasta ~0,004 rad en `targets`).
- Licencias: código y pesos bajo Apache-2.0; los activos de malla 3D upstream están bajo CC-BY-NC-SA-4.0 y no se incluyen, por lo que reutilizar geometría del proyecto original requiere revisar esa licencia.
- Proyecto independiente: no está afiliado ni avalado por Tenstorrent, Pollen Robotics ni bluepanda.
- Repositorio muy reciente (creado el 2026-12-27), con 33 descargas y 0 likes; ecosistema de pruebas reducido.
- Idiomas: la model card declara `en`, aunque el modelo no procesa texto; el campo es meramente informativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Haverbex/microduck-bicycle-P150
- Modelo base: https://huggingface.co/bluepanda/microduck-bicycle (revisión `33c768d925d9bef95bda8a71b9a1dfa4e5fc8e03`)
- Simulador oficial Tenstorrent: https://github.com/tenstorrent/ttsim
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia modelos 3D (CC-BY-NC-SA-4.0): incluida en `LICENSE-MODELS.md` del repositorio upstream

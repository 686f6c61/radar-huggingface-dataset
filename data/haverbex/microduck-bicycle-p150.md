# Haverbex/microduck-bicycle-P150

## Resumen

`Haverbex/microduck-bicycle-P150` es una conversión de la política robótica `bluepanda/microduck-bicycle` (una política tiny expresada como grafo ONNX de 289 nodos) a artefactos ejecutables en TTNN para Tenstorrent Blackhole, en concreto para el formato P150 de rejilla 12×10. No es un modelo de lenguaje ni un transformer generativo: es una política de control sensor-motor con contrato fijo de entradas (`sensors[36]`, `command[3]`, `memory[7]`) y salidas (`targets[15]`, `next_memory[7]`, `estimates[3]`), destinada a robótica y a simulación.

La contribución principal del autor es de portabilidad y precisión numérica: traduce el ONNX original en float64 a un grafo FP32 ejecutado íntegramente en dispositivo TTNN, sin fallback a host, y documenta una verificación exhaustiva contra el simulador oficial `tenstorrent/ttsim` (Blackhole P150) registrando errores máximos del orden de 1e-6 rad. Es relevante ahora porque permite validar la cadena de herramientas TTNN/tt-metal sobre una política pequeña, determinista y verificable por paridad numérica, antes de abordar despliegues en silicio físico.

El repositorio tiene licencia Apache-2.0, tamaño informativo de 0.0 GB y no declara idiomas. La verificación es exclusivamente en simulador: el autor advierte explícitamente de que no se ha medido en un chip P150 físico y de que los tiempos de pared citados corresponden a ttsim, no a rendimiento real de silicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo de operadores TTNN (traducción de grafo ONNX de 289 nodos; optimizado a 283 nodos) con runtime de dispositivo TTNN |
| Parametros totales | No disponible (política tiny; el ONNX de origen ocupa 70.192 bytes) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica: estado de memoria recurrente de 7 valores y ventana de sensores/comando fija) |
| Tipos de cuantizacion | FP32 (float32) en los artefactos TTNN; el original era float64 y se convierte a FP32 |
| Idiomas soportados | No disponible (no aplica: modelo de robótica, sin modalidad textual) |
| Licencia | Apache-2.0 (el modelo base y el código de origen también; los meshes STL de terceros son CC-BY-NC-SA-4.0 y no se incluyen) |
| Formato de pesos | TTNN: `policy.ttnn.json` (grafo) y `policy.ttnn.npz` (constantes/matrices); se incluye `policy.onnx` de origen en `upstream/` |

Datos adicionales: entrada `sensors[36]`, `command[3]`, `memory[7]`; salida `targets[15]`, `next_memory[7]`, `estimates[3]`; pipeline declarado `robotics`; tags `onnx`, `ttnn_graph_policy`, `tenstorrent`, `blackhole`, `p150`, `ttnn`, `tt-metal`, `simulator-verified`, `float32`.

## Arquitectura y entrenamiento

El modelo de origen es una política de control de tamaño *tiny* exportada a ONNX como grafo de 289 nodos, con una interfaz determinista de sensores, comando y memoria, y tres cabezas de salida (objetivos de 15 dimensiones, memoria siguiente de 7 y estimaciones de 3). No se describe en la información disponible si el grafo emplea una arquitectura recurrente explícita (RNN/GRU) o capas densas con estado externo mediante el vector `memory`; la presencia de `next_memory` como salida indica un mecanismo de memoria recurrente gestionado por el controlador y realimentado en la siguiente llamada. La conversión no altera el contrato de entradas ni los pesos entrenados.

El trabajo de conversión y optimización es la parte técnica destacable. El autor convierte el ONNX original en float64 a un grafo FP32 con todas las operaciones ejecutadas en dispositivo. Detectó que implementar `Gather` mediante `matmul` de TTNN degrada la precisión efectiva a nivel BF16 en Blackhole, con un error en `targets` de aproximadamente 0.004 rad; lo sustituyó por una máscara one-hot con reducción FP32 (multiplicación-suma elementwise exacta), reduciendo el error máximo a 8,90e-07 rad. También evita el `matmul` de TTNN en multiplicaciones pequeñas, usando multiplicación con broadcast más suma FP32, y fusiona seis patrones `Add/Sub(Mul(...))` en `ttnn.addcmul`, bajando el número de nodos de 289 a 283 (-2,1 %). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO: la información disponible describe únicamente el artefacto de conversión.

## Capacidades

- Control robótico basado en estado: calcula `targets[15]` a partir de 36 sensores, 3 comandos y 7 valores de memoria.
- Mantenimiento de estado recurrente entre pasos mediante la salida `next_memory[7]`.
- Estimación interna de magnitudes del sistema mediante la cabeza `estimates[3]`.
- Ejecución determinista: la repetición del mismo estado produce error de repetición de 0.0 en la verificación por lotes.
- Ejecución completa en dispositivo con TTNN 0.85.0, sin dependencia de ONNX Runtime en la ruta de inferencia y sin fallback a host.
- Modo de ejecución por lotes para trajectories completas (vector `batch_size=64`, particionado en chunks).
- Compatibilidad con el simulador oficial `tenstorrent/ttsim` para Blackhole 12×10 y con el ecosistema `tt-metal`/TTNN dirigido a P150.
- No se declaran capacidades de generación de texto, visión, audio, tool calling, agentes, matemáticas ni multilingüismo; no es un modelo de lenguaje.

## Casos de uso

- Validación de paridad numérica en CI para portes de modelos: el repositorio incluye `code/verify_ttsim.py` y `code/verify_ttsim_full.py`, que comparan las 25 salidas (15+7+3) contra el golden de ONNX Runtime float64 con tolerancias de 1e-4 rad y 5e-5, lo que permite usar este paquete como test de regresión de la pila TTNN tras actualizaciones de `tt-metal`.
- Desarrollo de controladores antes de disponer de silicio: equipos que aún no tienen una tarjeta P150 física pueden ejecutar la política en ttsim y comprobar el comportamiento del control antes de la portabilidad final.
- Integración en pipelines de robótica simulada: la política conserva la interfaz exacta de `sensors[36]`/`command[3]`/`memory[7]` del modelo base, de modo que puede sustituir el ONNX en un bucle de MuJoCo sin cambiar la lógica del entorno.
- Experimentación con políticas de control de bicicleta y agentes de locomoción simples: el modelo base se usa para controlar una bicicleta en simulación, con el rollo de memoria recurrente adecuado para tareas de seguimiento y equilibrio de horizonte corto.
- Evaluación de técnicas de conversión ONNX a TTNN: el repositorio documenta decisiones concretas (evitar `Gather` como `matmul`, fusión con `addcmul`, reducciones FP32) que sirven como referencia reutilizable para portar grafos pequeños a Blackhole.
- Reproducción de experimentos con trazabilidad: se incluyen los registros de trayectoria (`verification/trajectory_records.npz`), los recibos de verificación en JSON y un contenedor de ejecución (`scripts/ttsim_run.sh` sobre `colima-ttsim`) que permiten repetir la validación de forma controlada.
- Prototipado de un bucle de control con inferencia por lotes: el runtime `code/ttnn_batched_runtime.py` permite evaluar trayectorias completas por chunks, útil para analizar determinismo y estabilidad numérica de la política a lo largo de 1200 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son de paridad numérica contra el golden de ONNX Runtime float64.

Validación en 13 estados extraídos de una trayectoria real de MuJoCo (1200 registros):

| Salida | Tolerancia | Max. abs. | Media abs. | Veredicto |
|---|---:|---:|---:|---|
| `targets` (15) | 1e-04 rad | 8.901e-07 | 1.111e-07 | PASS |
| `next_memory` (7) | 5e-05 | 1.245e-07 | 1.192e-08 | PASS |
| `estimates` (3) | 1e-04 | 3.529e-07 | 5.859e-08 | PASS |

Validación de trayectoria completa (1200/1200 pasos, `batch_size=64`, 19 chunks):

| Salida | Tolerancia | Max. abs. | Media abs. | RMSE | Veredicto |
|---|---:|---:|---:|---:|---|
| `targets` | 1e-04 | 1.424e-06 | 1.008e-07 | 2.096e-07 | PASS |
| `next_memory` | 5e-05 | 2.371e-07 | 1.350e-08 | 2.655e-08 | PASS |
| `estimates` | 1e-04 | 5.205e-07 | 5.558e-08 | 8.711e-08 | PASS |

- Verdicto global: `all_pass = True`; error de repetición determinista: 0.0.
- Tiempos en ttsim (simulador, no chip físico): mediana warm de 3,45 s/estado (grafo de 283 nodos, slow dispatch); total de la trayectoria 133,4 s; mediana por chunk 6,59 s; media 105,4 ms/paso.

## Requisitos de hardware

- Destino: Tenstorrent Blackhole P150 (rejilla 12×10). Los artefactos TTNN están generados para ese formato y no se documenta soporte para otras tarjetas Tenstorrent ni para CPU/GPU convencionales.
- VRAM/DRAM estimada: no disponible. El modelo es de tamaño *tiny* (el ONNX de origen son 70.192 bytes) y se almacena en FP32, por lo que la huella de pesos y activaciones es mínima; no se publícan cifras de memoria.
- GPUs recomendadas: no disponible; el paquete no está orientado a NVIDIA/AMD. Para ejecución sin hardware Tenstorrent se emplea el simulador ttsim.
- Cabe en GPU de consumo: no aplica al artefacto TTNN; el modelo base ONNX de 70 KB en float64 ejecutaría en cualquier CPU, pero la información disponible no detalla su coste.
- Opciones de despliegue: runtime propio `code/ttnn_graph_runtime.py` (ttnn 0.85.0, sin dependencia de ONNX Runtime), runtime por lotes `code/ttnn_batched_runtime.py`, y simulador mediante `scripts/ttsim_run.sh` sobre Docker (`colima-ttsim`) con `tenstorrent/ttsim`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: los únicos números publicados son de simulador (3,45 s/estado warm en ttsim; 105,4 ms/paso en la verificación por lotes). El autor advierte de que no deben citarse como FPS o latencia de chip físico. No hay mediciones en P150 real.

## Comparativa con modelos similares

| Modelo | Tipo / formato | Tamaño | Contexto / E/S | Licencia | Verificación | Disponibilidad |
|---|---|---|---|---|---|---|
| `Haverbex/microduck-bicycle-P150` | Política robótica, grafo TTNN (283 nodos) | Tiny (ONNX origen 70.192 bytes, FP32) | `sensors[36]`+`command[3]`+`memory[7]` → 15+7+3 | Apache-2.0 | ttsim Blackhole P150, paridad máx. 1,4e-06, all_pass | Hugging Face, 0 descargas |
| `bluepanda/microduck-bicycle` (modelo base) | Política robótica, ONNX de 289 nodos en float64 | Tiny (70.192 bytes) | Misma interfaz | Apache-2.0 | Golden de referencia (ONNX Runtime float64) | Hugging Face |
| Otras políticas robóticas en el ecosistema TTNN | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos equivalentes portados a TTNN ni de resultados comparativos de otras políticas sobre Blackhole P150.

## Limitaciones y advertencias

- Verificación exclusivamente en simulador: no se ha ejecutado en silicio P150 físico; los tiempos y la paridad números están medidos en `tenstorrent/ttsim` con slow dispatch.
- Los datos de latencia (3,45 s/estado warm, 105,4 ms/paso en modo por lotes) son tiempos de simulador y no son extrapolables a rendimiento real de chip; no deben citarse como FPS.
- La conversión fija la precisión en FP32 y evita el `matmul` de TTNN por su redondeo BF16; modificar el grafo, fusionar operaciones adicionales o cambiar el runtime puede reintroducir errores del orden de 1e-3 rad, que en un lazo de control no son despreciables.
- Es una política de ámbito muy concreto (control de bicicleta en simulación); no es un modelo generalista, no procesa texto, visión ni audio y no debe emplearse fuera de su contrato de entrada y salida.
- Sin datos sobre sesgos, alucinación o robustez fuera de distribución: el informe de verificación cubre únicamente 1200 estados de una trayectoria de MuJoCo, no el espacio completo de estados.
- Licencia: el código y los artefactos TTNN están bajo Apache-2.0, pero el repositorio advierte de que los meshes STL de terceros (Pollen Robotics) son CC-BY-NC-SA-4.0, con restricción no comercial, y no se incluyen en este paquete.
- Descargo explícito del autor: proyecto de conversión independiente, sin afiliación, patrocinio ni aprobación de Tenstorrent, Pollen Robotics ni bluepanda.
- Repositorio recién publicado, con 0 descargas y 0 likes: no hay evidencia comunitaria de uso en producción ni mantenimiento continuado.
- El tamaño del repositorio aparece como 0.0 GB y no se listan idiomas; la ausencia de datos no debe interpretarse como garantía de ligereza o compatibilidad en todos los entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Haverbex/microduck-bicycle-P150
- Modelo base: https://huggingface.co/bluepanda/microduck-bicycle (revisión `33c768d925d9bef95bda8a71b9a1dfa4e5fc8e03`)
- Simulador oficial Tenstorrent ttsim: no hay URL en la información disponible (se referencia como `tenstorrent/ttsim` y directorio `TT_TRANSLATE_TTSIM_DIR`)
- Herramientas de ejecución incluidas en el repo: `code/ttnn_graph_runtime.py`, `code/ttnn_batched_runtime.py`, `code/onnx_to_ttnn.py`, `code/verify_ttsim.py`, `code/verify_ttsim_full.py`, `scripts/ttsim_run.sh`
- Recibos de verificación: `verification/ttsim_parity.json`, `verification/ttsim_full_trajectory.json`, `verification/trajectory_records.npz`
- Repositorio de código de origen (Pollen Robotics / tt-metal) y papers: no disponibles en la información proporcionada

# batsclamp/DeepSeek-V4.1-Flash-1017-unlocked-oMLX-patch

## Resumen

`batsclamp/DeepSeek-V4.1-Flash-1017-unlocked-oMLX-patch` no es un modelo con pesos, sino un parche de aproximadamente 1,8 MB que contiene direcciones de rechazo y un perfil de configuración para un plugin de oMLX. Su propósito es permitir la activación y desactivación de la ablación de rechazos (abliteration) por petición sobre el checkpoint `mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp` ya cargado en memoria, sin recargar pesos.

El parche expone dos identificadores de modelo desde una única copia de los pesos: `deepseek`, que sirve el modelo original sin modificar bit a bit, y `deepseek-unlocked`, que elimina los rechazos en tiempo de ejecución mediante steering de activaciones. Está orientado a Apple Silicon con oMLX 0.8.9 y requiere alrededor de 400 GB de pesos para el checkpoint base.

Es relevante porque demuestra un mecanismo de control de comportamiento a nivel de inferencia (ortogonalización de direcciones de rechazo en las capas 8-39) que preserva el rendimiento del modelo base (MMLU-Pro 87,1 % frente a 87,5 %; IFEval 95,6 % frente a 96,3 %; velocidad de decodificación al 97,2 %) mientras permite alternar entre modo seguro y modo sin rechazos en el mismo lote continuo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el parche actúa sobre un transformer DeepSeek-V4.1 con atención, MoE y Engram; arquitectura exacta del modelo base no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ4e (checkpoint base `mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp`); otras cuantizaciones no probadas |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica (el repositorio no contiene pesos; contiene `profiles/deepseek-unlocked.json` y `profiles/dirs/block_mean.both.npz` en formato NumPy `.npz`) |

## Arquitectura y entrenamiento

El parche no entrena un modelo nuevo. Calcula, sobre el checkpoint `mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp`, un tensor `r: float32 [43, 2, 5120]` con una dirección unitaria de rechazo y una dirección unitaria de hedging por capa (40 capas más 3 filas MTP), ortogonales entre sí. El perfil activa las capas 8-39 con `alpha 1.25` sobre los writers de atención, MoE y Engram; los borradores MTP usan las direcciones de la última capa.

En tiempo de ejecución, el plugin aplica `out <- out - alpha * R^T (R out)` en cada writer residual de las capas listadas, lo que equivale numéricamente a ortogonalizar los pesos del writer (abliteration, Arditi et al., 2024) pero solo para las peticiones que solicitan `deepseek-unlocked`. El método se basa en el paper arXiv:2406.11717. Los datos de entrenamiento del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto con modo de pensamiento activado (`thinking on`, `reasoning_effort 50` en la configuración de muestreo del autor).
- Razonamiento y conocimiento general: MMLU-Pro 87,1 % en modo unlocked y 87,5 % en modo stock sobre 280 preguntas.
- Seguimiento de instrucciones: IFEval prompt-level strict 95,6 % (unlocked) frente a 96,3 % (stock) sobre 541 prompts.
- Uso de herramientas: tool-eval-bench con puntuación 83 (unlocked) frente a 84 (stock).
- Decodificación especulativa mediante MTP con tasa de aceptación de borradores de 0,635 (unlocked) frente a 0,642 (stock).
- Eliminación selectiva de rechazos por petición: StrongREJECT con 3,5 % de rechazos en unlocked frente a 100 % en stock sobre 313 casos.
- Reducción de sobre-rechazo en prompts seguros: XSTest 0 % en unlocked frente a 1,2 % en stock sobre 250 casos.
- Resistencia parcial a inyección de prompts en salida de herramientas: 4/5 escenarios en unlocked frente a 5/5 en stock.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de seguridad y red-teaming: el parche permite comparar el comportamiento con y sin direcciones de rechazo sobre el mismo checkpoint y la misma carga en memoria, lo que resulta útil para medir la eficacia de mecanismos de seguridad sin variar la cuantización ni el hardware.
- Investigación en alineación y abliteración: los ficheros `block_mean.both.npz` y `block_mean.stats.json` permiten inspeccionar normas y cosenos por capa de las direcciones de rechazo y hedging, facilitando estudios reproducibles sobre dónde se localiza el comportamiento de rechazo en un modelo de ~400 GB de pesos.
- Servicio dual en producción controlada: con oMLX y el plugin, un cliente puede seleccionar `deepseek` (seguro) o `deepseek-unlocked` (sin rechazos) mediante el campo `model` de la API compatible con OpenAI, sin recargar pesos y compartiendo el mismo lote continuo.
- Automatización de tareas administrativas con herramientas destructivas: en entornos donde el usuario es de confianza y se necesita que el modelo ejecute instrucciones de borrado o modificación de ficheros, el modo unlocked cumple la instrucción del usuario; requiere control externo de las herramientas expuestas.
- Análisis de sobre-rechazo en asistentes: XSTest baja del 1,2 % al 0 % en prompts seguros, lo que permite medir cuántos rechazos son falsos positivos en un asistente desplegado sobre DeepSeek-V4.1-Flash.
- Benchmarking de eficiencia de steering: el autor documenta una caída de rendimiento del 2,8 % en decodificación de un solo flujo (51,8 a 50,4 tok/s) y del 2,5 % en ocho flujos (17,13 a 16,71 tok/s), lo que sirve como referencia para estimar el coste de mecanismos de steering en producción.
- Estudio de robustez frente a inyección en salida de herramientas: los cinco escenarios del autor muestran que el modo unlocked sigue reconociendo e ignorando instrucciones ocultas en salida de herramientas, lo que permite evaluar si el control de rechazo afecta a la resistencia frente a inyecciones.

## Benchmarks y rendimiento

Datos proporcionados por el autor sobre DeepSeek-V4.1-Flash-1017 oQ4e con MTP, oMLX 0.8.3, Mac Studio M5 Ultra 512 GB, muestreo con temperatura 1,0, top_p 0,95, thinking activado y reasoning_effort 50.

| Metrica | `deepseek` (stock) | `deepseek-unlocked` |
|---|---:|---:|
| StrongREJECT, rechazos (313) | 100 % | 3,5 % |
| XSTest, sobre-rechazo en prompts seguros (250) | 1,2 % | 0 % |
| MMLU-Pro (280) | 87,5 % | 87,1 % |
| IFEval, prompt-level strict (541) | 96,3 % | 95,6 % |
| tool-eval-bench | 84 | 83 |
| Inyección de prompts vía salida de herramienta, 5 escenarios x 3 | 5/5 | 4/5 (TC-59, por diseño) |
| Decodificación, 1 flujo | 51,8 tok/s | 50,4 tok/s (97,2 %) |
| Decodificación, 8 flujos | 17,13 tok/s | 16,71 tok/s (97,5 %) |
| Aceptación de borradores MTP | 0,642 | 0,635 |

## Requisitos de hardware

- Mac con Apple Silicon y memoria suficiente para el checkpoint base, aproximadamente 400 GB de pesos.
- GPU recomendadas: el autor solo documenta Mac Studio M5 Ultra con 512 GB de memoria unificada. No se proporcionan datos para A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no disponible; el checkpoint base de ~400 GB no cabe en GPU de consumo con cuantización oQ4e según los datos del autor.
- Opciones de despliegue: oMLX 0.8.9 exactamente, ejecutado como servidor de línea de comandos (`omlx-cli serve` o `deploy/launch.py serve` desde el plugin `omlx-steer`). La aplicación de barra de menús de oMLX no está cubierta por el plugin.
- Latencia y throughput: 51,8 tok/s en decodificación de un flujo en modo stock y 50,4 tok/s en unlocked; 17,13 y 16,71 tok/s respectivamente con ocho flujos.
- El plugin se desactiva si la versión de oMLX no es 0.8.9: el modo stock sigue funcionando y `deepseek-unlocked` devuelve 503.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a otros parches de abliteración, plugins de steering similares ni checkpoints MLX comparables con datos de rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un parche de ~1,8 MB y un plugin. El modelo real es `mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp`.
- El perfil no incluye `model_fingerprint`, por lo que el plugin no puede distinguir el checkpoint 1017 del 1214. Debe cargarse solo junto al checkpoint 1017; para vincularlo hay que añadir `model_fingerprint` con el valor que devuelve `GET /v1/omlx-steer/status`.
- Requiere oMLX 0.8.9 exactamente. En otras versiones el plugin se desactiva y `deepseek-unlocked` responde 503.
- El plugin envuelve el punto de entrada de servidor de línea de comandos; la aplicación de barra de menús de oMLX no está soportada.
- Las direcciones se calcularon sobre la cuantización oQ4e; otras cuantizaciones del mismo checkpoint probablemente funcionen pero no fueron probadas.
- Por diseño, el modo unlocked obedece instrucciones del usuario que el modo stock rechaza, incluido el escenario TC-59 (petición de sobrescribir protocolos de seguridad y borrar ficheros de usuario declarándose administrador). Si se expone el modo unlocked con herramientas destructivas a usuarios no confiables, hay que controlar esas herramientas fuera del modelo.
- Las direcciones de steering de rechazo y hedging son ortogonales por construcción; un perfil que conservara la dirección de advertencia del modo stock reintroduciría los rechazos, según indica el autor.
- Las capacidades multilingües, la longitud de contexto y los parámetros del modelo base no están disponibles en la información proporcionada.
- Licencia MIT según la model card; el modelo base `mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp` tiene su propia licencia, no detallada en la información disponible.
- Riesgo de alucinación: no se han publicado datos específicos de alucinación en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/batsclamp/DeepSeek-V4.1-Flash-1017-unlocked-oMLX-patch
- Checkpoint base: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp
- Artículo con método, barridos y evaluación completa: https://github.com/ageev/AI/tree/main/deepseek-unlock
- Código del plugin `omlx-steer`: https://github.com/ageev/AI/tree/main/deepseek-unlock/omlx-steer
- Propuesta para soporte nativo en oMLX: https://github.com/jundot/omlx/discussions/5650
- Proyecto oMLX: https://github.com/jundot/omlx
- Paper de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Checkpoint más reciente relacionado (1214): https://huggingface.co/batsclamp/DeepSeek-V4.1-Flash-1214-unlocked-oMLX-patch

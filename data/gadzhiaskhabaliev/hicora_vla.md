# gadzhiaskhabaliev/HiCora_VLA

## Resumen

HiCora_VLA es un repositorio de artefactos de investigación publicado por gadzhiaskhabaliev que contiene los pesos, bancos de evaluación y datos de un estudio comparativo de políticas de visión-lenguaje-acción (VLA) sobre tareas de manipulación robótica del benchmark MetaWorld. No es un modelo único, sino un conjunto estructurado de seis tareas (`box-close`, `hammer`, `stick-pull`, `disassemble`, `coffee-push`, `door-open`) con tres políticas entrenadas por tarea: un profesor BAR (`fullbar`), un estudiante con árbol de padres (`parents_attn24_s0`) y un estudiante plano (`flat_attn24_s0`).

El objetivo del estudio es medir si la destilación desde un profesor BAR de SmolVLA 2.2B hacia estudiantes con atención reducida (24) mantiene o mejora el éxito en tareas MetaWorld, y si la estructura de árbol de padres aporta ventaja frente a una arquitectura plana. El interés inmediato es metodológico más que de producto: los artefactos permiten reproducir la comparativa con bancos cerrados (`screen_48x2`, 96 episodios), latencias y estadística pareada.

El repositorio ocupa 50 GB, usa licencia MIT y fue actualizado el 29 de diciembre de 2026. Cuatro de las seis tareas están cerradas; `coffee-push` y `door-open` seguían en curso en el momento del snapshot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA (transformer politico con vision congelada, text LoRA r=16 y action expert de 512) sobre codificador de acciones RVQ por tarea |
| Parametros totales | ~2.2B en el profesor BAR (`fullbar`, ~4.7 GiB de checkpoint); parametros de los estudiantes no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; horizonte de accion de 20 pasos de plan y 8 de ejecucion, `max_t=200` |
| Tipos de cuantizacion | no disponible; checkpoints en `best.pt` y export Hugging Face del codec |
| Idiomas soportados | no disponible (entrada de texto via LoRA, idiomas no declarados) |
| Licencia | MIT |
| Formato de pesos | PyTorch `best.pt` (safetensors en el repo), export Hugging Face para `codecs/*_rvq_fit/hf/` y manifiesto `MANIFEST.sha256` |

## Arquitectura y entrenamiento

Cada tarea tiene un codec RVQ específico entrenado sobre 40 demostraciones de un experto scriptado, con un umbral de aceptación de replay no inferior a 29/40. Sobre ese codec se entrena el profesor `fullbar` (BAR con SmolVLA 2.2B) durante 6000 pasos y se destila hacia dos estudiantes con atención de tamaño 24: `parents_attn24_s0` (con árbol de padres) y `flat_attn24_s0` (plano). Los estudiantes se entrenan con un único seed (`s0`) y guardan solo los pesos, sin estado del optimizador.

La receta de entrenamiento documentada es: warmup 100, weight decay 1e-10, cosine schedule con un solo ciclo desde el paso 0, `stack` 1e-4, LoRA 1e-5, clip 1, acumulación de batch 32 y presupuesto de 6000 pasos. La visión está congelada, el text aplica LoRA `r=16`, el action expert tiene dimensión 512, el plan es de 20 pasos y la ejecución de 8, con `max_t=200`. Las observaciones usan dos cámaras (`corner` y `behindGripper`) a 128×128 y un vector de estado `agent_pos` de 9D.

El protocolo de selección de `best.pt` usa la media de dos repeticiones de `dev_64`, evaluando cada 500 pasos desde el paso 1000. En caso de empate en éxito se elige el menor `val_sel_loss = L1_h8 + L1_h20 + 0.1 * grip_BCE`. `dev_64` es el banco de selección, no un test cerrado. La métrica final sobre las tareas cerradas se obtiene con `screen_48x2` (48 escenas × 2 repeticiones = 96 episodios), con bancos disjuntos frente a `train` (34 episodios), `demo` (40) y entre sí.

## Capacidades

- Ejecución de políticas VLA para manipulación robótica en seis tareas de MetaWorld: `box-close`, `hammer`, `stick-pull`, `disassemble`, `coffee-push` y `door-open`.
- Control de acciones continuas condicionado en dos vistas de cámara (128×128) y estado propioceptivo de 9D.
- Planificación de acciones sobre un horizonte de 20 pasos con ejecución en bloques de 8 y horizonte de episodio `max_t=200`.
- Codificación y decodificación de acciones mediante codec RVQ ajustado por tarea.
- Destilación desde profesor BAR hacia estudiantes de atención reducida, con y sin árbol de padres.
- Soporte de tool calling, razonamiento multi-paso, visión general o audio: no disponible; el alcance es exclusivamente robótico.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas de entrada.

## Casos de uso

- Reproducción de la comparativa de políticas: cargar `checkpoints/<task>/fullbar/best.pt`, `parents_attn24_s0/best.pt` y `flat_attn24_s0/best.pt` con los bancos `screen_48.json` y `screen_48_inits.json` y reejecutar las 96 repeticiones para verificar la tabla de éxitos.
- Auditoría de destilación BAR a estudiante: usar `teacher_cache.json` (con el hash del `fullbar` origen y `CACHE_SHA.json`) para reentrenar `parents_attn24_s0` y `flat_attn24_s0` sobre las 256 ventanas cacheadas y medir la brecha con el profesor.
- Evaluación de estructura de atención en políticas robóticas: comparar atención con árbol de padres frente a atención plana con presupuesto de 6000 pasos y seed 0 en las tareas con test cerrado (`box-close`, `hammer`, `stick-pull`, `disassemble`).
- Estudio de compresión de acciones con RVQ: reentrenar o inspeccionar el codec `codecs/<task>_rvq_fit/best.pt` y su export Hugging Face para medir la tasa de reconstrucción de trayectorias con el umbral replay ≥ 29/40.
- Análisis de varianza y significancia estadística: usar los ficheros de `reports/<task>_clean/` (estadística pareada e intervalos de confianza) como plantilla para otros experimentos en MetaWorld.
- Verificación de integridad y trazabilidad de artefactos: aplicar `sha256sum -c MANIFEST.sha256` y contrastar `best_meta.json` de cada checkpoint (paso, éxito en `dev_64`, motivo de selección, SHA256) para auditorías de pipeline de investigación.

## Benchmarks y rendimiento

Test cerrado `screen_48x2` (éxitos sobre 96 episodios, un seed `s0`):

| Política | box-close | hammer | stick-pull | disassemble |
|---|---:|---:|---:|---:|
| fullbar | 55/96 | 82/96 | 66/96 | 7/96 |
| parents_attn24_s0 | 70/96 | 83/96 | 83/96 | 2/96 |
| flat_attn24_s0 | 69/96 | 86/96 | 82/96 | 4/96 |

Banco de selección `dev_64` (media de dos repeticiones, éxito sobre 64, con paso del mejor checkpoint):

| Política | box-close | hammer | stick-pull | disassemble | coffee-push | door-open |
|---|---:|---:|---:|---:|---:|---:|
| fullbar | 35.0 (3000) | 56.0 (5500) | 46.0 (4000) | 9.0 (3000) | 14.0 (2000) | 64.0 (3000) |
| parents_attn24_s0 | 43.0 (3500) | 60.5 (2500) | 54.0 (4500) | 5.0 (2500) | 16.5 (3000) | 64.0 (3500) |
| flat_attn24_s0 | 46.0 (3500) | 59.5 (5000) | 50.0 (5000) | 8.0 (4000) | 15.5 (1500, en curso) | 64.0 (1000, en curso) |

Lectura de las contrastes pareados reportados en el snapshot:

- `box-close`: los estudiantes superan a `fullbar` en el punto, con intervalos que cruzan 0.
- `hammer`: la ventaja observada en `dev_64` apenas se mantiene en el test cerrado.
- `stick-pull`: ambos estudiantes superan a `fullbar` con intervalos que no cruzan 0 (`parents−fullbar` [5.2, 30.2] y `flat−fullbar` [3.1, 30.2]); `parents` y `flat` quedan próximos.
- `disassemble`: las tres políticas son débiles, con intervalos que cruzan 0 o lo tocan.

No se reportan benchmarks estándar tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El checkpoint del profesor `fullbar` ocupa ~4.7 GiB; el repositorio completo suma 50 GB, por lo que el almacenamiento debe contemplarse aparte del entrenamiento.
- VRAM de inferencia para `fullbar` estimada a partir del tamaño de checkpoint: no disponible en el repositorio; el tamaño de pesos (~4.7 GiB) sugiere que encaja en GPUs consumer de gama alta en FP16/BF16, pero no se documenta la memoria de activaciones.
- Memorias de los estudiantes (`parents_attn24_s0`, `flat_attn24_s0`): no disponibles; solo contienen pesos (`best.pt`), sin optimizador.
- GPU recomendadas: no disponibles; el snapshot no incluye latencias ni perfiles de hardware.
- Opciones de despliegue: no disponibles; el repositorio entrega checkpoints PyTorch, export Hugging Face del codec RVQ, bancos JSON y configuración de entrenamiento, sin integración documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el protocolo menciona que existe un paso de latencia en las tareas cerradas (`reports/<task>_clean/latency`), pero no se publican números en el snapshot.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Estado en el snapshot |
|---|---|---|---|---|---|
| HiCora_VLA (`fullbar`) | VLA basado en SmolVLA 2.2B | ~2.2B | no disponible | MIT | pesos por tarea (`checkpoints/<task>/fullbar/best.pt`) |
| HiCora_VLA `parents_attn24_s0` | Estudiante con árbol de padres, atención 24 | no disponible | no disponible | MIT | solo pesos, seed 0 |
| HiCora_VLA `flat_attn24_s0` | Estudiante plano, atención 24 | no disponible | no disponible | MIT | solo pesos, seed 0 |
| SmolVLA 2.2B (referencia base) | VLA general de Hugging Face | 2.2B | no disponible en este snapshot | MIT (según autoría original) | no incluido en este repo |

La comparativa útil es interna al repositorio: `fullbar` frente a `parents_attn24_s0` y `flat_attn24_s0`. No se ha realizado comparación externa con otras familias VLA en el material disponible.

## Limitaciones y advertencias

- Es un repositorio de artefactos de investigación, no un modelo listo para producción: no hay pipeline de inferencia documentado ni servicio desplegado.
- Dos de las seis tareas (`coffee-push`, `door-open`) estaban en curso; sus `best.pt` podrían cambiar hasta finalizar la selección, y no tienen test cerrado `screen_48x2` ejecutado.
- Solo se usó seed 0 (`s0`); no hay segundo seed, lo que limita la estimación de varianza entre semillas.
- `dev_64` es banco de selección, no cerrado; las cifras de `dev_64` no deben interpretarse como rendimiento final.
- El protocolo `screen_48x2` usa 96 episodios por política y tarea; la potencia estadística es baja para diferencias inferiores a pocos puntos porcentuales, como muestran los intervalos que cruzan 0 en `box-close`, `hammer` y `disassemble`.
- Los estudiantes guardan solo pesos sin estado del optimizador, por lo que no son reanudables de forma directa.
- Se documenta un banco descartado (`BAD_ONE_POSE`) en `box-close` y `hammer` por colapso de escenarios a una sola pose; no forma parte del estudio y conviene excluirlo de análisis posteriores.
- Idiomas soportados, sesgos y riesgos de alucinación no están caracterizados; en un VLA el riesgo relevante es de acciones fuera de distribución en entornos no representados por los bancos MetaWorld.
- Licencia MIT: permite uso comercial con atribución; sin embargo, la ausencia de interfaz de despliegue y de validación en entornos reales hace que el uso comercial directo no esté soportado por los artefactos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gadzhiaskhabaliev/HiCora_VLA
- Informe de box-close y hammer: `reports/FINAL_REPORT.md` (dentro del repositorio)
- Informe de stick-pull y disassemble: `reports/FINAL_REPORT_TWO_TASKS.md` (dentro del repositorio)
- Manifiesto de integridad: `MANIFEST.sha256` (dentro del repositorio)
- Caché del profesor: `reports/<task>_clean/teacher_cache.json` y `CACHE_SHA.json`
- Bancos de evaluación: `reports/<task>_clean/dev_64.json`, `screen_48.json`, `BANKS_SHA.json`
- Datos de demostración: `data/<task>_scripted_v2.zarr`
- Codecs RVQ: `codecs/<task>_rvq_fit/best.pt` y `codecs/<task>_rvq_fit/hf/`

No se han encontrado papers, blogs, demos ni repositorios externos asociados en la información proporcionada.

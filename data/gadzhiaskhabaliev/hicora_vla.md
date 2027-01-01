# gadzhiaskhabaliev/HiCora_VLA

## Resumen

HiCora VLA es un repositorio de artefactos experimentales publicado por gadzhiaskhabaliev que agrupa pesos, códecs de acción y bancos de evaluación para tareas de robótica manipulativa del entorno MetaWorld. No es un modelo generativo de propósito general, sino un conjunto de políticas VLA (Vision-Language-Action) entrenadas sobre seis tareas cerradas (`box-close`, `hammer`, `stick-pull`, `disassemble`, `coffee-push`, `door-open`) como material reproducible y verificable de un artículo, cada una comparada en tres variantes de política: `fullbar`, `parents_attn24_s0` y `flat_attn24_s0`.

El diseño metodológico se apoya en un códec RVQ por tarea que transforma acciones continuas en tokens discretos, un profesor `fullbar` (BAR, SmolVLA 2.2B) entrenado durante 6000 pasos y dos estudiantes con módulo de atención de 24 dimensiones (uno con árbol de padres y otro plano). El punto que más atención recibe es la comparación pareada sobre el banco cerrado `screen_48x2` (48 escenas por 2 repeticiones, 96 episodios), donde los estudiantes superan estadísticamente al profesor en `stick-pull` y `coffee-push` pero quedan por debajo en `door-open`.

Su relevancia es acotada: se trata de un snapshot experimental de un único semilla (`s0`) con licencia MIT, útil para reproducir resultados o reutilizar los códecs RVQ, más que un modelo listo para desplegar en producción. El repositorio ocupa 64,4 GB y no incluye card técnica formal ni documentación de inferencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas VLA sobre backbone SmolVLA (profesor `fullbar` de 2.2B) y estudiantes con atención de dimensión 24; códec de acciones RVQ por tarea; estado de entrenamiento de robótica (visión congelada, texto con LoRA r=16, action expert de 512) |
| Parametros totales | 2.2B en el profesor `fullbar`; los estudiantes no declaran su cómputo total (solo almacenan pesos, sin optimizador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens de LLM; en la práctica el control usa ventanas de observación con `max_t=200` pasos de ejecución y plan de 20 pasos |
| Tipos de cuantizacion | No disponible (no se publican artefactos cuantizados) |
| Idiomas soportados | No disponibles (las instrucciones de las tareas están en inglés dentro de MetaWorld; no se declara multilingüismo) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch) para políticas y códecs, `.ckpt` para checkpoints no finales, y exportación del códec en formato Hugging Face en `codecs/<task>_rvq_fit/hf/`; el repo se etiqueta como `safetensors` aunque los artefactos principales descritos son `.pt` |

## Arquitectura y entrenamiento

El pipeline del experimento es el siguiente: 40 demostraciones generadas por un experto basado en script alimentan a un códec RVQ específico de tarea (con umbral de aceptación de replay ≥ 29/40). A partir de esas demostraciones se construye un profesor `fullbar` sobre SmolVLA 2.2B entrenado con BAR (weight decay `1e-10`, warmup 100, un cosine desde el paso 0, stack `1e-4`, LoRA `1e-5`, clip 1, acumulación de batch 32 y presupuesto de 6000 pasos). La visión permanece congelada, el texto usa LoRA con rango 16 y el módulo de acción tiene dimensión 512. Las observaciones incluyen dos cámaras (`corner` y `behindGripper`, 128×128) y un vector de estado `agent_pos` de 9 dimensiones.

Después se destila un caché del profesor con 256 ventanas extraídas de los 34 episodios de entrenamiento y se entrenan dos estudiantes que solo difieren en el módulo de atención (`parents_attn24_s0` con árbol de padres frente a `flat_attn24_s0` plano). La selección de `best.pt` se hace sobre el banco `dev_64` con la media de dos repeticiones, evaluando cada 500 pasos desde el paso 1000 y eligiendo, en caso de empate, el menor `val_sel_loss = L1_h8 + L1_h20 + 0.1 * grip_BCE`. Un único seed (`s0`) está ejecutado; no hay repeticiones multi-seed ni optimizador guardado para los estudiantes.

## Capacidades

- Control robótico continuo en tareas de manipulación de MetaWorld mediante políticas VLA condicionadas a observación visual y estado propioceptivo.
- Ejecución de rollouts largos con planificación de 20 pasos y ejecución de 8 pasos por ciclo, hasta un horizonte `max_t=200`.
- Representación y decodificación de acciones mediante códecs RVQ por tarea, exportables a formato Hugging Face.
- Comparación cuantitativa pareada entre tres políticas con intervalos de confianza bootstrap y `val_sel_loss` para el conjunto `dev_64`.
- Latencia medida por tarea disponible en `reports/<task>_clean/latency`.
- No se declara soporte de tool calling, function calling, razonamiento multi-paso textual, visión general, audio ni capacidades multilingües.
- No incluye modo "thinking" ni etiquetas think.

## Casos de uso

- Reproducción de un experimento de destilación VLA: descargar el repo, verificar `MANIFEST.sha256` y ejecutar `screen_48x2` sobre los checkpoints para validar las cifras publicadas en los informes de `reports/`.
- Investigación en distilación profesor-estudiante para políticas robóticas: los pares `fullbar` vs `parents_attn24_s0` y `flat_attn24_s0` ofrecen puntos de medida directos con la misma semilla y los mismos bancos.
- Estudio de códecs discretos de acción: los códecs RVQ en `codecs/<task>_rvq_fit/` y su exportación HF sirven para experimentar con representaciones discretizadas de acciones en MetaWorld.
- Evaluación de esquemas de atención con árbol de padres frente a atención plana en tareas con interacción con objetos (stick-pull es el caso donde la diferencia medida es más clara: parents 83/96 vs fullbar 66/96, CI95 [5.2, 30.2]).
- Reproducibilidad de informes: los ficheros `reports/FINAL_REPORT.md`, `FINAL_REPORT_TWO_TASKS.md` y `FINAL_REPORT_OVERNIGHT.md` contienen los números y las oclusiones; el repo sirve como auditoría de las afirmaciones del artículo.
- Análisis de fallos en tareas difíciles: `disassemble` con 7/96 (fullbar), 2/96 (parents) y 4/96 (flat), y `coffee-push` con 28/96, 38/96 y 23/96 aportan casos negativos publicados con intervalos.
- Reutilización del material de entrenamiento: `data/<task>_scripted_v2.zarr` contiene 40 demostraciones scripted por tarea, utilizables como base para entrenar códecs o políticas propias.
- No es un caso de uso adecuado para desplegar un agente robótico en hardware real: los bancos son simulados en MetaWorld y solo hay un seed.

## Benchmarks y rendimiento

Resultados de éxito sobre el banco cerrado `screen_48x2` (48 escenas × 2 repeticiones = 96 episodios) con un único seed (`s0`):

| Política | box-close | hammer | stick-pull | disassemble | coffee-push | door-open |
|---|---:|---:|---:|---:|---:|---:|
| fullbar | 55/96 | 82/96 | 66/96 | 7/96 | 28/96 | 96/96 |
| parents_attn24_s0 | 70/96 | 83/96 | 83/96 | 2/96 | 38/96 | 92/96 |
| flat_attn24_s0 | 69/96 | 86/96 | 82/96 | 4/96 | 23/96 | 95/96 |

Selección sobre `dev_64` (media de dos repeticiones, 64 episodios por política) con paso de checkpoint entre paréntesis:

| Política | box-close | hammer | stick-pull | disassemble | coffee-push | door-open |
|---|---:|---:|---:|---:|---:|---:|
| fullbar | 35.0 (3000) | 56.0 (5500) | 46.0 (4000) | 9.0 (3000) | 14.0 (2000) | 64.0 (3000) |
| parents_attn24_s0 | 43.0 (3500) | 60.5 (2500) | 54.0 (4500) | 5.0 (2500) | 16.5 (3000) | 64.0 (3500) |
| flat_attn24_s0 | 46.0 (3500) | 59.5 (5000) | 50.0 (5000) | 8.0 (4000) | 15.5 (1500) | 64.0 (1000) |

Contrastes pareados importantes:

- `stick-pull`: parents − fullbar CI95 [5.2, 30.2]; flat − fullbar CI95 [3.1, 30.2]; ambos excluyen el 0.
- `coffee-push`: parents − fullbar +10.4 puntos, CI95 [1.0, 20.8]; flat − fullbar no excluye el 0.
- `door-open`: fullbar 96/96, flat 95/96, parents 92/96; los intervalos de los estudiantes no superan a fullbar.
- `box-close`: los estudiantes superan a fullbar en punto, pero los intervalos cruzan el 0.
- `hammer`: la ventaja observada en `dev_64` casi desaparece en el test cerrado.
- `disassemble`: las tres políticas son débiles y los intervalos tocan o cruzan el 0.

## Requisitos de hardware

- El repositorio completo ocupa 64,4 GB; reservar al menos ese espacio en disco más margen para la descarga y la verificación `sha256sum -c MANIFEST.sha256`.
- Cada `fullbar/best.pt` ocupa aproximadamente 4,7 GiB, coherente con un backbone SmolVLA 2.2B en precisión habitual (fp16/bf16). Los estudiantes almacenan solo pesos sin optimizador y son más ligeros, aunque su tamaño exacto no está declarado.
- VRAM estimada no disponible en el repositorio; para inferencia bf16 de un 2.2B se sitúa típicamente en el rango de 5–8 GB, pero no hay medición publicada en la información disponible.
- No se especifican GPU recomendadas; el entrenamiento menciona clúster con almacenamiento compartido, sin modelo de GPU declarado.
- No se publica latencia por paso en el README, aunque el repo incluye ficheros de latencia en `reports/<task>_clean/latency`.
- Opciones de despliegue: no se documentan recetas de vLLM, llama.cpp, Ollama ni TGI. Los pesos son `.pt` estándar de PyTorch y el códec tiene exportación HF en `codecs/<task>_rvq_fit/hf/`. Sin código de inferencia en el repo, cualquier despliegue está fuera del alcance documentado.

## Comparativa con modelos similares

Las tres políticas del propio repositorio son la única comparativa publicada en la información disponible. Como referencia de categoría VLA, el backbone utilizado es SmolVLA 2.2B.

| Modelo | Parámetros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiCora VLA fullbar | 2.2B (SmolVLA) | plan 20, ejecución 8, `max_t=200` | 6/6 tareas con screen_48x2; 96/96 en door-open | MIT | Hugging Face `gadzhiaskhabaliev/HiCora_VLA` |
| HiCora parents_attn24_s0 | no disponible | igual que fullbar | 83/96 en stick-pull, 92/96 en door-open | MIT | Igual |
| HiCora flat_attn24_s0 | no disponible | igual que fullbar | 82/96 en stick-pull, 95/96 en door-open | MIT | Igual |
| Otros modelos VLA de MetaWorld | no disponible | no disponible | no disponible | no disponible | no disponible |

No se incluyen comparativas externas a SmolVLA porque la información disponible no aporta métricas de otros modelos sobre los mismos bancos.

## Limitaciones y advertencias

- Un solo seed (`s0`): no hay validación multi-semilla, por lo que las diferencias medidas no son robustas frente a varianza de inicialización.
- Tareas incompletas: `push` y `drawer-open` se quedaron a unos 600 pasos de 6000 por falta de espacio en disco; `window-open` no llegó a entrenarse; `lever-pull` tiene código guardado pero su mejor replay fue 24/40, por debajo del umbral de 29/40, y no existe `codec_verified.json`.
- Los checkpoints `last.ckpt` de `push` y `drawer-open` no son equivalentes a `best.pt` y no deben usarse como resultados del artículo.
- El banco `dev_64` es de selección y no un test cerrado; solo `screen_48x2` lo es, y tampoco está aislado de la selección previa.
- `disassemble` tiene rendimiento muy bajo en las tres políticas; `coffee-push` también (23–38/96), y los intervalos no siempre excluyen el 0, lo que limita conclusions.
- `box-close` y `hammer` presentan un banco descartado (`BAD_ONE_POSE`) no incluido en la comparación final; cualquier reproducción debe usar los bancos `_clean`.
- Sesgos: no se documentan análisis de sesgos demográficos, ni evaluación fuera de MetaWorld, ni transferencia a robots reales.
- Alucinación: el modelo es una política VLA, no un LLM conversacional; el riesgo de alucinación textual no aplica, aunque puede ejecutar acciones incorrectas o fuera de distribución sin aviso.
- Idiomas: la información de la model card no declara soporte multilingüe; las instrucciones de tarea son probablemente en inglés.
- Licencia MIT permite uso comercial y redistribución, pero los pesos están respaldados por un repositorio de 64,4 GB con artefactos que el autor describe como material de artículo; no hay garantía de mantenimiento ni de disponibilidad a largo plazo.
- No hay código de inferencia, pipeline `transformers` documentado, ni integración con frameworks habituales; integrar los `.pt` en un entorno de robótica requiere trabajo adicional.
- El SHA256 del repo debe verificarse antes de usar los pesos; el propio autor indica que los `best.pt` del clúster se contrastaron contra esta copia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gadzhiaskhabaliev/HiCora_VLA
- Model card: https://huggingface.co/gadzhiaskhabaliev/HiCora_VLA/blob/main/README.md
- Caché del profesor de cada tarea: `reports/<task>_clean/teacher_cache.json`
- Informe de box-close y hammer: `reports/FINAL_REPORT.md`
- Informe de stick-pull y disassemble: `reports/FINAL_REPORT_TWO_TASKS.md`
- Informe de coffee-push y door-open: `reports/FINAL_REPORT_OVERNIGHT.md`
- Configuraciones de entrenamiento: `configs/`
- Códecs RVQ: `codecs/<task>_rvq_fit/best.pt`
- Manifiesto de integridad: `MANIFEST.sha256`, `CACHE_SHA.json`

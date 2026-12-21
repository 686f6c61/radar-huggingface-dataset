# hyzac/twohandedsortv9finallong_moe_240k

## Resumen

`twohandedsortv9finallong_moe_240k` es un checkpoint de política robótica de tipo Mixture-of-Experts (MoE) desarrollado por el usuario `hyzac`, entrenado para la tarea de clasificación de piezas de LEGO con dos manos (`twohandedsort`) en un entorno simulado. Corresponde al paso final de 240k de la línea de entrenamiento `twohandedsortv9`, y se presenta como una continuación más larga del checkpoint `v9_final@180k`.

El modelo no es un LLM: es un specialist de simulación con arquitectura Top1-MoE-ACT (Action Chunking Transformer con enrutado Top-1 de expertos), empaquetado como `model.pt` + `config.json` en la raíz del repositorio. Su relevancia radica en que documenta un resultado de evaluación reproducible (70% de éxito en 40 episodios) sobre un protocolo concreto, lo que permite comparar directamente checkpoints de la misma estirpe.

El repositorio ocupa 1.0 GB, está publicado bajo licencia Apache 2.0 y no declara idiomas ni datos de arquitectura detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Top1-MoE-ACT (Action Chunking Transformer con enrutado Top-1 de expertos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; actúa sobre observaciones de simulación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt` + `config.json`) |
| Pipeline | robotics |
| Tamano del repositorio | 1.0 GB |
| Paso de entrenamiento | 240k |

## Arquitectura y entrenamiento

El modelo sigue la familia ACT (Action Chunking Transformer), una política de imitación que predice secuencias de acciones (chunks) a partir de observaciones visuales y de estado. Sobre esa base se añade un bloque Mixture-of-Experts con enrutado Top-1: para cada token/consulta se selecciona un único experto, lo que reduce el coste de cómputo respecto a un MoE denso de capacidad equivalente. El checkpoint pertenece a la línea `twohandedsortv9` y es la continuación larga de `v9_final@180k`, entrenada hasta el paso 240k.

No se dispone en la información proporcionada del número de tokens o episodios de entrenamiento, la composición del dataset `twohandedsortv9`, ni si se emplearon técnicas de RLHF/DPO (poco habituales en políticas robóticas de imitación). Tampoco se detalla la configuración de expertos (número de expertos, dimensionalidad, función de enrutado) más allá de la etiqueta Top1-MoE-ACT.

## Capacidades

- Control robótico bimanual en simulación: manipulación de piezas de LEGO con dos pinzas flotantes (`floating grippers`).
- Ejecución de la tarea `sort_to_random` dentro del protocolo de evaluación definido por el autor.
- Predicción de acciones por chunks (Action Chunking), con ensamblado temporal configurable (`temporal-ensemble-coeff 0.01`).
- Soporte de `switch-after 5` con flush al cambiar de política/experto, según el protocolo de evaluación.
- Enrutado Top-1 de expertos para especialización por consulta.
- No dispone de capacidades de generación de texto, visión general, tool calling, agentes ni multilingüismo: es un specialist de simulación.

## Casos de uso

- Evaluación comparativa de checkpoints de la línea `twohandedsortv9`: el modelo sirve como referencia de paso 240k frente a `v9_final@180k`, permitiendo medir si la continuación larga mejora la tasa de éxito en `sort_to_random`.
- Investigación en políticas de imitación con MoE: útil para estudiar el efecto del enrutado Top-1 en tareas de manipulación bimanual, comparando curvas de éxito frente a políticas ACT densas.
- Clasificación bimanual de piezas en simulación: aplicable como política base en entornos tipo MuJoCo/Isaac con dos pinzas flotantes y límite de 45 s por episodio a 30 fps.
- Generación de datos sintéticos de demostración: ejecutando la política sobre semillas 0-19 y el conjunto `random20` para producir trayectorias etiquetadas.
- Benchmark interno reproducible: el protocolo (30 fps, 45 s, 40 episodios, ensemble 0.01, switch-after 5) permite replicar resultados y auditar mejoras entre versiones.
- Estudio de estabilidad de entrenamiento prolongado: al ser una continuación de 180k a 240k, sirve para analizar degradación o saturación de la política con más pasos.
- Base para destilación o fine-tuning en tareas de sorting más restringidas: el checkpoint puede inicializar políticas especializadas en subconjuntos de piezas.

## Benchmarks y rendimiento

Evaluación publicada por el autor (`overall.md`, 2026-12-21). Protocolo: tarea `sort_to_random`, pinzas flotantes, ambas manos, límite de 45 s, 30 fps, ensemble temporal 0.01, switch-after 5 con flush.

| Conjunto | Episodios | Exito | Tasa |
|---|---|---|---|
| Semillas 0-19 | 20 | 14 | 70% |
| `random20` (20 semillas) | 20 | 14 | 70% |
| Combinado | 40 | 28 | 70% |

Semillas de `random20`: 5344, 11077, 15066, 26906, 27258, 37777, 39266, 42594, 45762, 48857, 52669, 59246, 66264, 80317, 85887, 85927, 91198, 92729, 93070, 94870.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 1.0 GB, lo que sugiere que el checkpoint cabe holgadamente en GPU de consumo, pero no se confirma el pico de memoria en ejecución.
- GPU recomendadas: no disponibles. Por tamaño de checkpoint, cualquier GPU con al menos ~2-4 GB de VRAM libre debería poder cargarlo; no hay datos oficiales.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de 1.0 GB, aunque no está verificado en la información disponible.
- Opciones de despliegue: evaluación local mediante `huggingface_hub.snapshot_download` y el módulo `top1_moe_act.eval` con `PYTHONPATH=.` y un entorno `.venv-lerobot`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles. El protocolo de evaluación fija 30 fps y 45 s por episodio, lo que implica al menos 1350 pasos por episodio, pero no se reporta latencia del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Paso | Exito (40 episodios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `twohandedsortv9finallong_moe_240k` | Top1-MoE-ACT | 240k | 28/40 (70%) | Apache 2.0 | Hugging Face |
| `v9_final@180k` (referencia citada) | ACT (línea v9) | 180k | no disponible | no disponible | no disponible |
| Otros checkpoints `twohandedsortv9` | ACT/MoE | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- Es un specialist de simulación: no generaliza a manipulación real sin transferencia adicional (sim-to-real no documentado).
- El éxito del 70% implica un 30% de fallos en el protocolo evaluado; no es adecuado para despliegues que requieran fiabilidad alta sin supervisión.
- La evaluación se limita a 40 episodios (semillas 0-19 y `random20`); la incertidumbre estadística es apreciable (±~7 puntos porcentuales al 95%).
- Depende de un protocolo concreto (ensemble 0.01, switch-after 5, 45 s, 30 fps); cambiar estos parámetros puede alterar el rendimiento.
- Requiere código y dependencias específicas (`top1_moe_act.eval`, entorno `.venv-lerobot`); no es un checkpoint estándar de transformers.
- No se documentan sesgos, composición del dataset ni posibles artefactos de la simulación.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/hyzac/twohandedsortv9finallong_moe_240k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

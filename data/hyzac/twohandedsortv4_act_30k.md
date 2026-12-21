# hyzac/twohandedsortv4_act_30k

## Resumen

`twohandedsortv4_act_30k` es un checkpoint de política robótica basado en la arquitectura ACT (Action Chunking Transformer) entrenado con la librería LeRobot de Hugging Face sobre el conjunto de datos `kavin734/twohandedsortv4`. El modelo está especializado en una tarea concreta de manipulación bimanual: la clasificación de piezas de LEGO con dos manos y pinzas flotantes en un entorno simulado (`specialist-sim`), bajo la tarea `sort_to_random`.

El checkpoint corresponde al paso 30k del entrenamiento y contiene 51.689.104 parámetros, con un tamaño de repositorio de 0,2 GB en formato safetensors. Se trata de un modelo pequeño, orientado a inferencia en tiempo real (30 fps) y a la evaluación en simulación, no a un modelo de lenguaje general. Su relevancia radica en que documenta un resultado reproducible de evaluación bimanual (22/40 éxitos combinados) y en que sus pesos son idénticos a los de `kavin734/twohandedsortv4_act`, lo que permite verificar la trazabilidad del entrenamiento.

La ficha refleja la información disponible en el Hub y en la model card; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.689.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tarea | `sort_to_random` (clasificación bimanual de LEGO) |
| Entradas | `camera1` / `camera2` (cámara izquierda y derecha) |
| Frecuencia de control | 30 fps |
| Paso de entrenamiento | 30k |
| Dataset | `kavin734/twohandedsortv4` |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura es ACT (Action Chunking Transformer), un transformer de predicción de acciones por bloques (action chunks) que combina observaciones visuales de dos cámaras (`camera1` y `camera2`) con el estado del robot para generar secuencias de acciones de control. El modelo está diseñado para manipulación bimanual con pinzas flotantes, y en la evaluación se emplea un ensamblado temporal (temporal ensemble) con coeficiente 0,01.

El entrenamiento se realizó con LeRobot sobre el dataset `kavin734/twohandedsortv4`, hasta el paso 30k. No se dispone de información sobre el número total de tokens o episodios de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste adicionales (RLHF, DPO u otras), por lo que esos datos se consideran no disponibles. La model card indica que los pesos son idénticos a los del repositorio `kavin734/twohandedsortv4_act`, es decir, este repositorio es una re-subida bajo el usuario `hyzac` con deduplicación por hash de pesos.

## Capacidades

- Control robótico bimanual: genera acciones para dos manos con pinzas flotantes en la tarea de clasificación de LEGO (`sort_to_random`).
- Percepción visual dual: consume simultáneamente las cámaras `camera1` y `camera2` (izquierda y derecha).
- Predicción de acciones por bloques (action chunking) con ensamblado temporal para suavizar la ejecución.
- Operación a 30 fps en el protocolo de evaluación.
- Especialización en un entorno simulado concreto (`specialist-sim`), no generalista.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Evaluación reproducible en simulación: cargar el checkpoint con `PreTrainedPolicy.from_pretrained("hyzac/twohandedsortv4_act_30k")` y ejecutar la tarea `sort_to_random` en `specialist-sim` para comparar resultados frente a otros checkpoints de la misma línea de entrenamiento.
- Línea base de referencia (baseline) para investigación en manipulación bimanual: su métrica publicada (22/40 éxitos combinados) sirve como punto de comparación para nuevos experimentos de ACT o de políticas alternativas.
- Desarrollo de pipelines de entrenamiento con LeRobot: el checkpoint se puede usar como inicialización o como punto de control intermedio (paso 30k) para continuar el entrenamiento con el dataset `twohandedsortv4`.
- Validación de protocolos de evaluación: el modelo permite reproducir el protocolo documentado (pinzas flotantes, ambas manos, límite de 45 s, 30 fps, temporal ensemble 0,01) y verificar la consistencia de métricas entre semillas.
- Integración en bucle cerrado de control robótico simulado: al ser un modelo de 51,7 M de parámetros y 0,2 GB, puede ejecutarse a 30 fps en una GPU de consumo para pruebas de control en tiempo real.
- Auditoría de trazabilidad de pesos: al ser una re-subida con pesos idénticos a `kavin734/twohandedsortv4_act`, sirve para verificar la deduplicación por hash y la reproducibilidad de artefactos publicados.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son los de la evaluación `overall.md` (2026-12-21) bajo el protocolo `sort_to_random`, pinzas flotantes, ambas manos, límite de 45 s, 30 fps y temporal ensemble 0,01:

| Conjunto de semillas | Resultado |
|---|---|
| Semillas 0-19 | 10/20 (50 %) |
| Semillas aleatorias (random20: 5344, 11077, 15066, 26906, 27258, 37777, 39266, 42594, 45762, 48857, 52669, 59246, 66264, 80317, 85887, 85927, 91198, 92729, 93070, 94870) | 12/20 (60 %) |
| Combinado | 22/40 (55 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors y un repo de 0,2 GB, la huella en memoria es del orden de cientos de MB, aunque no se documenta el consumo real.
- GPU recomendadas: no disponible; al ser un modelo pequeño orientado a 30 fps, es compatible con GPU de consumo, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 0,2 GB, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: LeRobot (`PreTrainedPolicy.from_pretrained`) y el script de evaluación `specialist_sim.scripts.eval`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: el protocolo de evaluación fija 30 fps y un límite de 45 s por episodio; no se publican latencias ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hyzac/twohandedsortv4_act_30k` | 51.689.104 | no disponible | 22/40 (55 %) en `sort_to_random` | apache-2.0 | Hub de Hugging Face |
| `kavin734/twohandedsortv4_act` | no disponible | no disponible | no disponible | no disponible | Hub de Hugging Face (pesos idénticos según la model card) |

No se dispone de información sobre otros modelos comparables de la misma categoría (políticas ACT bimanuales) en la información proporcionada, por lo que la comparativa se limita a los dos repositorios citados.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo está entrenado para la tarea `sort_to_random` en el entorno `specialist-sim`; no es un modelo generalista ni transferible sin reentrenamiento.
- Tasa de éxito moderada: 22/40 (55 %) en el protocolo documentado, con variación entre semillas (50 % en 0-19 y 60 % en random20), lo que implica un riesgo relevante de fallo en producción.
- Dependencia del protocolo: los resultados están ligados a pinzas flotantes, ambas manos, 45 s, 30 fps y temporal ensemble 0,01; cambios en estas condiciones invalidan las métricas.
- Sin información sobre sesgos, alucinación o limitaciones de idioma, al no ser un modelo de lenguaje.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero no se documentan condiciones adicionales del dataset `kavin734/twohandedsortv4`.
- Repositorio re-subido: los pesos son idénticos a `kavin734/twohandedsortv4_act`; conviene verificar el hash antes de usar en producción para evitar confusiones de versión.
- Sin datos de cuantización ni de despliegue en hardware real; la evaluación es exclusivamente en simulación.
- Descargas y likes en el Hub: 0 en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/hyzac/twohandedsortv4_act_30k
- Repositorio con pesos idénticos: https://huggingface.co/kavin734/twohandedsortv4_act
- Dataset: https://huggingface.co/datasets/kavin734/twohandedsortv4
- Librería LeRobot: https://github.com/huggingface/lerobot

# hyzac/twohandedsortv5_act_200k

## Resumen

`twohandedsortv5_act_200k` es un checkpoint de politica robótica basado en la arquitectura ACT (Action Chunking Transformer) entrenado con la librería LeRobot de Hugging Face. Lo publica el usuario `hyzac` como re-subida de los pesos de `kavin734/twohandedsortv5_act`, entrenados sobre el dataset `twohandedsortv5` para la tarea de clasificación de piezas de LEGO con dos manos (`sort_to_random`) en un entorno simulado especializado (`specialist-sim`).

El modelo resuelve una tarea concreta de manipulación bimanual: coger y ordenar piezas con dos pinzas flotantes en 45 segundos a 30 fps. Con 34,3 millones de parámetros y un repositorio de 0,1 GB, es un modelo pequeño y ligero orientado a investigación en robótica y evaluación de políticas de imitación, no a propósito general.

Su relevancia radica en que reporta resultados de evaluación muy altos (38/40 en combinación de semillas, 20/20 en el conjunto `random20`) y se distribuye con licencia Apache 2.0, lo que facilita su reutilización y reproducción en experimentos de robótica simulada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parámetros totales | 34.330.192 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `pretrained_model` de LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT, un transformer de chunking de acciones diseñado para imitación robótica: predice secuencias de acciones futuras a partir de observaciones (imágenes y estado del robot) en lugar de una única acción por paso. Se carga mediante `lerobot` como política preentrenada (`PreTrainedPolicy`), con una estructura de carpeta `pretrained_model` estándar.

El entrenamiento se realizó sobre el dataset `kavin734/twohandedsortv5`, con 200.000 pasos de entrenamiento (de ahí el sufijo `200k`). La evaluación se ejecuta en el entorno `specialist_sim` con la tarea `sort_to_random`, pinzas flotantes en ambas manos, límite de 45 segundos y 30 fps, usando ensemble temporal de 0,01. No se dispone de información sobre número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Generación de acciones de manipulación robótica bimanual mediante chunking de acciones.
- Clasificación y ordenación de piezas de LEGO en entorno simulado (`sort_to_random`).
- Control de dos pinzas flotantes de forma simultánea.
- Ejecución a 30 fps con ensemble temporal configurable.
- Inferencia integrada con el ecosistema LeRobot (`PreTrainedPolicy.from_pretrained`).
- Evaluación reproducible mediante el script `specialist_sim.scripts.eval`.
- No dispone de capacidades de lenguaje, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación de políticas de imitación en simulación: usar el checkpoint como referencia de rendimiento (38/40) para comparar nuevas políticas ACT en la misma tarea `sort_to_random` bajo el protocolo de 45 s y 30 fps.
- Reproducción de experimentos de robótica bimanual: cargar el modelo con LeRobot y ejecutar el script de evaluación para validar resultados en semillas 0-19 y el conjunto `random20`.
- Línea base en investigación de manipulación con dos manos: emplear los pesos como punto de partida para fine-tuning en tareas de clasificación con pinzas flotantes.
- Integración en pipelines de simulación especializada: usar el checkpoint dentro de `specialist_sim` para pruebas automatizadas de agentes robóticos en entornos controlados.
- Estudio de ensemble temporal en ACT: modificar el coeficiente de ensemble (0,01 por defecto) para analizar el impacto en la tasa de éxito de la tarea.
- Validación de deduplicación de pesos: comprobar la equivalencia de pesos con `kavin734/twohandedsortv5_act` en flujos de gestión de modelos en el Hub.

## Benchmarks y rendimiento

| Protocolo | Resultado |
|---|---|
| Semillas 0-19 | 18/20 (90 %) |
| Conjunto `random20` | 20/20 (100 %) |
| Combinado | 38/40 (95 %) |

Condiciones: tarea `sort_to_random`, pinzas flotantes, ambas manos, límite de 45 s, 30 fps, ensemble temporal 0,01, evaluación en `overall.md` del 2026-12-21.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 34,3 M de parámetros y 0,1 GB de repo, el modelo es muy ligero y cabe en GPU de consumo.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna (RTX 30/40, etc.), aunque no se especifican requisitos oficiales.
- Opciones de despliegue: LeRobot (`PreTrainedPolicy.from_pretrained`) y `specialist_sim.scripts.eval`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; la evaluación se ejecuta a 30 fps en simulación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hyzac/twohandedsortv5_act_200k` | 34,3 M | no disponible | 38/40 combinado | Apache 2.0 | Hugging Face |
| `kavin734/twohandedsortv5_act` | no disponible | no disponible | pesos idénticos (hash dedup) | no disponible | Hugging Face |
| Otros modelos ACT de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en una única tarea (`sort_to_random`) y un único entorno simulado (`specialist_sim`); no generaliza a otras tareas ni a robótica real sin validación adicional.
- Sin capacidades de lenguaje ni de visión general; no es un modelo de propósito general.
- Los resultados de evaluación (38/40) corresponden a un protocolo y semillas concretos; no hay garantía de transferencia a otras condiciones.
- No se especifican sesgos, riesgos de alucinación ni limitaciones de contexto porque no aplican a este tipo de política robótica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende del dataset `twohandedsortv5` y del entorno `specialist_sim`, cuyas condiciones no se detallan.
- Es una re-subida de pesos ya existentes (`kavin734/twohandedsortv5_act`); conviene verificar la deduplicación por hash antes de usarlo en producción.
- No se proporcionan requisitos de hardware oficiales ni métricas de latencia/throughput.

## Enlaces

- Hugging Face: https://huggingface.co/hyzac/twohandedsortv5_act_200k
- Dataset: https://huggingface.co/datasets/kavin734/twohandedsortv5
- Modelo original (pesos idénticos): https://huggingface.co/kavin734/twohandedsortv5_act
- LeRobot: https://github.com/huggingface/lerobot

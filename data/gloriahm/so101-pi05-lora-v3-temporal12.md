# gloriaHM/so101-pi05-lora-v3-temporal12

## Resumen

`so101-pi05-lora-v3-temporal12` es un adaptador LoRA sobre el modelo base `lerobot/pi05_base`, un modelo de vision-lenguaje-accion (VLA) basado en flow-matching para control robótico. Lo desarrolla la usuaria de Hugging Face gloriaHM y está orientado al brazo robótico de 6 grados de libertad SO-101, equipado con dos cámaras RGB (`side` y `eye_in_hand`, 640×480 a 30 Hz).

El adaptador se entrena sobre el dataset `gloriaHM/so101-pi05-datacentric-v3` (196 demostraciones curadas, 43.904 fotogramas) con una innovación concreta: ponderación temporal de la pérdida (Temporal ×2). Mientras el modelo predice bloques de 50 acciones (`chunk_size=50`), el controlador en bucle cerrado del SO-101 solo ejecuta las 12 primeras (`n_action_steps=12`) antes de replanificar; por eso se aplica un peso de 2,0× a los pasos ejecutados 1..12 y de 1,0× a los pasos futuros 13..50 durante el entrenamiento.

Es relevante porque muestra una mejora medible en evaluación con robot real: +22,7 puntos porcentuales de tasa de introducción en caja (Box-In) frente a la versión original del adaptador, con 0/22 bloqueos largos y un 100 % de precisión de objetivo en 22 ensayos físicos. El adaptador ocupa solo 30,3 MB y se entrenó en una única RTX 4090 de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) con flow-matching; base PaliGemma VLM + Action Expert, adaptador LoRA sobre 128 módulos |
| Parametros totales | No disponible (el adaptador LoRA tiene 30.261.176 bytes en `adapter_model.safetensors`; 0,18 % de parámetros entrenables sobre el base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Modelo base | lerobot/pi05_base |
| Configuracion LoRA | r=16, lora_alpha=32, lora_dropout=0,05, 128 modulos objetivo; Vision Encoder congelado |
| Tamano del repo | 0,1 GB |
| Libreria | lerobot (0.4.3+) |
| Checkpoint | 024395 (epoca 5.0), 24.395 pasos |
| Dataset de entrenamiento | gloriaHM/so101-pi05-datacentric-v3 (196 demostraciones, 43.904 fotogramas) |
| Hardware de entrenamiento | 1× RTX 4090 (24 GB) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `lerobot/pi05_base`, un modelo VLA que combina un VLM PaliGemma con un módulo Action Expert entrenado mediante flow-matching para predecir bloques de acciones. El adaptador LoRA se aplica sobre 128 módulos objetivo repartidos entre el VLM PaliGemma y el Action Expert, con el codificador de visión congelado. La configuración LoRA es r=16, alpha=32 y dropout de 0,05, lo que supone un 0,18 % de parámetros entrenables (30,3 MB).

El entrenamiento usa 196 demostraciones (43.904 fotogramas) del dataset `so101-pi05-datacentric-v3`, semilla fija, tasa de aprendizaje 1,5e-5 y 24.395 pasos (5,0 épocas). La innovación principal es la ponderación temporal de la pérdida: se aplica un peso de 2,0× a los pasos 1..12 (los que ejecuta realmente el controlador en bucle cerrado) y de 1,0× a los pasos 13..50 (predicciones futuras), manteniendo la validación sin ponderar. El resto de hiperparámetros son idénticos a `gloriaHM/so101-pi05-lora-v3`, lo que permite aislar el efecto de la ponderación temporal.

## Capacidades

- Control robótico de un brazo SO-101 de 6 grados de libertad mediante predicción de bloques de 50 acciones con flow-matching.
- Entrada multimodal: dos cámaras RGB (`side` y `eye_in_hand`, 640×480 a 30 Hz) más instrucción textual.
- Condicionamiento por lenguaje natural: se han probado instrucciones como "Put the black and white panda into the blue container" o "green toy into box".
- Ejecución en bucle cerrado: el controlador ejecuta las 12 primeras acciones y replanifica con observaciones nuevas.
- Sensibilidad al prompt: las instrucciones con destino explícito funcionan mejor que las que solo indican el objeto (ver limitaciones).
- No dispone de capacidades de generación de texto, código, matemáticas, visión general ni tool calling; es un adaptador específico de política robótica.

## Casos de uso

- Manipulación pick-and-place en laboratorio: el adaptador predice bloques de 50 acciones y el controlador ejecuta 12 antes de replanificar con las cámaras `side` y `eye_in_hand`, lo que permite tareas de recogida y depósito en caja con 100 % de precisión de objetivo en 22 ensayos reales.
- Investigación en ponderación temporal de pérdidas para VLA: sirve como punto de partida reproducible (mismos datos, semilla e hiperparámetros que la versión original) para estudiar el efecto de ponderar los pasos realmente ejecutados frente a los futuros.
- Evaluación de adaptadores LoRA de bajo coste en robótica: con 30,3 MB de adaptador y entrenamiento en una RTX 4090, es viable iterar variantes sobre el mismo modelo base sin reentrenar el VLM completo.
- Prototipado de control en bucle cerrado con SO-101: la carga mediante `PI05Policy.from_pretrained` y `make_pre_post_processors` de LeRobot 0.4.3+ permite integrar el adaptador en un pipeline de control existente.
- Benchmark de referencia para ablaciones de LoRA: la comparación con `V3 Original` y `V3 Frozen VLM` (92 LoRA) ofrece una línea base para medir el impacto de congelar el VLM o cambiar la ponderación.
- Tareas de recogida con instrucción textual corta: instrucciones del tipo "green toy into box" obtuvieron 5/5 de precisión de objetivo en la prueba zero-shot, útil para interfaces de voz o texto en entornos controlados.

## Benchmarks y rendimiento

Evaluación offline sobre 10 trayectorias no vistas (586 fotogramas) y online en el brazo SO-101 físico en bucle cerrado (`exec=12`, sin despliegue en lazo abierto, 1.950 llamadas de inferencia verificadas por SHA256):

| Modelo | MAE offline Exec-12 ↓ | Ensayos reales (4 casos) | Precision de objetivo | Tasa de agarre | Tasa Box-In (IC Wilson 95 %) | Macro Box-In 4 casos | P(Box\|Grasp) | Arranque mediano | Bloqueos largos (≥30) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| V3 + Temporal ×2 (este repo) | 2,511° | 22 | 100,0 % (22/22) | 68,2 % (15/22) | 68,2 % (15/22, [47,3; 83,6]) | 65,8 % | 100,0 % (15/15) | 9,0 pasos | 0/22 (0 %) |
| V3 Original | 2,568° | 22 | 100,0 % (22/22) | 54,5 % (12/22) | 45,5 % (10/22, [26,9; 65,3]) | 44,2 % | 83,3 % (10/12) | 8,0 pasos | 0/22 (0 %) |
| V3 Frozen VLM (92 LoRA) | 2,843° | 25 | 80,0 % (20/25) | 28,0 % (7/25) | 16,0 % (4/25, [6,4; 34,7]) | 14,9 % | 57,1 % (4/7) | 9,0 pasos | 0/25 (0 %) |

Resultados adicionales reportados:

- Consistencia offline: Temporal ×2 supera a V3 Original en 10/10 trayectorias no vistas, 4/4 escenarios y 6/6 articulaciones, manteniendo sin cambios el MAE de Chunk-50 (4,928°).
- Mejora en robot real: +22,7 pp de Box-In sobre V3 Original (5-0 pares discordantes en 22 pares alternos emparejados por cubo, McNemar exacto bilateral p = 0,0625; Fisher p = 0,223) y +52,2 pp sobre Frozen VLM (Fisher bilateral p = 0,00037).
- Sonda zero-shot de lenguaje (9 ensayos reales): prompt completo "Put the black and white panda into the blue container" → 2/2 agarre, 1/2 Box-In; prompt corto con destino "green toy into box" → 5/5 objetivo, 2/5 Box-In; prompt ultra-corto sin destino "pick up the cute panda" → 0/2, coherente con el aviso de sensibilidad a prompts cortos de la sonda offline.

## Requisitos de hardware

- Entrenamiento: una RTX 4090 (24 GB), según la model card.
- Inferencia: no se especifica VRAM exacta; el adaptador pesa 30,3 MB y se carga sobre `lerobot/pi05_base` en CUDA. El requisito real dependerá del tamaño del modelo base, no disponible en la información proporcionada.
- GPU recomendadas: no disponibles; el único dato es la RTX 4090 usada para entrenar.
- Despliegue: librería LeRobot 0.4.3+ mediante `PI05Policy.from_pretrained` y `make_pre_post_processors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM de texto y no aplican a este adaptador robótico).
- Latencia y throughput: no disponibles; la evaluación reporta 1.950 llamadas de inferencia con verificación SHA256 en el hot-swap de tres checkpoints, y un arranque mediano de 9,0 pasos, pero no tiempos en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Box-In real) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gloriaHM/so101-pi05-lora-v3-temporal12 | LoRA 30,3 MB sobre pi05_base | No disponible | 68,2 % (15/22) | Apache 2.0 | Hugging Face |
| gloriaHM/so101-pi05-lora-v3 | LoRA sobre pi05_base | No disponible | 45,5 % (10/22) | No disponible en la información | Hugging Face |
| V3 Frozen VLM (92 LoRA) | LoRA sobre pi05_base (92 módulos) | No disponible | 16,0 % (4/25) | No disponible en la información | No disponible como repo independiente en la información |

No se dispone de datos de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Sensibilidad al prompt: los prompts cortos sin destino explícito fallan (0/2 en "pick up the cute panda"); las instrucciones deben incluir el objeto y el destino.
- Especificidad de dominio: el adaptador está entrenado exclusivamente para el brazo SO-101 con dos cámaras RGB en una configuración concreta; no es un modelo generalista.
- Sin capacidades de texto, código ni visión general: es una política robótica, no un LLM.
- Estadística limitada: la mejora principal sobre V3 Original no alcanza significación estadística con los umbrales habituales (McNemar p = 0,0625; Fisher p = 0,223) con 22 ensayos; la comparación con Frozen VLM sí es significativa (p = 0,00037).
- Licencia Apache 2.0 en el adaptador, pero las condiciones del modelo base `lerobot/pi05_base` y del dataset deben verificarse por separado antes de uso comercial.
- No hay información sobre sesgos, alucinación en sentido lingüístico, idiomas soportados ni cuantizaciones; el modelo no genera texto libre.
- El adaptador requiere la versión 0.4.3+ de LeRobot y el modelo base; no es autónomo.
- Verificación de integridad: SHA256 del adaptador `645f56465fe2dd794cc993623827f5318f28563956eeec3a2bcbda72dc461676`; conviene comprobarlo tras la descarga.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/gloriaHM/so101-pi05-lora-v3-temporal12
- Dataset de entrenamiento: https://huggingface.co/datasets/gloriaHM/so101-pi05-datacentric-v3
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Versión original del adaptador: https://huggingface.co/gloriaHM/so101-pi05-lora-v3
- Librería LeRobot: no se proporciona URL en la información disponible.

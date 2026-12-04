# cleany-ai/setupv3_act_dino_pick_v2_20261204_0740

## Resumen

`setupv3_act_dino_pick_v2_20261204_0740` es una política de control robótico basada en ACT (Action Chunking Transformer) publicada por el usuario cleany-ai en Hugging Face. No se trata de un modelo de lenguaje: es un checkpoint de imitación entrenado para operar un brazo robótico SO-101 en una tarea concreta de recogida y clasificación de residuos dentro del proyecto Cleany. El modelo consume observaciones visuales y produce secuencias de acciones articulares, siguiendo el paradigma de políticas visomotoras de LeRobot.

El checkpoint tiene 61.962.310 parámetros y está empaquetado en formato safetensors dentro de un repositorio de 0,2 GB. Se entrenó durante 50.000 pasos (run completado el 2026-12-04) sobre el dataset `cleany-ai/cleany_pick_v2`, con aumento de imagen activado y batch size de 8. La variante `act_dino` indica que la política incorpora un backbone visual DINO, lo que la diferencia de un ACT estándar con encoder ResNet.

Es relevante ahora porque ejemplifica el flujo actual de entrenamiento y despliegue de políticas robóticas de código abierto con LeRobot: checkpoints pequeños, reproducibles y ligados explícitamente a una configuración física concreta (`setupv3`). Su utilidad es acotada: solo es válido para ese montaje físico y requiere scripts específicos para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone visual DINO (`act_dino`) |
| Parametros totales | 61.962.310 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política visomotora, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tamano del repositorio | 0,2 GB |
| Setup fisico | `setupv3` (solo valido para este montaje) |
| Dataset de entrenamiento | `cleany-ai/cleany_pick_v2` |
| Pasos de entrenamiento | 50.000 de 50.000 |
| Batch size | 8 |
| Aumento de imagen | activado |
| Run de entrenamiento | `act_dino_pick_v2_20261204_0407` |

## Arquitectura y entrenamiento

La política sigue la familia ACT, un transformer que predice *chunks* de acciones (varias acciones futuras de una vez) a partir de observaciones visuales y del estado del robot. La variante `act_dino` sustituye o complementa el encoder visual habitual con un backbone DINO, lo que suele mejorar la robustez de las representaciones visuales frente a cambios de iluminación y textura. El modelo tiene 61,96 millones de parámetros, un tamaño típico para políticas de imitación desplegables en hardware modesto.

El entrenamiento se realizó sobre el dataset `cleany-ai/cleany_pick_v2` durante 50.000 pasos con batch size de 8 y aumento de imagen activado, lo que indica un régimen de imitación supervisada (behavior cloning) con regularización visual para mejorar la generalización. No se dispone de información sobre el número de episodios, la composición exacta del dataset ni si hubo fases de refinamiento adicionales. La model card advierte que la política `act_dino` requiere los scripts `scripts/policies/lerobot_policy_act_dino`, por lo que no es cargable con un LeRobot estándar sin ese código.

## Capacidades

- Control visomotor de un brazo robótico SO-101 para tareas de recogida (`pick`) en el montaje `setupv3`.
- Predicción de secuencias de acciones (action chunking) a partir de imágenes y estado del robot.
- Ejecución de una política de imitación entrenada específicamente para la tarea del dataset `cleany_pick_v2`.
- Integración con el ecosistema LeRobot mediante `--policy.path=cleany-ai/setupv3_act_dino_pick_v2_20261204_0740`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan modos especiales (thinking, visión general, audio) más allá del encoder visual DINO.

## Casos de uso

- Clasificación de residuos en el robot Cleany: la política ejecuta la maniobra de recogida de objetos sobre el brazo SO-101 en el montaje `setupv3`, usando las observaciones de cámara para localizar y agarrar el objeto.
- Reproducción de experimentos de imitación: sirve como checkpoint de referencia para comparar el efecto del backbone DINO frente a un ACT con encoder ResNet en la misma tarea.
- Base para fine-tuning: al estar entrenado 50.000 pasos sobre `cleany_pick_v2`, puede usarse como inicialización para variantes de la tarea de pick en el mismo setup.
- Validación de pipelines LeRobot: útil para probar el flujo de carga de políticas personalizadas (`lerobot_policy_act_dino`) y el despliegue con `--policy.path`.
- Docencia e investigación en robótica de imitación: ejemplo compacto (62 M parámetros, 0,2 GB) para estudiar action chunking y aumento de imagen en políticas visomotoras.
- Despliegue en hardware de borde: su tamaño reducido permite inferencia en GPUs de gama consumer o incluso en dispositivos embebidos con aceleración, siempre que se respete el setup físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de la tarea ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (62 M parámetros, ~0,25 GB en fp32 y ~0,12 GB en fp16) es previsible que quepa en GPUs consumer, pero no hay dato oficial.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería bastar, pero no se confirma.
- Cabe en GPU consumer: probablemente sí por tamaño, aunque no se especifica.
- Opciones de despliegue: LeRobot con `--policy.path=cleany-ai/setupv3_act_dino_pick_v2_20261204_0740` y los scripts `scripts/policies/lerobot_policy_act_dino`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cleany-ai/setupv3_act_dino_pick_v2_20261204_0740` | 61,96 M | Pick robótico (SO-101, setupv3) | no aplica | no disponible | Hugging Face, 0 descargas |
| ACT estándar de LeRobot | no disponible | Políticas visomotoras genéricas | no aplica | según checkpoint | Hugging Face / repos LeRobot |
| Políticas Diffusion Policy | no disponible | Manipulación robótica | no aplica | según checkpoint | Hugging Face / repos Diffusion Policy |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada. La comparación se limita a categoría (políticas de imitación para manipulación) y disponibilidad.

## Limitaciones y advertencias

- La política es válida únicamente para el montaje físico `setupv3`; no debe esperarse transferencia a otros setups, cámaras o brazos.
- Requiere los scripts `scripts/policies/lerobot_policy_act_dino`; no se carga con un LeRobot estándar sin ese código.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- No hay información sobre sesgos, tasas de fallo ni robustez ante cambios de iluminación o de objetos fuera del dataset.
- Riesgo de sobreajuste al dataset `cleany_pick_v2`: al ser una política de imitación con 50.000 pasos sobre una tarea concreta, su generalización es limitada por diseño.
- Sin benchmarks publicados: no se puede evaluar su rendimiento frente a alternativas.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.
- El modelo no procesa lenguaje ni soporta tool calling; cualquier caso de uso conversacional o de agentes queda fuera de su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/cleany-ai/setupv3_act_dino_pick_v2_20261204_0740
- Dataset de entrenamiento: `cleany-ai/cleany_pick_v2` (referenciado en la model card, sin URL directa en la información proporcionada)
- LeRobot (librería): no se incluye URL en la información proporcionada
- Scripts de política `act_dino`: `scripts/policies/lerobot_policy_act_dino` (ruta interna, sin URL en la información proporcionada)
- Paper de ACT: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada

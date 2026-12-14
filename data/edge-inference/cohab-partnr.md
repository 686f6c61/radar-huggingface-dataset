# edge-inference/cohab-partnr

## Resumen

CoHab SetTable skills (pi0.5) es un conjunto de dos políticas de robótica (pick y place) publicadas por el usuario edge-inference para la tarea SetTable del benchmark MS-HAB, ejecutadas sobre un robot Fetch en el simulador ManiSkill3. El modelo se construye sobre la arquitectura pi0.5 de LeRobot, un modelo visión-lenguaje-acción (VLA) entrenado desde cero con demostraciones de simulador, y resuelve el problema de manipular y colocar objetos (manzana o cuenco) sobre una mesa dentro de una cadena de tareas más larga que incluye abrir nevera o cajón, navegar y cerrar.

La relevancia del artefacto reside en su enfoque de composición: en lugar de un único modelo monolítico, se encadenan políticas especializadas por habilidad con un planificador externo (Qwen3.5-9B) que elige el siguiente paso de un menú y un juez de resultados basado en imagen. Los pesos publicados cubren únicamente las habilidades de pick y place; la navegación y las acciones de abrir y cerrar provienen de políticas RL ya publicadas por MS-HAB, y el reinicio de brazo es una primitiva scripted.

El repositorio ocupa 18,8 GB y contiene checkpoints en formato safetensors bajo la librería LeRobot. No se especifican el número de parámetros, la longitud de contexto ni los idiomas soportados en la información disponible. La licencia es BSD 3-Clause con copyright de NVIDIA Corporation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (modelo visión-lenguaje-acción de LeRobot) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD 3-Clause (Copyright (c) 2026, NVIDIA CORPORATION) |
| Formato de pesos | safetensors (bajo `<checkpoint>/pretrained_model`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 implementada en LeRobot, un VLA que combina percepción visual (cámara RGB de cabeza, imagen de profundidad de cabeza y cámara RGB de muñeca) con propriocepción (posiciones articulares, pinza, pan y tilt de cabeza) para producir acciones. La política no recibe pose de objeto ni de objetivo; debe inferir la tarea a partir de las observaciones. El espacio de acciones sigue el controlador `pd_joint_delta_pos` de Fetch en MS-HAB con 13 dimensiones: 7 de brazo, pinza, pan y tilt de cabeza, torso y base.

El entrenamiento se realizó desde cero sobre demostraciones de simulador, con batch 64 y recorte de los primeros 15 fotogramas de cada demostración (corresponden al alcance y agarre a velocidad completa del profesor, que la política no debe imitar). El checkpoint de pick se entrenó 70K pasos con demostraciones de SetTable, demostraciones reproducidas desde estados de inicio de pick dentro de la cadena completa y demostraciones desde estados de reintento tras fallo y reinicio de brazo. El checkpoint de place se entrenó 50K pasos con demostraciones de place y desde estados de inicio de cadena. No se menciona RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Manipulación pick-and-place: agarre de manzana o cuenco y colocación sobre la mesa del objetivo.
- Percepción multimodal: RGB de cabeza, profundidad de cabeza y RGB de muñeca, más propriocepción.
- Ejecución de subtareas dentro de una cadena más larga (abrir, navegar, pick, place, cerrar) coordinada por un planificador externo.
- Recuperación de fallos: la política de pick se beneficia de datos de reintento, elevando la tasa de éxito en segundos intentos del 15 % al 20 %.
- Integración con un juez de resultados basado en imagen que valida las colocaciones.
- No soporta tool calling, function calling ni razonamiento multi-paso autónomo: la planificación recae en Qwen3.5-9B externo.
- No se documentan capacidades multilingües ni modo thinking.

## Casos de uso

- Evaluación de benchmarks de manipulación: usar los checkpoints como línea base reproducible para la tarea SetTable de MS-HAB en ManiSkill3, comparando tasas de éxito por subtarea.
- Investigación en composición de habilidades: estudiar cómo el encadenamiento de políticas especializadas con un planificador externo afecta la tasa de éxito global (0,94 objetos por cadena de dos).
- Desarrollo de pipelines VLA: integrar las políticas en flujos LeRobot para experimentar con percepción multimodal (RGB + profundidad + propriocepción) en tareas de pick-and-place.
- Estudio de recuperación ante fallos: analizar el efecto de datos de reintento en la robustez de la política de pick (67 % primer intento, 20 % segundo, 8 % tercero).
- Prototipado de jueces de resultado: reutilizar el juez de imagen que acepta el 89 % de las colocaciones y comparar con la confirmación del simulador (71 %).
- Docencia e investigación en robótica simulada: reproducir el experimento completo con el código de github.com/edge-inference/partnr-maniskill y el vídeo de demostración.
- Análisis de brecha sim-to-real potencial: aunque no se documenta transferencia a hardware real, los checkpoints sirven como punto de partida para estudiar la generalización fuera del simulador.

## Benchmarks y rendimiento

Resultados publicados en la model card (tasas de éxito sobre 200 episodios por celda, dos pasos ejecutados por predicción, éxito `zone` para place):

| Habilidad | Checkpoint | Val manzana / cuenco | Train manzana / cuenco | Chain starts manzana / cuenco |
|---|---|---|---|---|
| pick | `pi05_pick_trim15_dp_mix3sc/final` | 59,5 / 54,0 | 38,0 / 53,5 | 45,0 / 77,5 |
| place | `pi05_place_trim15_p_mixsc/final` | 78,5 / 77,5 | 81,5 / 82,0 | 49,0 / 70,0 |

Resultados en cadena completa (500 planes retenidos, planificador + juez, reinicio scripted, un robot, 18-11-2026):

| Métrica | Valor |
|---|---|
| Objetos colocados por cadena de dos | 0,94 |
| Cadenas con al menos un objeto | 66,8 % |
| Cadenas con ambos objetos | 27,6 % |
| Éxito de pick en primer intento | 67 % |
| Éxito de pick en segundo intento | 20 % |
| Éxito de pick en tercer intento | 8 % |
| Place aceptado por el juez | 89 % |
| Place confirmado por el simulador | 71 % |

Con el checkpoint de pick anterior (mezcla de datos bidireccional) los mismos planes dieron 0,86 objetos por cadena.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parámetros ni cuantizaciones).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (`PI05Policy.from_pretrained`), entorno ManiSkill3 con wrappers de MS-HAB; no se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 18,8 GB (pesos safetensors, sin estado del optimizador).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoHab SetTable skills (pi0.5) | no disponible | no disponible | Pick-and-place SetTable en MS-HAB | BSD 3-Clause | Hugging Face |
| Políticas RL de MS-HAB (navigate/open/close) | no disponible | no disponible | Navegación y apertura/cierre en MS-HAB | no disponible | Publicadas por MS-HAB |
| pi0.5 base de LeRobot | no disponible | no disponible | VLA general | no disponible | LeRobot |

No se dispone de datos de benchmarks comparativos con otros modelos VLA en la información proporcionada.

## Limitaciones y advertencias

- Los pesos cubren solo pick y place; navegación, apertura y cierre dependen de políticas RL externas de MS-HAB y el reinicio de brazo es scripted.
- Solo se cubre la variante de un robot; la variante de dos robots del benchmark no está soportada.
- El juez de resultados acepta aproximadamente una de cada cinco colocaciones que el simulador rechaza (objeto fuera de la mesa o presupuesto de fuerza excedido).
- La tasa de éxito en cadena completa es modesta: 27,6 % de cadenas con ambos objetos y 0,94 objetos por cadena de dos.
- El éxito de pick decae fuertemente en reintentos (67 % → 20 % → 8 %).
- Entrenado únicamente con demostraciones de simulador; no se documenta validación en hardware real ni transferencia sim-to-real.
- No se especifican sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no es de lenguaje natural.
- La licencia BSD 3-Clause permite uso comercial con atribución a NVIDIA Corporation, pero conviene revisar las licencias de las políticas RL de MS-HAB y del planificador Qwen3.5-9B usadas en la cadena.
- Los pesos se publican sin estado del optimizador, lo que limita la reanudación de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/edge-inference/cohab-partnr
- Código, wrappers de entorno y benchmark de cadena: https://github.com/edge-inference/partnr-maniskill
- Vídeo de demostración: `replay.mp4` en el repositorio de Hugging Face (grabado el 15-11-2026, plan de tarea 55, 1.179 pasos)
- LeRobot: no disponible en la información proporcionada
- MS-HAB: no disponible en la información proporcionada
- ManiSkill3: no disponible en la información proporcionada

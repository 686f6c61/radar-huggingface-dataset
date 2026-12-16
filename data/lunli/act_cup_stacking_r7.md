# LunLi/act_cup_stacking_r7

## Resumen

`LunLi/act_cup_stacking_r7` es un checkpoint de política robótica basada en ACT (Action Chunking Transformer) entrenado con LeRobot 0.4.4 para la tarea de apilamiento de vasos (cup stacking) en simulación Isaac Sim 5.1 / Isaac Lab / LeIsaac, sobre un brazo Franka con cámara frontal y de muñeca y estado articular de 9 dimensiones. Lo publica el usuario LunLi como entrega final de un proyecto de curso de physical AI.

El modelo no es un LLM: es una política de imitación que mapea observaciones (imágenes y estado articular) a secuencias de acciones articulares, con un horizonte de chunk de 100 pasos y un backbone ResNet-18. Cuenta con 51.673.736 parámetros y un repo de 0,2 GB en formato safetensors.

Su relevancia es acotada pero concreta: documenta una cadena de fine-tuning iterativa (act_r3 → act_r3s → act_r4 → act_r6 → act_r7) con aumento de datos por frames obsoletos y evalúa robustez frente a desplazamientos de los vasos hasta ±30 cm y variaciones de iluminación, lo que lo convierte en un caso reproducible de ingeniería de políticas ACT en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet-18, chunk de 100 pasos |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,2 GB, librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer de chunking de acciones: codifica observaciones visuales con ResNet-18, las combina con el estado articular (9-D) y decodifica un chunk de 100 acciones. El checkpoint raíz ejecuta con ensamblado temporal (`n_action_steps=1`, `temporal_ensemble_coeff=0.01`), que es el modo enviado; la carpeta `h20/config.json` contiene los mismos pesos replanificando cada 20 pasos sin ensamblado.

La cadena de entrenamiento parte de act_r3 y pasa por act_r3s, act_r4 y act_r6 (778 episodios) hasta act_r7, que es act_r6 afinado 10.000 pasos sobre el dataset `LunLi/cup_stacking_r7` (1.185 episodios guionizados con vasos hasta ±27 cm respecto a la pose nominal) con aumento de frames obsoletos. El entorno es Isaac Sim 5.1 con Isaac Lab y LeIsaac, brazo Franka único, cámara frontal y de muñeca.

## Capacidades

- Generación de acciones articulares para el brazo Franka en la tarea de apilamiento de vasos en simulación.
- Política de imitación con chunking de 100 pasos y ensamblado temporal de acciones.
- Robustez frente a desplazamientos de los vasos hasta ±30 cm respecto a la pose nominal (con degradación progresiva).
- Robustez frente a variaciones de iluminación (intensidad 1000-11000, temperatura de color 2000-8000 K).
- Dos modos de ejecución: ensamblado temporal (`n_action_steps=1`) y replanificación cada 20 pasos (`n_action_steps=20`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües: es una política robótica especializada.

## Casos de uso

- Evaluación de políticas ACT en simulación: el checkpoint sirve como referencia reproducible para comparar configuraciones de ensamblado temporal frente a replanificación cada 20 pasos en la tarea de cup stacking.
- Estudio de robustez a perturbaciones de posición: los resultados a ±20, ±24 y ±30 cm permiten analizar la degradación de la política y diseñar aumentos de datos dirigidos.
- Estudio de robustez a condiciones de iluminación: el resultado de 95/100 con intensidad 1000-11000 y temperatura 2000-8000 K sirve como línea base para evaluar sensibilidad visual del backbone ResNet-18.
- Docencia y proyectos de physical AI: el repo incluye scripts de rollout (`scripts/rollout.py`) y entorno (`scripts/sim_env.sh`) que permiten reproducir la evaluación con semillas fijas.
- Depuración de artefactos de evaluación: el problema conocido del primer episodio perdido (dos frames pre-reset con peso máximo en el ensamblado temporal) es un caso práctico para estudiar cómo el ensamblado temporal amplifica errores de arranque.
- Base para fine-tuning en tareas de manipulación similares: los 51,7 M de parámetros y el formato safetensors permiten reutilizar los pesos como inicialización en tareas de apilamiento o colocación con brazo Franka.

## Benchmarks y rendimiento

Resultados publicados en la model card (script oficial `scripts/rollout.py` tras la corrección de damping-10 del TA; tests de estrés con semilla 101, 100 episodios cada uno):

| Test | act_r7 (TE) | act_r6 (TE) |
|---|---|---|
| Evaluación pública, semillas 42 y 1-5 (300 episodios) | 294/300 | 297/300 |
| Vasos ±20 cm | 93/100 | 90/100 |
| Vasos ±24 cm | 71/100 | 53/100 |
| Vasos ±30 cm | 46/100 | 19/100 |
| Vasos ±18 cm + intensidad 1000-11000, temperatura 2000-8000 K | 95/100 | 95/100 |

El modo `h20` (replanificación cada 20 pasos) obtiene 50/100 a ±24 cm, por debajo del modo con ensamblado temporal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y repo de 0,2 GB, el peso de los pesos es de decenas a cientos de MB, pero el coste dominante es el renderizado de Isaac Sim (cámaras frontal y de muñeca).
- GPU recomendadas: no disponible; el entorno Isaac Sim 5.1 / Isaac Lab requiere GPU con soporte RTX, y el rollout se ejecuta con `--device=cuda`.
- Cabe en GPU consumer: previsiblemente sí para la política, pero el simulador Isaac Sim impone requisitos de GPU RTX; no se especifican modelos concretos.
- Opciones de despliegue: LeRobot 0.4.4 con `scripts/rollout.py` sobre Isaac Sim / Isaac Lab / LeIsaac; descarga con `hf download LunLi/act_cup_stacking_r7 --local-dir outputs/hf/act_r7`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LunLi/act_cup_stacking_r7 | 51.673.736 | no aplica | 294/300 eval pública; 71/100 a ±24 cm | no disponible | Hugging Face (0 descargas, 0 likes) |
| act_r6 (checkpoint previo de la misma cadena) | no disponible | no aplica | 297/300 eval pública; 53/100 a ±24 cm | no disponible | referenciado en la model card |
| Otras políticas ACT de LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de políticas ACT comparables en la información proporcionada.

## Limitaciones y advertencias

- El primer episodio tras arrancar el proceso de rollout suele perderse: el primer reset muestra la escena pre-reset durante dos frames y el ensamblado temporal da a ese primer chunk el peso máximo. Los 6 fallos públicos son todos del episodio 0; del episodio 1 en adelante es 294/294. El modo `h20` no tiene este problema pero rinde peor lejos de la pose nominal (50/100 a ±24 cm).
- La evaluación pública de act_r7 (294/300) es ligeramente inferior a la de act_r6 (297/300); la mejora de act_r7 se concentra en robustez a desplazamientos (±24 cm: 71 frente a 53; ±30 cm: 46 frente a 19).
- El rendimiento cae de forma marcada lejos de la pose nominal: 46/100 a ±30 cm.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Entrenado y evaluado únicamente en simulación (Isaac Sim 5.1 / Isaac Lab / LeIsaac) con brazo Franka, cámara frontal y de muñeca y estado articular de 9-D; no hay evidencia de transferencia a robot real.
- Especializado en una única tarea (cup stacking); no es un modelo generalista.
- Repo con 0 descargas y 0 likes: sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LunLi/act_cup_stacking_r7
- Dataset: https://huggingface.co/datasets/LunLi/cup_stacking_r7
- Código: https://github.com/LiLOUIS0803/physical-ai26-course-project (rama `cup-stacking`)

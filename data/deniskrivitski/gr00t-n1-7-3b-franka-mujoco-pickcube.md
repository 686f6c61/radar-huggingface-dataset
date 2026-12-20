# deniskrivitski/GR00T-N1.7-3B-Franka-MuJoCo-PickCube

## Resumen

GR00T-N1.7-3B-Franka-MuJoCo-PickCube es un ajuste fino (post-training) del modelo vision-language-action (VLA) `nvidia/GR00T-N1.7-3B` de NVIDIA, realizado por el usuario deniskrivitski. El modelo ha sido entrenado con 100 demostraciones generadas por script en un entorno simulado de MuJoCo, sobre un brazo Franka Panda equipado con pinza Robotiq 2F-85, para la tarea de recoger un cubo rojo entre tres objetos distractores.

El modelo recibe como entrada una cámara exterior, una cámara de muñeca y la instrucción textual "pick up the red cube", y produce como salida objetivos de posición articular. Sobre 300 escenas de evaluación no vistas, consigue levantar el cubo en el 35,3 % de los ensayos (IC 95 %: 29,9–41,0 %), frente al 2,7 % del modelo base sin ajuste, lo que demuestra que el post-training sobre un conjunto reducido de demostraciones mejora sustancialmente la tarea.

Es relevante porque documenta de forma exhaustiva y reproducible el proceso de adaptación de un VLA generalista a una tarea concreta de manipulación, incluyendo análisis de fallos, intervalos de confianza y publicación de todos los rollouts. No obstante, el propio autor advierte que el modelo es exclusivamente de simulación y no ha sido validado en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en GR00T N1.7 (detalles internos no disponibles) |
| Parametros totales | 3.144.016.000 (aproximadamente 3,14 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción de texto en inglés) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un modelo vision-language-action de NVIDIA orientado a robótica. La arquitectura interna concreta (tipo de transformer, mecanismo de atención, componentes de visión y lenguaje) no está detallada en la información disponible. El modelo procesa dos flujos de imagen (cámara exterior y cámara de muñeca) junto con una instrucción textual, y genera acciones como objetivos de posición articular a 15 Hz de frecuencia de control.

El ajuste fino se realizó sobre 100 episodios de demostración generados por script en MuJoCo, con el brazo Franka Panda y la pinza Robotiq 2F-85. Las demostraciones cubren posiciones del cubo en x ∈ [0, 0,19] m; no hay demostraciones más allá de 0,19 m porque el demostrador falló en los 40 diseños que muestreó por encima de 0,20 m y los episodios fallidos se descartaron. No se dispone de información sobre número de tokens, composición del dataset, ni si se empleó RLHF o DPO. El checkpoint publicado (`main`) corresponde al paso 10000 del entrenamiento; la pérdida de entrenamiento descendió de 0,011 a 0,006 entre los pasos 6000 y 10000 sin mejora en la tasa de éxito.

## Capacidades

- Generación de acciones de manipulación robótica (objetivos de posición articular) a partir de observaciones visuales y una instrucción textual.
- Procesamiento de entrada multimodal: dos cámaras (exterior y de muñeca) más instrucción de texto.
- Control de un brazo Franka Panda con pinza Robotiq 2F-85 en simulación MuJoCo.
- Ejecución de la tarea específica "pick up the red cube" entre tres distractores.
- Planificación en bucle cerrado: cada inferencia devuelve 40 pasos y se ejecutan los 28 primeros antes de replanificar, con hasta 20 inferencias por episodio.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales como thinking o visión generalista fuera de la tarea entrenada.

## Casos de uso

- Investigación en aprendizaje por imitación: el modelo sirve como caso de estudio reproducible para evaluar cómo el post-training de un VLA generalista con pocas demostraciones (100 episodios) mejora una tarea concreta, pasando del 2,7 % al 35,3 % de éxito.
- Benchmark de políticas robóticas en simulación: permite comparar checkpoints (6000, 8000, 10000) y analizar la relación entre pérdida de entrenamiento y tasa de éxito en tareas de pick-and-place.
- Desarrollo de pipelines de evaluación en robótica: el protocolo publicado (semillas de escena, bucle de control a 15 Hz, criterio de éxito basado en altura del cubo) puede reutilizarse como plantilla para evaluar otros modelos VLA en MuJoCo.
- Estudio de modos de fallo en manipulación: el análisis detallado de errores de alcance (sobrealcance de 2 cm en cubos cercanos, subalcance de 3 cm en lejanos) y de ausencia de recuperación permite diseñar estrategias de mejora como demostraciones con reintentos.
- Generación de datos sintéticos de evaluación: los rollouts publicados en `deniskrivitski/groot-eval-rollouts` (vídeos y resultados de 300 ensayos por modelo) pueden usarse para entrenar modelos de detección de fallos o para validar métricas de éxito.
- Prototipado de tareas de pick-and-place antes de transferir a robot físico: aunque el modelo no está validado en hardware real, puede emplearse como punto de partida para estudiar la brecha sim-to-real en entornos controlados.

## Benchmarks y rendimiento

Evaluación sobre 300 escenas no vistas (semillas 5000–5299), con intervalo de confianza exacto de Clopper–Pearson:

| Modelo | Cubo levantado | IC 95 % | Sin contacto | Contacto sin agarre | Agarrado sin levantar |
|---|---|---|---|---|---|
| zero-shot `nvidia/GR00T-N1.7-3B` | 8 / 300 (2,7 %) | 1,2–5,2 % | 89 | 164 | 39 |
| `checkpoint-6000` | 113 / 300 (37,7 %) | 32,2–43,4 % | 82 | 93 | 12 |
| `checkpoint-8000` | 107 / 300 (35,7 %) | 30,2–41,4 % | 86 | 88 | 19 |
| `checkpoint-10000` (`main`) | 106 / 300 (35,3 %) | 29,9–41,0 % | 82 | 95 | 17 |

Rendimiento por distancia del cubo (coordenada x en el marco de la mesa):

| Cubo x | Episodios de entrenamiento | zero-shot | 6000 | 8000 | 10000 |
|---|---|---|---|---|---|
| 0–0,05 m (más cercano) | 29 | 0 / 49 | 17 / 49 | 18 / 49 | 18 / 49 |
| 0,05–0,10 m | 28 | 0 / 80 | 45 / 80 | 42 / 80 | 38 / 80 |
| 0,10–0,15 m | 28 | 1 / 59 | 39 / 59 | 37 / 59 | 37 / 59 |
| 0,15–0,20 m | 15 | 2 / 49 | 9 / 49 | 10 / 49 | 13 / 49 |
| 0,20–0,25 m (más lejano) | 0 | 5 / 63 | 3 / 63 | 0 / 63 | 0 / 63 |

Los tres checkpoints no difieren estadísticamente entre sí (McNemar emparejado, p ≥ 0,36). La escena determina el resultado: 83 escenas son resueltas por los tres checkpoints y 168 por ninguno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 43,6 GB, lo que sugiere pesos en precisión alta (probablemente bf16/fp32) y posibles artefactos adicionales. Con cuantización a 8 bits podría estimarse en torno a 3–4 GB, pero no hay datos publicados.
- GPU utilizadas en la evaluación: NVIDIA L4 (latencia media de inferencia de 0,17 s), L40S (ensayos 1–100 de checkpoint-10000) y T4 (ensayos 1–2 de zero-shot).
- Cabe en GPU de consumo: no confirmado; el tamaño de parámetros (3,14 mil millones) es compatible con GPUs como RTX 3090 o RTX 4090 en cuantización, pero no hay validación publicada.
- Opciones de despliegue: el modelo usa la librería `lerobot`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El script de evaluación `evaluate.py` está disponible en el repositorio de GitHub.
- Latencia y throughput: latencia media de inferencia de 0,17 s en L4; control a 15 Hz; cada inferencia devuelve 40 pasos y se ejecutan 28 antes de replanificar; máximo de 20 inferencias (37 s) por episodio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `deniskrivitski/GR00T-N1.7-3B-Franka-MuJoCo-PickCube` | 3,14 mil millones | no disponible | 35,3 % de éxito en 300 escenas | nvidia-open-model-license | Hugging Face (2 descargas) |
| `nvidia/GR00T-N1.7-3B` (base, zero-shot) | 3,14 mil millones (modelo base) | no disponible | 2,7 % de éxito en las mismas 300 escenas | nvidia-open-model-license | Hugging Face |
| Otros VLA comparables (p. ej. RT-2, OpenVLA) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base `nvidia/GR00T-N1.7-3B`, que obtiene un 2,7 % de éxito frente al 35,3 % del ajuste fino. No se han proporcionado datos de otros modelos VLA para comparar en la misma tarea.

## Limitaciones y advertencias

- Exclusivamente simulación: el modelo nunca ha ejecutado en un robot físico y nada sobre él está validado para seguridad en robots reales. Fue entrenado y evaluado en una única escena de MuJoCo y una única tarea.
- Sesgo de escena: el resultado depende fuertemente de la escena; 168 de 300 escenas no son resueltas por ninguno de los checkpoints.
- Error de alcance de 2–3 cm sin recuperación: en cubos cercanos sobrealcanza unos 2 cm y en lejanos subalcanza unos 3 cm; los agarres exitosos terminan dentro de 1,5 cm. No existe reintento: en 320 de 326 éxitos el agarre ocurre en la tercera inferencia, y en todos los fallos la pinza ya se ha cerrado.
- Ausencia de demostraciones más allá de x = 0,19 m: el demostrador falló en los 40 diseños por encima de 0,20 m y los episodios fallidos se descartaron; la política no levanta casi nada en esa zona (0/63 en checkpoint-10000), lo que supone un tercio de todos los fallos.
- Fallo de objeto equivocado: cuando el cubo está fuera de alcance, la política a veces agarra un distractor cercano (5–7 ensayos por checkpoint).
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto; el riesgo equivalente es la generación de acciones incorrectas o no recuperables.
- Restricciones de licencia: `nvidia-open-model-license`; deben revisarse los términos del enlace oficial para uso comercial y redistribución.
- Caveat para producción: el modelo no está listo para desplegar en producción física; cualquier uso debe limitarse a investigación en simulación o como punto de partida para validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deniskrivitski/GR00T-N1.7-3B-Franka-MuJoCo-PickCube
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/deniskrivitski/franka-mujoco-pick-red-cube
- Dataset de rollouts de evaluación: https://huggingface.co/datasets/deniskrivitski/groot-eval-rollouts
- Repositorio de código y análisis: https://github.com/deniskr/groot-mujoco-franka
- Conclusiones de evaluación: https://github.com/deniskr/groot-mujoco-franka/blob/training/docs/evaluation-conclusions.md
- Script de evaluación: https://github.com/deniskr/groot-mujoco-franka/blob/training/evaluate.py
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

# Louis1283/stretch4-smolvla-450m-s2-place

## Resumen

Stretch 4 SmolVLA-450M (Skill 2, `place_counter`) es una política de visión-lenguaje-acción (VLA) de 450 millones de parámetros, afinada a partir de SmolVLA base y desarrollada por el usuario Louis1283. Su cometido es específico: transportar un objeto y colocarlo en posición vertical sobre una encimera en el simulador MuJoCo, controlando un robot Hello Robot Stretch 4.

El modelo sigue el enfoque de flow matching propio de la familia SmolVLA y se distribuye dentro del ecosistema LeRobot como repositorio de safetensors de 6,0 GB. Incorpora dos checkpoints recomendados: uno entrenado sobre un entorno sin puerta (`DirectBottleEnv`) y otro adaptado a escenas con puerta articulada. Se publica bajo licencia Apache-2.0 y está orientado a investigación en robótica y a la replicación de experimentos de manipulación jerárquica.

Su relevancia radica en que demuestra que un VLA de tamaño moderado (450M) puede resolver tareas de colocación de precisión subcentimétrica con 240 demostraciones canónicas, y en que la metodología de habilidades encadenadas (Skill 1 -> Skill 2) y de adaptación por renderizado de puerta está abierta en un repositorio público.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA con flow matching (familia LeRobot) |
| Parámetros totales | 450M (según nombre del modelo) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (recomienda pesos maestros en fp32 bajo autocast bf16) |
| Idiomas soportados | No disponible (los idiomas de la model card no están declarados; el modelo no es de lenguaje general) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repositorio LeRobot) |

## Arquitectura y entrenamiento

El modelo es un afinado de SmolVLA (450M), un VLA que combina codificadores visuales y de lenguaje con una cabeza de acción entrenada mediante flow matching para generar trayectorias continuas de control. No se ha publicado en la información disponible la composición detallada del dataset más allá de las demostraciones canónicas. Se entrenó sobre 240 demostraciones canónicas de un solo manifold con parámetros de colocación concretos (`placement_ext=0.28`, liberación de 0,495 de anchura, retracción de -0,16 m), con inicios alineados con Skill 1 y recuperaciones intermedias y sobre encimera.

El checkpoint v2 (`step_004500_ema`) se entrenó en el entorno sin puerta `DirectBottleEnv`. El segundo checkpoint (`step_002000_ema`) se obtuvo afinando 2.000 pasos adicionales sobre escenas renderizadas con puerta articulada (`qpos[24] en [84, 93] grados`, paridad de píxel `abs_diff = 0.000`). En inferencia se recomienda planificación cada 5 pasos (`replan = 5`) a 4 Hz, combinada con una guarda de fatiga motora de la articulación `s10[6:10]` a 20 Hz.

## Capacidades

- Generación de acciones de manipulación (transporte y colocación vertical) para un robot Stretch 4 en MuJoCo.
- Política dedicada a una sola habilidad (Skill 2, `place_counter`) dentro de una cadena jerárquica S1 -> S2.
- Colocación de precisión: desplazamientos objetivo de 4,1–10,2 mm y desviación de verticalidad de 0,0006–0,0009 grados en rollouts encadenados de 4 habilidades (`chain4`).
- Soporte de recuperaciones a mitad de tarea y recuperaciones sobre encimera.
- Adaptación a variantes de entorno (puerta sin bisagra y con bisagra).
- Guarda de seguridad de fatiga motora mediante la señal `s10[6:10]` a 20 Hz.
- No se declaran capacidades de tool calling, agentes textuales, multilingüismo general ni visión-a-lenguaje conversacional.

## Casos de uso

- Investigación en robótica de manipulación: replicar el experimento de colocación de Skill 2 sobre Stretch 4 en MuJoCo usando los checkpoints y el repositorio público de código y benchmarks.
- Evaluación de políticas VLA en entornos simulados: usar `DirectBottleEnv` y las escenas con puerta articulada para medir precisión de colocación (MAE de 10 pasos) y tasa de éxito end-to-end.
- Benchmarking de cadenas multi-habilidad: integrar el modelo como Skill 2 en un pipeline S1 -> S2 y comparar con alternativas VLA equivalentes en `dev15`.
- Desarrollo de sistemas de recuperación de errores: aprovechar las recuperaciones a mitad y sobre encimera para estudiar robustez ante fallos parciales de agarre o transporte.
- Investigación en control seguro con señales propioceptivas: explorar el uso de la guarda de fatiga motora (`--onboard-strain-guard`) como mecanismo de seguridad en producción simulada.
- Enseñanza y divulgación de VLA con flow matching: servir como ejemplo pequeño (450M) y abierto (Apache-2.0) para estudiar cómo un modelo de este tamaño resuelve tareas de colocación de precisión subcentimétrica.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| `val_mae10` (checkpoint v2, step_004500_ema) | 0,00562 |
| Éxito end-to-end S1 -> S2 en `dev15` (v2) | 11/15 (73,3%) |
| Éxito por variante (v2) | Middle 5/5 (100%), Lower 3/5, Upper 3/5 |
| Fuerza de fixture en los 11 aciertos | 0,000 Ns |
| `val_mae10` (checkpoint con puerta, step_002000_ema) | 0,00573 |
| `align_lower` (checkpoint con puerta) | 0,00485 |
| `release_withdraw` (checkpoint con puerta) | 0,00283 |
| Offset objetivo en `chain4` (4 habilidades) | 4,1–10,2 mm |
| Desviación de verticalidad en `chain4` | 0,0006–0,0009 grados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros de LLM) en la información disponible; las métricas anteriores son específicas de la tarea robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información publicada; el repositorio ocupa 6,0 GB y se recomienda mantener los pesos maestros en fp32 bajo autocast bf16, lo que sugiere un requisito de memoria superior a los ~2 GB de un modelo bf16 puro.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; dado el tamaño del repositorio (6,0 GB) y el uso de fp32/bf16, sería presumiblemente viable en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: LeRobot (`lerobot` como librería) y el pipeline de evaluación del repositorio `louisyeung1283/stretch4-hierarchical-vla` (`pipeline/s2_eval_cloud.py --onboard-strain-guard`). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un VLA.
- Latencia y throughput estimados: no disponible. Se documenta una re-planificación a 4 Hz (`replan = 5`) y una guarda propioceptiva a 20 Hz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stretch 4 SmolVLA-450M (este modelo) | 450M | No disponible | Apache-2.0 | Hugging Face (LeRobot) |
| SmolVLA base (`lerobot/smolvla_base`) | 450M (según nombre) | No disponible | No disponible en la información proporcionada | Hugging Face (LeRobot) |
| Otros VLA de tamaño comparable | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables adicionales en la información proporcionada; la única referencia directa es SmolVLA base, del que este modelo es un afinado especializado.

## Limitaciones y advertencias

- El modelo es específico de una sola habilidad (`place_counter`) y de un robot concreto (Hello Robot Stretch 4) en MuJoCo; no es un modelo de propósito general.
- Los entrenamientos se hicieron con 240 demostraciones canónicas y parámetros de colocación fijos (`placement_ext=0.28`, liberación de 0,495, retracción de -0,16 m); el rendimiento fuera de esas condiciones no está documentado.
- En `dev15` la tasa de éxito es del 73,3% (11/15), con fallos documentados en las variantes Lower y Upper (3/5 cada una); no hay datos sobre generalización a objetos o escenas no vistas.
- El checkpoint v2 se entrenó en un entorno sin puerta; la versión con puerta requiere el afinado de 2.000 pasos sobre escenas renderizadas con puerta articulada.
- La evaluación es exclusivamente en simulación (MuJoCo); no se han publicado resultados en robot físico.
- No se declaran idiomas soportados ni capacidades de lenguaje general, por lo que no debe usarse como modelo de texto.
- Licencia Apache-2.0: uso comercial permitido, con las condiciones estándar de la licencia. No se mencionan restricciones adicionales.
- El repositorio no tiene descargas ni likes (0/0), lo que indica que es una publicación reciente sin validación independiente por parte de la comunidad.
- No se especifican requisitos de hardware oficiales ni cuantizaciones validadas; el autor insiste en mantener fp32 bajo bf16 autocast, lo que puede complicar el despliegue en entornos con VRAM limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Louis1283/stretch4-smolvla-450m-s2-place
- SmolVLA base: https://huggingface.co/lerobot/smolvla_base
- Repositorio de código, arquitectura y benchmarks: https://github.com/louisyeung1283/stretch4-hierarchical-vla
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.

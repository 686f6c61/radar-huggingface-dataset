# Dongkkka/k1-white-shelf-xr1-head-95ep-100k

## Resumen

XR-1 para la tarea de manipulación de cartón en la estantería blanca del robot ROBOTIS K1 es una política de control robótico (vision-language-action) afinada a partir del modelo base Xiaomi-Robotics-1-5B de Xiaomi Robotics. El autor, Dongkkka, ha entrenado el modelo sobre 95 demostraciones fijas en el simulador MuJoCo en las que el robot K1 se aproxima a una estantería blanca baja, se alinea con un cartón, lo agarra con ambas manos, lo deposita dentro de un contorno verde sobre una mesa y regresa a la posición inicial. El conjunto de entrenamiento cubre 95 posiciones laterales del cartón, de −67 a +27 cm en incrementos de 1 cm, con 184.530 observaciones sincronizadas a 25 Hz.

La política recibe una imagen RGB de la cámara de la cabeza de 640 × 480 píxeles, los 23 ángulos articulares actuales en radianes y la instrucción de la tarea, y predice un bloque de 30 × 23 objetivos de posición articular absoluta en radianes a 25 Hz. El modelo combina 675.250.688 parámetros entrenables en FP32 con los parámetros de visión-lenguaje congelados del XR-1 5B base, lo que lo convierte en un ejemplo de adaptación de bajo coste de un VLA grande a una tarea concreta de manipulación bimanual.

Es relevante porque muestra cómo un modelo base de robótica de 5B parámetros puede especializarse en una tarea concreta con un conjunto de demostraciones relativamente pequeño (95 episodios) y un número moderado de parámetros entrenables, manteniendo el backbone de visión-lenguaje congelado. La licencia Apache 2.0 facilita su reutilización y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en Xiaomi-Robotics-1-5B, con cabeza de política para predicción de acciones |
| Parametros totales | 675.250.688 parámetros entrenables (en FP32); el total con el backbone congelado no se especifica |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP32) |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan en inglés en el ejemplo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) + model_states.pt del base |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño XR-1 de Xiaomi Robotics, un modelo vision-language-action que combina un backbone de visión-lenguaje (Qwen3-VL, según la revisión del procesador referenciada en `config.json`) con una cabeza de política que produce acciones motoras. En esta ficha, los parámetros del backbone de visión-lenguaje permanecen congelados y solo se entrenan 675.250.688 parámetros, que se cargan desde `model.safetensors` y se combinan con el estado del modelo base (`model_states.pt`) en tiempo de carga. La política predice bloques de 30 pasos × 23 articulaciones de objetivos de posición absoluta en radianes a 25 Hz.

El entrenamiento se realizó durante 100.000 pasos de optimizador desde la inicialización oficial de XR-1, sobre 95 demostraciones fijas en MuJoCo con 184.530 observaciones sincronizadas a 25 Hz. Las demostraciones cubren 95 posiciones laterales del cartón de −67 a +27 cm en incrementos de 1 cm. La instrucción de entrenamiento fue una frase larga en inglés que describe el recorrido completo: caminar desde el pasillo de la mesa de comedor hasta el cartón en el armario blanco bajo, levantarlo con ambas manos, llevarlo de vuelta rodeando las sillas y soltarlo dentro del contorno verde de la mesa, y volver vacío a la posición inicial. No se especifica si hubo RLHF, DPO u otras fases de alineación.

## Capacidades

- Control robótico de manipulación bimanual: agarre de un cartón con ambas manos y colocación en una posición objetivo.
- Navegación y locomoción: el robot se desplaza desde una posición inicial hasta la estantería y regresa.
- Percepción visual monocámara: procesa una imagen RGB de cabeza de 640 × 480 para localizar el cartón y el contorno verde.
- Fusión de estado propioceptivo: integra los 23 ángulos articulares actuales en radianes.
- Condicionamiento por instrucción en lenguaje natural: la política recibe una instrucción de tarea textual.
- Predicción de trayectorias de acción en bloque: genera 30 pasos × 23 articulaciones de objetivos absolutos a 25 Hz.
- Generalización posicional limitada: entrenado sobre 95 posiciones laterales del cartón en un rango de 94 cm.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento explícito.

## Casos de uso

- Automatización de picking y placing en almacén simulado: la política puede recoger un cartón de una estantería baja y depositarlo en una zona marcada, adecuada para prototipos de logística en MuJoCo antes de trasladar la política a un robot físico.
- Investigación en manipulación bimanual: sirve como referencia para estudiar agarres con dos manos y coordinación de las 23 articulaciones del K1 en tareas de carga y descarga.
- Benchmark de adaptación de VLA: permite evaluar cuánto rendimiento se obtiene al congelar el backbone de visión-lenguaje y entrenar solo 675 M de parámetros sobre 95 demostraciones.
- Generación de datos sintéticos y aumento de dataset: la política entrenada puede usarse para generar trayectorias adicionales en MuJoCo que amplíen la cobertura posicional del cartón.
- Pruebas de robustez posicional: al cubrir de −67 a +27 cm en incrementos de 1 cm, permite medir la degradación de la política fuera de ese rango lateral.
- Educación y divulgación en robótica: el ejemplo de inferencia incluido en la model card facilita reproducir la tarea en un entorno CUDA con el fork fijado de XR-1.
- Validación de pipelines de simulación a realidad: la política puede servir como punto de partida para experimentos de transferencia sim-to-real en el robot ROBOTIS K1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los 675.250.688 parámetros entrenables en FP32 ocupan aproximadamente 2,7 GB; el backbone de visión-lenguaje congelado del XR-1 5B añade varios GB adicionales, por lo que se recomienda una GPU con al menos 16-24 GB de VRAM para cargar el modelo completo, aunque no se dispone de una cifra oficial.
- GPU recomendadas: no disponible de forma oficial; por el tamaño del backbone, se sugieren GPU de clase A100, H100 o RTX 4090 para inferencia cómoda.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB, aunque no está confirmado.
- Opciones de despliegue: el ejemplo oficial usa un entorno CUDA con el fork fijado de XR-1 (`xr1_inference.K1XR1`) y el procesador Qwen3-VL fijado; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no son adecuados para este tipo de política VLA.
- Latencia y throughput: no disponible; la política opera a 25 Hz según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dongkkka/k1-white-shelf-xr1-head-95ep-100k | 675 M entrenables + backbone XR-1 5B congelado | no disponible | Manipulación bimanual de cartón en K1 (MuJoCo) | Apache 2.0 | Hugging Face |
| XiaomiRobotics/Xiaomi-Robotics-1-5B (base) | 5B (aproximado por el nombre) | no disponible | VLA generalista de robótica | no disponible | Hugging Face |
| Otras políticas específicas de tarea para K1 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación MuJoCo: no hay evidencia de transferencia a un robot físico ROBOTIS K1.
- Cobertura posicional limitada: solo 95 posiciones laterales del cartón entre −67 y +27 cm; fuera de ese rango el comportamiento no está validado.
- Una sola tarea y una sola instrucción: la política está especializada en el recorrido descrito y no se ha evaluado en otras tareas o instrucciones.
- Dependencia de una cámara de cabeza concreta y de la clave `observation.images.head_rgb`, así como del orden de articulaciones definido en `normalization.json`.
- Requiere el fork fijado de XR-1 y la revisión concreta del procesador Qwen3-VL; cambios de versión pueden romper la compatibilidad.
- Riesgo de alucinación visual y de fallos de agarre en posiciones no vistas durante el entrenamiento.
- No se documentan sesgos demográficos ni lingüísticos, pero la instrucción de entrenamiento está en inglés y no se garantiza el comportamiento con instrucciones en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base XR-1 5B debe verificarse por separado en cuanto a sus términos.
- El repositorio tiene solo 23 descargas y 0 likes, por lo que no hay validación comunitaria del rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Dongkkka/k1-white-shelf-xr1-head-95ep-100k
- Modelo base XR-1 5B: https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-1-5B/tree/ee21d524b5c52ac961d941e1bc7d6d92836c3d5e
- Arquitectura XR-1: https://github.com/LocoManiLab/Xiaomi-Robotics-1/tree/8598deffcc560c4ca8aad616c82f925b248de8c1
- Procesador Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct

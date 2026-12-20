# lucazanett/pi05_plug_insertion_bs_low_01_no_tactile_no_force_swap20

## Resumen

`lucazanett/pi05_plug_insertion_bs_low_01_no_tactile_no_force_swap20` es un checkpoint de política robótica de tipo Vision-Language-Action (VLA), obtenido mediante ajuste fino de `lerobot/pi05_base` (π₀.₅ de Physical Intelligence) con la librería LeRobot. El modelo resuelve una tarea concreta de manipulación: "Pick up the charger and insert it in the middle socket" (coger el cargador e insertarlo en la toma central), sobre un robot `hrii_panda` con dos cámaras RGB.

La relevancia de este checkpoint es acotada y experimental: se trata de un ajuste fino de una sola tarea, con 100 episodios y 78 286 fotogramas de entrenamiento a 50 FPS, y sin resultados de evaluación publicados. El nombre del repositorio sugiere una variante sin entrada táctil ni de fuerza ("no_tactile_no_force") con un intercambio de configuración ("swap20"), pero la model card no documenta estos ejes de ablación.

El modelo base π₀.₅ es un VLA de Physical Intelligence orientado a generalización en entornos abiertos; la implementación en LeRobot está adaptada del repositorio OpenPI. Los pesos ocupan 9,4 GB en el Hub y suman 4 143 404 816 parámetros según los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) π₀.₅; implementación LeRobot adaptada de OpenPI; detalles internos de capas no disponibles |
| Parametros totales | 4 143 404 816 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de control robótico, no modelo de chat) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada multimodal visual y de estado; la instrucción de tarea es texto) |
| Licencia | gemma |
| Formato de pesos | safetensors (librería `lerobot`) |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | hrii_panda |
| Camaras | behind_rgb, wrist_rgb |
| Entradas | `observation.images.base_0_rgb` (3, 224, 224); `observation.images.left_wrist_0_rgb` (3, 224, 224); `observation.images.right_wrist_0_rgb` (3, 224, 224); `observation.state` (32,) |
| Salidas | `action` (10,) |
| Tamano del repositorio | 9,4 GB |
| Libreria | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo es una política VLA de la familia π₀.₅: consume observaciones visuales (tres vistas RGB de 224×224) y un vector de estado de 32 dimensiones, y produce un vector de acción de 10 dimensiones. La arquitectura interna (número de capas, mecanismo de atención, módulo de lenguaje) no está detallada en la información disponible; la model card solo indica que la implementación de LeRobot deriva del repositorio OpenPI de Physical Intelligence.

El ajuste fino se realizó sobre el dataset `lucazanett/plug_insertion_bs_low_01_clean`, con 100 episodios, 78 286 fotogramas a 50 FPS y la tarea única de insertar un cargador en la toma central. La configuración de entrenamiento documentada es: 30 000 pasos, batch size 8, optimizador AdamW, learning rate 2,5e-05, semilla 1000 y LeRobot 0.7.0. No se documenta el uso de RLHF, DPO ni datos adicionales fuera de ese dataset.

## Capacidades

- Control robótico de manipulación: genera acciones de 10 dimensiones a partir de tres vistas RGB y del estado del robot.
- Ejecución de una tarea específica de inserción: "Pick up the charger and insert it in the middle socket".
- Política de imitación entrenada por comportamiento clonado sobre demostraciones (100 episodios).
- Entrada multimodal: imágenes (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`) más estado proprioceptivo de 32 dimensiones.
- Integración con LeRobot mediante `lerobot-rollout` y `lerobot-train`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües; el modelo no es un asistente conversacional.

## Casos de uso

- Investigación en imitación robótica: reproducir el pipeline completo de ajuste fino de π₀.₅ sobre un dataset propio, usando este checkpoint como referencia de configuración (30 000 pasos, batch 8, LR 2,5e-05).
- Banco de pruebas de ablaciones: el nombre del repositorio sugiere una variante sin entrada táctil ni de fuerza; puede emplearse para comparar el efecto de eliminar esas modalidades frente a checkpoints con ellas.
- Automatización de tareas de inserción en laboratorio: ejecutar la política sobre un `hrii_panda` con dos cámaras para validar la viabilidad de inserción de conectores en un entorno controlado.
- Evaluación de generalización de VLA: medir el éxito de la política ante cambios de posición de objetos, iluminación o distractores, tal como propone la propia plantilla de evaluación de la model card.
- Punto de partida para reentrenamiento: partir de `lerobot/pi05_base` o de este checkpoint para adaptar la política a otras tareas de ensamblaje con el mismo robot.
- Docencia y formación en LeRobot: ilustrar el flujo `lerobot-train` → `lerobot-rollout` con un caso real de una sola tarea y un dataset pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye la plantilla de evaluación con la frase explícita "_No evaluation results have been provided for this policy yet._", por lo que no hay tasas de éxito en robot real ni métricas de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, los pesos suman 4 143 404 816 parámetros y el repositorio ocupa 9,4 GB, lo que sugiere pesos en precisión de 16 bits; no se documenta el consumo real en ejecución.
- GPU recomendadas: no disponible. La model card indica `--policy.device=cuda` en el comando de entrenamiento, sin especificar modelo de GPU.
- Cabe en GPU de consumo: no disponible; no se confirma ni descarta.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para ajuste fino). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible. El dataset de entrenamiento se grabó a 50 FPS, pero no se publica la frecuencia de inferencia alcanzada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_plug_insertion_bs_low_01_no_tactile_no_force_swap20 | 4 143 404 816 | no disponible | sin evaluación publicada | gemma | Hugging Face (0 descargas, 0 likes) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face (modelo base) |
| π₀.₅ de Physical Intelligence (OpenPI) | no disponible | no disponible | no disponible en la información | no disponible en la información | Blog y repositorio OpenPI |

La comparativa con alternativas de la misma categoría (otras políticas VLA para manipulación) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Política de una sola tarea: entrenada únicamente para "Pick up the charger and insert it in the middle socket"; no se espera que generalice a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no existe evidencia cuantitativa de tasa de éxito en robot real.
- Dataset pequeño: 100 episodios y 78 286 fotogramas, con una sola configuración de robot (`hrii_panda`) y dos cámaras; riesgo alto de sobreajuste al entorno de captura.
- Dependencia de la configuración de sensores: las claves de observación (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`) y el vector de estado de 32 dimensiones deben coincidir exactamente con las del entrenamiento.
- El nombre del repositorio indica ausencia de entrada táctil y de fuerza; no se documenta el impacto de esa decisión en el rendimiento.
- Licencia `gemma`: implica las restricciones de uso de la familia Gemma; deben revisarse antes de cualquier uso comercial.
- Sin datos de idiomas, cuantización ni contexto: no es un modelo de lenguaje para texto y no debe evaluarse como tal.
- Riesgo de alucinación en el sentido habitual de los LLM no aplica directamente, pero sí el riesgo de acciones erróneas o inseguras en el robot ante condiciones fuera de distribución.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucazanett/pi05_plug_insertion_bs_low_01_no_tactile_no_force_swap20
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/lucazanett/plug_insertion_bs_low_01_clean
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/plug_insertion_bs_low_01_clean
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Guía de π₀.₅ en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference

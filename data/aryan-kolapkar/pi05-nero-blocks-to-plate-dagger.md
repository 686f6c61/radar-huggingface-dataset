# aryan-kolapkar/pi05-nero-blocks-to-plate-dagger

## Resumen
El modelo `aryan-kolapkar/pi05-nero-blocks-to-plate-dagger` es una política de visión-lenguaje-acción (VLA) basada en π0.5, desarrollada por Aryan Kolapkar, que ha sido ajustada para ejecutar una tarea concreta de manipulación robótica: recoger bloques y colocarlos en un plato con un brazo AgileX NERO de un solo brazo. Se trata de un fine-tuning de `lerobot/pi05_base` mediante demostraciones teleoperadas y correcciones humanas recogidas durante rollouts de la política (DAgger), lo que la convierte en un caso de estudio de aprendizaje por imitación con intervención humana en el bucle.

El checkpoint publicado corresponde a las 1.000 actualizaciones de un entrenamiento configurado para 6.000 pasos, con 76 demostraciones teleoperadas y 50 clips de corrección humana. El modelo consume dos imágenes de cámara (global RealSense y muñeca OAK), el estado articular del robot y una instrucción en inglés, y predice posiciones articulares absolutas y apertura de pinza en chunks de 50 pasos. Es relevante ahora porque ilustra el flujo completo de entrenamiento DAgger aplicado a un VLA de última generación sobre hardware de bajo coste, aunque su rendimiento en bucle cerrado no está verificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π0.5 (transformer multimodal con flujo de acciones) |
| Parámetros totales | 4.143.404.816 (4,14 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (entrada multimodal: 2 imágenes 224×224, estado articular de 8 valores y texto de tarea) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (instrucción de tarea) |
| Licencia | Gemma |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento
El modelo parte de `lerobot/pi05_base`, la implementación en LeRobot de π0.5 de Physical Intelligence, una política VLA que combina un backbone de visión-lenguaje con un experto de acción que genera trayectorias de control. La entrada se compone de dos imágenes RGB de 224×224 (cámara global RealSense y cámara de muñeca OAK), un vector de estado de 8 dimensiones (`[J1..J7, gripper_width]`) y una instrucción textual en inglés. La salida es un chunk de 50 pasos con 8 valores absolutos de posición articular (radianes) y apertura de pinza (metros), no poses cartesianas del efector final.

El entrenamiento se realizó en dos fases. Primero, un fine-tuning con 76 demostraciones teleoperadas del dataset `aryan-kolapkar/PickPlace_AgileXNero_singlearm` (split 60/8/8 para entrenamiento/validación/prueba). Después, una fase DAgger que mezcló las 60 demostraciones de entrenamiento con 50 clips de corrección humana, cada uno repetido tres veces; las correcciones son segmentos controlados por un humano desde estados visitados por la política, no demostraciones completas. El checkpoint publicado se entrenó con batch size 32 y learning rate 2,5 × 10⁻⁵ durante 1.000 actualizaciones de un plan de 6.000.

## Capacidades
- Generación de acciones de manipulación robótica: predicción de trayectorias articulares absolutas en chunks de 50 pasos.
- Percepción visual multimodal: procesa simultáneamente dos vistas RGB (global y de muñeca) a 224×224.
- Condicionamiento por instrucción en lenguaje natural en inglés (por ejemplo, "Pick up the blocks and place them in the plate.").
- Control de pinza integrado mediante la octava dimensión de la acción.
- Aprendizaje por imitación con correcciones humanas en el bucle (DAgger), lo que permite refinar la política sobre estados de fallo reales.
- Integración con LeRobot: preprocesador y postprocesador guardados que gestionan batching, normalización y tokenización.
- No dispone de tool calling ni de capacidades de agente conversacional; es una política robótica, no un asistente de texto.

## Casos de uso
- Recogida y colocación de bloques en un plato con el brazo AgileX NERO: es la tarea exacta para la que se entrenó, con instrucción fija y dos cámaras.
- Investigación en DAgger y human-in-the-loop: el checkpoint sirve como referencia para estudiar cómo las correcciones humanas sobre estados visitados por la política mejoran el comportamiento en tareas de manipulación.
- Prototipado de pipelines de aprendizaje por imitación en LeRobot: permite reproducir el flujo completo (teleoperación, grabación de dataset, fine-tuning y despliegue) sobre un brazo de 7 articulaciones.
- Evaluación de políticas VLA en laboratorio: útil como baseline para comparar configuraciones de cámaras, iluminación o estrategias de corrección antes de escalar a tareas más complejas.
- Docencia y demostraciones de robótica: el modelo y su dataset asociado permiten ilustrar conceptos de VLA, chunking de acciones y control articular en un entorno reproducible.
- Integración en servidores de inferencia robótica: con el código de inferencia de NERO, el checkpoint puede cargarse en un servidor local que alimenta observaciones y ejecuta los targets predichos por el controlador.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reporta una tasa de éxito en bucle cerrado verificada para este checkpoint.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4,14 mil millones de parámetros en precisión completa (FP32) serían necesarios aproximadamente 16,6 GB solo para pesos, y en BF16 unos 8,3 GB, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no disponible. Por tamaño del modelo, cabría esperar GPUs de gama alta (A100, H100, RTX 4090) o GPUs de consumo con al menos 16-24 GB en cuantizaciones de menor precisión, pero no hay confirmación oficial.
- ¿Cabe en GPU de consumo? no disponible; el tamaño del repositorio es de 9,4 GB, lo que da una referencia aproximada del espacio en disco requerido.
- Opciones de despliegue: LeRobot (librería oficial del modelo) y el servidor de inferencia NERO del repositorio `arubittu/nero-arm-teleop`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aryan-kolapkar/pi05-nero-blocks-to-plate-dagger` | 4,14 mil millones | 2 imágenes 224×224 + estado 8D + texto | Pick-and-place de bloques en plato | Gemma | Hugging Face (33 descargas) |
| `lerobot/pi05_base` | no disponible en la información | multimodal (visión + lenguaje + estado) | Política VLA general base | no disponible en la información | Hugging Face |
| π0.5 (Physical Intelligence) | no disponible en la información | multimodal | Política VLA general | no disponible en la información | Paper arXiv:2504.16054 |

La comparativa se limita al modelo base y al trabajo original de π0.5, ya que no se dispone de datos de otros VLA ajustados a tareas equivalentes en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos; el modelo está entrenado en un único entorno, con objetos, cámaras e iluminación concretos.
- Riesgo de alucinación: no aplica en el sentido textual, pero la política puede generar trayectorias erróneas o inseguras fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: solo entiende instrucciones en inglés; la tarea está fijada a "Pick up the blocks and place them in the plate." y el rendimiento con otros objetos, cámaras, iluminación o robots es desconocido.
- Restricciones de licencia: el modelo usa la licencia Gemma de su checkpoint base, con las restricciones de uso comercial que esta impone; el dataset asociado tiene licencia Apache 2.0 por separado.
- Caveats para producción: no hay tasa de éxito verificada en bucle cerrado; el checkpoint es de 1.000 pasos de un plan de 6.000, por lo que puede estar infraentrenado; se recomienda supervisar el robot y mantener una parada de emergencia al alcance; el controlador decide cuántos targets del chunk ejecutar antes de replanificar.
- Configuración: la configuración del modelo incluye una ranura de cámara vacía adicional que debe gestionarse correctamente al preparar las observaciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/aryan-kolapkar/pi05-nero-blocks-to-plate-dagger
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/aryan-kolapkar/PickPlace_AgileXNero_singlearm
- Paper de π0.5: https://arxiv.org/abs/2504.16054
- Código de inferencia NERO: https://github.com/arubittu/nero-arm-teleop/blob/main/pi05_inference.py
- Repositorio del proyecto NERO: https://github.com/arubittu/nero-arm-teleop
- Licencia Gemma: https://huggingface.co/lerobot/pi05_base

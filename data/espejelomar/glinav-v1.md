# espejelomar/glinav-v1

## Resumen

GLiNav es un modelo de decisión para navegación robótica local, publicado por el investigador espejelomar. Se trata de un finetune de 113 MiB sobre GLiFormer Base v1 (1.008 MiB, de Knowledgator), que recibe el estado del mundo y responde seis preguntas concretas: avance en x, avance en y, giro en yaw, parada, estado de la tarea y objetivo. No depende de ningún modelo alojado en la nube: la inferencia es completamente local.

El modelo no está atado a un robot concreto. El usuario aporta el estado del mundo y conserva sus propias capas de percepción, movimiento y seguridad; GLiNav solo emite la decisión de navegación. Sobre el modelo se monta un controlador que bloquea finalizaciones prematuras y reactiva el movimiento cuando el robot se queda atascado.

La relevancia actual reside en su enfoque de "modelo de sistema uno" para robótica: decisiones rápidas, de baja latencia y ejecutables en hardware de consumo. El autor probó el sistema en Linux con una GPU NVIDIA RTX 3050 de 4 GiB, lo que sitúa el despliegue al alcance de equipos modestos. El modelo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiFormer (finetune sobre knowledgator/gliformer-base-v1) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (delta de 113 MiB sobre el modelo base) |

## Arquitectura y entrenamiento

GLiNav se construye como un finetune de GLiFormer Base v1, un modelo de la familia GLiFormer orientado a decisiones estructuradas. El checkpoint publicado es un delta de 113 MiB que requiere el modelo base de 1.008 MiB para funcionar; ambos deben descargarse y cargarse conjuntamente. La librería de referencia es `gliformer`, y el pipeline declarado es `robotics`.

El entrenamiento se realizó con 6.000 estados de habitación sintéticos generados con las herramientas de estado del mundo y geometría de DimOS. No se emplearon escenas de Habitat, imágenes ni grabaciones de robots reales. El modelo aprende a mapear el estado del mundo a seis grupos de respuestas (drive.x, drive.y, drive.yaw, stop, task y target). Sobre la salida del modelo se aplica un controlador determinista que implementa una guarda de finalización de un metro y una lógica de recuperación ante estancamientos; el autor documenta que el controlador mejora sustancialmente los resultados frente al modelo solo.

## Capacidades

- Decisión de navegación local: responde a seis preguntas por tick (avance en x, avance en y, giro en yaw, parada, estado de la tarea y objetivo).
- Selección de objetivo: identifica el objeto o punto de destino dentro del estado del mundo proporcionado.
- Control de parada con guarda de finalización: el controlador rechaza la finalización si el objetivo está a más de un metro.
- Recuperación ante estancamiento: el controlador detecta ticks consecutivos sin progreso y reactiva el movimiento.
- Integración en bucles propios: API de Python (`GLiNavModel`, `GLiNavController`) que permite mantener el modelo cargado y el historial del controlador entre ticks.
- Independencia del robot: cualquier plataforma (por ejemplo, Unitree Go2) puede usarlo aportando su propio estado del mundo.
- Sin dependencia de servicios alojados: toda la inferencia ocurre en local.
- Idioma: únicamente inglés.

## Casos de uso

- Navegación de robots móviles en interiores: el modelo recibe posiciones de objetos y estado del mundo desde la capa de percepción del robot y emite comandos de avance, giro y parada; es adecuado porque su latencia observada (~232 ms) encaja en bucles de control de frecuencia moderada.
- Prototipado rápido en simulación: con escenas HSSD en Habitat, el modelo permite validar políticas de navegación antes de trasladarlas a hardware físico, sin coste de inferencia en la nube.
- Robots de bajo coste con GPU de consumo: al caber en una RTX 3050 de 4 GiB, permite desplegar navegación basada en modelos en plataformas con presupuesto de cómputo reducido.
- Investigación en modelos de decisión: sirve como referencia reproducible para estudiar la combinación de un modelo neuronal con un controlador determinista de seguridad (guarda de finalización y recuperación).
- Integración en pilas de robótica existentes: el contrato de entrada (`example-request.json`) permite sustituir el estado del mundo en cada tick y mantener el controlador vivo dentro del bucle del usuario.
- Evaluación comparativa de políticas de navegación: el autor lo compara con el modelo alojado Jev sobre 73 tareas de Habitat, lo que facilita replicar la comparación con otras políticas.
- Demostraciones y docencia: el ejemplo incluido ejecuta un tick completo y muestra las respuestas crudas del modelo, las respuestas tras el controlador y los eventos generados, útil para explicar el flujo de decisión.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 73 tareas de Habitat en escenas HSSD, comparando GLiNav con el modelo alojado Jev de TypeSafe (solo tareas en las que ambas ejecuciones fueron limpias):

| Medida | GLiNav | Jev |
|---|---:|---:|
| Objetivos alcanzados | 38/73 (52,1%) | 29/73 (39,7%) |
| Finalizaciones prematuras | 0 | 5 |
| Ruta de decisión | Local | Alojada |
| Respuesta observada | ~232 ms | ~328 ms |

Comparación del mismo modelo con y sin controlador:

| Configuración | Objetivos alcanzados | Finalizaciones prematuras |
|---|---:|---:|
| Solo modelo | 24/73 (32,9%) | 4 |
| GLiNav completo | 38/73 (52,1%) | 0 |

En las 79 primeras tentativas auditadas, la configuración completa alcanzó 41 objetivos sin finalizaciones prematuras. El autor advierte que las ejecuciones fueron separadas, no una carrera en vivo, y que los tiempos de respuesta provienen de rutas distintas (local frente a alojada), por lo que son cifras operativas aproximadas y no una prueba de velocidad. Los resultados son de decisión de navegación en simulador, no de navegación por cámara ni con robot físico, y no constituyen una puntuación del leaderboard estándar de Habitat.

## Requisitos de hardware

- VRAM estimada: cabe en una GPU de 4 GiB; el autor probó con una NVIDIA RTX 3050 de 4 GiB.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el entorno probado usa RTX 3050. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: sí, en RTX 3050 de 4 GiB; la inferencia en CPU no está soportada.
- Espacio en disco: aproximadamente 7 GiB libres para el modelo base, el entorno CUDA/PyTorch, el delta de GLiNav y el código fuente de las dependencias.
- Software: Python 3.14, Git, CUDA y PyTorch; dependencias fijadas en `requirements.lock.txt`.
- Despliegue: script `glinav_controller.py` y API de Python (`GLiNavModel`, `GLiNavController`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~232 ms de respuesta observada en el entorno del autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (73 tareas Habitat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiNav | no disponible (delta de 113 MiB sobre base de 1.008 MiB) | no disponible | 38/73 objetivos, 0 finalizaciones prematuras | Apache 2.0 | Local, Hugging Face |
| Jev (TypeSafe) | no disponible | no disponible | 29/73 objetivos, 5 finalizaciones prematuras | no disponible | Alojado |
| GLiFormer Base v1 | no disponible (1.008 MiB) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo no ve, no detecta objetos, no construye mapas y no garantiza seguridad; el autor indica explícitamente que no debe conectarse directamente a un robot sin capas propias de percepción y seguridad.
- Los resultados se obtuvieron en simulador con posiciones de objetos proporcionadas por el simulador y escenas previamente vistas por el autor; no son navegación por cámara ni con robot físico.
- No constituyen una puntuación del leaderboard estándar de Habitat ni del benchmark de 327 tareas "Can Jev Nav?".
- El entrenamiento usó 6.000 estados sintéticos generados con DimOS; no se emplearon escenas de Habitat, imágenes ni grabaciones reales, lo que puede limitar la generalización a entornos reales.
- La comparación con Jev se hizo en ejecuciones separadas, no en vivo, y los tiempos de respuesta proceden de rutas distintas (local frente a alojada).
- El estudio con y sin controlador no es un estudio causal según el propio autor.
- Solo soporta inglés.
- Requiere el modelo base de Knowledgator además del delta; no es un checkpoint autónomo.
- La inferencia en CPU no está soportada.
- El controlador necesita ver ticks consecutivos para detectar estancamientos; debe mantenerse vivo el objeto `GLiNavController` o enviar los ticks agrupados.
- Pueden aparecer avisos no fatales de Torch y FlashDeberta en stderr durante la primera carga.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias upstream (GLiFormer, GLiNER).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espejelomar/glinav-v1
- Modelo base GLiFormer Base v1: https://huggingface.co/knowledgator/gliformer-base-v1
- Blog de TypeSafe sobre Jev y modelos de sistema uno: https://typesafe.ai/blog/introducing-system-one-models-and-jev
- Repositorio GLiFormer: https://github.com/Knowledgator/GLiFormer
- Repositorio GLiNER: https://github.com/urchade/GLiNER
- Dataset HSSD: https://huggingface.co/datasets/hssd/hssd-hab
- Vídeo de demostración: https://huggingface.co/espejelomar/glinav-v1/resolve/main/replay.mp4

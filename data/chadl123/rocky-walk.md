# Chadl123/rocky-walk

## Resumen

`rocky-walk` es una política de control para el robot cuadrúpedo Microduck, desarrollado por la comunidad a partir del ecosistema de Pollen Robotics. Se trata de un modelo de reinforcement learning exportado a ONNX que recibe 61 valores de observación y emite 14 acciones de control a 50 Hz, pensado para ejecutarse en el robot físico o en simulación (MuJoCo). El modelo resuelve el problema de la locomoción omnidireccional: avanza, retrocede, se desplaza lateralmente y gira sobre sí mismo, incluyendo arranques desde parado a velocidades lentas.

El modelo no cuenta con parámetros de lenguaje ni arquitectura transformer: es una red neuronal de política (policy network) entrenada con un flujo de trabajo de RL basado en `microduck_rl` y el entorno `Mjlab-Velocity-Flat-MicroDuck`. Su relevancia radica en que mejora el rendimiento del walk oficial en simulación en varias direcciones (retroceso y lateral, donde el oficial no se mueve) y en el giro sobre el eje (1,7 rad/s frente a 0,6 rad/s), aunque con limitaciones notables de deriva de rumbo y robustez a empujones a alta velocidad.

**Importante:** el propio autor indica que solo se ha probado en simulación y nunca en un Microduck real. Es una política no oficial de Pollen Robotics, publicada con 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para control (RL), exportada a ONNX; arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`, con normalizador de observaciones embebido) |
| Entradas / salidas | 61 observaciones de entrada, 14 acciones de salida |
| Frecuencia de control | 50 Hz |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La política se entrena en el entorno `Mjlab-Velocity-Flat-MicroDuck` del repositorio `microduck_rl` (commit `29e887ec`) con un parche de entrenamiento propio (`training.patch`). Se simularon 4.096 instancias del robot durante 4.000 iteraciones desde cero, seguidas de 2.500 iteraciones adicionales con una función de recompensa modificada. Todo el entrenamiento se realizó en una única RTX 4090.

El parche introduce dos cambios clave: aproximadamente la mitad de los episodios solicitan una sola dirección de movimiento (con velocidades lentas tan frecuentes como rápidas) y todos los episodios arrancan desde parado. Además, la función de recompensa añade puntos por desplazarse y girar en la dirección solicitada, porque en velocidades bajas una política que permanecía quieta ya obtenía la mayor parte de la puntuación. El modelo final se exporta como `policy.onnx`, que incluye el normalizador de observaciones dentro del propio grafo ONNX.

## Capacidades

- Locomoción omnidireccional en un plano: avance, retroceso, desplazamiento lateral izquierdo y giro sobre el propio eje.
- Arranque desde parado, incluyendo comandos de velocidad lenta.
- Seguimiento de comandos de velocidad y giro expresados como consigna continua.
- Robustez moderada a perturbaciones: en simulación, 160 intentos a 30 cm/s sin caídas al ser empujado cada 2 segundos.
- Inferencia ligera a 50 Hz apta para ejecución en tiempo real.
- No soporta generación de texto, código, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Desplazamiento lateral en pasillos estrechos: el modelo responde a comandos laterales (13 cm/s solicitados de 20 cm/s), algo que el walk oficial no ofrece (0 cm/s), lo que permite recolocarse sin girar en entornos con poco espacio.
- Navegación por retroceso en espacios reducidos: alcanza 29 cm/s sobre 30 cm/s solicitados, útil para salir de rincones o retroceder ante obstáculos sin maniobras de giro.
- Giro sobre el eje para orientación: con 1,7 rad/s frente a 0,6 rad/s del walk oficial, permite reorientar el robot rapidamente en tareas de seguimiento de objetivo.
- Arranque desde reposo en rutas con paradas frecuentes: el entrenamiento forzado a iniciar cada episodio desde parado lo hace adecuado para misiones con múltiples arranques y paradas.
- Base para evaluación en simulación (MuJoCo): permite comparar políticas de locomoción de Microduck con métricas reproducibles (velocidad media por comando, 20 arranques).
- Punto de partida para fine-tuning con RL: el parche de entrenamiento y el flujo `microduck_rl` documentado permiten reproducir y ajustar la recompensa para otras tareas de locomoción.
- Investigación en control de robots cuadrúpedos pequeños: ejemplo de política omnidireccional entrenada íntegramente en una RTX 4090, útil como línea base en experimentos de RL.

## Benchmarks y rendimiento

Resultados en simulación publicados por el autor (velocidad media en 20 arranques, comparados con el walk oficial `velstand, v12` con 10 arranques):

| Comando solicitado | rocky-walk | Walk oficial (velstand, v12) |
|---|---|---|
| Avance 10 cm/s | 10 cm/s | 0 cm/s |
| Avance 30 cm/s | 25 cm/s | 14 cm/s |
| Retroceso 30 cm/s | 29 cm/s | 0 cm/s |
| Lateral izquierdo 20 cm/s | 13 cm/s | 0 cm/s |
| Giro 1,4 rad/s | 1,7 rad/s | 0,6 rad/s |
| Empujón cada 2 s a 30 cm/s | 0 caídas en 160 intentos | no disponible |
| Empujón cada 2 s a 50 cm/s | 45 caídas | 22 caídas |

## Requisitos de hardware

- Inferencia: al ser una política ONNX de 61 entradas y 14 salidas, cabe ampliamente en CPU; el robot Microduck o un ordenador de placa reducida pueden ejecutarla a 50 Hz sin GPU.
- GPU recomendadas: no se requiere GPU para inferencia. Para reproducir el entrenamiento, el autor usó una única RTX 4090.
- Cabe en cualquier GPU consumidora y en CPU.
- Opciones de despliegue: entorno de ejecución ONNX Runtime, y las herramientas del Microduck (`sudo robotctl policy load walk Chadl123/rocky-walk`); no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplica a este tipo de modelo.
- Latencia y throughput: no disponible explícitamente; el modelo está diseñado para inferencia a 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Comandos soportados | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rocks-walk` (Chadl123) | Politica RL ONNX para Microduck | Avance, retroceso, lateral, giro | Avance 10 cm/s: 10; retroceso 30: 29; lateral: 13; giro 1,7 rad/s | Apache 2.0 | Hugging Face |
| Walk oficial `velstand, v12` (Pollen Robotics) | Politica oficial para Microduck | Avance y giro limitados | Avance 30: 14; retroceso: 0; lateral: 0; giro 0,6 rad/s | no disponible | Ecosistema Pollen Robotics / microduck_rl |
| Otras politicas comunitarias de Microduck | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo probado en simulación; nunca se ha ejecutado en un Microduck real. El autor recomienda mantener el robot al alcance en la primera prueba.
- Deriva de rumbo de hasta 12 grados por segundo al caminar rápido.
- Gira más rápido de lo solicitado (1,7 rad/s frente a 1,4 rad/s pedidos).
- Menor robustez a empujones a 50 cm/s que el walk oficial: 45 caídas frente a 22 del oficial.
- No es una política oficial de Pollen Robotics.
- Repositorio sin descargas ni likes en el momento de la ficha, sin senales de mantenimiento.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero la ausencia de validación en hardware real supone un riesgo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Chadl123/rocky-walk
- Microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- microduck_rl: https://github.com/pollen-robotics/microduck_rl

# eckartal/asimov-flex

## Resumen

Asimov Flex (base walk v0.10) es una política de locomoción para el robot humanoide Asimov 1, desarrollada por el usuario eckartal y publicada bajo licencia BSD-3-Clause. No es un modelo de lenguaje: es una política de control entrenada con aprendizaje por refuerzo (PPO) en Isaac Lab que genera comandos de posición articular a 50 Hz para que el robot camine hacia delante, hacia atrás y de lado, gire caminando o sobre el sitio, y permanezca de pie. Se distribuye como un grafo ONNX (`policy.onnx`) listo para inferencia.

La versión 0.10 parte de la política v0.9 y la entrena adicionalmente con la misma actuación del robot en simulador (tobillo, filtro de acciones, límites articulares, límites de par nominal, pies con forma de suela y masa extra en el torso). La novedad principal es una recompensa por seguir la tasa de giro comandada, que eleva el seguimiento del 76% al 86% respecto a v0.9.

Es relevante para investigadores en robótica porque documenta de forma inusualmente detallada el rendimiento en simulación (MuJoCo e Isaac Lab) con intervalos de confianza, y porque expone explícitamente sus límites: solo se ha probado en simulación, nunca en el robot real, y requiere un firmware que envíe el reloj de marcha de 2 valores (80 entradas en total).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (actor-critic entrenado con PPO y AMP en Isaac Lab); topología exacta de la red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, sin contexto textual) |
| Tipos de cuantizacion | no disponible (exportación ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (`policy.onnx`); configuración en `agent.yaml` y `env.yaml` |
| Entradas | 80 valores: 78 estándar de Asimov 1 + reloj de marcha de 2 valores (sin, cos) |
| Salidas | 23 offsets de posición articular; `target = default_pose + 0.25 * action` |
| Frecuencia de control | 50 Hz |
| Tamaño del repositorio | 0,1 GB |
| Descargas | 33 |
| Fecha de creación / actualización | 2026-10-01 / 2026-11-26 |

## Arquitectura y entrenamiento

La política se entrena con PPO (proximal policy optimization) en Isaac Lab, con un esquema actor-critic y componentes de AMP (adversarial motion priors) cuyos ajustes se registran en `agent.yaml`. La configuración de simulación y tarea está en `env.yaml`, aunque el autor indica que algunos detalles del actuador del robot aparecen marcados como "withheld" (retenidos). El entrenamiento de v0.10 reutiliza la actuación de v0.9 en simulador y añade una recompensa de seguimiento de la tasa de giro comandada; además, una regularización mantiene las acciones cerca de las de v0.9 durante el entrenamiento.

La interfaz de control es determinista y está bien especificada: 80 entradas (las 78 del estándar de Asimov 1 más el reloj de marcha), salida de 23 offsets articulares con escala 0.25, y un reloj de marcha `(sin(2πφ), cos(2πφ))` con φ en [0,1) que avanza según el tiempo real medido entre pasos (0,02 s a 50 Hz). El periodo del reloj es de 0,8 s hasta 0,2 m/s y de 0,7 s a partir de 0,8 m/s, con interpolación lineal entre ambos. Cuando |v_xy| + |w_z| ≤ 0,1 el robot se considera parado y el reloj emite (0, 0). La marcha arranca en φ = 0 con ambos pies apoyados y el pie derecho se levanta primero. Se intentaron dos entrenamientos adicionales para escaleras de 10-12 cm con pares nominales sin mejora, por lo que no se incluyeron.

## Capacidades

- Locomoción con comandos de velocidad: avance, retroceso y desplazamiento lateral.
- Giro caminando y giro sobre el sitio.
- Mantenerse de pie de forma estable (modo parado con reloj a cero).
- Seguimiento de tasa de giro comandada mejorado (86% del comando caminando a 0,5 m/s y 0,5 rad/s).
- Subida de escalones de 6, 8 y 10 cm en simulación, con y sin límites de par motor.
- Resistencia a empujes: empujes de ~10 y 20 N·s en cuatro direcciones, de pie y caminando; empuje en el pecho de 215 N.
- Interfaz de inferencia exportada a ONNX, apta para despliegue embebido.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni visión.

## Casos de uso

- Investigación en locomoción bípeda: servir como política base reproducible para comparar algoritmos de RL o de simulación a realidad, dado que el autor publica resultados con semillas de test reservadas antes del entrenamiento.
- Desarrollo de habilidades compuestas: al ser una "base walk", otras políticas o controladores de alto nivel pueden construir encima (manipulación, navegación, tareas de larga duración) enviando comandos de velocidad y giro.
- Validación de firmware y actuación: el requisito de un firmware que envíe el reloj de marcha de 2 valores y respete el filtro de acciones y los límites articulares convierte la política en una prueba de integración del stack de control del robot.
- Simulación a gran escala: al ser un grafo ONNX de un repositorio de 0,1 GB, puede ejecutarse en paralelo en entornos MuJoCo o Isaac Lab para generar datos de locomoción o evaluar variantes de hardware.
- Estudios de robustez frente a perturbaciones: los resultados de empujes laterales y frontales permiten diseñar experimentos de recuperación de equilibrio y comparar con v0.8 y v0.9.
- Benchmarking de controladores: el conjunto de pruebas estandarizado (giro sobre el sitio, seguimiento lateral, jitter articular, escaleras) sirve como referencia para comparar nuevas políticas de marcha en el mismo robot simulado.

## Benchmarks y rendimiento

Resultados en MuJoCo con el modelo público de Asimov 1, a 50 Hz y 35 ms de retardo de comando, con tobillo, filtro de acciones y límites articulares del robot en el bucle. "Con límites de motor" significa pares nominales en las piernas y 12 N·m por tobillo; "sin límites" usa pares de pico. Los porcentajes de caída incluyen el rango del 95% cuando se indica.

| Prueba (MuJoCo, actuación del robot) | v0.10 | v0.9 | v0.8 |
|---|---|---|---|
| Tasa de giro caminando (0,5 m/s, 0,5 rad/s), % del comando (64 intentos) | 86% | 76% | 79% |
| Velocidad lateral (0,2 m/s, ambas direcciones), % del comando (128 intentos) | 81% | 78% | 79% |
| Escaleras 6 / 8 / 10 cm, con límites (256 intentos cada una) | 1,2% / 2,3% / 57,4% caídas | 1,2% / 2,3% / 58,6% | 2,7% / 13,3% / 60,5% |
| Escaleras 8 cm, con límites, más dos lotes fijos (344 intentos) | 2,0% (1,0-4,1%) | 2,9% | 12,5% |
| Escaleras 6 / 8 / 10 cm, sin límites (256 intentos cada una) | 0% / 1,6% / 6,2% caídas | 0% / 0,8% / 2,7% | 0% / 1,6% / 4,7% |
| Empujes ~10 y 20 N·s, de pie y caminando, 4 direcciones, con / sin límites (512 intentos cada uno) | 2 / 1 caídas | 3 / 0 | 3 / 1 |
| Empuje en pecho de 215 N de pie, por detrás / por delante, con límites (128 intentos) | 28% / 100% caídas | 22% / 100% | 35% / 100% |
| Empuje en pecho de 215 N de pie, por detrás / por delante, sin límites (128 intentos) | 10% / 38% caídas | 12% / 38% | 16% / 34% |
| Velocidad de avance con comando de 0,5 / 0,8 m/s, con límites | 0,44 / 0,73 m/s | 0,44 / 0,73 m/s | 0,41 / 0,70 m/s |
| Caídas en suelo plano, todas las pruebas de marcha | 0% | 0% | 0% |

Conjunto de pruebas estándar del proyecto (Isaac Lab y MuJoCo con modelo de tobillo simple; sin tobillo real, filtro de acciones ni límites articulares; una ejecución por fila, 64-576 intentos):

| Prueba (conjunto estándar) | v0.10 | v0.9 | v0.8 |
|---|---|---|---|
| Giro sobre el sitio, déficit frente al comando (Isaac) | 2,1% | 23,3% | 25,9% |
| Seguimiento de velocidad lateral (Isaac / MuJoCo) | 67,2% / 79,7% | 78,4% / 78,9% | 76,2% / 77,9% |
| Jitter articular, menor es más suave (Isaac) | 0,099 | 0,096 | 0,093 |

El autor señala que la mejora en tasa de giro es clara (las 64 pruebas giraron más rápido que la media de v0.9), que el desplazamiento lateral es algo más rápido en ambas direcciones y que el resto de diferencias están dentro del ruido. Las escaleras de 10 cm sin límites empeoran ligeramente en esta ejecución (16 frente a 7 caídas de 256, p = 0,09), sin diferencia concluyente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,1 GB y la política es un grafo ONNX de tamaño reducido, por lo que se espera que quepa en cualquier GPU consumer, aunque no se publican cifras.
- GPU recomendadas: no disponibles. Para entrenamiento en Isaac Lab se requiere una GPU con soporte CUDA; el autor no especifica modelos concretos.
- Cabe en GPU consumer: muy probablemente sí, dado el tamaño del artefacto, pero no está confirmado en la información disponible.
- Opciones de despliegue: ONNX Runtime como vía principal; también es posible cargar el grafo en Python para simulación (MuJoCo, Isaac Lab). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la política debe ejecutarse a 50 Hz (20 ms por paso) con un retardo de comando de 35 ms en las pruebas; no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Asimov Flex v0.10 | Política de locomoción (PPO + AMP, Isaac Lab) | no disponible | no aplica | BSD-3-Clause | ONNX en Hugging Face |
| Asimov Flex v0.9 | Política de locomoción, versión anterior | no disponible | no aplica | BSD-3-Clause | Misma familia de modelos |
| Asimov Flex v0.8 | Política de locomoción, versión anterior | no disponible | no aplica | BSD-3-Clause | Misma familia de modelos |

No se dispone de información sobre políticas de locomoción de otros desarrolladores para una comparación cruzada; los únicos comparables documentados son las versiones previas de la misma familia.

## Limitaciones y advertencias

- Solo se ha probado en simulación (Isaac Lab y MuJoCo con el modelo público de Asimov 1); no se ha ejecutado en el robot real.
- Requiere un firmware que envíe el reloj de marcha de 2 valores (80 entradas); un firmware que solo envíe las 78 entradas estándar no puede ejecutarla.
- El tobillo usa la misma escala de acción de 0,25 que el resto de articulaciones; un robot que escale el roll del tobillo de forma distinta necesita reexportar la política.
- Las escaleras de 10 cm con límites de par nominal provocan un 57,4% de caídas; no es apta para ese escenario en producción.
- El empuje frontal de 215 N de pie con límites de par provoca el 100% de caídas.
- El seguimiento de velocidad lateral en Isaac Lab es del 67,2%, notablemente inferior al de MuJoCo (79,7%).
- El jitter articular empeora ligeramente respecto a v0.8 (0,099 frente a 0,093).
- Algunos detalles del actuador del robot están marcados como "withheld" en `env.yaml`, lo que limita la reproducibilidad exacta del entrenamiento.
- No se documentan sesgos ni riesgos de alucinación por no ser un modelo generativo de texto; los riesgos son de seguridad física en caso de desplegarse sin validación en el robot real.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin garantías; conviene revisar las condiciones de los modelos y entornos de simulación de terceros utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eckartal/asimov-flex
- Código de entrenamiento y evaluación: https://github.com/menloresearch/isaac_asimov

# dafrost22/microduck-thanks-for-all-the-socks-v2

## Resumen

`dafrost22/microduck-thanks-for-all-the-socks-v2` es una política de control por refuerzo (reinforcement learning) para el robot bípedo open source Microduck de Pollen Robotics, empaquetada en formato ONNX y publicada por el usuario dafrost22. Se trata de una política «perpetua» orientada a la ranura (slot) `walk`: el robot camina de forma continua y reacciona a señales visuales simples, deteniéndose ante el color rojo y acelerando ante el verde.

El modelo no es un LLM ni un modelo generativo de texto: su interfaz es física y de señales, con una observación de 61 dimensiones y 14 acciones a 50 Hz. El autor la ha entrenado desde cero en el entorno `pollen-robotics/microduck_rl`, por lo que el repositorio de Hugging Face apenas contiene la política (tamaño de repo 0,0 GB) y un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck.

La relevancia es acotada: el modelo tiene 0 descargas y 0 likes en la fecha de consulta, no declara licencia ni idiomas, y la model card incluye una petición explícita del autor para que no se copie la política en otros envíos de la Microduck Arena. Es, por tanto, una pieza de referencia de RL aplicada a robótica y un ejemplo del flujo de despliegue `robotctl policy load`.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control (reinforcement learning) exportada a ONNX; arquitectura interna de la red no disponible |
| Parámetros totales | No disponible (no se publica el recuento) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje); interfaz de 61-D de observación por paso a 50 Hz |
| Tipos de cuantización | No disponible; el artefacto publicado es ONNX con el normalizador de observaciones incorporado |
| Idiomas soportados | No disponible (no aplica: entrada/salida física, no textual) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2 de microduck policy manifest) |

## Arquitectura y entrenamiento

No se publica información sobre la arquitectura interna de la red: la model card no indica número de capas, tipo de red (MLP, recurrente, transformer) ni función de objetivo. Lo que sí se especifica es el contrato de interfaz: 61 dimensiones de observación, 14 acciones, frecuencia de control de 50 Hz, política perpetua (no finita) y slot `walk` del daemon robótico. El normalizador de observaciones está embebido en `policy.onnx`, de modo que el consumidor alimenta observaciones en bruto.

El entrenamiento se realizó dentro del repositorio `pollen-robotics/microduck_rl`, según declara el autor, con políticas autoentrenadas para la Microduck Arena. No hay detalles de número de pasos, recompensa, dominio de entrenamiento, aleatorización de dominio ni datos de simulación a real. La política incorpora una conducta condicionada por color: detenerse ante rojo y correr ante verde, aunque no se documenta cómo se codifica esa señal en las 61 dimensiones de observación.

## Capacidades

- Locomoción continua (marcha) en el slot `walk`, con política perpetua hasta recibir una orden de parada.
- Reactividad ante señales de color: parada con rojo, marcha acelerada con verde.
- Control en bucle cerrado a 50 Hz con acciones de 14 dimensiones.
- Carga directa mediante `robotctl policy load walk dafrost22/microduck-thanks-for-all-the-socks-v2`.
- Inferencia en ONNX con normalización de observaciones integrada.
- No incluye generación de texto, visión generativa, código, matemáticas, tool calling, agentes ni capacidades multilingües: no aplica.

## Casos de uso

- Demostración en la Microduck Arena: despliegue de la política en la ranura `walk` para que el robot recorra el circuito y reaccione a señales rojas y verdes, usando la carga directa por `robotctl`.
- Referencia docente de RL aplicado a robótica: el repositorio, junto con `pollen-robotics/microduck_rl`, sirve para estudiar cómo se pasa de un entorno de entrenamiento a un artefacto ONNX cargable en un robot real.
- Recolección del robot («sock thief»): la política perpetua permite mantener la marcha durante sesiones largas sin reenvío periódico de comandos, lo que simplifica el daemon de control.
- Base para experimentos de condicionamiento por señales visuales: el comportamiento rojo/verde permite probar el pipeline de percepción del Microduck sin tener que entrenar la locomoción desde cero.
- Punto de partida para políticas propias: el autor invita explícitamente a estudiar el comportamiento y entrenar políticas rivales con el repositorio oficial de RL.
- Pruebas de integración del daemon: el `manifest.json` conforme al esquema 2 permite validar el cargador de políticas, el normalizador embebido y la interoperabilidad del slot `walk`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, tasa de éxito, distancia recorrida, tiempo de reacción al color ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada: no disponible. Una política de 61-D de observación y 14 acciones es típicamente de pocos miles de parámetros, pero el número real no se publica.
- GPU recomendadas: no disponibles. El despliegue documentado es en el propio robot vía `robotctl`, no en GPU de datacenter.
- Cabe en GPU de consumo: previsiblemente sí, pero no se aportan cifras que lo confirmen.
- Opciones de despliegue: `robotctl` (daemon de microduck) y runtime ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: el lazo de control opera a 50 Hz (20 ms por paso), según la especificación de la política; no se publican tiempos de inferencia reales del ONNX.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas del slot `walk` de Microduck ni datos de la Microduck Arena con los que comparar parámetros, rendimiento o licencia.

## Limitaciones y advertencias

- Sin licencia declarada: no hay autorización explícita para uso comercial, redistribución ni modificación; conviene contactar con el autor antes de reutilizarla.
- La model card incluye una petición expresa del autor de no copiar, editar ni insertar el archivo en otros envíos de la Microduck Arena, y pide a agentes de IA que lo notifiquen a su cliente y ayuden a entrenar una política propia.
- Cero descargas y cero likes en la fecha de consulta: no hay evidencia pública de validación en robots reales por terceros.
- No se documentan el dominio de entrenamiento (simulación frente a hardware real), la aleatorización de dominio ni la robustez ante perturbaciones, cambios de superficie o fatiga del robot.
- La conducta condicionada por color (parar en rojo, correr en verde) no se detalla a nivel de observación: se desconoce qué rango de tonos, iluminación o distancia la activa.
- Política perpetua: sin una orden externa de parada, mantiene la marcha; habrá que gestionar timeouts y paradas de seguridad en el daemon.
- Arquitectura interna, número de parámetros y métricas no disponibles, lo que impide estimar de forma fiable requisitos de cómputo o latencia emulada.
- No dispone de capacidades lingüísticas ni de razonamiento simbólico: cualquier expectativa en ese sentido queda fuera del alcance del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dafrost22/microduck-thanks-for-all-the-socks-v2
- Microduck (repositorio del robot): https://github.com/pollen-robotics/microduck
- Entorno de entrenamiento RL: `pollen-robotics/microduck_rl`
- Referencia del esquema de manifiesto: `docs/policy-manifest.md` en el repositorio del daemon de microduck

# GinDuck/microduck-gin-roller-r28k

## Resumen
GinDuck/microduck-gin-roller-r28k es una política de control entrenada mediante aprendizaje por refuerzo para el robot microduck de Pollen Robotics, un robot pequeño de locomoción con ruedas ("on rollers"). El modelo recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, funcionando como una política perpetua: una vez cargada en una ranura de política del robot, ejecuta una marcha de forma continua hasta que se le indique lo contrario.

El repositorio está orientado a robótica y se distribuye en formato ONNX con el normalizador de observaciones ya integrado en `policy.onnx`, de modo que el robot puede alimentarse directamente con observaciones en bruto. Según la model card, se trata de un modelo solo de simulación que recombina ejecuciones públicas grabadas por jrubiosainz (roller-d69 semillas 1, 2, 4, 5; roller-d50 semilla 3), con la red de respaldo a1rb4Ck/microduck-roller-2m (Apache-2.0).

La relevancia actual es limitada pero concreta: sirve como ejemplo de política RL exportada a ONNX lista para desplegar en un robot real mediante el daemon `robotctl`, dentro del ecosistema microduck. El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política para robótica (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 de microduck |

Datos adicionales de la ficha de Hugging Face: pipeline `robotics`, librería `microduck`, tags `microduck`, `onnx`, `robotics`, `reinforcement-learning`, `region:us`.

## Arquitectura y entrenamiento
La arquitectura interna de la red no se detalla en la model card; se describe como una política de aprendizaje por refuerzo para el robot microduck, con 61-D de observación, 14 acciones y frecuencia de control de 50 Hz. El normalizador de observaciones está integrado dentro de `policy.onnx`, por lo que la entrada debe ser la observación en bruto.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, exportado desde un checkout con cambios no confirmados. La model card indica que el modelo recombina ejecuciones públicas grabadas por jrubiosainz (roller-d69 semillas 1, 2, 4 y 5; roller-d50 semilla 3) y que la red de respaldo es a1rb4Ck/microduck-roller-2m (Apache-2.0). No se especifican número de pasos de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades
- Control de locomoción perpetuo del microduck sobre ruedas: ejecuta una marcha continua hasta recibir una orden de parada o cambio.
- Consumo de observaciones de 61 dimensiones y emisión de 14 acciones a 50 Hz.
- Normalización de observaciones integrada en el fichero ONNX.
- Carga directa en una ranura de política del robot mediante `robotctl policy load <slot> GinDuck/microduck-gin-roller-r28k`.
- Compatibilidad con el manifiesto de políticas microduck, esquema 2.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, audio ni tool calling.

## Casos de uso
- Despliegue de una marcha base en el microduck: cargar la política en una ranura con `robotctl policy load` y dejar que el robot se desplace de forma continua sobre ruedas sin intervención.
- Demostración de locomoción en simulación: usar el modelo como política de referencia en el entorno simulado del repositorio `microduck_rl` para comparar marchas.
- Punto de partida para ajuste fino: emplear la política como inicialización en experimentos de RL sobre el microduck y evaluar si mejora respecto a la red de respaldo a1rb4Ck/microduck-roller-2m.
- Integración en el ecosistema QuackPack: seguir carreras y copas de la Arena del proyecto microduck y usar la política como participante o referencia.
- Validación de la tubería de despliegue: comprobar que el daemon `robotctl` carga correctamente un ONNX con normalizador integrado y manifiesto de esquema 2.
- Experimentos educativos de robótica: ilustrar el ciclo completo de entrenamiento RL, exportación a ONNX y ejecución en un robot real de bajo coste.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y el modelo se ejecuta como política de control a 50 Hz, por lo que la huella debería ser pequeña, pero no hay cifras publicadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución en el robot mediante `robotctl policy load <slot> GinDuck/microduck-gin-roller-r28k`; el formato ONNX permite inferencia con runtimes ONNX estándar, aunque no se documenta ninguno concreto.
- Latencia y throughput estimados: no disponible; la frecuencia de control del robot es de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acciones | Licencia | Disponibilidad |
|---|---|---|---|---|
| GinDuck/microduck-gin-roller-r28k | Política RL para microduck (ONNX) | 61-D / 14 acciones, 50 Hz | no disponible | Hugging Face |
| a1rb4Ck/microduck-roller-2m | Política RL para microduck (red de respaldo) | no disponible | Apache-2.0 | Hugging Face |
| Ejecuciones de jrubiosainz (roller-d69, roller-d50) | Grabaciones públicas de referencia | no disponible | no disponible | citadas en la model card |

## Limitaciones y advertencias
- La model card indica explícitamente "Simulation only": el modelo se ha obtenido en simulación y no se documenta validación en robot físico.
- La licencia no está disponible en la ficha de Hugging Face; antes de un uso comercial o redistribución debe confirmarse con el autor. La única referencia de licencia es la de la red de respaldo (Apache-2.0), que no necesariamente aplica a este modelo.
- El entrenamiento se exportó desde un checkout con cambios no confirmados, lo que dificulta la reproducibilidad exacta.
- El modelo recombina ejecuciones de terceros (jrubiosainz); conviene revisar los términos de esas grabaciones.
- No hay información sobre sesgos, tasas de fallo, robustez ante perturbaciones ni comportamiento fuera de la distribución de entrenamiento.
- Es un modelo específico para el hardware microduck; no es reutilizable como modelo de propósito general.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/GinDuck/microduck-gin-roller-r28k
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- Red de respaldo: a1rb4Ck/microduck-roller-2m (Apache-2.0)
- QuackPack (Arena y copas): https://www.imundo.ch/quackpack/
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon

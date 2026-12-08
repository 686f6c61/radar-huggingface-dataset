# DenRakEiw/microduck-songkran-duck-tug12

## Resumen

microduck-songkran-duck-tug12 es una política de control motor entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. El modelo resuelve la tarea de tirar de la cuerda (tug of war) dentro del entorno de simulación Mjlab, y se distribuye como un fichero ONNX listo para cargarse en una ranura de política del demonio robotctl del robot. No es un modelo de lenguaje: es un controlador de comportamiento (gait) que mapea observaciones proprioceptivas a acciones de motor.

La política es de tipo perpetuo: se ejecuta de forma continua hasta que se le indica lo contrario, a 50 Hz, con un espacio de observación de 61 dimensiones y 14 acciones. El autor la publica bajo el identificador DenRakEiw y el repositorio tiene un tamaño de 0,0 GB (solo pesos y manifiesto), lo que es coherente con una red neuronal pequeña exportada a ONNX.

Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de un pipeline completo de entrenamiento con RL en mjlab (2048 entornos paralelos, currículo de recompensas, oponentes de sparring) y como política funcional para experimentos de robótica de bajo coste con microduck. La información pública disponible es muy escasa: no hay licencia declarada, ni idiomas, ni benchmarks, ni métricas de rendimiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de política entrenada con RL (PPO implícito en mjlab), exportada a ONNX; topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje); ventana de observación de 61 dimensiones |
| Tipos de cuantizacion | no disponible (exportación ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política se entrenó con el framework mjlab sobre la tarea `Mjlab-TugOfWar-MicroDuck`, definida en el repositorio `pollen-robotics/microduck-challenges` (rama `denrakeiw-070`, commit `6c0b5d452`). El entrenamiento partió de la base `mjlab-microduck 0.1.0 @ 1efd853be`, con checkpoint inicial `model_18300.pt` de una ejecución previa (`tw63-d`), semilla 66 y 2048 entornos paralelos. El checkpoint final exportado es el 19600. La normalización de observaciones está integrada dentro de `policy.onnx`, de modo que el robot debe alimentar observaciones en crudo.

El régimen de entrenamiento incluye un currículo de pesos por etapas (rate de acción, sesgo de pose de cabeza, rango de centro de masa), un conjunto de oponentes de sparring cargados como políticas ONNX con pesos ponderados (titan-v1, c5-rumezhak, c5-suraj-phanindra, c5-GinDuck, c5-jrubiosainz, c5-SSH111111, reference) y un ajuste fino de recompensas orientado a la tarea de tirar de la cuerda: `pit-margin-reward` (2.0), `marker-verdict` (50.0), `settle-gap` (10.0), `back-pull` (2.0), `track-linear-velocity` (1.0), `head-pose-tracking` (0.8), `heading-hold` (0.4) y penalización `exploded-out` (-300.0). La reproducibilidad es aproximada: el propio autor advierte que el RL en GPU no es bit-reproducible entre máquinas, por lo que repetir el comando produce una política comparable, no idéntica.

## Capacidades

- Control motor continuo de un cuadrúpedo microduck a 50 Hz con 14 acciones.
- Política perpetua: mantiene la marcha indefinidamente hasta recibir una orden de parada o recarga.
- Comportamiento específico de tug of war: tracción de cuerda, gestión de margen de foso y veredicto de marcador.
- Seguimiento de pose de cabeza y mantenimiento de rumbo (`heading-hold`).
- Seguimiento de velocidad lineal y estabilización del centro de masa.
- Integración con el demonio `robotctl` mediante carga en ranura de política.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Demostración de tug of war con microduck: cargar la política en una ranura con `robotctl policy load` y enfrentarla a otras políticas del repositorio de challenges para evaluar tracción y estabilidad.
- Banco de pruebas de RL en robótica de bajo coste: usar el comando de reproducción documentado como referencia para validar pipelines de entrenamiento con mjlab, currículos y oponentes de sparring.
- Evaluación comparativa de políticas: enfrentar esta política contra las de sparring referenciadas (titan-v1, c5-*) en el mismo entorno simulado para medir márgenes de victoria.
- Investigación en locómoción de cuadrúpedos pequeños: analizar el comportamiento de marcha perpetua a 50 Hz con 61 observaciones como caso de estudio de control reactivo.
- Educación y divulgación: ejemplo autocontenido de exportación ONNX con normalizador embebido y manifiesto de esquema 2 para enseñar el ciclo completo simulación a robot.
- Pruebas de integración del demonio robotctl: validar la carga de políticas, el formateo del manifiesto y el flujo de observaciones en crudo en un robot real.
- Base para ajuste fino: partir de estos pesos como inicialización para tareas derivadas de tracción o empuje en el mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, tasas de victoria ni curvas de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política es una red pequeña exportada a ONNX, por lo que se espera un consumo mínimo, pero no se documenta.
- GPU recomendadas: no disponible. Para el entrenamiento, el comando usa 2048 entornos paralelos, lo que requiere una GPU de gama alta (A100/H100 o similar), pero el autor no especifica el hardware empleado.
- Cabe en GPU consumer: probablemente sí para inferencia, dado el tamaño del artefacto, aunque no está confirmado en la documentación.
- Opciones de despliegue: ONNX Runtime a través del demonio `robotctl` del microduck; también podría ejecutarse con cualquier runtime ONNX estándar, aunque no se documenta.
- Latencia y throughput estimados: no disponible; la política opera a 50 Hz por diseño.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones | Acciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-songkran-duck-tug12 | Política RL (ONNX) para microduck | 61 | 14 | no disponible | Hugging Face |
| titan-v1 (oponente de sparring) | Política RL para microduck | no disponible | no disponible | no disponible | referenciada en el comando de entrenamiento |
| c5-rumezhak / c5-suraj-phanindra / c5-GinDuck / c5-jrubiosainz / c5-SSH111111 | Políticas RL para microduck | no disponible | no disponible | no disponible | referenciadas en el comando de entrenamiento |

No se dispone de datos públicos de parámetros, contexto ni rendimiento de las alternativas para una comparación cuantitativa.

## Limitaciones y advertencias

- Información muy escasa: sin licencia declarada, sin idiomas, sin métricas y sin descripción de la topología de red.
- Especialización estrecha: la política está entrenada para una única tarea (tug of war) y un único robot (microduck); no es transferible a otros morfologías sin reentrenamiento.
- Reproducibilidad limitada: el autor advierte que el RL en GPU no es bit-reproducible; los pesos no se pueden regenerar exactamente.
- Exportación desde un checkout con cambios sin commitear, lo que dificulta auditar el código exacto usado.
- Dependencia de la infraestructura microduck: requiere el demonio `robotctl` y el esquema 2 del manifiesto para su carga.
- Sin garantías de seguridad para uso en robots reales: no se documentan pruebas de robustez ante perturbaciones, caídas o fallos de sensor.
- Riesgo de sobreajuste a los oponentes de sparring usados en el entrenamiento, lo que puede reducir el rendimiento frente a políticas no vistas.
- Uso comercial: restricciones desconocidas al no declararse licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug12
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de challenges y tareas: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio (referenciada en la model card, sin URL directa disponible)

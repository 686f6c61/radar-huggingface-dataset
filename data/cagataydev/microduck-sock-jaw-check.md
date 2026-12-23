# cagataydev/microduck-sock-jaw-check

## Resumen

`cagataydev/microduck-sock-jaw-check` es una política de control para el robot MicroDuck de Pollen Robotics, publicada como un modelo de la librería `microduck` con formato ONNX. No es un modelo de lenguaje: es un controlador de movimiento que adapta los pesos de VelStand (la política de locomoción de MicroDuck) añadiendo un canal de mandíbula (jaw), una comprobación de postura y temporización, y estado recurrente. Su función concreta es ejecutar una apertura y cierre controlados del pico durante cuatro segundos manteniendo la postura de pie, sin emitir comandos de marcha.

La versión 2 corrige el comportamiento de la versión de tres segundos, que cancelaba la apertura de forma permanente si el pico superaba los 4° en cualquiera de los primeros 12 ticks de política. La nueva versión concede 1,3 segundos para que el pico libre se estabilice y exige, en el tick 65, que las últimas diez lecturas estén todas en 4° o menos. El modelo está pensado como diagnóstico simulado ("dashboard simulation") y el propio autor advierte de que no tiene validación en hardware físico.

Su relevancia es acotada pero clara para quien trabaja con políticas robóticas de Pollen Robotics: documenta un patrón de adaptación de una política de locomoción existente para añadir un actuador adicional con lógica de seguridad (cancelación por postura inválida, tasa angular, comando de cuerpo o falta de realimentación de acción previa) y ofrece artefactos de verificación reproducibles (traza de ángulos, 160 tests de simulación, vídeo de replay).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control robótico (adaptación de la política VelStand de MicroDuck) con estado recurrente; no es un transformer ni un modelo de lenguaje |
| Parámetros totales | no disponible (el repo ocupa 0.0 GB según Hugging Face) |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (modelo de robótica; ventana de observación definida por ticks de política, no por tokens) |
| Tipos de cuantización | ONNX cuantizado (tag `base_model:quantized:pollen-robotics/microduck-policies`); no se detallan esquemas concretos |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (librería `microduck`) |

## Arquitectura y entrenamiento

El modelo deriva de `pollen-robotics/microduck-policies`, en concreto de la política VelStand (commit `df9dd1a8dc0d266234776c71637a34a3da255644`), bajo licencia Apache 2.0. La adaptación añade tres elementos: un canal de mandíbula (jaw) sobre las 14 salidas de cuerpo de VelStand, una comprobación de temporización y postura, y estado recurrente. El controlador mantiene las 14 salidas de cuerpo de VelStand con comando de marcha a cero, de modo que el robot permanece de pie mientras el pico se abre hacia 22° y vuelve a cerrarse.

La lógica de seguridad es la parte más elaborada del modelo. La versión anterior cancelaba la apertura de forma permanente si el pico superaba 4° en cualquiera de los primeros 12 ticks de política. La versión 2 permite 1,3 segundos para que el pico libre se asiente y, en el tick 65, exige que las últimas diez lecturas estén todas a 4° o menos; si esa comprobación falla, el pico permanece cerrado. Siguen cancelando el barrido una postura inválida, una tasa angular fuera de rango, un comando de cuerpo inválido o la ausencia de realimentación de la acción previa. No hay reintento automático. Un reset del controlador que pierda tanto el estado como la realimentación de acción suprime el reinicio; perder solo el estado recurrente con realimentación de acción normal puede parecer una nueva invocación.

No se dispone de datos sobre número de tokens, composición del dataset ni uso de RLHF/DPO, porque no es un modelo de lenguaje. El autor no documenta el procedimiento de entrenamiento o ajuste de la adaptación más allá de indicar que los pesos de cuerpo provienen de VelStand.

## Capacidades

- Ejecución de una secuencia de apertura y cierre del pico de cuatro segundos manteniendo la postura de pie (VelStand con comando de marcha a cero).
- Comprobación de postura y temporización: ventana de asentamiento de 1,3 segundos y verificación en el tick 65 de que las últimas diez lecturas están a 4° o menos.
- Cancelación por condiciones inválidas: postura inválida, tasa angular fuera de rango, comando de cuerpo inválido o falta de realimentación de acción previa.
- Gestión de estado recurrente y supresión de reinicio tras reset del controlador.
- Ejecución en simulación mediante el dashboard de MicroDuck (Teach → Find moves → Hub search → Simulate).
- No incluye locomoción, alcance (reach) ni marcha: el modelo no camina ni alcanza objetos.
- No detecta obstrucciones ni confirma agarre.
- No tiene validación en hardware físico según el autor.

## Casos de uso

- Diagnóstico simulado de la mandíbula en el dashboard de MicroDuck: cargar `cagataydev/microduck-sock-jaw-check` desde Teach → Find moves → Hub search, elegir Simulate y verificar que la duración mostrada es de cuatro segundos (la versión de tres segundos es la revisión antigua). Sirve para validar el comportamiento del canal jaw antes de tocar hardware.
- Verificación de lógica de seguridad en políticas robóticas: el modelo documenta un patrón reutilizable de cancelación por postura, tasa angular y realimentación de acción que puede replicarse en otros actuadores añadidos a políticas de locomoción existentes.
- Pruebas de regresión con los artefactos publicados: el repo incluye `trajectory.json` (traza de ángulos), `qualification.json` (160 tests de simulación) y `replay.mp4`, útiles como línea base para comparar revisiones futuras.
- Validación en MuJoCo con condiciones variadas: el autor reporta 96 arranques con offset sobre seis ángulos iniciales y 16 tensiones de alimentación simuladas, todos completando una apertura con pico entre 20,7° y 21,1°, más 64 tests de reset que suprimen aperturas posteriores. Este conjunto sirve como referencia para quien quiera reproducir el protocolo de cualificación.
- Integración en pipelines de evaluación de políticas MicroDuck: al estar en formato ONNX y en la librería `microduck`, puede cargarse en el mismo entorno de simulación que las políticas base para comparar comportamiento del canal jaw frente a VelStand sin jaw.
- Educación y demostración de control con estado recurrente: el caso de "pérdida de estado recurrente con realimentación de acción normal que parece una nueva invocación" es un ejemplo concreto de un fallo sutil en controladores con memoria, útil para explicar por qué el reset debe cubrir estado y realimentación a la vez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en el sentido habitual (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje. El autor sí publica resultados de verificación en simulación:

| Prueba | Resultado |
|---|---|
| Simulación en dashboard | Alcanza 20,9° y regresa a −2,4° |
| MuJoCo, 96 arranques con offset (6 ángulos iniciales × 16 tensiones simuladas) | Los 96 completan una apertura, con pico entre 20,7° y 21,1° |
| Tests de reset (64) | Todos suprimen aperturas posteriores tras el reset y cumplen las comprobaciones de handover en postura de pie |
| Preview | Arranca a 8,2° con realimentación de servo simulada; el último segundo muestra recuperación de postura de pie |

Estas pruebas usan estados iniciales sintéticos y no cubren fallos de servo, interrupciones de hardware ni mandíbulas obstruidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 0.0 GB y el modelo es una política de control pequeña en ONNX; no se publican requisitos de memoria.
- GPU recomendadas: no disponible. Al ser una política de robótica de tamaño reducido, no se documenta hardware de aceleración específico.
- Cabe en GPU de consumo: no disponible como dato explícito; por el tamaño del repo (0.0 GB) es esperable que sí, pero el autor no lo confirma.
- Opciones de despliegue: entorno `microduck` de Pollen Robotics (dashboard con Simulate) y simulación en MuJoCo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. El modelo opera por ticks de política y el autor referencia ventanas de 12 ticks y el tick 65, pero no publica tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cagataydev/microduck-sock-jaw-check` | Política de control MicroDuck (ONNX, diagnóstico de mandíbula) | no disponible (repo 0.0 GB) | no aplica | Apache 2.0 | Hugging Face, librería `microduck` |
| `pollen-robotics/microduck-policies` (VelStand) | Política de locomoción MicroDuck | no disponible | no aplica | Apache 2.0 | Hugging Face; base de este modelo |
| `cagataydev/microduck-sock-jaw-check` (revisión de tres segundos, commit `d8be9c6f`) | Revisión anterior del mismo diagnóstico | no disponible | no aplica | Apache 2.0 | Hugging Face (árbol de revisiones) |

No se conocen otros modelos comparables en la información disponible. La comparación más directa es con la política base VelStand, de la que este modelo hereda las 14 salidas de cuerpo, y con su propia revisión anterior, que cancelaba la apertura de forma permanente ante una lectura superior a 4° en los primeros 12 ticks.

## Limitaciones y advertencias

- No tiene validación en hardware físico: el autor lo declara explícitamente ("Version 2 has no hardware validation"). Debe mantenerse desactivado el control físico mientras se use como diagnóstico.
- No detecta obstrucciones ni confirma agarre: el controlador no puede saber si el pico está bloqueado.
- No camina ni alcanza: el modelo no emite comandos de marcha y no sirve para locomoción.
- Las pruebas usan estados iniciales sintéticos y no cubren fallos de servo, interrupciones de hardware ni mandíbulas obstruidas.
- Sin reintento automático: si falla la comprobación del tick 65 o se cumple una condición de cancelación, el pico permanece cerrado.
- Ambigüedad en el reset: perder solo el estado recurrente con realimentación de acción normal puede parecer una nueva invocación; un reset que pierda estado y realimentación a la vez suprime el reinicio.
- Riesgo de revisión obsoleta: una copia guardada puede quedar fijada a una revisión antigua (la de tres segundos); conviene comprobar que la duración mostrada es de cuatro segundos.
- El preview y el póster están bajo CC BY-NC-SA 4.0, no Apache 2.0: el uso comercial de esos artefactos concretos está restringido aunque los pesos sean Apache 2.0.
- No aplica la advertencia habitual de sesgos o alucinación de modelos de lenguaje, pero sí la de no extrapolar el comportamiento simulado a hardware real sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-jaw-check
- Revisión de tres segundos: https://huggingface.co/cagataydev/microduck-sock-jaw-check/tree/d8be9c6fe9a6d7264ea446e9aa81baf44c8c77e1
- Política base VelStand: https://huggingface.co/pollen-robotics/microduck-policies/tree/df9dd1a8dc0d266234776c71637a34a3da255644
- Repositorio MicroDuck RL de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0 (preview y póster): https://creativecommons.org/licenses/by-nc-sa/4.0/
- Artefactos citados en la model card (relativos al repo): `replay.mp4`, `trajectory.json`, `qualification.json`, `poster.jpg`

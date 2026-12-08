# jaippolito/microduck-rokler-duck

## Resumen

Microduck-rokler-duck es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto Microduck, desarrollado por Pollen Robotics. No se trata de un modelo de lenguaje, sino de una policy que mapea observaciones de 61 dimensiones a 14 acciones de control a 50 Hz, pensada para ejecutarse sobre ruedas (rollers) en el entorno simulado Microduck Arena. El autor del artefacto publicado en Hugging Face es el usuario jaippolito.

El modelo resuelve una tarea concreta: la "Roller Sprint" de 2 metros, una prueba de velocidad en la que el robot debe desplazarse de forma continua. La política es de naturaleza perpetua, es decir, mantiene la marcha indefinidamente hasta que se le indica lo contrario, y se carga en una ranura de política del daemon del robot mediante el comando `robotctl policy load`.

Su relevancia radica en que ejemplifica el flujo de trabajo de entrenamiento y despliegue de políticas de RL para robótica de bajo coste: entrenamiento en simulación con mjlab, exportación a ONNX con el normalizador de observaciones integrado y despliegue directo en hardware real. El repositorio es extremadamente ligero (0,0 GB reportados) y el modelo cuenta con 48 descargas y ningún "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo exportada a ONNX (arquitectura de red no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (schema 2 del manifiesto de políticas de microduck) |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Entorno de entrenamiento | mjlab-microduck 0.1.0 (commit 1efd853be) |
| Tarea | Mjlab-RollerSprint2m-MicroDuck |
| Checkpoint | 850 |
| Semilla | 1 |
| Normalizador | Integrado en `policy.onnx` (se alimenta con observaciones en bruto) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red neuronal (capas, activaciones o número de parámetros). Lo que sí especifica es el pipeline completo: la política se entrena con mjlab, un entorno de simulación física para aprendizaje por refuerzo, sobre la tarea `Mjlab-RollerSprint2m-MicroDuck`, que simula el sprint en rollers de 2 metros en el Microduck Arena. El entrenamiento se ejecutó con 2048 entornos en paralelo, un máximo de 1000 iteraciones, guardado cada 50 iteraciones, semilla 1 y registro en TensorBoard bajo el nombre de ejecución `roller-r1`.

El artefacto exportado incluye el normalizador de observaciones embebido en el propio fichero ONNX, de modo que el consumidor debe alimentar observaciones en bruto sin preprocesado adicional. El entrenamiento se realizó desde un checkout con cambios sin confirmar, según indica el propio autor, y el propio autor advierte de que el proceso no es bit-reproducible entre máquinas: repetir el entrenamiento con el mismo código, `uv.lock`, comando y semilla produce una política comparable, pero no idéntica. No se menciona el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de control motor.

## Capacidades

- Control locomotor continuo del robot Microduck sobre ruedas a 50 Hz.
- Ejecución de una marcha perpetua: mantiene el desplazamiento hasta recibir una orden de parada.
- Mapeo directo de observaciones de 61 dimensiones a 14 acciones de control.
- Normalización de observaciones integrada en el modelo exportado, lo que simplifica la integración con el daemon.
- Carga y despliegue mediante `robotctl policy load <slot> <repo>`.
- Compatibilidad con el manifiesto de políticas schema 2 del daemon de microduck.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Demostración de velocidad en el Microduck Arena: la política está entrenada específicamente para la prueba Roller Sprint de 2 metros, por lo que su uso natural es ejecutar y cronometrar esa prueba con el robot real o en simulación.
- Validación del pipeline de entrenamiento a despliegue: sirve como referencia reproducible para verificar que un flujo mjlab → ONNX → `robotctl` funciona de extremo a extremo en un robot Microduck con rollers.
- Benchmark de políticas de locomoción: al ser una política perpetua con métricas de velocidad, permite comparar el rendimiento de distintas políticas cargadas en la misma ranura del daemon.
- Base para fine-tuning o inicialización: el checkpoint y la configuración de entrenamiento publicados permiten partir de una política funcional para experimentar con variantes de la tarea o del entorno.
- Docencia e investigación en RL aplicado a robótica: el repositorio de retos (`microduck-challenges`) y la simplicidad del modelo lo hacen adecuado para prácticas de entrenamiento con entornos paralelos (2048 envs) y semillas fijas.
- Pruebas de integración del daemon: el modelo permite validar la carga de políticas en ranuras, la gestión de manifiestos schema 2 y el consumo de observaciones en bruto por parte del runtime del robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un vídeo de repetición (`replay.mp4`) de la ejecución de la política en el Roller Sprint de 2 metros del Microduck Arena, pero no proporciona métricas numéricas de velocidad, tiempo de recorrido ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio reporta 0,0 GB y el modelo es un ONNX de política de control, por lo que la huella debería ser muy reducida.
- GPU recomendadas: no disponible. Para el entrenamiento, la model card solo indica el uso de GPU con 2048 entornos paralelos, sin especificar modelo.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del artefacto es plausible que la inferencia quepa en hardware de consumo, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: runtime `microduck` mediante `robotctl policy load`; el formato ONNX permite inferencia con ONNX Runtime, aunque la model card no lo menciona explícitamente.
- Latencia y throughput: la política opera a 50 Hz (20 ms por paso de control); no se publican cifras de latencia de inferencia ni throughput.

## Comparativa con modelos similares

No se dispone de información sobre políticas comparables para el Microduck en la documentación proporcionada. El repositorio `microduck-challenges` podría contener otras políticas de referencia, pero sus datos no se han incluido en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-rokler-duck | no disponible | no aplica | no disponible | no disponible | Hugging Face (48 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está especificada, lo que impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- El modelo está entrenado exclusivamente para la tarea `Mjlab-RollerSprint2m-MicroDuck` sobre rollers; no se espera que funcione en otras configuraciones del robot ni en terrenos distintos.
- El entrenamiento se exportó desde un checkout con cambios sin confirmar, lo que introduce incertidumbre sobre la correspondencia exacta entre el código publicado y los pesos.
- La reproducibilidad no está garantizada: el propio autor advierte de que el RL en GPU no es bit-reproducible entre máquinas.
- No hay datos publicados sobre sesgos, tasas de alucinación ni comportamiento fuera de distribución, más allá del vídeo de repetición.
- Al ser una política perpetua, requiere una orden explícita de parada; en producción debe existir un mecanismo de seguridad independiente que detenga el robot.
- No se documentan los parámetros de la red ni el proceso de exportación a ONNX más allá de la integración del normalizador.
- El número de descargas (48) y la ausencia de "likes" sugieren una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaippolito/microduck-rokler-duck
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Vídeo de repetición: https://huggingface.co/jaippolito/microduck-rokler-duck/resolve/main/replay.mp4
- Póster del vídeo: https://huggingface.co/jaippolito/microduck-rokler-duck/resolve/main/replay-poster.png

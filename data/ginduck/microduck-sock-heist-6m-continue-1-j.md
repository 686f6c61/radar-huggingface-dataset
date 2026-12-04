# GinDuck/microduck-sock-heist-6m-continue-1-j

## Resumen

microduck-sock-heist-6m-continue-1-j es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo resuelve una tarea concreta de manipulación y locomoción: acercarse a un calcetín, agarrarlo y escapar sin ser detectado por los guardias en un escenario de simulación denominado Sock Heist. El autor, GinDuck, lo publica como checkpoint de una ejecución de seguimiento, con un rendimiento reportado de aproximadamente 10 segundos por episodio en sus propias pruebas.

Se trata de una política perpetua (perpetual policy) que se ejecuta de forma continua a 50 Hz hasta recibir una orden de parada, con una observación de 61 dimensiones y 14 acciones de control. El artefacto se distribuye en formato ONNX con el normalizador de observaciones ya integrado, de modo que el robot consume observaciones en bruto. No es un modelo de lenguaje ni un modelo generativo de propósito general: es un controlador específico de tarea para robótica.

La relevancia de esta ficha es acotada: el modelo tiene cero descargas y cero likes, el repositorio ocupa 0.0 GB según los metadatos y no incluye información sobre licencia ni idiomas. Su interés es principalmente como ejemplo reproducible de un pipeline de entrenamiento con mjlab y como artefacto desplegable mediante el daemon robotctl. Los datos disponibles no permiten evaluar su calidad más allá de la afirmación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo entrenada con mjlab (mjlab-microduck 0.1.0); arquitectura de red no especificada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; política perpetua con observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible; se distribuye ONNX (posible cuantización no documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) más manifest.json con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La política se entrenó con mjlab, el framework de simulación y entrenamiento por refuerzo del ecosistema microduck, sobre la tarea Mjlab-SockHeist6m-MicroDuck. El entrenamiento se ejecutó con 4096 entornos paralelos, un máximo de 1500 iteraciones y semilla 1, partiendo del commit 395d47056 de la rama sock-continue del repositorio microduck-challenges. El checkpoint publicado corresponde a la iteración 700 y se apoya en la base mjlab-microduck 0.1.0 en el commit 1efd853be. La ejecución comenzó el 31 de octubre de 2026.

La model card no detalla la topología de la red neuronal, el número de parámetros ni la composición del dataset, que en este caso es generado por el simulador. El autor advierte explícitamente que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el comando con el mismo código, el mismo uv.lock y la misma semilla produce una política comparable, pero no idéntica. El normalizador de observaciones está embebido en policy.onnx, lo que simplifica el despliegue al eliminar el preprocesado manual.

## Capacidades

- Control locomotor y de manipulación del microduck: ejecuta una secuencia de aproximación, agarre del calcetín y huida en el escenario Sock Heist.
- Política perpetua: se ejecuta de forma continua a 50 Hz hasta que se le indique lo contrario, comportándose como una marcha cargada en una ranura de política.
- Interfaz de observación de 61 dimensiones y 14 acciones, con normalización integrada en el artefacto ONNX.
- Despliegue mediante el daemon robotctl con el comando de carga de política por ranura.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües, de visión, audio ni modo de pensamiento.
- No se documentan capacidades de generalización fuera del escenario de entrenamiento.

## Casos de uso

- Demostración de aprendizaje por refuerzo en robótica: sirve como ejemplo reproducible de un pipeline completo de entrenamiento con mjlab, desde el comando de entrenamiento hasta el checkpoint desplegable, útil en docencia y divulgación técnica.
- Prueba de integración del daemon robotctl: permite validar el flujo de carga de políticas por ranura y el consumo de un manifest con esquema 2 en un robot microduck real o simulado.
- Benchmark interno de simulación a realidad: al ser una tarea con condiciones acotadas (guardias, calcetín, límite temporal), facilita medir la brecha entre el rendimiento en simulación y el comportamiento en hardware.
- Base para experimentos de continuación de entrenamiento: la rama sock-continue y el checkpoint 700 permiten partir de este estado y explorar ajustes finos con otras semillas o configuraciones.
- Escenario de evaluación de robustez: la tarea de evasión de guardias en unos 10 segundos permite estudiar la sensibilidad de la política a variaciones del entorno simulado.
- Material para comparativas de políticas: al compartir la misma tarea y el mismo framework, se puede contrastar con otras políticas de la misma familia publicadas por la comunidad microduck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada por el autor es un tiempo de aproximadamente 10 segundos por episodio en sus propias pruebas, sin datos de tasa de éxito, varianza entre episodios ni evaluación en hardware real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio figura como 0.0 GB y no se documenta el número de parámetros, aunque por la naturaleza de la tarea se espera un modelo de pocos millones de parámetros.
- GPU recomendadas: no disponibles; para el entrenamiento se emplearon 4096 entornos paralelos, lo que requiere una GPU de datacenter, pero el autor no especifica el modelo utilizado.
- Compatibilidad con GPU de consumo: no confirmada; la inferencia ONNX de una política de este tipo es plausible en CPU o en GPU de gama media, pero no hay datos que lo respalden.
- Opciones de despliegue: ONNX Runtime como vía natural dado el formato de pesos, y el daemon robotctl con el comando `sudo robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-continue-1-j`.
- Latencia y throughput estimados: no disponibles; la política opera a 50 Hz según la model card, pero no se documentan tiempos de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Contexto / observación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-heist-6m-continue-1-j | Política RL (ONNX) | Sock Heist en microduck | 61-D obs, 14 acciones, 50 Hz | no disponible | Hugging Face, 0 descargas |
| Otras políticas de microduck-challenges | Política RL | Tareas del repositorio de retos | Variable según tarea | no disponible | Repositorio público de Pollen Robotics |
| Políticas de locomotion para cuadrúpedos comerciales | Política RL | Locomoción genérica | Variable | habitualmente propietaria | No públicas en la mayoría de casos |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una política entrenada en simulación, puede heredar sesgos del escenario y de la distribución de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de los modelos de lenguaje, pero existe riesgo de comportamiento fuera de distribución ante observaciones no vistas durante el entrenamiento.
- Limitaciones de contexto o idioma: no aplica idioma; la política está acotada a la tarea Sock Heist y a la morfología del microduck.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no se puede asumir permiso de uso comercial sin contactar con el autor.
- Reproducibilidad: el propio autor advierte que el entrenamiento no es reproducible bit a bit entre máquinas.
- Madurez: cero descargas y cero likes, sin validación externa conocida; el rendimiento reportado procede únicamente de las pruebas del autor.
- Despliegue: requiere el daemon robotctl y el esquema 2 del manifiesto de políticas, lo que limita su uso fuera del ecosistema microduck.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-continue-1-j
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos microduck: https://github.com/pollen-robotics/microduck-challenges
- Enlace externo citado en la model card (QuackPack): https://www.imundo.ch/quackpack/

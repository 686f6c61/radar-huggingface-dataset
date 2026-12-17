# GinDuck/microduck-sock-heist-6m-daily-1-d

## Resumen

`sock-heist-6m-daily-1-d` es una política de control para el robot bípedo microduck, publicada por el usuario GinDuck dentro de un flujo de entrenamiento diario de políticas de locomoción con refuerzo. El modelo no es un modelo de lenguaje: es una política de control entrenada con aprendizaje por refuerzo (RL) en simulación para ejecutar una marcha perpetua que recorre aproximadamente 6 metros en unos 10 segundos, correspondiente a la tarea `Mjlab-SockHeist6m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`.

El artefacto se distribuye en formato ONNX (`policy.onnx`) junto con un `manifest.json` que sigue el esquema 2 del manifiesto de políticas de microduck, y se carga en el robot mediante el comando `robotctl policy load`. La observación tiene 61 dimensiones y la acción 14 dimensiones a 50 Hz, con el normalizador de observaciones integrado en el propio ONNX.

Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de un pipeline de RL con `mjlab` (4096 entornos paralelos, 600 iteraciones máximas) y como política lista para cargar en el robot físico mediante el daemon `robotctl`, dentro de un ecosistema de retos y competiciones ("Arena") de microduck.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con aprendizaje por refuerzo (arquitectura de red no especificada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control a 50 Hz) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Tarea | `Mjlab-SockHeist6m-MicroDuck` |
| Checkpoint | 40 (semilla 3) |
| Tamaño del repositorio | 0.0 GB (según la información de Hugging Face) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, número de parámetros ni tipo de política). Lo que sí se documenta es el proceso de entrenamiento: política de refuerzo entrenada en el entorno `Mjlab-SockHeist6m-MicroDuck` del repositorio `microduck-challenges`, rama `daily-1`, commit `32c69bc64`, sobre la base `mjlab-microduck 0.1.0 @ 1efd853be`. El entrenamiento se lanzó el 2026-12-15 con 4096 entornos paralelos, un máximo de 600 iteraciones del agente, semilla 3 y registro en TensorBoard con el nombre de ejecución `daily-1`.

El checkpoint publicado es el 40, entrenado "un poco más con una nueva semilla" respecto a la ejecución anterior, y logra una marcha de aproximadamente 6 metros en unos 10 segundos. El autor advierte explícitamente de que el entrenamiento con RL en GPU no es reproducible bit a bit entre máquinas: repetir el comando con el mismo código, `uv.lock` y semilla produce una política comparable, no los mismos pesos. El normalizador de observaciones está embebido en `policy.onnx`, de modo que el robot debe alimentar observaciones en crudo.

## Capacidades

- Locomoción bípeda perpetua: la política ejecuta una marcha continua ("runs until told otherwise") que se mantiene activa hasta que se le indique lo contrario.
- Control a 50 Hz con observaciones de 61 dimensiones y acciones de 14 dimensiones.
- Integración con el daemon `robotctl` mediante carga en un slot de política (`robotctl policy load <slot> ...`).
- Compatibilidad con el esquema 2 de manifiesto de políticas de microduck.
- Inferencia en ONNX con normalización de observaciones incluida.
- No dispone de generación de texto, razonamiento, visión, tool calling, capacidades multilingües ni modo de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Despliegue en el robot físico microduck: cargar la política en un slot con `robotctl policy load` para que el robot ejecute la marcha de forma autónoma y continua durante la sesión de pruebas.
- Evaluación comparativa de políticas en la Arena: el autor mantiene competiciones y copas ("Arena race and cup") en las que esta política compite frente a otras del mismo repositorio, permitiendo comparar distancias y tiempos (≈6 m en ≈10 s).
- Reproducción de experimentos de RL: usar el comando documentado con `uv sync`, 4096 entornos y semilla 3 para validar el pipeline de entrenamiento y obtener una política comparable.
- Base para ajuste fino o continuación de entrenamiento: al partir de un checkpoint de 40 iteraciones sobre la tarea `Mjlab-SockHeist6m-MicroDuck`, sirve como punto de partida para experimentos de mayor duración o con otras semillas.
- Integración en aplicaciones de seguimiento: el autor enlaza la app QuackPack para iPhone, que permite seguir las carreras y copas de la Arena; esta política puede aparecer como participante en dichas competiciones.
- Pruebas de robustez de locomoción: al ser una política de marcha perpetua, es útil para medir deriva, estabilidad y consumo en ejecuciones largas sobre el robot real.
- Referencia de formato de artefacto: el par `policy.onnx` + `manifest.json` (esquema 2) sirve como ejemplo de empaquetado de políticas para el daemon de microduck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la métrica de la tarea: aproximadamente 6 metros recorridos en unos 10 segundos (velocidad media aproximada de 0,6 m/s).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio figura como 0.0 GB y la política se ejecuta en el propio robot, por lo que el requisito de memoria es mínimo.
- GPU recomendadas: no aplica para inferencia en el robot; el entrenamiento se realizó con RL en GPU con 4096 entornos paralelos, pero no se especifica el modelo de GPU utilizado.
- Cabe en GPU de consumo: sí, previsiblemente cualquier GPU de consumo es suficiente para inferencia, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: `robotctl` (daemon de microduck) con carga en slot; el artefacto es un `policy.onnx` ejecutable con runtime ONNX.
- Latencia y throughput estimados: no disponibles; el control opera a 50 Hz (periodo de 20 ms), lo que fija el presupuesto de latencia por paso.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. La única referencia dentro del mismo ecosistema es la ejecución previa de la serie `daily-1` de GinDuck, de la que este checkpoint 40 es una continuación con nueva semilla; no se publican métricas comparativas entre ambas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sock-heist-6m-daily-1-d | no disponible | no aplica | ≈6 m en ≈10 s | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una política de RL entrenada en simulación, es esperable una brecha sim-a-real (sim-to-real gap) no cuantificada en la información disponible.
- Riesgo de alucinación: no aplica (no es un modelo de lenguaje).
- Limitaciones de contexto o idioma: no aplica; la limitación relevante es la ventana de observación de 61 dimensiones y la frecuencia fija de 50 Hz.
- Licencia: no disponible, por lo que no puede confirmarse la viabilidad de uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Reproducibilidad: el propio autor advierte de que el entrenamiento con RL en GPU no es reproducible bit a bit; repetir el comando produce una política comparable, no los mismos pesos.
- Alcance: el modelo está especializado en una única tarea (`Mjlab-SockHeist6m-MicroDuck`) y en un único robot (microduck); no es transferible sin más a otras plataformas.
- Madurez: el repositorio registra 0 descargas y 0 likes, y el tamaño declarado es 0.0 GB, lo que sugiere un artefacto muy pequeño y sin validación externa publicada.
- Dependencia de infraestructura: requiere el daemon `robotctl` y el esquema 2 de manifiesto; un cambio de esquema o de versión del daemon podría romper la carga.
- Normalización: el normalizador está embebido en el ONNX; alimentar observaciones ya normalizadas produciría un comportamiento incorrecto.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-d
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack: https://www.imundo.ch/quackpack/

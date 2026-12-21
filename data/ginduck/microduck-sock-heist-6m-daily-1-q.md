# GinDuck/microduck-sock-heist-6m-daily-1-q

## Resumen

`sock-heist-6m-daily-1-q` es una política de control entrenada mediante aprendizaje por refuerzo para el robot bípedo microduck de Pollen Robotics. Se trata de un checkpoint (número 170) del entrenamiento diario `daily-1`, que consigue un desplazamiento de aproximadamente 10 segundos sobre 6 metros, lo que corresponde a una velocidad media cercana a 0,6 m/s. El modelo no es un modelo de lenguaje: es una política perpetua de locomoción que se ejecuta a 50 Hz y se carga en una ranura de política del firmware del robot.

La política recibe observaciones de 61 dimensiones y emite 14 acciones de control articular. El repositorio incluye `policy.onnx`, un grafo ONNX en el que el normalizador de observaciones está integrado, de modo que la política consume observaciones en bruto sin preprocesado externo. La tarea de entrenamiento se denomina `Mjlab-SockHeist6m-MicroDuck` y forma parte del conjunto de retos `microduck-challenges` de Pollen Robotics.

Su relevancia es acotada pero clara: demuestra un flujo de trabajo reproducible de extremo a extremo para robótica de bajo coste, desde la simulación con mjlab hasta el despliegue en el robot físico mediante `robotctl`. El repositorio figura con 0 descargas y 0 likes, tamaño de 0,0 GB y licencia no especificada, por lo que debe tratarse como un artefacto experimental de investigación más que como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control entrenada por refuerzo; se distribuye como grafo ONNX) |
| Parametros totales | No disponible (el nombre del repositorio sugiere aproximadamente 6 millones, sin confirmar) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (política reactiva a 50 Hz; sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (el sufijo `-q` del nombre sugiere cuantización, sin detalle) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` con esquema 2 de microduck |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red: no se especifica si es un MLP, una red recurrente o un transformer pequeño. Lo que sí se documenta es la interfaz de la política: 61 dimensiones de observación, 14 acciones y frecuencia de control de 50 Hz, con un normalizador de observaciones embebido en el propio grafo ONNX. La política es de tipo perpetuo, es decir, se ejecuta de forma continua hasta que se le indique lo contrario, y se carga en una ranura de política del demonio `robotctl` del microduck.

El entrenamiento se realizó con mjlab (versión base `mjlab-microduck 0.1.0`, commit `1efd853be`), sobre la rama `daily-1` del repositorio `microduck-challenges` (commit `32c69bc64`), con el identificador de tarea `Mjlab-SockHeist6m-MicroDuck`, semilla 3 y checkpoint 170. El comando de reproducción emplea 4096 entornos paralelos, un máximo de 600 iteraciones del agente y registro en TensorBoard. El autor advierte explícitamente de que el entrenamiento por refuerzo en GPU no es reproducible bit a bit entre máquinas: repetir el mismo comando con la misma semilla produce una política comparable, no los mismos pesos.

## Capacidades

- Locomoción bípeda continua: la política genera una marcha perpetua a 50 Hz que se ejecuta hasta recibir una orden de parada.
- Desplazamiento de aproximadamente 6 metros en unos 10 segundos, según la descripción del checkpoint.
- Control articular de 14 acciones a partir de 61 observaciones en bruto, con normalización integrada en el modelo.
- Despliegue directo en el robot físico mediante `sudo robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-q`.
- Compatibilidad con el manifiesto de políticas de microduck (esquema 2), lo que permite cargarla como una ranura de política más.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Competición en la Arena de microduck: la política está entrenada específicamente para la tarea `SockHeist6m` y puede inscribirse en carreras y copas de la Arena, con seguimiento desde la aplicación QuackPack.
- Investigación en locomoción bípeda de bajo coste: sirve como línea base reproducible para comparar políticas entrenadas con mjlab sobre el mismo robot y la misma tarea.
- Desarrollo de pipelines de aprendizaje por refuerzo: el repositorio documenta el comando exacto de entrenamiento, la versión de `uv.lock` y el commit, lo que facilita reproducir el flujo completo en un entorno de laboratorio.
- Validación de despliegue sim-to-real: al distribuirse como ONNX con normalizador embebido, permite probar la cadena completa de transferencia de simulación a robot físico con `robotctl`.
- Docencia y formación en robótica: el modelo y su manifiesto ilustran el formato de política de microduck y el uso de ranuras de política en un robot real de forma segura y acotada.
- Experimentación con semillas y checkpoints: al ser un checkpoint intermedio (170) de un entrenamiento diario, resulta útil para estudiar la evolución de la marcha y la variabilidad entre semillas.
- Integración en aplicaciones de seguimiento: el autor enlaza la aplicación QuackPack para seguir carreras y copas, por lo que la política puede formar parte de demostraciones públicas de robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es que el checkpoint completa aproximadamente 6 metros en unos 10 segundos, sin métricas comparativas formales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el modelo se ejecuta como un grafo ONNX de política de control, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no aplica para inferencia en el robot; el entrenamiento se realizó con 4096 entornos paralelos, lo que requiere una GPU de gama alta, aunque no se especifica el modelo concreto.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño reducido del artefacto, aunque no se documenta un requisito mínimo.
- Opciones de despliegue: `robotctl` del demonio de microduck (carga en ranura de política); el formato ONNX permite además ejecución con ONNX Runtime en otros entornos.
- Latencia y throughput estimados: la política opera a 50 Hz, es decir, 20 ms por paso de control; no se publican mediciones de latencia adicionales.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la categoría de políticas de locomoción para el robot microduck y no se han encontrado alternativas documentadas en la información disponible.

## Limitaciones y advertencias

- Licencia no especificada: no se indica si se permite uso comercial, modificación o redistribución; debe consultarse al autor antes de cualquier uso fuera de investigación.
- Artefacto experimental: 0 descargas y 0 likes, creado y actualizado en 2026, sin evidencia de validación por terceros.
- Entrenamiento no reproducible bit a bit: el propio autor advierte de que la misma semilla y el mismo comando producen políticas comparables, no idénticos pesos.
- Tarea muy específica: está entrenada para la tarea `SockHeist6m` y no se documenta su generalización a otros terrenos, velocidades u objetivos.
- Arquitectura no documentada: se desconoce la red interna, lo que dificulta el análisis de robustez y sesgos de control.
- El sufijo `-q` sugiere cuantización, pero no se detalla el esquema ni su impacto en el rendimiento.
- Sin métricas formales de éxito, estabilidad ni consumo energético; el único dato es la distancia y el tiempo aproximados.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de NLP ni usarse para tareas de texto, visión o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-q
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos microduck: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack: https://www.imundo.ch/quackpack/

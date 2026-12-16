# GinDuck/microduck-sock-heist-6m-daily-1-b

## Resumen

`microduck-sock-heist-6m-daily-1-b` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje: es un agente de control continuo que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, destinado a ejecutar una marcha perpetua ("sock-heist walker") que recorre aproximadamente 6 metros en unos 10 segundos.

Lo publica el usuario GinDuck como parte de una serie de checkpoints diarios ("daily-1", checkpoint 20, semilla 3) dentro del repositorio de retos `microduck-challenges`. El interés radica en que es un ejemplo reproducible de entrenamiento RL a escala (4096 entornos paralelos, 600 iteraciones) para robótica de bajo coste, empaquetado en ONNX con el normalizador de observaciones integrado para su despliegue directo en el robot mediante `robotctl`.

El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta, lo que indica un artefacto experimental de un proyecto de investigación abierto más que un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal de control; arquitectura interna no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política reactiva de 61-D de observación por paso) |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política se entrenó con aprendizaje por refuerzo en el entorno `Mjlab-SockHeist6m-MicroDuck`, dentro del repositorio `pollen-robotics/microduck-challenges` (rama `daily-1`, commit `32c69bc64`). El entrenamiento partió de la base `mjlab-microduck 0.1.0` (commit `1efd853be`), con 4096 entornos paralelos, 600 iteraciones máximas, semilla 3 y registro en TensorBoard, iniciado el 15 de diciembre de 2026. El checkpoint publicado es el 20.

El modelo es una política perpetua ("perpetual"): no tiene condición de terminación y sigue generando acciones indefinidamente, lo que la hace adecuada como marcha cargada en una ranura de política del robot. La observación es de 61 dimensiones y la acción de 14 dimensiones a 50 Hz. El normalizador de observaciones está integrado en `policy.onnx`, de modo que el robot alimenta observaciones en bruto. La reproducibilidad no es bit a bit: el propio autor advierte que el RL en GPU no es determinista entre máquinas, por lo que repetir el comando con la misma semilla produce una política comparable, no idéntica.

## Capacidades

- Control locomotor continuo de un robot cuadrúpedo microduck mediante política reactiva a 50 Hz.
- Generación de una marcha perpetua sin condición de parada, apta para cargarse en una ranura de política del daemon `robotctl`.
- Consumo de observaciones en bruto de 61 dimensiones con normalización embebida en el ONNX.
- Emisión de 14 acciones de control por paso.
- Ejecución de una tarea de desplazamiento ("sock-heist") de aproximadamente 6 metros en unos 10 segundos.
- No dispone de capacidades de lenguaje, visión, tool calling, razonamiento multietapa ni multilingüismo: es exclusivamente un controlador de robótica.

## Casos de uso

- Marcha base para el robot microduck: cargar la política en una ranura con `sudo robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-b` para que el robot camine de forma continua sin intervención.
- Experimentación en robótica de bajo coste: usar el checkpoint como referencia reproducible para comparar políticas en el reto `SockHeist6m` del repositorio `microduck-challenges`.
- Benchmarking de entrenamiento RL: servir como punto de comparación (checkpoint 20, semilla 3) frente a otros checkpoints de la serie `daily-1` para evaluar el efecto de más iteraciones o distintas semillas.
- Integración en competiciones y demos: el autor menciona carreras y copas del Arena seguidas desde iPhone con QuackPack, por lo que la política puede emplearse como participante en esas pruebas.
- Investigación en simulación a realidad: al estar en ONNX con normalizador integrado, facilita trasladar una política entrenada en mjlab a un robot físico sin reimplementar el preprocesado.
- Docencia y formación en RL aplicado: el comando de reproducción completo (`uv sync`, `uv run train ...`) permite a estudiantes reproducir el pipeline de entrenamiento con 4096 entornos y 600 iteraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica declarada en la model card es cualitativa: la política recorre aproximadamente 6 metros en unos 10 segundos ("about 10 s over 6 m").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y no se detalla el número de parámetros de la red.
- GPU recomendadas: no disponible para inferencia; para el entrenamiento el autor emplea 4096 entornos paralelos en GPU (modelo de entrenamiento masivo, típicamente requiere GPU de gama alta tipo A100/H100, aunque no se especifica).
- Cabe en GPU de consumo: no disponible; al ser una política de control de dimensión reducida (61 observaciones, 14 acciones), es plausible que la inferencia sea ligera, pero no hay datos confirmados.
- Opciones de despliegue: ejecución en el robot mediante `robotctl policy load` con `policy.onnx` y `manifest.json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: la política opera a 50 Hz (paso de 20 ms), según la model card; no se publican latencias medidas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de la misma categoría (políticas RL para microduck) con datos de parámetros, contexto o rendimiento. El único punto de comparación mencionado son otros checkpoints de la propia serie `daily-1` del autor, sin métricas publicadas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Reproducibilidad no bit a bit: el RL en GPU no es determinista entre máquinas; la misma semilla produce políticas comparables, no idénticas.
- Política perpetua sin condición de parada: el robot seguirá ejecutando la marcha hasta que se le indique lo contrario, lo que exige gestión externa de parada.
- Entrenada para una tarea concreta (`SockHeist6m`): no es una política generalista y su comportamiento fuera de esa tarea no está caracterizado.
- Sin datos de sesgos, alucinación o multilingüismo: no aplican a un controlador de robótica, pero tampoco hay evaluación de robustez ante perturbaciones, terreno variable o fallos de sensores.
- Artefacto experimental: 0 descargas y 0 likes, sin benchmarks publicados; no debe tratarse como política lista para producción sin validación propia.
- Dependencia de la infraestructura microduck: requiere el daemon `robotctl` y el esquema 2 de manifiesto de políticas; no es portable a otros robots sin adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-b
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos microduck: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (Arena, carreras y copas): https://www.imundo.ch/quackpack/

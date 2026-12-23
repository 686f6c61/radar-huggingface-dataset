# GinDuck/microduck-sock-heist-6m-daily-1-v

## Resumen

microduck-sock-heist-6m-daily-1-v es una política de control para robots articulados del proyecto microduck, desarrollada por el usuario GinDuck y publicada en Hugging Face. Se trata de un modelo de aprendizaje por refuerzo (reinforcement learning) entrenado con el framework mjlab y exportado a ONNX, pensado para ejecutarse en el robot microduck de Pollen Robotics como una política perpetua que controla la marcha del robot de forma continua.

El modelo recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, lo que corresponde a un controlador de bajo nivel para las articulaciones del robot. La tarea entrenada, denominada "sock-heist 6m", consiste en que el robot camine aproximadamente 6 metros en unos 10 segundos. Es el checkpoint 220 de la rama daily-1, entrenado con la semilla 3 y basado en mjlab-microduck 0.1.0.

Su relevancia es limitada fuera del ecosistema microduck: es un artefacto de investigación y competición (Arena races y cups) con cero descargas y cero likes en el momento de la consulta, y no está pensado como modelo de propósito general. Aun así, sirve como ejemplo reproducible de un pipeline completo de RL para robótica con exportación a ONNX y despliegue en hardware real mediante el daemon robotctl.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (RL) exportada a ONNX; arquitectura de red no detallada en la información disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (distribución en ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política sigue el paradigma de aprendizaje por refuerzo para control motor: observaciones de 61 dimensiones como entrada y 14 acciones como salida, ejecutándose a 50 Hz de forma perpetua. El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que el robot debe alimentar observaciones en bruto. El entrenamiento se realizó con mjlab-microduck 0.1.0 (commit 1efd853be) sobre la tarea `Mjlab-SockHeist6m-MicroDuck`, en la rama `daily-1` del repositorio microduck-challenges (commit 32c69bc64), con 4096 entornos paralelos, 600 iteraciones máximas, semilla 3 y registro en TensorBoard.

El autor advierte explícitamente que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el mismo comando con la misma semilla produce una política comparable, no los mismos pesos. No se documentan detalles sobre la arquitectura interna de la red (capas, función de activación, algoritmo RL concreto como PPO o SAC) ni sobre el dataset o entorno de simulación más allá de la referencia a mjlab.

## Capacidades

- Control de locomoción del robot microduck: genera una marcha perpetua a 50 Hz a partir de 61 observaciones.
- Ejecución de la tarea "sock-heist 6m": desplazamiento de aproximadamente 6 metros en unos 10 segundos.
- Integración con el daemon robotctl mediante carga en un slot de política (`robotctl policy load`).
- Normalización de observaciones integrada en el propio ONNX, sin preprocesado externo.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Competición en la Arena de microduck: la política está entrenada específicamente para la tarea sock-heist de 6 metros, por lo que puede cargarse directamente en un robot microduck para participar en carreras y copas gestionadas desde la app QuackPack.
- Demostración de locomoción en hardware real: sirve para validar que una política entrenada en simulación (mjlab) se transfiere al robot físico mediante el daemon robotctl y el formato ONNX.
- Punto de partida para experimentos de RL: el repositorio microduck-challenges y el comando de reproducción documentado permiten reentrenar con otras semillas o checkpoints para comparar políticas.
- Investigación en transferencia sim-a-real: al ser una política perpetua con observaciones en bruto, es útil como caso de estudio de robustez de controladores RL en un robot de bajo coste.
- Benchmarking de infraestructura de entrenamiento: la configuración de 4096 entornos y 600 iteraciones sirve como referencia de carga para evaluar GPUs en pipelines de RL con mjlab.
- Integración en aplicaciones de seguimiento de carreras: el enlace a QuackPack sugiere su uso dentro de un ecosistema de visualización de resultados de la Arena, aunque el modelo en sí solo aporta la política de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica mencionada en la model card es cualitativa: aproximadamente 10 segundos para recorrer 6 metros en la tarea sock-heist.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y la política es un ONNX de tamaño no documentado, presumiblemente pequeño para ejecutarse en el controlador del robot.
- GPU recomendadas: no aplica para inferencia (la política se ejecuta en el robot a 50 Hz); para reentrenamiento, la configuración de 4096 entornos paralelos requiere una GPU de gama alta, aunque no se especifica el modelo.
- Cabe en consumer GPU: sí para inferencia (se ejecuta en el propio robot microduck); para entrenamiento no se documenta.
- Opciones de despliegue: daemon robotctl del proyecto microduck (`sudo robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-v`); runtime ONNX.
- Latencia y throughput estimados: control a 50 Hz (20 ms por ciclo) según la model card; no se detallan tiempos de cómputo por inferencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros modelos comparables de políticas RL para microduck ni alternativas de la misma categoría con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Tarea muy específica: la política está entrenada para sock-heist de 6 metros y no es generalizable a otras tareas de control sin reentrenamiento.
- Reproducibilidad limitada: el propio autor indica que el entrenamiento RL no es reproducible bit a bit entre máquinas.
- Sin documentación de arquitectura interna ni de número de parámetros, lo que dificulta el análisis técnico y la comparación.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de uso o validación independiente.
- Dependencia del ecosistema microduck: requiere el daemon robotctl y el esquema 2 del manifiesto de políticas; no es portable a otros robots sin adaptación.
- Sin datos de sesgos, alucinación ni idioma porque no es un modelo de lenguaje, pero tampoco se documentan métricas de robustez ante perturbaciones físicas.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-v
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- App QuackPack: https://www.imundo.ch/quackpack/

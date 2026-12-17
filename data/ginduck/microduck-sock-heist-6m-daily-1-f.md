# GinDuck/microduck-sock-heist-6m-daily-1-f

## Resumen

microduck-sock-heist-6m-daily-1-f es una politica de control por refuerzo (reinforcement learning) entrenada para el robot cuadrupedo microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un policy checkpoint que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, pensado para ejecutarse de forma continua ("perpetual") sobre el robot fisico. El autor, GinDuck, lo publica como parte de una serie de checkpoints diarios ("daily-1", checkpoint 60, semilla 3) orientados a la tarea Sock Heist de 6 metros.

El modelo se distribuye en formato ONNX con el normalizador de observaciones ya integrado en `policy.onnx`, de modo que la politica consume observaciones en bruto. La relevancia es acotada pero concreta: demuestra un flujo reproducible de entrenamiento con GPU (mjlab, 4096 entornos paralelos, 600 iteraciones) y despliegue directo en robot mediante `robotctl`, dentro del ecosistema de retos y competiciones de microduck (Arena, QuackPack).

No hay informacion sobre licencia, idiomas ni tamano de pesos en la metadata disponible; el repositorio figura con 0.0 GB y cero descargas, lo que sugiere un artefacto experimental de bajo perfil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de reinforcement learning para control robotico (sin detalles de red disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (politica de control; 61-D observacion, 14 acciones, 50 Hz) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del policy manifest de microduck) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red (capas, tamano, tipo de policy). Lo que si se especifica es la interfaz: observacion de 61 dimensiones, 14 acciones, frecuencia de control de 50 Hz, y comportamiento perpetuo (la politica se ejecuta en bucle hasta que se le indique lo contrario, cargada en un slot de politica del daemon `robotctl`). El normalizador de observaciones esta embebido en `policy.onnx`, por lo que se alimentan observaciones sin preprocesar.

El entrenamiento se realizo con el framework mjlab (base `mjlab-microduck 0.1.0 @ 1efd853be`) sobre la tarea `Mjlab-SockHeist6m-MicroDuck`, del repositorio `pollen-robotics/microduck-challenges` (rama `daily-1`, commit `32c69bc64`). Se usaron 4096 entornos paralelos, 600 iteraciones maximas del agente, semilla 3 y registro en TensorBoard, con inicio el 2026-12-15T07:43:15Z. El autor advierte que el entrenamiento con RL en GPU no es bit-reproducible entre maquinas: repetir el comando con el mismo codigo, `uv.lock` y semilla produce una politica comparable, no los mismos pesos. El checkpoint 60 corresponde a un entrenamiento "un poco mas alla" con nueva semilla, con un rendimiento aproximado de 10 s sobre 6 m.

## Capacidades

- Locomocion cuadrupeda continua para el robot microduck (politica perpetua de marcha).
- Control en tiempo real a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Ejecucion de la tarea "sock-heist" de 6 metros (recorrido de 6 m en aproximadamente 10 s).
- Integracion directa con el daemon `robotctl` mediante `robotctl policy load <slot> <repo>`.
- Consumo de observaciones en bruto gracias al normalizador embebido en el ONNX.
- No dispone de generacion de texto, vision, tool calling, agentes ni capacidades multilingues: es exclusivamente una politica de control motor.

## Casos de uso

- Despliegue en robot fisico microduck: cargar la politica en un slot con `robotctl policy load` y ejecutar la marcha de forma continua para recorrer 6 m en competiciones o pruebas de campo, aprovechando que la politica es perpetua y no requiere reinicio.
- Competiciones Arena y seguimiento via QuackPack: usar el checkpoint como participante en las carreras de microduck y seguir los resultados en la app QuackPack, ya que el autor lo publica como parte de su serie diaria de entrenamiento.
- Reproduccion de experimentos de RL: clonar `microduck-challenges` en el commit `32c69bc64`, sincronizar con `uv` y relanzar el entrenamiento con 4096 entornos para obtener una politica comparable y validar el pipeline.
- Comparacion de checkpoints y semillas: evaluar el efecto de la semilla 3 y del checkpoint 60 frente a otros checkpoints de la serie daily-1 en la misma tarea Sock Heist.
- Base para fine-tuning o continuacion de entrenamiento: partir de este checkpoint como inicializacion para tareas de locomocion mas exigentes dentro del mismo simulador mjlab.
- Integracion en pipelines de investigacion en robotica: servir la politica ONNX en un bucle de control a 50 Hz para estudiar estabilidad de marcha, consumo o transferencia sim-a-real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la descripcion cualitativa del autor: aproximadamente 10 s para recorrer 6 m en la tarea Sock Heist con el checkpoint 60.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano de la red no se especifica; el repo figura con 0.0 GB, lo que sugiere un artefacto muy pequeno).
- GPU recomendadas: no disponible para inferencia; para entrenamiento se emplearon 4096 entornos paralelos en GPU (modelo concreto no especificado).
- Cabe en consumer GPU: previsiblemente si, dado el caracter ligero de una politica de control a 50 Hz, aunque no se confirma en la informacion.
- Opciones de despliegue: runtime ONNX en el robot via `robotctl` (daemon de microduck); el entrenamiento se ejecuta con `uv run train` sobre mjlab.
- Latencia y throughput estimados: control a 50 Hz (20 ms por paso); no se publican cifras de latencia de inferencia ni throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros checkpoints ni politicas comparables con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de reutilizarlo en produccion.
- Entrenamiento no bit-reproducible: el propio autor advierte que repetir el comando con la misma semilla produce una politica comparable, no los mismos pesos.
- Especifico de hardware: la politica esta entrenada para el microduck (61-D observacion, 14 acciones, 50 Hz) y no es transferible a otros robots sin reentrenamiento.
- Rendimiento modesto y experimental: ~10 s sobre 6 m en el checkpoint 60, con cero descargas y cero likes; es un artefacto de serie diaria, no una politica validada en produccion.
- Sin datos de arquitectura, parametros ni benchmarks: dificulta evaluar robustez, sesgos de simulacion o generalizacion sim-a-real.
- Dependencia del ecosistema microduck: requiere el daemon `robotctl` y el manifest schema 2 para su carga; fuera de ese entorno no es directamente utilizable.
- Riesgo de sobreajuste al simulador mjlab: no hay evidencia publicada de transferencia al robot fisico en condiciones reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-f
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- App QuackPack (seguimiento de carreras): https://www.imundo.ch/quackpack/

# GinDuck/microduck-sock-heist-6m-daily-1-i

## Resumen

`sock-heist-6m-daily-1-i` es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. Forma parte de la serie diaria del autor GinDuck y corresponde al checkpoint 90 de un entrenamiento con semilla 3 sobre la tarea `Mjlab-SockHeist6m-MicroDuck`, orientada a que el robot camine unos 6 metros en aproximadamente 10 segundos.

La política es perpetua (se ejecuta de forma continua hasta que se le indique lo contrario) y opera a 50 Hz, consumiendo observaciones de 61 dimensiones y produciendo 14 acciones. Se distribuye en formato ONNX con el normalizador de observaciones integrado en el propio fichero `policy.onnx`, lo que permite alimentar observaciones en bruto sin preprocesado adicional.

Su relevancia es acotada: no es un modelo de lenguaje ni de propósito general, sino un artefacto de investigación en robótica de código abierto vinculado al ecosistema microduck y a la plataforma QuackPack. El repositorio no ocupa espacio apreciable (0,0 GB) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL para control robótico; red neuronal no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política reactiva de 61-D observación por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red neuronal en la información disponible. Se trata de una política de aprendizaje por refuerzo entrenada con el framework `mjlab` (versión base `mjlab-microduck 0.1.0 @ 1efd853be`) sobre la tarea `Mjlab-SockHeist6m-MicroDuck`, en la rama `daily-1` del repositorio `pollen-robotics/microduck-challenges` (commit `32c69bc64`).

El entrenamiento se ejecutó con 4096 entornos paralelos (`--env.scene.num-envs 4096`), un máximo de 600 iteraciones del agente (`--agent.max-iterations 600`), semilla 3 y registro en TensorBoard. El autor advierte que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el mismo comando con la misma semilla produce una política comparable, no pesos idénticos. El checkpoint publicado corresponde al paso 90.

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck: genera una marcha perpetua a 50 Hz.
- Consumo de observaciones de 61 dimensiones y emisión de 14 acciones por paso.
- Normalización de observaciones integrada en el modelo ONNX, de modo que acepta observaciones en bruto.
- Ejecución continua hasta recibir una orden de parada o cambio de política.
- Carga directa en un robot mediante el comando `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-i`.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Investigación en locomoción de cuadrúpedos: sirve como línea base reproducible para comparar políticas entrenadas con distintas semillas y checkpoints dentro de la tarea `Mjlab-SockHeist6m-MicroDuck`.
- Despliegue en el robot microduck: se carga en una ranura de política con `robotctl` y se ejecuta en tiempo real a 50 Hz para hacer caminar al robot unos 6 metros en torno a 10 segundos.
- Competiciones y demos en QuackPack: el autor vincula el modelo a las carreras y copas de la Arena que se siguen desde la app QuackPack, por lo que encaja como política participante en esos eventos.
- Evaluación de pipelines de RL con mjlab: permite validar el flujo completo de entrenamiento, exportación a ONNX e integración del manifiesto schema 2 en un caso concreto.
- Estudio de robustez de políticas perpetuas: al ejecutarse de forma indefinida, es útil para analizar deriva, estabilidad de la marcha y comportamiento ante perturbaciones en el robot físico.
- Referencia para desarrolladores del ecosistema microduck: ilustra el formato esperado de un paquete de política (ONNX con normalizador embebido más `manifest.json`) que otros autores pueden replicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento mencionado en la model card es cualitativo y específico de la tarea: aproximadamente 10 segundos para recorrer unos 6 metros en el escenario sock-heist.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo es una política de control de tamaño reducido, pero no se publica el número de parámetros.
- GPU recomendadas: no disponible. El entrenamiento se realizó con 4096 entornos paralelos, lo que sugiere el uso de GPU de datacenter, pero no se especifica el hardware.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: ejecución en el robot mediante `robotctl` (daemon de microduck); el artefacto es un `policy.onnx`, por lo que en principio puede ejecutarse con cualquier runtime ONNX, aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponibles; la política está diseñada para operar a 50 Hz (20 ms por paso).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de la serie daily ni modelos comparables con datos de parámetros, contexto o rendimiento. Como referencia del mismo ecosistema, el propio autor menciona la rama `daily-1` y el checkpoint 90 como parte de una serie de entrenamientos diarios, pero sin cifras que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial o redistribución; conviene contactar con el autor antes de reutilizarlo en producción.
- Modelo altamente especializado: solo es válido para la tarea `Mjlab-SockHeist6m-MicroDuck` y el robot microduck; no generaliza a otras tareas ni plataformas.
- Reproducibilidad limitada: el propio autor indica que el entrenamiento con RL en GPU no es reproducible bit a bit entre máquinas, por lo que los pesos exactos no se pueden regenerar de forma determinista.
- Sin métricas publicadas: no hay benchmarks, curvas de recompensa ni tasas de éxito documentadas en la información disponible.
- Sin datos de sesgo o alucinación aplicables, al no ser un modelo de lenguaje; el riesgo principal es el fallo físico de la marcha en el robot real.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia externa sobre su funcionamiento.
- Dependencia de infraestructura específica: requiere el daemon `robotctl` y el esquema de manifiesto schema 2 de microduck para su carga.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-i
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack: https://www.imundo.ch/quackpack/

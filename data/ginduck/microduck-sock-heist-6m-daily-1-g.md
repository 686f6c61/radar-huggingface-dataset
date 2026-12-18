# GinDuck/microduck-sock-heist-6m-daily-1-g

## Resumen

`sock-heist-6m-daily-1-g` es una política de control entrenada con aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. Forma parte de una serie de checkpoints publicados diariamente por el usuario GinDuck dentro de las competiciones microduck-challenges, y corresponde al checkpoint 70 de la rama `daily-1`. El modelo resuelve una tarea concreta de locomoción: recorrer aproximadamente 6 metros en unos 10 segundos, con una política perpetua que se ejecuta de forma continua hasta que se le indica lo contrario.

Técnicamente es un modelo de política (policy) que consume observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, empaquetado en formato ONNX con el normalizador de observaciones integrado en el propio fichero. No es un modelo de lenguaje ni tiene parámetros de tipo transformer: es una red neuronal de control entrenada con RL en el simulador mjlab-microduck. Su relevancia es práctica para la comunidad de robótica open source: permite cargar una política entrenada en un robot real mediante el comando `robotctl policy load` y reproducir el entrenamiento con el código y la configuración publicados.

El repositorio es muy reciente (creado el 18 de diciembre de 2026), tiene 0 descargas y 0 likes, y no declara licencia ni idiomas. El tamaño del repo es de 0.0 GB, lo que indica que los pesos son muy ligeros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (RL); arquitectura interna no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible; el artefacto se distribuye en ONNX |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

El modelo es una política de aprendizaje por refuerzo entrenada en el simulador mjlab-microduck (versión 0.1.0, commit `1efd853be`) sobre la tarea `Mjlab-SockHeist6m-MicroDuck`, perteneciente al repositorio `pollen-robotics/microduck-challenges`. La política opera a 50 Hz, recibe observaciones de 61 dimensiones y emite 14 acciones. El normalizador de observaciones está integrado en `policy.onnx`, de modo que el robot puede alimentar observaciones en bruto sin preprocesado adicional.

El entrenamiento se realizó con 4096 entornos en paralelo, 600 iteraciones máximas del agente, semilla 3, logger de TensorBoard y nombre de ejecución `daily-1`, sobre la rama `daily-1` en el commit `32c69bc64`. El checkpoint publicado es el 70, iniciado el 15 de diciembre de 2026. El autor indica que el entrenamiento no es bit-reproducible entre máquinas: reproducir el comando produce una política comparable, no los mismos pesos. No se dispone de información sobre la composición del dataset de entrenamiento, el algoritmo RL concreto ni si hubo fases de ajuste posteriores.

## Capacidades

- Locomoción perpetua: la política se ejecuta de forma continua hasta que se le indica lo contrario, manteniendo una marcha estable.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 acciones, adaptado a la cinemática del robot microduck.
- Normalización de observaciones integrada en el fichero ONNX, lo que simplifica la integración en el robot.
- Carga directa en un robot real mediante `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-g`.
- Compatibilidad con el manifiesto de políticas microduck (schema 2), lo que permite su gestión por slots en el daemon.
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso: es exclusivamente un controlador de locomoción.

## Casos de uso

- Competiciones de robótica: la política está pensada para participar en las carreras y copas de la Arena de microduck, donde el robot debe recorrer distancias de forma autónoma; su entrenamiento específico para la tarea `SockHeist6m` la hace adecuada para pruebas cronometradas de aproximadamente 6 metros.
- Demostraciones de locomoción en robot real: cargando la política en un slot con `robotctl policy load`, se puede mostrar una marcha estable en el microduck físico sin entrenamiento adicional.
- Investigación en aprendizaje por refuerzo aplicado a robótica: el repositorio publica el código, el commit y el comando exacto de entrenamiento, lo que permite reproducir y modificar la política como punto de partida para experimentos con otras semillas o hiperparámetros.
- Benchmarking de políticas en simulación: al estar empaquetada en ONNX con normalizador integrado, puede evaluarse en pipelines de simulación o en el daemon microduck para comparar checkpoints de la serie `daily-1`.
- Integración en aplicaciones de seguimiento: el autor menciona QuackPack como aplicación iOS para seguir las carreras y copas de la Arena, por lo que la política sirve como contenido ejecutable asociado a esas competiciones.
- Desarrollo de controladores por slots: el formato de manifiesto schema 2 permite cargar y descargar políticas en caliente en el daemon, útil para probar distintas políticas (por ejemplo, checkpoints de la misma serie) en un mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que la política recorre aproximadamente 6 metros en unos 10 segundos, sin métricas formales de recompensa, éxito o comparación con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 0.0 GB y los pesos son una política de control de dimensiones reducidas (61 observaciones, 14 acciones), por lo que es previsible que quepa en cualquier dispositivo con capacidad de ejecutar ONNX.
- GPU recomendadas: no se especifican; al ser una política de control a 50 Hz, la inferencia puede ejecutarse en CPU o en hardware embebido del robot.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, aunque no se han publicado requisitos concretos.
- Opciones de despliegue: el daemon microduck mediante `robotctl policy load`; el artefacto ONNX puede ejecutarse con ONNX Runtime u otros runtimes compatibles.
- Latencia y throughput estimados: no disponibles; la política está diseñada para operar a 50 Hz (20 ms por paso).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La serie `daily-1` de GinDuck incluye otros checkpoints de la misma tarea, pero no se han facilitado sus datos. Tampoco se han proporcionado políticas alternativas de microduck para comparar parámetros, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se declara licencia en el repositorio, por lo que el uso comercial o la redistribución de los pesos no están claramente autorizados.
- Tarea muy específica: la política está entrenada para la tarea `SockHeist6m` y no se garantiza su funcionamiento en otras tareas o entornos.
- Reproducibilidad limitada: el propio autor advierte de que el entrenamiento con RL en GPU no es bit-reproducible entre máquinas; repetir el comando produce una política comparable, no los mismos pesos.
- Sin benchmarks formales: no hay métricas publicadas de éxito, recompensa o robustez, solo una descripción cualitativa del tiempo de recorrido.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.
- Dependencia del ecosistema microduck: requiere el daemon y el manifiesto schema 2 de microduck para su carga en robot.
- Sin información sobre sesgos, alucinación o idiomas: no aplica a un modelo de control, pero tampoco se documentan limitaciones de dominio (terrenos, perturbaciones, variaciones de hardware).

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-g
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack: https://www.imundo.ch/quackpack/

# GinDuck/microduck-sock-heist-6m-daily-1-w

## Resumen

`microduck-sock-heist-6m-daily-1-w` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. Se publica como un checkpoint ("checkpoint 230") de la variante `daily-1`, asociado a la tarea `Mjlab-SockHeist6m-MicroDuck` del repositorio `microduck-challenges`, con semilla 3 y entrenamiento iniciado el 15 de diciembre de 2026.

El modelo no es un modelo de lenguaje: es una política perpetua que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, empaquetada en un archivo `policy.onnx` con el normalizador de observaciones ya integrado. Su relevancia es acotada y experimental: se trata de un artefacto de un experimento diario de entrenamiento de locomoción ("sock-heist walker") con un rendimiento declarado de aproximadamente 10 s para recorrer unos 6 m, sin descargas ni "likes" en el momento de la consulta.

El repositorio ocupa 0.0 GB según Hugging Face, lo que sugiere un artefacto muy pequeño, coherente con una red de política ligera para un robot de bajo coste. No hay información sobre arquitectura de red, número de parámetros ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para robot; red neuronal de la que no se detalla topología) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política perpetua; observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (exportación a ONNX) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red. Se sabe que la política opera sobre un espacio de observación de 61 dimensiones y un espacio de acción de 14 dimensiones a 50 Hz, y que el normalizador de observaciones está embebido en `policy.onnx`, de modo que el robot debe alimentar observaciones en bruto. El artefacto se carga en una ranura de política del daemon mediante `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-w`.

El entrenamiento se realizó con la tarea `Mjlab-SockHeist6m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, rama `daily-1`, commit `32c69bc64`, checkpoint 230, semilla 3, sobre `mjlab-microduck 0.1.0 @ 1efd853be`. El comando de reproducción usa `--env.scene.num-envs 4096`, `--agent.max-iterations 600`, logger de TensorBoard y nombre de ejecución `daily-1`. El autor advierte explícitamente de que el entrenamiento con RL en GPU no es reproducible bit a bit entre máquinas: repetir el comando con la misma semilla produce una política comparable, no los mismos pesos.

## Capacidades

- Locomoción cuadrúpeda perpetua: la política se ejecuta de forma continua ("runs until told otherwise") como marcha cargada en una ranura de política.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Tarea específica de "sock-heist": el autor reporta aproximadamente 10 s para recorrer unos 6 m.
- Normalización de observaciones integrada en el ONNX, sin preprocesado externo.
- Carga y despliegue mediante `robotctl` en el daemon de microduck.
- No se documentan capacidades de visión, lenguaje, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Investigación en locomoción con RL: usar la política como línea base reproducible para comparar checkpoints de la rama `daily-1` en la tarea `Mjlab-SockHeist6m-MicroDuck`, ejecutando el comando de entrenamiento documentado con `uv` y 4096 entornos.
- Demostraciones de robot de bajo coste: cargar la política en una ranura del microduck con `robotctl policy load` para exhibir una marcha entrenada en simulación y evaluar su transferencia al hardware.
- Evaluación de pipelines de simulación a realidad: medir el tiempo de recorrido de 6 m en el robot físico frente al reportado en entrenamiento (unos 10 s) para cuantificar la brecha sim-real.
- Integración en competiciones o carreras de la Arena: el autor enlaza QuackPack para seguir carreras y copas de la Arena en iPhone, por lo que la política puede emplearse como participante en esas pruebas.
- Benchmarking de políticas ONNX en el daemon: servir como ejemplo mínimo de manifiesto schema 2 y política perpetua para validar el flujo de carga `robotctl` en el repositorio del daemon.
- Docencia y formación en RL aplicado a robótica: el flujo completo (`git clone`, `uv sync`, `uv run train ...`) permite que estudiantes reproduzcan un entrenamiento con 4096 entornos y 600 iteraciones y comparen políticas resultantes.
- Estudio de reproducibilidad en RL: dado que el autor documenta la no reproducibilidad bit a bit, la política sirve como caso de estudio para analizar la varianza entre ejecuciones con la misma semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es cualitativo y de tarea: aproximadamente 10 s para recorrer unos 6 m en la tarea `sock-heist` con el checkpoint 230.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB, lo que indica un artefacto muy pequeño, pero no se detalla la red.
- GPU recomendadas: no disponible para inferencia. Para el entrenamiento documentado se emplean 4096 entornos paralelos y 600 iteraciones con `mjlab-microduck`, lo que en la práctica requiere una GPU de gama alta, aunque el autor no especifica modelo.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ejecución en el robot mediante `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-w`; inferencia ONNX con el runtime del daemon de microduck. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de robótica).
- Latencia y throughput: la política opera a 50 Hz por diseño (20 ms por paso); no se publican mediciones adicionales de latencia.

## Comparativa con modelos similares

No se dispone de información sobre políticas comparables en la documentación proporcionada. Como referencia interna del mismo autor y familia, la propia rama `daily-1` de `microduck-challenges` genera políticas comparables con la misma receta y semilla, pero el autor indica que no son idénticas bit a bit. No hay datos de parámetros, contexto ni rendimiento de alternativas que permitan una tabla comparativa.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Tarea muy específica ("sock-heist"): la política está entrenada para un objetivo concreto y no se documenta generalización a otras tareas de locomoción.
- Rendimiento modesto: unos 10 s para 6 m implica una velocidad media aproximada de 0.6 m/s, sin datos de estabilidad, consumo o tasa de caídas.
- No reproducibilidad bit a bit: el propio autor advierte que reentrenar con la misma semilla y comando produce una política comparable, no los mismos pesos.
- Sin información sobre sesgos, alucinación o idiomas: no aplican como tales, pero tampoco se documentan modos de fallo de la política.
- Dependencia de la versión del daemon y del esquema de manifiesto: `manifest.json` sigue el schema 2 de `docs/policy-manifest.md` del repositorio del daemon, por lo que cambios de esquema pueden romper la carga.
- Sin validación externa publicada: 0 descargas y 0 "likes" en Hugging Face en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-w
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- QuackPack (seguimiento de carreras de la Arena): https://www.imundo.ch/quackpack/
- Resultado de búsqueda web sin relación con el modelo (obituarios): https://www.dead-people.com/last-30-days

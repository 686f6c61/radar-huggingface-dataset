# DenRakEiw/microduck-gradient-ascent-v9-own-policy-0708

## Resumen

`microduck-gradient-ascent-v9-own-policy-0708` es una política de control por refuerzo para el robot bípedo microduck de Pollen Robotics (observación de 61 dimensiones, 14 acciones discretas, frecuencia de control de 50 Hz). Lo publica el usuario DenRakEiw como un ajuste fino (*finetune*) sobre `dafrost22/microduck-rosscomp-hill-get-your-own-policy`, y está etiquetado con el pipeline `robotics` y la librería `microduck`. El objetivo declarado es una marcha perpetua: el modelo se ejecuta de forma continua hasta recibir una orden de parada y se carga en una ranura de política del demonio `robotctl`.

La relevancia de este repositorio es más metodológica que de rendimiento: la red subyacente es propia del autor (dos capas ocultas de 256 unidades que además reciben altura, velocidad y distancia), entrenada primero imitando la marcha de la política base de dafrost22 y después optimizada para velocidad con PPO sobre una réplica en GPU de la física de la Arena. El dato "0,708 s" corresponde al tiempo de referencia de la entrada en la Arena, según la model card, en simulación y con la advertencia explícita de que no debe usarse en un robot real.

Un detalle crítico: el repositorio tiene un tamaño de 0,0 GB y la propia model card indica que la red entrenada no se incluye en el archivo, ya que la Arena no entrega altura, velocidad y distancia a sus participantes. Lo que se distribuye es la reproducción de cinco carreras grabadas, reconocidas a partir de la pose inicial, más un `policy.onnx` y un `manifest.json` (esquema 2 del manifiesto de políticas de microduck).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control (perceptrón multicapa, no transformer); dos capas ocultas de 256 unidades según la model card |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; bucle de control a 50 Hz con observación de 61 dimensiones y 14 acciones |
| Tipos de cuantización | No disponible; exportación en ONNX (`policy.onnx`) con normalizador de observaciones integrado |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (la model card solo expone una petición informal de atribución denominada "regla de la casa") |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con el esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La política es una red MLP de dos capas ocultas de 256 neuronas que consume observaciones de 61 dimensiones (que incluyen altura, velocidad y distancia en la versión entrenada) y emite 14 acciones a 50 Hz. El entrenamiento se hizo en dos fases: primero aprendizaje por imitación de la marcha de la política incluida en `dafrost22/microduck-rosscomp-hill-get-your-own-policy`, y después optimización para velocidad mediante PPO en una copia GPU de la física de la Arena. Para parte del entrenamiento se usó la velocidad media (distancia sobre tiempo) de `jrubiosainz/microduck-hill-d36-own-policy-64d902d3`, `jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6` y `jrubiosainz/microduck-hill-d49-own-policy-9e9856ae` como referencia, sin reutilizar acciones grabadas de esas políticas. Tampoco se emplearon carreras de dafrost22, ni total ni parcialmente.

Según la model card, el entrenamiento se ejecutó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, con cambios sin confirmar en el checkout de exportación, y el código se escribió con agentes de IA. El archivo publicado no contiene la red entrenada (la Arena no suministra las señales de altura, velocidad y distancia que necesita), sino la reproducción de cinco carreras grabadas que se reconocen por la pose inicial; desde cualquier otra pose inicial actúa una red propia anterior del autor denominada `songkran-duck_6027`.

## Capacidades

- Locomoción bípeda perpetua en simulación: la política se ejecuta indefinidamente hasta recibir una orden de parada, encargada de generar una marcha completa.
- Control reactivo a partir de 61 observaciones y 14 acciones discretas a 50 Hz.
- Reproducción de cinco carreras registradas, identificadas por la pose inicial.
- Uso como profesor (*teacher*): la model card invita expresamente a entrenar nuevas políticas a partir de esta sin restricciones formales.
- No es un modelo de lenguaje: no hay generación de texto, razonamiento, código, matemáticas, visión, audio ni *tool calling*.
- No dispone de modo *thinking* ni de etiquetas think.
- Sin capacidades multilingües: la lista de idiomas no está disponible porque no aplica al tipo de modelo.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: sirve como política inicial (*baseline*) o como profesor en esquemas de imitación para entrenar agentes bípedos con `pollen-robotics/microduck_rl`.
- Evaluación comparativa de marchas en simulador: permite medir velocidad y estabilidad frente a las políticas de `jrubiosainz` y `dafrost22` en las mismas condiciones de física de la Arena.
- Despliegue dentro del demonio `robotctl` sobre el robot microduck: `sudo robotctl policy load <slot> DenRakEiw/microduck-gradient-ascent-v9-own-policy-0708` carga la política con el normalizador de observaciones ya integrado en `policy.onnx`, por lo que se alimentan observaciones sin procesar.
- Estación de reproducción de carreras registradas: el archivo permite volver a mostrar las cinco carreras oficiales detectándolas por la pose inicial, útil para demos o depuración de escenarios.
- Pruebas de compatibilidad del manifiesto de políticas: es un ejemplo real de `manifest.json` conforme al esquema 2 (`docs/policy-manifest.md` del repositorio del demonio), aprovechable para validar herramientas de carga de políticas.
- Punto de partida para ajuste fino propio: la model card autoriza explícitamente entrenar políticas derivadas y renombrarlas libremente, lo que lo convierte en un ejercicio práctico para equipos que quieran experimentar con PPO sobre física simulada.
- No es adecuado para robótica física real: la propia model card advierte "simulation only, not for a real robot".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona un tiempo de referencia de 0,708 s como entrada en la Arena, sin desglose de métricas ni comparación tabulada con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y no se publica el tamaño de los pesos. Por la arquitectura descrita (dos capas ocultas de 256 unidades) la huella sería mínima, pero no hay cifras confirmadas.
- GPU recomendadas: no disponible. La model card solo indica que el entrenamiento con PPO se hizo en una copia GPU de la física de la Arena, sin especificar modelo.
- ¿Cabe en GPU de consumo? No disponible; no se publica ni el consumo ni el tamaño real del artefacto.
- Opciones de despliegue: `robotctl policy load <slot> <repo>` según la model card; `policy.onnx` es ejecutable mediante runtimes ONNX estándar. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: el bucle de control es de 50 Hz (20 ms por paso) según la descripción del robot; no se publican medidas de latencia ni de *throughput* de la política.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acciones | Licencia | Disponibilidad |
|---|---|---|---|---|
| DenRakEiw/microduck-gradient-ascent-v9-own-policy-0708 | MLP de política (PPO sobre imitación) | 61-D / 14 acciones a 50 Hz | No disponible | Hugging Face, repo de 0,0 GB, 0 descargas, 0 likes |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política base del ajuste (incluye la red de partida) | No disponible | No disponible | Hugging Face |
| jrubiosainz/microduck-hill-d36-own-policy-64d902d3 | Política de referencia de velocidad | No disponible | No disponible | Hugging Face |
| jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6 | Política de referencia de velocidad | No disponible | No disponible | Hugging Face |
| jrubiosainz/microduck-hill-d49-own-policy-9e9856ae | Política de referencia de velocidad | No disponible | No disponible | Hugging Face |

No hay datos públicos de parámetros, contexto ni rendimiento del resto de políticas, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente "not for a real robot"; no debe cargarse en un robot físico.
- El repositorio no contiene la red entrenada. Lo que se distribuye es la reproducción de cinco carreras grabadas reconocidas por la pose inicial; desde cualquier otra pose inicial la conducta observada corresponde a la red anterior `songkran-duck_6027`, no a la política v9 descrita.
- Licencia no disponible: no hay texto de licencia reconocible; la única condición expresada es una petición informal de atribución (llamar a los derivados "DenRakEiw's Unpaid Intern" si se pulen o editan las carreras grabadas), sin valor legal claro para uso comercial.
- Tamaño de repositorio de 0,0 GB y arquitectura de pesos no verificable: resulta imposible reproducir el entrenamiento o auditar los pesos a partir del artefacto publicado.
- Reproducibilidad del entrenamiento comprometida: la exportación se hizo desde un checkout con cambios sin confirmar (rama `denrakeiw-070`, commit `6c0b5d452`) y el código se generó con agentes de IA, sin detalles de hiperparámetros, número de pasos ni composición de datos.
- Riesgo de sobreajuste a las condiciones de la Arena: la física empleada en PPO es una copia en GPU del simulador, por lo que la transferencia a otras físicas o al robot real no está documentada.
- Sesgos y alucinación no aplican en el sentido habitual de modelos de lenguaje, pero sí existe el riesgo típico de políticas de RL entrenadas con objetivos de velocidad: comportamientos frágiles ante perturbaciones fuera de la distribución de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación externa ni comunidad que confirme el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-gradient-ascent-v9-own-policy-0708
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Políticas de referencia de velocidad:
  - https://huggingface.co/jrubiosainz/microduck-hill-d36-own-policy-64d902d3
  - https://huggingface.co/jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6
  - https://huggingface.co/jrubiosainz/microduck-hill-d49-own-policy-9e9856ae
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento citado: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (URL no disponible en la información proporcionada)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` del repositorio del demonio (URL no disponible en la información proporcionada)

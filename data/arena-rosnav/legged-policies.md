# arena-rosnav/legged-policies

## Resumen

Legged policies es un repositorio de políticas de locomoción para robots con patas, distribuidas en formato ONNX y creadas por el proyecto Arena (organización arena-rosnav). El repositorio agrupa, en carpetas independientes, políticas entrenadas por terceros y convertidas a ONNX para su uso directo en simulación y despliegue robótico. La única carpeta publicada hasta la fecha es `unitree_rl_gym`, que contiene políticas para los robots humanoides Unitree G1, H1 y H1 2.

El problema que resuelve es la distribución de controladores de locomoción ya entrenados en un formato portable e independiente del framework de entrenamiento original. Las políticas proceden de TorchScript y se han convertido a ONNX sin modificar los pesos, de modo que pueden ejecutarse con runtimes de inferencia estándar en lugar de requerir el stack completo de entrenamiento de Unitree.

Su relevancia actual es práctica: facilita integrar controladores de marcha en pipelines de robótica (simuladores, ROS, control en bucle) con un formato abierto y ligero. El repositorio no incluye datos de arquitectura, tamaño ni contexto, ya que no es un modelo de lenguaje sino un conjunto de políticas de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de control neuronal (redes con memoria LSTM según la model card) exportadas a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; entrada de observaciones y estado recurrente `hidden_state`/`cell_state`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | per-folder; la carpeta `unitree_rl_gym` es BSD-3-Clause, el resto según cada carpeta |
| Formato de pesos | ONNX (convertido desde TorchScript, pesos sin cambios) |

## Arquitectura y entrenamiento

La model card indica que las políticas de la carpeta `unitree_rl_gym` mantienen memoria recurrente mediante LSTM: aceptan `hidden_state` y `cell_state` como entradas y devuelven `next_hidden_state` y `next_cell_state`. No se detallan el número de capas, el tamaño de las capas ocultas, la dimensionalidad de las observaciones ni de las acciones.

Las políticas originales provienen del repositorio `unitreerobotics/unitree_rl_gym` en el commit `276801e` y se han convertido de TorchScript a ONNX sin alterar los pesos. No se especifican en la información disponible los datos de entrenamiento, el algoritmo de aprendizaje por refuerzo ni el entorno de simulación utilizados en el entrenamiento original.

## Capacidades

- Generación de comandos de locomoción para robots humanoides Unitree G1, H1 y H1 2 a partir de observaciones.
- Control con memoria recurrente mediante estado LSTM explícito (`hidden_state`, `cell_state`).
- Ejecución portable en formato ONNX con runtimes estándar.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código, visión ni tool calling.
- No se documentan capacidades multilingües ni modos especiales.

## Casos de uso

- Simulación de locomoción en Arena: cargar las políticas ONNX en el simulador del proyecto Arena para controlar los robots G1, H1 y H1 2 en entornos de evaluación.
- Integración en ROS: ejecutar las políticas con un runtime ONNX dentro de un nodo ROS para controlar la marcha del robot en tiempo real.
- Evaluación comparativa de controladores: usar las políticas convertidas como línea base frente a otros controladores en experimentos de navegación.
- Despliegue en hardware Unitree: llevar las políticas a los robots G1, H1 o H1 2 sin necesidad del stack de entrenamiento original.
- Investigación en aprendizaje por refuerzo: reutilizar las políticas como punto de partida o referencia en estudios de locomoción.
- Pruebas de integración de pipelines robóticos: validar la cadena de inferencia ONNX con estado recurrente antes de desplegar controladores propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0.0 GB y las políticas ONNX son ligeras, pero no se especifica el tamaño de los ficheros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el formato ONNX y el tamaño reducido del repo es probable que se ejecuten en CPU o GPU de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: cualquier runtime compatible con ONNX (ONNX Runtime, entre otros); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Robots | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arena-rosnav/legged-policies | Políticas de locomoción | G1, H1, H1 2 | ONNX | per-folder (BSD-3-Clause en `unitree_rl_gym`) | Hugging Face |
| unitreerobotics/unitree_rl_gym | Políticas de locomoción | G1, H1, H1 2 | TorchScript | BSD-3-Clause | GitHub |
| Otras políticas de locomoción | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es per-folder: cada carpeta tiene su propia licencia y debe revisarse individualmente antes de su uso comercial.
- La información disponible no detalla sesgos, riesgos de alucinación ni limitaciones de contexto, al no tratarse de un modelo de lenguaje.
- No se documentan los requisitos de observación ni el formato exacto de las entradas y salidas más allá del estado LSTM, lo que puede dificultar la integración sin consultar el código fuente.
- No se especifican datos de entrenamiento, robustez ni comportamiento fuera de distribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/arena-rosnav/legged-policies
- Proyecto Arena: https://github.com/voshch/Arena
- Repositorio de origen de las políticas: https://github.com/unitreerobotics/unitree_rl_gym

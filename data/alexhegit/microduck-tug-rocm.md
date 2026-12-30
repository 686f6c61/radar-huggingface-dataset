# alexhegit/microduck-tug-rocm

## Resumen

`alexhegit/microduck-tug-rocm` es una política de control para un robot caminante de la familia Microduck, publicada por el usuario alexhegit como entrada para el evento `tug-of-war` de la Microduck Arena. No es un modelo de lenguaje: es un controlador neuronal que recibe 61 observaciones y emite 14 objetivos de posición articular para los actuadores del robot, ejecutándose a 50 Hz en un formato ONNX compacto.

El modelo se entrenó con aprendizaje por refuerzo (PPO) sobre el simulador MuJoCo, mediante el proyecto `microduck_rl_unilab`, y se destaca que el entrenamiento se realizó en una GPU AMD con ROCm. Según la model card, la política resuelve una marcha `sprint_race_v2` adaptada al evento, con un remapeo del comando de tracción de -0,30 a +0,15 y objetivos a prueba de NaN, alcanzando un desplazamiento local de +109,9 cm y 5 victorias de 5 en enfrentamientos tipo "pozo" (pit wins).

Es relevante ahora porque demuestra un flujo completo de entrenamiento RL y despliegue de políticas robóticas en ONNX sobre hardware AMD ROCm, y porque el repositorio es un espejo de la política mantenida en `alexhegit/microduck-policies` (`tug-xl330-unilab-v1`), que conserva el mismo SHA-256 del archivo `policy.onnx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (no se detalla la arquitectura interna; política entrenada con PPO) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (política de control; ventana de observación de 61 entradas por paso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

Otras especificaciones: 61 observaciones de entrada, 14 salidas de objetivos de posición articular, frecuencia de inferencia de 50 Hz, pipeline `robotics`, entrena­miento en MuJoCo con `microduck_rl_unilab`, GPU de entrenamiento AMD ROCm.

## Arquitectura y entrenamiento

La información disponible no especifica la topología exacta de la red (número de capas, anchuras, funciones de activación). Se describe como una política `microduck-policy` exportada a ONNX que mapea 61 observaciones del robot y su entorno a 14 objetivos de posición articular, a una frecuencia de control de 50 Hz. El entrenamiento se realizó con PPO (Proximal Policy Optimization) en el simulador físico MuJoCo, usando el repositorio `microduck_rl_unilab` de rocPAI-Forge, y se ejecutó en una GPU AMD con ROCm.

Las innovaciones destacables documentadas por el autor son de carácter de control y robustez, no arquitectónicas: una marcha `sprint_race_v2` específica para la competición, un remapeo de la consigna de tracción de -0,30 a +0,15, y salvaguardas para evitar valores NaN en los objetivos articulares. El número de tokens, muestras de entrenamiento, composición del dataset y si hubo técnicas posteriores como DPO o RLHF no están disponibles (y no aplican en el sentido habitual de un LLM).

## Capacidades

- Control de locomoción de un robot caminante tipo Microduck en la tarea de "tug-of-war" (tira y afloja) a 50 Hz.
- Política de evento específica `sprint_race_v2` con remapeo de comando de tracción a +0,15.
- Robustez numérica: objetivos articulares NaN-safe, lo que reduce fallos catastróficos en simulación y despliegue.
- Desplazamiento local documentado de +109,9 cm y 5/5 victorias en enfrentamientos de tipo pit.
- Entrada de 61 observaciones y salida de 14 objetivos de posición articular listos para actuadores.
- Exportación ONNX, lo que permite inferencia portable en CPU, GPU o aceleradores compatibles.
- No incluye capacidades de lenguaje, visión, audio, tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Competición en la Microduck Arena: la política es directamente ejecutable como entrada del evento `tug-of-war`, con inferencia a 50 Hz y salidas articulares compatibles con el entorno de evaluación de la Arena.
- Investigación en aprendizaje por refuerzo para robótica: sirve como política de referencia entrenada en MuJoCo con PPO para reproducir o comparar estrategias de locomoción y tracción con `microduck_rl_unilab`.
- Despliegue de políticas ONNX en hardware heterogéneo: al estar exportada en ONNX, puede integrarse en runtimes de inferencia en CPU o GPU para validar el control embebido sin dependencias de frameworks de entrenamiento.
- Benchmark de pipelines ROCm en robótica: documenta un caso real de entrenamiento RL en GPU AMD y permite medir tiempos de entrenamiento e inferencia en esa plataforma.
- Estrategias de robustez numérica: úsese como ejemplo de diseño de políticas con objetivos NaN-safe y remapeos de comandos para tareas de contacto y tracción.
- Prototipado de controladores para robots caminantes de bajo coste: una política compacta a 50 Hz con 14 salidas puede probarse en plataformas educativas o de investigación con actuadores posicionales.
- Pruebas de transferencia sim-to-real: la política sirve como baseline para medir cuánto se degrada el rendimiento al pasar de MuJoCo a una plataforma física.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las métricas incluidas en la model card son especificas del evento: desplazamiento local de +109,9 cm, 5/5 victorias en enfrentamientos pit, y remapeo de comando de tracción de -0,30 a +0,15.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio declara un tamaño de 0,0 GB y un único archivo ONNX (`policy.onnx`), lo que sugiere un modelo muy pequeño.
- GPU recomendadas: no hay una recomendación publicada; el entrenamiento se realizó en una GPU AMD con ROCm, y la inferencia ONNX puede ejecutarse en CPU o en GPU NVIDIA/AMD compatibles.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido y la frecuencia de 50 Hz, aunque no hay datos oficiales de consumo de memoria.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) sobre CPU, GPU o aceleradores compatibles; ejecución a 50 Hz en el bucle de control del entorno Microduck Arena.
- Latencia y throughput estimados: no disponible; el requisito de control es de 20 ms por paso (50 Hz).

## Comparativa con modelos similares

| Modelo | Tipo | Entradas/salidas | Contexto o horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alexhegit/microduck-tug-rocm | Política RL para robot caminante | 61 observaciones / 14 objetivos articulares | Control a 50 Hz | Apache-2.0 | ONNX en Hugging Face |
| tug-xl330-unilab-v1 (alexhegit/microduck-policies) | Misma política (copia mantenida) | 61 / 14 | Control a 50 Hz | Apache-2.0 | ONNX en Hugging Face |
| Otras políticas de la Microduck Arena | Políticas RL para distintos eventos | No disponible | No disponible | No disponible | Hugging Face Spaces |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada; la única comparación documentada es la identidad de SHA-256 entre `policy.onnx` de este repositorio y `tug-xl330-unilab-v1.onnx` del repositorio de políticas mantenido.

## Limitaciones y advertencias

- Es un espejo: la versión mantenida y actualizada es `tug-xl330-unilab-v1` en `alexhegit/microduck-policies`; este repositorio solo se conserva para entradas existentes de la Arena.
- Es una política específica de tarea y de evento (`tug-of-war`, marcha `sprint_race_v2`); no debe esperarse generalización a otras tareas de control sin reentrenamiento.
- No es un modelo de lenguaje: no ofrece generación de texto, razonamiento, código ni capacidades multilingües, y las etiquetas de idioma no están disponibles.
- No se especifica la arquitectura interna ni el número de parámetros, lo que dificulta auditar el comportamiento o estimar memoria con precisión.
- Riesgo de sobreajuste al simulador MuJoCo: no hay evidencia publicada de transferencia sim-to-real.
- Los resultados reportados (+109,9 cm, 5/5 pit wins) son métricas del evento y no benchmarks independientes reproducidos.
- La exportación ONNX puede requerir matching exacto de la versión de opset y del orden de las 61 observaciones y 14 salidas; cualquier desviación puede producir objetivos articulares incorrectos.
- Aunque la licencia Apache-2.0 permite uso comercial, la responsabilidad por el despliegue físico de un controlador robótico no está cubierta por el autor.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/alexhegit/microduck-tug-rocm
- Repositorio de políticas mantenido: https://huggingface.co/alexhegit/microduck-policies/tree/main/policies/tug-xl330-unilab-v1
- ONNX mantenido: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/tug-xl330-unilab-v1/tug-xl330-unilab-v1.onnx
- Repositorio de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena

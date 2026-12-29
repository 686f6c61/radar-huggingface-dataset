# ducido/RSS_checkpoint_on_SO101

## Resumen

`ducido/RSS_checkpoint_on_SO101` es una coleccion de checkpoints de politica robotica obtenidos al ajustar el modelo fundacional de robotica NVIDIA GR00T-N1.7-3B sobre el brazo manipulador LeRobot SO-101. El autor (ducido) entrena cada politica en una simulacion propia de la tarea dentro del proyecto RSS, con una receta identica, y en dos de las tareas anade un coentrenamiento con las 10 demostraciones reales disponibles (alrededor del 5 % de las muestras de entrenamiento).

La relevancia del repositorio es metodologica: documenta un flujo completo real2sim2real (demostraciones reales breves, gemelo simulado de la tarea, entrenamiento en simulacion y evaluacion), con la simulacion y el codigo de cada tarea publicados en el mismo repositorio. Esta orientado a investigacion de imitation learning y sim2real, no a despliegue generalista.

Cada carpeta corresponde a una tarea distinta (`stack_cups`, `stack_red_on_blue`, `place_banana_plate` y sus variantes `_cotrain`), e incluye su propio README con entradas, salidas y codigo. El repositorio pesa 67,9 GB, con ficheros en formato safetensors y pipeline `robotics`, bajo licencia NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de NVIDIA GR00T-N1.7-3B (modelo fundacional de vision-lenguaje-accion de NVIDIA); detalles internos no disponibles |
| Parametros totales | 3 B segun el nombre del modelo base (no verificado; el recuento de parametros del repo esta sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (`license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `nvidia/GR00T-N1.7-3B`, un modelo fundacional de robotica de NVIDIA construido sobre NVIDIA Cosmos, que consume observaciones visuales y acciones motoras para tareas de manipulacion. Sobre esa base, el autor aplica ajuste fino con una receta comun para todas las tareas, documentada en la rama `sim-eval` del proyecto `ducido/real2sim2real`.

El entrenamiento se realiza principalmente sobre datos generados en un gemelo simulado de cada tarea del SO-101 (`so101_stack_cups_twin_RSS` y `RSS_so101_sim`). En las variantes `stack_cups_cotrain` y `stack_red_on_blue_cotrain` se incorporan ademas las 10 demostraciones reales de la tarea, que representan aproximadamente el 5 % de las muestras totales. No se documentan en la informacion disponible el numero de tokens o episodios de entrenamiento, la composicion exacta del dataset ni tecnicas de RLHF/DPO; al tratarse de imitation learning, no se indica uso de recompensa explicita.

## Capacidades

- Manipulacion robotica imitacion de tareas concretas: apilar vasos, apilar cubos y colocar un platano en un plato.
- Consumo de observaciones visuales y emision de acciones motoras para el brazo SO-101.
- Politicas independientes por tarea, cada una en su carpeta con README de entradas, salidas y codigo.
- Variantes con coentrenamiento real+simulado para dos de las tareas.
- Entrenamiento y evaluacion en simulacion (sim2real) con gemelos simulados publicados.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Investigacion en sim2real: permite reproducir un flujo completo de gemelo simulado, ajuste fino de GR00T y evaluacion de la politica en el robot antes de pasar al entorno real.
- Prototipado de politicas de apilamiento: las variantes `stack_cups` y `stack_red_on_blue` sirven como referencia para tareas de apilado con objetos o vasos en el SO-101.
- Comparacion de receta de entrenamiento: las parejas `*_cotrain` frente a `*` permiten medir el efecto de anadir el 5 % de datos reales frente a simulado puro.
- Manipulacion de objetos blandos o no rigidos: `place_banana_plate` ejemplifica el ajuste a objetos deformables donde la simulacion es dificil.
- Benchmark interno de politicas: el repositorio ofrece un conjunto homogeneo de checkpoints con la misma receta para evaluar de forma comparable distintas tareas.
- Formacion y docencia: el codigo y las carpetas por tarea con su propio README facilitan reproducir el pipeline paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; el modelo base tiene 3 B de parametros, pero no se confirma ni se infiere el tamano por la advertencia del autor.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio se descarga y se usa con `hf download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son modelos de robotica, no de texto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ducido/RSS_checkpoint_on_SO101` | 3 B (base, no verificado) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (22 descargas, 0 likes) |
| `nvidia/GR00T-N1.7-3B` | 3 B | no disponible | no disponible | NVIDIA Open Model License | No disponible en la informacion proporcionada |
| Otras politicas de imitation learning para SO-101 | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se documenta como referencia directa el modelo base NVIDIA GR00T-N1.7-3B; no se dispone de datos de rendimiento de ninguno de los dos.

## Limitaciones y advertencias

- Politica especifica por tarea: cada carpeta solo es valida para la tarea para la que se entreno y para la configuracion simulada/real concreta del SO-101.
- Datos reales muy limitados: el coentrenamiento usa solo 10 demostraciones reales por tarea (~5 %), por lo que la transferencia a entorno real es incierta.
- Riesgo de alucinacion no aplicable en el sentido de texto, pero si de politicas que fallan fuera de distribucion; no se documentan tasas de exito.
- Recuento de parametros sin verificar, segun advertencia del propio repositorio.
- Licencia NVIDIA Open Model License: uso comercial sujeto a restricciones que deben revisarse; no es una licencia abierta tipo MIT o Apache.
- Repositorio pesado (67,9 GB) y con poco trafico (22 descargas), por lo que no hay validacion comunitaria extensa.
- No se documentan requisitos de hardware ni cuantizaciones, lo que complica el despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ducido/RSS_checkpoint_on_SO101
- Proyecto y receta: https://huggingface.co/ducido/real2sim2real (rama `sim-eval`)
- Dataset simulacion de apilado de vasos: https://huggingface.co/datasets/ducido/so101_stack_cups_twin_RSS
- Dataset simulacion general: https://huggingface.co/datasets/ducido/RSS_so101_sim
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

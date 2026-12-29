# learner1119/gr00t-n1.7-square-mixed-200-end-s103

## Resumen

`gr00t-n1.7-square-mixed-200-end-s103` es un fine-tuning del modelo fundacional de robotica GR00T N1.7-3B de NVIDIA, publicado por el usuario `learner1119` en Hugging Face. El ajuste se ha realizado sobre la tarea Square de robomimic (manipulacion de un solo brazo en simulacion), empleando 200 demostraciones: 100 recogidas con codigo de captura reparado y ruido en las acciones, y 100 del primer codigo de captura.

El checkpoint utiliza dos camaras (externa y de muneca), la pose de la mano y la apertura de los dedos como estado, la etiqueta de encarnacion LIBERO_PANDA, 16 acciones a 20 Hz, batch 64 y tasa de aprendizaje 1e-4. Cada paso de una demostracion se usa como entrada y las acciones mas alla del final repiten la ultima, dado que el loader publico omite los ultimos 15 pasos.

Es relevante como ejemplo de especializacion de un modelo fundacional de control robotico de 3B parametros a una tarea concreta de manipulacion bimanual-manual en simulacion, con una receta de entrenamiento documentada de forma breve en la model card. El repo ocupa 12,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tuning de NVIDIA GR00T N1.7-3B, modelo fundacional de robotica) |
| Parametros totales | no disponible (el modelo base es de 3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion disponible; el checkpoint deriva de NVIDIA GR00T N1.7-3B, modelo fundacional de vision-lenguaje-accion para robotica. El fine-tuning se realiza sobre la tarea Square de robomimic en simulacion, con un solo brazo y dos flujos de camara: camara externa y camara de muneca.

Los datos de entrenamiento consisten en 200 demostraciones: 100 generadas con codigo de captura reparado al que se anadio ruido en las acciones y 100 del primer codigo de captura. Cada paso de una demostracion se trata como entrada; para las acciones posteriores al final de la trayectoria se repite la ultima accion, ya que el loader publico descarta los ultimos 15 pasos. El estado incluye la pose de la mano y la apertura de los dedos, con etiqueta de encarnacion LIBERO_PANDA y representacion de 16 acciones a 20 Hz. Hiperparametros: batch 64 y learning rate 1e-4. No se informa del numero de tokens, de la composicion del dataset ni de si hubo RLHF o DPO.

## Capacidades

- Control robotico de manipulacion: genera acciones de 16 dimensiones a 20 Hz a partir de observaciones visuales (dos camaras) y estado de la mano.
- Procesamiento de entrada multimodal: imagenes de camara externa y de muneca junto con pose de la mano y apertura de dedos.
- Especializacion en la tarea Square de robomimic en simulacion con un solo brazo.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes o multilingue en la informacion disponible.
- No se documenta un modo de razonamiento ni etiquetas think en la model card.

## Casos de uso

- Evaluacion de politicas de manipulacion en simulacion: el checkpoint puede cargarse en el entorno robomimic Square para medir tasa de exito frente a la politica base GR00T N1.7-3B, gracias a la correspondencia de encarnacion LIBERO_PANDA y a las 16 acciones a 20 Hz.
- Estudio de robustez frente a ruido en acciones: las 100 demostraciones con ruido permiten analizar como la politica generaliza cuando el estado de la mano y las trayectorias presentan perturbaciones.
- Generacion de datos sinteticos: la politica entrenada puede rodar en simulacion para recolectar trayectorias adicionales sobre la tarea Square y ampliar el dataset de entrenamiento.
- Transferencia a robot fisico en fase experimental: al fijar la encarnacion LIBERO_PANDA y el estado de mano y dedos, el checkpoint sirve como punto de partida para pruebas de sim-to-real en un brazo Panda.
- Investigacion sobre fine-tuning de modelos fundacionales: la receta documentada (200 demostraciones, batch 64, lr 1e-4) permite reproducir el ajuste y comparar variantes de codigo de captura.
- Analisis de efecto del loader: al ignorar el loader los ultimos 15 pasos y repetir la ultima accion, el checkpoint es util para evaluar el impacto de ese tratamiento del final de la trayectoria. Este caso de uso no se detalla en la informacion disponible y se deriva de la descripcion de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 12,6 GB en pesos safetensors; la VRAM necesaria para inferencia no esta disponible.
- El modelo base es de 3B parametros; no se indica el consumo exacto de memoria para carga en BF16 ni en precision reducida.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.).
- No se indica si cabe en GPU de consumo ni en cuales.
- No se documenta soporte con vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- No se informa de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-square-mixed-200-end-s103 | no disponible (base 3B) | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| NVIDIA GR00T N1.7-3B | 3B | no disponible | no disponible | no disponible | referenciado en la model card |
| Modelos comparables de robomimic Square | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre la tarea Square en simulacion; no hay evidencia en la informacion disponible de generalizacion a otras tareas o a robot fisico.
- Las 200 demostraciones proceden de dos versiones del codigo de captura, una de ellas con ruido en las acciones; no se cuantifica el impacto en el rendimiento.
- El tratamiento de los ultimos 15 pasos de cada demostracion (repeticion de la ultima accion al cargar con el loader publico) puede introducir sesgos en las trayectorias cercanas al final.
- No se documentan sesgos conocidos, limites de contexto ni de idioma.
- La licencia no esta disponible, por lo que el uso comercial no puede determinarse sin consultar la del modelo base NVIDIA GR00T N1.7-3B y la del repo.
- No se han publicado metricas de exito ni benchmarks que permitan validar el checkpoint en produccion.
- Riesgo de alucinacion no aplica al modelo en el sentido de generacion de texto, pero no se aportan metricas de estabilidad de la politica.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-square-mixed-200-end-s103
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B

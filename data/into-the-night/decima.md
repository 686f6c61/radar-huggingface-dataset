# into-the-night/decima

## Resumen

Decima es un adaptador LoRA de tipo evaluador y modelo de recompensa construido sobre Qwen/Qwen3.5-2B, desarrollado por el autor independiente into-the-night. No es un modelo generativo: recibe un contexto de evidencia (texto, documento largo o imagenes), una tarea de decision y dos o mas opciones candidatas, y devuelve una probabilidad calibrada para cada opcion segun el grado en que la evidencia la respalda. Esta orientado a tareas de decision fundamentada en evidencia y a la evaluacion de respuestas, no a la conversacion libre.

Tecnicamente es un adaptador PEFT de rango 128 (unos 125 millones de parametros) sobre el modelo base cargado en 4 bits NF4 con computo en FP16, mas una cabeza de lectura combinada que mezcla dos lecturas por opcion mediante una compuerta aprendida. El contexto maximo es de 8192 tokens y admite hasta cuatro imagenes por peticion de 448x448 pixeles como maximo. La version actual es la v5.4, descrita por el autor como un juez de respuestas mas robusto y menos sesgado por longitud que la v5.1, que sigue disponible en la revision `v5.1`.

Su relevancia actual reside en el nicho que ocupa: modelos pequenos (2B) especializados en puntuar opciones y evaluar respuestas, utiles como reward model o como componente de seleccion en pipelines de agentes, donde un modelo generativo grande resultaria caro o innecesario. El entrenamiento se realizo en el nivel gratuito de Kaggle con dos GPU T4, lo que da una idea de sus requisitos de recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128) sobre transformer Qwen3.5-2B con cabeza de lectura de punteros doble y compuerta |
| Parametros totales | 2B (modelo base) + ~125M (adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | Base cargado en 4-bit NF4 con computo FP16; pesos del adaptador y cabeza en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT y `pointer_head.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (commit `15852e8c16360a2fea060d615a32b45270f8a8fc`) y anade un adaptador LoRA de rango 128 junto con una cabeza de lectura combinada. La entrada se renderiza con un prompt fijo que coloca las imagenes antes del texto, dentro de la plantilla de chat y con el modo de razonamiento desactivado. Una unica pasada forward produce los estados ocultos, y cada opcion se lee dos veces: en el ultimo token de su propia linea y en su etiqueta dentro de la linea final de respuesta. Dos cabezas de punteros puntuan esas lecturas contra el estado del ultimo token y una compuerta las mezcla con un peso por peticion.

Cada cabeza `f` consiste en LayerNorm, una capa Linear de 2d a 256, GELU y una Linear de 256 a 1. La compuerta `g` proviene de una pequena red sobre la concatenacion del estado final, la media de los estados de linea y la media de los estados de etiqueta. La lectura por etiqueta ve todas las opciones antes de puntuar, lo que reduce la sensibilidad al padding y a la longitud. En tareas de evidencia la compuerta promedia 0,88, es decir, prioriza la lectura por linea. Las opciones se etiquetan de A a P hasta 16 opciones y, para listas mayores, de A a Z y despues AA, AB, etcetera.

Los datos de entrenamiento citados en la model card son los conjuntos tasksource/tasksource-jev-typed-decisions y allenai/wildguardmix. No se detalla el numero total de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible.

## Capacidades

- Puntuacion de opciones multiples: devuelve una probabilidad por candidato en lugar de texto generado.
- Decision fundamentada en evidencia: selecciona la opcion que el contexto respalda, con soporte para documentos largos de hasta 8192 tokens.
- Evaluacion de respuestas y modelado de recompensa: puntua pares de respuestas para juzgar calidad.
- Vision-lenguaje: procesa hasta cuatro imagenes por peticion, cada una redimensionada a un maximo de 448x448 pixeles.
- Soporte de hasta 16 opciones con etiquetas A-P y listas mayores con etiquetas extendidas.
- Capacidad de inspeccion de la compuerta interna mediante el atributo `d.last_gate` tras cada llamada.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso explicito; su funcion es exclusivamente de puntuacion.

## Casos de uso

- Revision de contratos y clausulas: dado el texto de una clausula como evidencia y una pregunta juridica, el modelo puntua opciones como "Si", "No" o "El contrato no lo dice". Su rendimiento en ContractNLI (86,7) lo hace adecuado para triaje documental.
- Evaluacion de respuestas en pipelines de RLHF o RLAIF: como reward model que puntua pares de respuestas generadas por otros modelos, con resultados declarados de 75,3 en RewardBench.
- Seleccion de respuestas en sistemas de agentes: dado un contexto de herramientas y observaciones, elegir entre acciones candidatas la que la evidencia respalda, sin necesidad de generar texto.
- Preguntas sobre imagenes: responder cuestiones de opcion multiple sobre escenas visuales, por ejemplo identificar el objeto mas cercano a la camara, con hasta cuatro imagenes por peticion.
- Verificacion de afirmaciones en documentacion tecnica: comprobar si un pasaje largo respalda una afirmacion concreta comparando opciones de veracidad.
- Moderacion y clasificacion de seguridad: el uso del dataset wildguardmix en el entrenamiento sugiere aplicacion en la clasificacion de contenido, puntuando categorias de riesgo como opciones.
- Triaje de soporte al cliente: clasificar una incidencia descrita en texto largo en una de varias categorias predefinidas, aprovechando la ventana de 8192 tokens.

## Benchmarks y rendimiento

Resultados declarados por el autor, en una unica ejecucion con semilla 43 y los mismos items para todos los modelos. Los items que exceden 8192 tokens cuentan como incorrectos.

| Modelo | Parametros | JevBench (231) | ContractNLI (300) | ConditionalQA (120) | tasksource (500) | Long docs (150) | Vision (564) | Vision official (106) | RewardBench (2985 pares) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Decima (v5.4) | 2B | 73,6 | 86,7 | 73,3 | 70,4 | 67,3 | 75,0 | 83,0 | 75,3 |
| d1-2B | 1,92B | 77,1 | 83,0 | 82,5 | 68,8 | 60,0 | 69,9 | 77,4 | 78,7 |
| d1-Omni-2B | 2,17B | 75,3 | 84,7 | 81,7 | 70,2 | 60,7 | 64,2 | 74,5 | no disponible |
| InternVL3.5-2B | 2B | 65,4 | 49,7 | 68,3 | 59,0 | 54,0 | 58,9 | 72,6 | no disponible |

Resultados adicionales del model-index: MMStar (1500 items, imagenes de hasta 448x448) con 63,2 de accuracy; RM-Bench (1327 prompts, estilos 3x3) con 67,4 de accuracy; DecisionBench (23 900 filas, filas de entidad en rondas de 32) con 73,8 de accuracy. Ninguno de estos resultados esta verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada: el modelo base en 4-bit NF4 ocupa aproximadamente 1-1,5 GB, mas el adaptador LoRA (~125M parametros, unos 250 MB en FP16) y la cabeza de lectura. En la practica, entre 3 y 5 GB de VRAM son suficientes para inferencia.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; el autor entreno en dos T4 del nivel gratuito de Kaggle.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: el repositorio incluye `decima.py` como codigo de inferencia autocontenido, con dependencias de transformers (>=5.19), peft, accelerate, bitsandbytes, flash-linear-attention, safetensors y pillow. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench | ContractNLI | RewardBench | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Decima (v5.4) | 2B + 125M LoRA | 8192 | 73,6 | 86,7 | 75,3 | Apache 2.0 | Hugging Face |
| d1-2B | 1,92B | no disponible | 77,1 | 83,0 | 78,7 | no disponible | no disponible |
| d1-Omni-2B | 2,17B | no disponible | 75,3 | 84,7 | no disponible | no disponible | no disponible |
| InternVL3.5-2B | 2B | no disponible | 65,4 | 49,7 | no disponible | no disponible | no disponible |

Decima destaca en ContractNLI, tareasource y documentos largos frente a d1-2B, mientras que d1-2B obtiene mejores resultados en JevBench, ConditionalQA y RewardBench. InternVL3.5-2B queda por debajo en todas las tareas de decision, aunque es un modelo generativo de proposito general.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- No genera texto: no puede usarse para conversacion, redaccion ni tool calling.
- La ventana de contexto esta limitada a 8192 tokens; las entradas que la exceden lanzan un error, y en la evaluacion esos items se contabilizan como incorrectos.
- Maximo de cuatro imagenes por peticion, cada una redimensionada a 448x448 pixeles, lo que limita la resolucion efectiva en tareas visuales detalladas.
- Todos los resultados de benchmarks son declarados por el autor, con una sola ejecucion y sin verificacion independiente; deben interpretarse con cautela.
- El modelo se entreno en hardware modesto (dos T4), lo que puede limitar la cobertura de dominios frente a modelos entrenados a mayor escala.
- Riesgo de alucinacion no aplica en el sentido generativo, pero existe riesgo de calibracion deficiente en opciones fuera de distribucion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero al derivar de Qwen3.5-2B conviene verificar las condiciones del modelo base.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/into-the-night/decima
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/wildguardmix
- Revision v5.1: https://huggingface.co/into-the-night/decima/tree/v5.1

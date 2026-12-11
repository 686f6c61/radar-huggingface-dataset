# flarewick/xlerobot-fold-towel-smolvla-skill-2-20261208-10k

## Resumen

xlerobot-fold-towel-smolvla-skill-2-20261208-10k es un checkpoint de politica robotica (vision-language-action, VLA) especializado en una unica tarea de manipulacion bimanual: doblar por la mitad una toalla ya doblada. Lo publica el usuario flarewick en Hugging Face y deriva de un ajuste fino sobre lerobot/smolvla_base, el modelo base de SmolVLA mantenido por Hugging Face dentro del ecosistema LeRobot.

El modelo consume una instruccion de tarea en lenguaje natural, tres flujos de imagen RGB (camara frontal o superior, muneca izquierda y muneca derecha) y un vector de estado articular de 12 dimensiones, y produce acciones de 12 dimensiones. Con 450.046.176 parametros (unos 450 M) y un repositorio de 0,9 GB, esta pensado para inferencia en hardware de robot real mediante la libreria lerobot, no para generacion de texto general.

Su relevancia es acotada pero clara: demuestra el flujo completo de especializacion de un VLA pequeno en una habilidad concreta a partir de 50 demostraciones bimanuales, con un checkpoint intermedio de 10.000 pasos de un entrenamiento de 20.000. Es material de referencia para quien investigue ajuste fino de politicas VLA y no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA (backbone de vision-lenguaje SmolVLM2-500M-Video-Instruct con cabeza de politica de acciones) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la instruccion de entrenamiento es en chino: `将对折后的毛巾再对折`) |
| Licencia | no disponible en el repositorio; los pesos upstream de SmolVLA y SmolVLM2 se distribuyen bajo Apache 2.0 |
| Formato de pesos | safetensors (repositorio con pesos, tokenizer y processor para LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA: un backbone de vision-lenguaje SmolVLM2 de aproximadamente 500 M de parametros que procesa la instruccion textual y las imagenes, acoplado a una cabeza que emite acciones continuas de 12 dimensiones. La entrada combina una instruccion de tarea, tres vistas RGB (superior, muneca izquierda, muneca derecha) y el estado articular de 12 dimensiones; la salida es la accion de 12 dimensiones que ejecuta el robot XLeRobot.

El ajuste fino se realizo sobre 50 demostraciones bimanuales de la habilidad "doblar de nuevo la toalla ya doblada", recogidas en el dataset sdjohnoi32109hjnsoikan/xlerobot-fold-towel-skill-2-20261208. El checkpoint publicado corresponde al paso 10.000 de una ejecucion de 20.000 pasos, por lo que es un punto intermedio y no el final del entrenamiento. La model card no detalla composicion del dataset, regimen de aumento de datos ni si hubo etapas de RLHF o DPO; en el contexto de LeRobot, el entrenamiento es de imitacion supervisada sobre las demostraciones.

## Capacidades

- Generacion de acciones roboticas de 12 dimensiones condicionadas por instruccion en lenguaje natural e imagenes RGB.
- Percepcion visual multi-camara: procesa simultaneamente vista superior, muneca izquierda y muneca derecha.
- Manipulacion bimanual: la dimensionalidad de estado y accion (12) corresponde a dos brazos.
- Ejecucion de una unica habilidad especializada: doblar por la mitad una toalla ya doblada.
- Integracion con el stack LeRobot para carga de pesos, tokenizer y processor.
- No dispone de tool calling, function calling ni razonamiento multi-paso general.
- No es un modelo de chat ni de generacion de texto libre.

## Casos de uso

- Investigacion en ajuste fino de VLA: sirve como referencia de como especializar smolvla_base en una habilidad concreta con 50 demostraciones y evaluar el efecto del numero de pasos comparando este checkpoint de 10.000 con el de 20.000.
- Reproduccion de experimentos de imitacion bimanual: permite replicar el pipeline de entrenamiento de LeRobot sobre el dataset citado y medir tasas de exito en la tarea de doblado.
- Benchmark interno de politicas: util como linea base especializada frente a smolvla_base sin ajustar en una tarea de manipulacion de tejidos.
- Pruebas de integracion en robot XLeRobot: al incluir tokenizer y processor, se puede desplegar directamente en el hardware objetivo para validar latencias y control en bucle cerrado.
- Docencia y demostraciones de VLA: el tamano de 450 M y el repositorio de 0,9 GB permiten cargarlo en entornos modestos para explicar el funcionamiento de una politica vision-lenguaje-accion.
- Estudio de generalizacion limitada: util para analizar como se degrada una politica sobreajustada a una instruccion cuando cambia la posicion inicial de la toalla o la iluminacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parametros en precision completa (fp32) serian unos 1,8 GB solo de pesos, y en bf16 alrededor de 0,9 GB, a lo que hay que sumar el coste del backbone visual y de las tres camaras en tiempo real.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, una GPU consumer reciente con 8 GB o mas deberia ser suficiente para los pesos, aunque el rendimiento en bucle cerrado depende del robot y de la frecuencia de control.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo, aunque no hay confirmacion del autor.
- Opciones de despliegue: libreria lerobot (unica via documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flarewick/xlerobot-fold-towel-smolvla-skill-2-20261208-10k | 450.046.176 | no disponible | Doblado de toalla bimanual (especializado) | no disponible en el repo | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | VLA generalista de proposito robotico | Apache 2.0 (upstream) | Hugging Face |
| HuggingFaceTB/SmolVLM2-500M-Video-Instruct | ~500 M | no disponible en la informacion | Vision-lenguaje (no politica) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Especializacion extrema: solo ejecuta la habilidad de doblar una toalla ya doblada con la instruccion de entrenamiento; fuera de ese dominio no cabe esperar comportamiento util.
- Checkpoint intermedio: corresponde al paso 10.000 de 20.000, por lo que no representa el mejor punto del entrenamiento segun el propio autor.
- Dataset pequeno: 50 demostraciones implican riesgo alto de sobreajuste a posiciones, iluminacion y texturas concretas.
- Instruccion en chino: la unica instruccion de entrenamiento documentada esta en chino, lo que limita el uso con instrucciones en castellano u otros idiomas.
- Licencia no declarada en el repositorio: la model card remite a la licencia upstream (Apache 2.0) de los pesos de SmolVLA y SmolVLM2, pero la licencia del checkpoint en si no figura; conviene verificar antes de cualquier uso comercial.
- Sin datos de evaluacion: no hay tasas de exito ni benchmarks publicados, de modo que el rendimiento real es desconocido.
- Sin informacion sobre cuantizacion ni contexto: no se puede planificar el despliegue en entornos con restricciones estrictas de memoria sin pruebas propias.
- Riesgo de fallo fisico: como toda politica robotica, un comportamiento erroneo puede danar el robot o el entorno; se recomienda supervisión y limites de par.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flarewick/xlerobot-fold-towel-smolvla-skill-2-20261208-10k
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Backbone SmolVLM2-500M-Video-Instruct: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sdjohnoi32109hjnsoikan/xlerobot-fold-towel-skill-2-20261208
- Licencia upstream referenciada en el repositorio: LICENSE.upstream.txt (incluido en el propio repositorio del modelo)

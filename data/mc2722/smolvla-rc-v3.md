# mc2722/smolvla-rc-v3

## Resumen

SmolVLA RC v3 es un ajuste fino del modelo de robotica `lerobot/smolvla_base`, desarrollado por el usuario mc2722, orientado a tareas de manipulacion robotica dentro del entorno conocido como Reality Check. El modelo parte de SmolVLA, una politica vision-lenguaje-accion (VLA) compacta construida sobre el modelo multimodal SmolVLM2-500M-Video-Instruct, que combina un codificador visual y un decodificador de lenguaje de aproximadamente 500 millones de parametros para traducir observaciones visuales e instrucciones en lenguaje natural en comandos de accion para un brazo robotico.

La relevancia de este checkpoint es acotada: se trata de un ajuste experimental (v3) sobre un dataset simulado propio (`mc2722/rc-sim-all-v3`) combinado con el dataset `w3joe/reality-check-dataset`, con sobremuestreo de los 90 episodios oficiales hasta representar en torno al 20 por ciento de cada lote de entrenamiento. No se trata de un modelo de proposito general ni de un lanzamiento oficial, sino de un artefacto de investigacion para un entorno de simulacion concreto.

El modelo recibe tres flujos de imagen (muneca, brazo izquierdo y brazo derecho) a 360x640, el estado de las articulaciones (6 posiciones mas pinza) y una instruccion textual, y emite un vector de 7 valores de accion. Está publicado con licencia Apache 2.0 y formato safetensors, con un repositorio de 4,8 GB que incluye el checkpoint, el modelo base y los pesos de SmolVLM2 sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA, sobre SmolVLM2-500M-Video-Instruct |
| Parametros totales | no disponible (modelo base de aproximadamente 500 M en el componente VLM) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (las instrucciones se procesan via el tokenizer de SmolVLM2; el autor no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint LeRobot con `config.json`, `model.safetensors` y pre/post-procesadores) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `lerobot/smolvla_base`, que a su vez es una politica VLA compacta que acopla el modelo multimodal SmolVLM2-500M-Video-Instruct con una cabeza de accion. La entrada combina tres imagenes (`observation.images.wrist`, `observation.images.left`, `observation.images.right`) a resolucion 360x640, un vector de estado (`observation.state`) con 6 posiciones articulares mas la pinza, y una instruccion en lenguaje natural. La salida es un vector de accion de 7 valores: 6 objetivos articulares absolutos en radianes y la pinza (0 cerrada, 1 abierta), con un chunk de 50 acciones del que la politica consume 16.

El entrenamiento se realizo sobre el dataset simulado `mc2722/rc-sim-all-v3` (version 3.0) combinado con `w3joe/reality-check-dataset` (version 3.0), aplicando un sobremuestreo de los 90 episodios oficiales hasta que representasen aproximadamente el 20 por ciento de cada lote. El repositorio incluye los checkpoints intermedios de entrenamiento. El wrapper de politica convierte las articulaciones absolutas predichas en deltas relativos (`joint_delta`) respecto al objetivo comandado rastreado (HOME_Q mas deltas aplicados), recortados a mas o menos 0,05 rad, con la articulacion de muneca 3 mapeada al angulo equivalente en 2π mas cercano. No se documentan en la informacion disponible detalles sobre volumen total de tokens, composicion exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de observaciones visuales multi-camara e instrucciones en lenguaje natural.
- Control de brazo robotico de 6 grados de libertad mas pinza mediante objetivos articulares absolutos convertidos a deltas relativos.
- Comprension de instrucciones textuales gracias al componente SmolVLM2-500M-Video-Instruct.
- Procesamiento de tres vistas simultaneas (muneca, izquierda, derecha) a 360x640.
- Prediccion en chunks de acciones (chunk de 50, consumo de 16) para control con horizonte corto.
- Inferencia totalmente offline: el repositorio empaqueta el checkpoint, el modelo base y SmolVLM2 para cargar sin conexion.
- No se documentan capacidades de tool calling, agentes multi-paso, thinking mode, audio ni vision generalista fuera del pipeline robotico.

## Casos de uso

- Manipulacion en simulacion Reality Check: el modelo se usa como politica de control dentro del entorno simulado para el que fue entrenado, traduciendo las tres vistas y el estado articular en comandos de brazo.
- Investigacion en politicas VLA compactas: sirve como punto de partida reproducible para estudiar el efecto del sobremuestreo de episodios oficiales (20 por ciento del lote) en el ajuste fino de SmolVLA.
- Evaluacion de transferencia sim-a-real: al combinar un dataset simulado con el dataset Reality Check, puede emplearse para medir la brecha entre dominios en tareas de picking y colocacion.
- Experimentos de control con deltas relativos: el wrapper de `joint_delta` con recorte a mas o menos 0,05 rad permite probar politicas de accion relativa sobre un robot de 6 ejes mas pinza.
- Docencia y prototipado en robotica: al ser un modelo de aproximadamente 500 M de parametros con licencia Apache 2.0, es viable para laboratorios con recursos limitados que quieran experimentar con VLA sin depender de modelos de miles de millones de parametros.
- Base para ajustes posteriores: el checkpoint y los checkpoints intermedios incluidos permiten reanudar el entrenamiento o adaptarlo a un nuevo conjunto de episodios manteniendo la arquitectura SmolVLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repositorio (4,8 GB, que incluye checkpoint, modelo base y SmolVLM2) y un componente VLM de aproximadamente 500 M de parametros, es esperable que quepa en GPUs de consumo con 8-16 GB en precision completa o reducida, aunque el autor no lo confirma.
- GPU recomendadas: no disponible. Por tamano, una RTX 3090, RTX 4090 o A100 serian suficientes, pero no hay datos publicados.
- Compatibilidad con GPU de consumo: probable por el tamano del modelo, sin confirmacion del autor.
- Opciones de despliegue: libreria LeRobot (el repositorio esta etiquetado como `lerobot`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a politicas de accion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mc2722/smolvla-rc-v3 | no disponible (base VLM de aproximadamente 500 M) | no disponible | Politica VLA para manipulacion robotica | Apache 2.0 | Hugging Face, 0 descargas |
| lerobot/smolvla_base | no disponible (base VLM de aproximadamente 500 M) | no disponible | Politica VLA generalista | Apache 2.0 | Hugging Face (modelo base) |
| HuggingFaceTB/SmolVLM2-500M-Video-Instruct | aproximadamente 500 M | no disponible | Modelo multimodal video-lenguaje | Apache 2.0 | Hugging Face |

La comparacion con otras politicas VLA de mayor tamano (por ejemplo, familias basadas en modelos de 3-7 mil millones de parametros) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de un autor individual, sin revision por pares ni validacion externa documentada; 0 descargas y 0 likes en el momento de la consulta.
- Entrenado especificamente para el entorno Reality Check; es probable que no generalice a otros robots, camaras o configuraciones articulares sin reentrenamiento.
- El wrapper de accion recorta los deltas a mas o menos 0,05 rad y mapea la muneca 3 al angulo equivalente en 2π; este comportamiento puede introducir artefactos en trayectorias fuera del dominio de entrenamiento.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez; al tratarse de un modelo de accion, el riesgo principal es la ejecucion de movimientos incorrectos en hardware real.
- Idioma: el autor no declara idiomas soportados; las instrucciones dependen del tokenizer de SmolVLM2 y no hay garantia de rendimiento en castellano.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y SmolVLM2 conservan sus propias condiciones (ambos Apache 2.0 segun la model card); conviene verificar las licencias de los datasets empleados antes de un uso productivo.
- No apto para produccion sin evaluacion previa en el entorno objetivo: no hay benchmarks, latencias ni tasas de exito publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mc2722/smolvla-rc-v3
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Modelo multimodal subyacente: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Dataset de ajuste fino: https://huggingface.co/datasets/mc2722/rc-sim-all-v3
- Dataset Reality Check: https://huggingface.co/datasets/w3joe/reality-check-dataset

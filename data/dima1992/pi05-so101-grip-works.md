# dima1992/pi05-so101-grip-works

## Resumen

pi05-so101-grip-works es un ajuste fino completo del modelo vision-language-action (VLA) pi0.5, en su implementacion de LeRobot, partiendo del checkpoint base `lerobot/pi05_base`. Lo desarrolla el usuario de Hugging Face dima1992 y esta especializado en una tarea muy concreta de manipulacion robotica: recoger cubos de colores y depositarlos en platos de colores con un brazo SO-101. El modelo resuelve el problema de control de un robot de bajo coste mediante instrucciones en lenguaje natural, lo que lo hace relevante como ejemplo reproducible de adaptacion de un VLA generalista a un hardware asequible.

El entrenamiento se realizo sobre 230 episodios teleoperados (69.555 fotogramas a 30 fps) con dos camaras, una cenital y otra en la muneca, y seis prompts distintos que combinan colores de cubo y de plato. El checkpoint publicado corresponde al paso 3.000 de una ejecucion prevista de 50.000 pasos, por lo que es un modelo en progreso y no una version final.

La arquitectura subyacente es la de pi0.5, un VLA que combina un backbone vision-language con un modulo de generacion de acciones por chunks, aunque la model card no detalla la configuracion interna de parametros. El repositorio ocupa 9,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 (implementacion LeRobot, `PI05Policy`) |
| Parametros totales | no disponible (el repo incluye `model_report.json` con el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 para entrenamiento) |
| Idiomas soportados | no disponible (prompts de entrenamiento en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `checkpoint.pt` (pickle de PyTorch con `model`, `config` y `stats`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA) de pi0.5 sobre el checkpoint `lerobot/pi05_base`. La politica `PI05Policy` de LeRobot procesa dos vistas de camara (`base_0_rgb` cenital y `left_wrist_0_rgb` de muneca, ambas a 224x224 con letterbox) y genera chunks de acciones con horizonte 50. Las cinco articulaciones del brazo se predicen en forma relativa al estado actual (chunk-relative), mientras que la pinza se predice en valor absoluto en escala 0-100. La normalizacion usa cuantiles q01/q99 almacenados en `norm_stats.json`.

El entrenamiento uso batch global de 80 sobre 2 GPU B200 en BF16, con optimizador AdamW (betas 0.9 y 0.95, weight decay 0.01), learning rate 2.5e-5 con decaimiento coseno y warmup de 1.000 pasos, y clipping de gradiente a 1.0. La aumentacion fue unicamente geometrica (recorte al 95 % y rotacion de ±5 grados en la camara cenital), sin variacion de color porque los prompts nombran colores explicitamente. Se empleo un split 90/10 por episodios con semilla 42 y no se uso RTC (real-time chunking). El orden de acciones y estado es: `shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_roll, gripper`, con articulaciones en grados y pinza en escala 0-100.

## Capacidades

- Control de robot manipulador SO-101 mediante instrucciones en lenguaje natural (seis prompts fijos de recogida y colocacion).
- Percepcion visual con dos camaras simultaneas (cenital y de muneca) para localizar cubos y platos por color.
- Generacion de acciones por chunks de horizonte 50, con articulaciones relativas al estado y pinza absoluta.
- Distincion de seis combinaciones de color de cubo (rojo, verde, amarillo) y plato (verde, naranja, morado).
- Ejecucion de tareas pick-and-place de un solo paso por episodio.
- No dispone de tool calling, capacidades de agente multi-paso, dialogo general ni otras modalidades mas alla de vision y accion.

## Casos de uso

- Prototipado de pick-and-place con SO-101: sirve como punto de partida para quien quiera reproducir un pipeline de imitacion con LeRobot sobre un brazo de bajo coste, cargando `checkpoint.pt` y `norm_stats.json`.
- Clasificacion y manipulacion por color en linea de montaje simulada: el modelo distingue cubos rojo, verde y amarillo y platos verde, naranja y morado, util para tareas de seleccion visual sencilla.
- Base para ajuste fino adicional: al ser un full fine-tune de `pi05_base` con licencia Apache 2.0, puede reentrenarse con nuevos objetos o posiciones sin restricciones de uso comercial.
- Evaluacion de politicas VLA en laboratorio: el checkpoint intermedio (paso 3.000) permite analizar la curva de aprendizaje frente a checkpoints posteriores de la misma ejecucion.
- Docencia e investigacion en robotica de imitacion: el conjunto de 230 episodios y la configuracion documentada facilitan replicar el experimento con semilla fija.
- Integracion en entornos de simulacion o gemelos digitales del SO-101: las acciones en grados y la pinza en escala 0-100 se mapean directamente al controlador del brazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de validacion es el error absoluto medio (MAE) de accion de 0,927 sobre 23 episodios reservados, medido en grados para las articulaciones y en escala 0-100 para la pinza, en el paso 3.000 de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 9,4 GB en BF16, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos sin cuantizar.
- GPU recomendadas: el entrenamiento se hizo en 2x B200; para inferencia se necesita una GPU con suficiente memoria para el checkpoint completo, sin datos publicados sobre modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada; queda condicionada al tamano real de parametros recogido en `model_report.json` y a posibles cuantizaciones no documentadas.
- Opciones de despliegue: carga via `torch.load(..., weights_only=False)` y la clase `PI05Policy` de LeRobot; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de accion robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-so101-grip-works | no disponible | no disponible | Pick-and-place SO-101 | Apache 2.0 | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | VLA generalista | no disponible en la informacion | Hugging Face |
| Otros VLA para SO-101 | no disponible | no disponible | Manipulacion | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 3.000 de 50.000, con MAE de validacion de 0,927; el autor advierte de que puede ser reemplazado por versiones posteriores.
- Dominio muy restringido: solo seis prompts fijos, tres colores de cubo y tres de plato; no generaliza a objetos, posiciones o instrucciones fuera de ese conjunto.
- Dependencia de dos camaras concretas (cenital y muneca) con encuadre y calibracion especificos; cambios en la disposicion pueden degradar el rendimiento.
- Riesgo de sobreajuste al entorno de recogida de datos y de fallo ante iluminacion o fondos distintos, ya que no se aplico aumentacion de color.
- El archivo `checkpoint.pt` es un pickle: debe cargarse con `weights_only=False` solo si se confia en el repositorio, por riesgo de ejecucion de codigo.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos, idiomas soportados ni garantias de seguridad fisica en operacion real.
- No hay informacion sobre cuantizaciones ni sobre el numero exacto de parametros, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dima1992/pi05-so101-grip-works
- Modelo base: https://huggingface.co/lerobot/pi05_base
- LeRobot (repositorio): https://github.com/huggingface/lerobot

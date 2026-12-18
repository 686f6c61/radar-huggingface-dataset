# jaibrdhn/DualWM

## Resumen

DualWM es un modelo del mundo (world model) de video condicionado por acciones para manipulacion robotica, desarrollado por Jai Bardhan, Elizaveta Isianova, Josef Sivic y Vladimir Petrik en el Czech Institute of Informatics, Robotics and Cybernetics (CIIRC) de la Universidad Tecnica de Praga. Su particularidad es que la misma red de difusion genera video futuro y, en una sola llamada, predice las caracteristicas DINOv2 de los frames futuros, lo que permite planificar en espacio de caracteristicas hacia una imagen objetivo (goal-image planning).

El modelo parte de los pesos EMA de un Ctrl-World entrenado sobre DROID durante 80k pasos desde Stable Video Diffusion, y se afina durante 38k pasos adicionales sobre las 72.3k episodios de entrenamiento de DROID. La red UNet contiene 1.54 B parametros en float32; el autoencoder SVD, el codificador de texto CLIP y DINOv2 se cargan por separado desde sus releases originales.

Es relevante porque unifica generacion de video y planificacion en un unico conjunto de pesos, evitando entrenar un modelo separado para predecir representaciones. Se distribuye bajo la licencia comunitaria de Stable Video Diffusion y esta pensado como artefacto de investigacion, no para control critico de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion condicionada por acciones (base Ctrl-World sobre Stable Video Diffusion) con cabeza DINO |
| Parametros totales | 1.54 B (UNet, codificador de acciones y cabeza DINO, pesos EMA en float32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 6 frames de historia (0.8 a 4.8 s atras) mas el frame actual a 5 Hz; salida de 4 frames (0.8 s) |
| Tipos de cuantizacion | no disponible (checkpoints en float32; el codigo carga bf16 en CUDA) |
| Idiomas soportados | no disponible (condicionamiento textual via CLIP) |
| Licencia | stable-video-diffusion-community (Stability AI Community License) |
| Formato de pesos | safetensors (`dualwm_3view_118k.safetensors`, `dualwm_exterior_118k.safetensors`) |

## Arquitectura y entrenamiento

El backbone es el UNet de SVD condicionado por acciones de Ctrl-World, con condicionamiento textual CLIP. La entrada son seis frames de historia y el frame actual a 5 Hz, cada vista a 192 x 320 pixeles (latente de 4 x 24 x 40, con las vistas apiladas en altura), junto con acciones de 7 dimensiones por frame: pose absoluta del efector final en el marco base del robot (posicion y angulos de Euler) y gripper, escaladas a [-1, 1] segun los percentiles 1 y 99 de DROID. La salida son los siguientes cuatro frames (un chunk de 0.8 s) y, por celda latente, las caracteristicas DINOv2-B/14 de cada frame de la ventana con una confianza.

La cabeza DINO es una piramide de caracteristicas sobre los cuatro bloques del decodificador del UNet, con una compuerta de copia en las camaras exteriores; su estimacion se realimenta como 769 canales de entrada por celda durante el muestreo (feedback de banda amortiguado para sigma en [1, 20]). El entrenamiento parte de los pesos EMA de Ctrl-World entrenado 80k pasos sobre DROID desde SVD, y continua 38k pasos sobre los 72.3k episodios de DROID con un nodo de 8 GPU H200, batch global 32, AdamW (lr 1e-5; 1e-4 para la cabeza DINO), bf16, EMA 0.9995 y semilla 2234. La funcion de perdida es la de EDM mas 0.05 veces una perdida coseno ponderada por confianza frente a las caracteristicas DINOv2 de los frames reales decodificados, con dos pasadas por paso, historia DINO de los frames de contexto y dropout de contexto de pixel. El modelo solo-exterior ve una camara exterior por muestra, elegida al azar.

## Capacidades

- Generacion de video futuro condicionada por acciones de robot (chunks de 0.8 s a 5 Hz).
- Prediccion simultanea de caracteristicas DINOv2 futuras en una sola llamada de red.
- Planificacion por goal-image en espacio de caracteristicas (feature-space planning).
- Soporte de multiples vistas: dos camaras exteriores mas camara de muneca (`3view`) o una sola camara exterior (`exterior`).
- Condicionamiento textual via CLIP.
- Razonamiento de trayectorias a corto plazo mediante chunks encadenados (multi-chunk).
- No dispone de tool calling, function calling ni modo de razonamiento explicito.
- Capacidades multilingues: no disponible.

## Casos de uso

- Planificacion de manipulacion robotica: dado un objetivo visual, el modelo predice en espacio DINOv2 las caracteristicas futuras y busca la secuencia de acciones que minimiza el error hacia el objetivo, con errores de 1.5 a 3.7 cm en tareas de DROID.
- Generacion de datos sinteticos de video para robotica: se pueden muestrear rollouts condicionados por acciones para aumentar datasets de entrenamiento de politicas, aprovechando la salida de 4 frames por llamada.
- Evaluacion offline de politicas: el world model actua como simulador aprendido para comparar acciones candidatas sin ejecutarlas en el robot real, dado que fue evaluado en episodios held-out de DROID y en simulacion.
- Prediccion de subtareas encadenadas: con planificacion multi-chunk se abordan tareas compuestas (error de 11.1 a 12.3 cm), util para descomponer metas largas en chunks de 0.8 s.
- Investigacion en representaciones: la cabeza DINO permite estudiar la coherencia entre video generado y caracteristicas semantico-visuales, util para analizar sesgos y deriva del modelo.
- Prototipado de control con camara de muneca: la variante `3view` incorpora la vista de muneca, adecuada para tareas de agarre donde la camara exterior sola no basta (error de 1.5 cm frente a 2.6 cm en tareas de tela).

## Benchmarks y rendimiento

Resultados de goal reaching offline en DROID (error de accion E en cm, menor es mejor), de la Tabla 1 del paper:

| Planificador | cloth | other tasks | subtasks (multi-chunk) |
|---|---|---|---|
| DualWM (exterior only) | 2.6 | 3.7 | 11.1 |
| DualWM (three views) | 1.5 | 2.5 | 12.3 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 12.3 GB y el codigo carga el modelo en bf16 en CUDA, por lo que se requiere una GPU con suficiente memoria para UNet, autoencoder SVD, CLIP y DINOv2.
- GPU recomendadas: el entrenamiento se realizo en 8 H200; para inferencia no se especifican GPUs recomendadas.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: el codigo oficial (`github.com/Jai2500/dualwm`) con `build_model("3view")` o `build_model("exterior")`; carga desde Hugging Face con `huggingface-cli download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de video).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualWM | 1.54 B (UNet) | 6 frames historia + 4 de salida a 5 Hz | Error 1.5-3.7 cm en DROID | SVD Community | Hugging Face y GitHub |
| Ctrl-World | no disponible | no disponible | no disponible | no disponible | base de DualWM |
| Stable Video Diffusion (base) | no disponible | no disponible | no condicionado por acciones | SVD Community | Hugging Face |

No se dispone de datos comparativos con otros world models de robotica en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo sobre DROID (brazo Franka Panda y configuracion de camaras de DROID); las predicciones degradan fuera de las escenas, robot y colocaciones de camara de DROID.
- El rendimiento empeora en horizontes largos (error de 11.1 a 12.3 cm en subtareas multi-chunk frente a 1.5 a 3.7 cm en tareas simples).
- Es un artefacto de investigacion, no apto para control critico de seguridad.
- Licencia Stable Video Diffusion Community: restricciones de uso comercial segun sus terminos; revisar `LICENSE.md` y `NOTICE`.
- Riesgo de alucinacion visual en la generacion de video: los frames futuros son predicciones, no observaciones reales.
- Idiomas soportados no disponibles; el condicionamiento textual depende de CLIP.
- El modelo solo-exterior ve una camara por muestra, lo que limita la informacion disponible en comparacion con `3view`.
- Numero de descargas muy bajo (3) y sin likes al momento de la consulta, lo que indica adopcion incipiente.

## Enlaces

- Hugging Face: https://huggingface.co/jaibrdhn/DualWM
- Pagina del proyecto: https://jaibardhan.com/dualwm/
- Codigo en GitHub: https://github.com/Jai2500/dualwm
- Modelo base: https://huggingface.co/stabilityai/stable-video-diffusion-img2vid
- Licencia: https://huggingface.co/jaibrdhn/DualWM/blob/main/LICENSE.md

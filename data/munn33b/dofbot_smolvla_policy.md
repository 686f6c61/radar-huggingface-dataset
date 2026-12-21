# munn33b/dofbot_smolvla_policy

## Resumen

`munn33b/dofbot_smolvla_policy` es una política de imitación visual-lenguaje-acción (VLA) basada en SmolVLA y entrenada con LeRobot para un brazo robótico Yahboom DOFBOT de 5 grados de libertad con pinza. El modelo recibe una imagen RGB de cámara, el estado articular (6 valores) y una instrucción textual del tipo "pick up the red block and place it on the green square", y devuelve acciones de posición articular en bloques de 50 pasos. Cuenta con unos 450 millones de parámetros totales y un repositorio de 1,2 GB en formato safetensors.

El detalle crítico de este checkpoint es que el backbone VLM (`HuggingFaceTB/SmolVLM2-500M-Video-Instruct`) se construyó desde su configuración con pesos aleatorios y quedó congelado durante todo el entrenamiento (`load_vlm_weights=false` y `train_expert_only=true`). Solo se entrenaron el experto de acción y las capas de proyección de estado y acción. Por tanto, las características visuales y lingüísticas provienen de una red fija inicializada al azar, lo que limita seriamente la generalización y el seguimiento de instrucciones.

Se trata de un experimento académico o de aprendizaje, no de un modelo listo para producción: no se ha evaluado sobre el robot real y no se reporta tasa de éxito. Su interés radica precisamente en documentar un caso de entrenamiento de SmolVLA sin inicialización previa del VLM, útil como referencia para quienes depuran pipelines de LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (VLA basada en SmolVLM2-500M-Video-Instruct + experto de acción con flow matching) |
| Parametros totales | ~450 M (301 M en BF16 en el backbone congelado, 149 M en FP32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (instrucción de hasta 48 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema SmolVLA: un backbone VLM (SmolVLM2-500M-Video-Instruct, 16 capas utilizadas) que procesa la imagen de cámara y la instrucción textual, acoplado a un experto de acción que genera trayectorias mediante flow matching con 10 pasos de denoising. Las acciones se emiten en chunks de 50 pasos. La imagen de entrada (3 × 480 × 640) se redimensiona con padding a 512 × 512. El estado de entrada son 6 valores (`joint1`–`joint5`, `finger_left_joint`) y la acción de salida son 6 valores (`joint1`–`joint5`, `gripper`), ambos normalizados con media y desviación estándar guardadas en los ficheros de pre y post-procesado.

El entrenamiento se realizó sobre el dataset `munn33b/dofbot_pick_place` (LeRobot v3.0, `robot_type: yahboom_dofbot`): 300 episodios, 59.478 fotogramas a 10 fps y 16 tareas que cubren todas las combinaciones de color bloque-cuadrado (rojo, verde, azul, amarillo). Se ejecutaron 20.000 pasos (unas 21,5 épocas) con batch 64, optimizador AdamW (lr 1e-4, betas 0.9/0.95, weight decay 1e-10, grad clip 10), schedule coseno con 1.000 pasos de warmup y decaimiento hasta 2,5e-6 en 30.000 pasos, semilla 1000 y sin aumento de imagen. El hardware fue una única NVIDIA Quadro P5000 (16 GB, Pascal) en fp32, a unos 8,8 s/paso y unas 49 horas totales, con LeRobot 0.7.1 y PyTorch 2.14.1+cu126. La pérdida registrada era de ~0,056 en el paso 12.800, último paso con log; la ejecución completó los 20.000 pasos sin registrar pérdida posterior.

La innovación técnica destacable es negativa: al no cargar los pesos preentrenados del VLM (`--policy.path` vacío, `load_vlm_weights=false`) y mantener el backbone congelado, las representaciones visuales y lingüísticas son aleatorias y fijas. La receta habitual de SmolVLA parte de `lerobot/smolvla_base` con `--policy.path=lerobot/smolvla_base`.

## Capacidades

- Generación de acciones de posición articular en chunks de 50 pasos para un brazo de 5 DoF con pinza.
- Condicionamiento por instrucción textual en inglés con plantilla fija ("pick up the {color} block and place it on the {color} square"), hasta 48 tokens.
- Percepción visual a partir de una única cámara RGB (clave `camera1`).
- Tareas de pick-and-place restringidas a 16 combinaciones de color bloque-cuadrado.
- Integración nativa con LeRobot (`SmolVLAPolicy.from_pretrained`) y con las herramientas de grabación y evaluación de LeRobot.
- No dispone de tool calling, function calling, modo de razonamiento explícito, capacidades de audio ni soporte multilingüe declarado.

## Casos de uso

- Reproducción de experimentos de SmolVLA: sirve como referencia documentada de un entrenamiento con backbone VLM aleatorio y congelado, útil para comparar frente a la receta con `lerobot/smolvla_base`.
- Depuración de pipelines de LeRobot: el checkpoint permite validar la carga de políticas, los pre y post-procesadores con estadísticas de normalización y el formateo de observaciones (imagen, estado, tarea) antes de lanzar entrenamientos reales.
- Punto de partida para fine-tuning: puede reanudarse con `--policy.pretrained_path=munn33b/dofbot_smolvla_policy` y un `--output_dir` nuevo, por ejemplo para descongelar el backbone o cargar pesos preentrenados del VLM.
- Docencia y formación en robótica de imitación: ilustra de forma concreta el impacto de no inicializar el VLM y de congelar el backbone, con cifras de entrenamiento completas (pasos, épocas, hardware, tiempos).
- Banco de pruebas de evaluación en simulación: permite medir la degradación de generalización entre las 16 combinaciones de color cuando las características visuales son aleatorias.
- Prototipado de control por chunks: el esquema de 50 pasos de acción y 10 pasos de denoising sirve para estudiar latencia y suavidad de trayectorias en un DOFBOT de 5 DoF.
- Referencia para datasets de pick-and-place: el dataset asociado (300 episodios, 59.478 fotogramas, 10 fps) puede reutilizarse para entrenar políticas con inicialización correcta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el checkpoint no se ha evaluado sobre el robot real y que no se reporta tasa de éxito. El único dato de entrenamiento es una pérdida de ~0,056 en el paso 12.800.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~450 M de parámetros, en FP32 ocuparía del orden de 1,8 GB de pesos, y en BF16/FP16 del orden de 0,9 GB, más el estado de la política y los búferes de imagen (512 × 512) y de acción.
- GPU recomendadas: no disponibles en la documentación; el entrenamiento se realizó en una NVIDIA Quadro P5000 de 16 GB en fp32.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (menos de 2 GB de pesos en FP32), aunque no hay pruebas publicadas en tarjetas concretas.
- Opciones de despliegue: LeRobot (`SmolVLAPolicy.from_pretrained`), con las herramientas de grabación y evaluación de LeRobot pasando `--policy.path=munn33b/dofbot_smolvla_policy`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia de entrenamiento, 8,8 s/paso en Quadro P5000 con batch 64 en fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `munn33b/dofbot_smolvla_policy` | ~450 M | no disponible (48 tokens de instrucción) | sin evaluación publicada; backbone VLM aleatorio y congelado | no disponible | Hugging Face, 0 descargas, 0 likes |
| `lerobot/smolvla_base` | no disponible | no disponible | receta oficial de referencia de SmolVLA con VLM preentrenado | no disponible | Hugging Face (citado en la model card como origen recomendado) |
| `HuggingFaceTB/SmolVLM2-500M-Video-Instruct` | ~500 M | no disponible | backbone VLM preentrenado usado por SmolVLA | no disponible | Hugging Face |

No se dispone de más datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- El backbone VLM se inicializó con pesos aleatorios y permaneció congelado durante todo el entrenamiento; las características visuales y lingüísticas no provienen de un modelo preentrenado.
- Generalización débil esperada y seguimiento de instrucciones débil entre las 16 combinaciones de color.
- No evaluado sobre el robot real; no hay tasa de éxito ni métricas de evaluación publicadas.
- Entrenado con una única vista de cámara y un único espacio de trabajo; puede fallar con otras condiciones de iluminación, posiciones de cámara u objetos.
- La pérdida solo se registró hasta el paso 12.800 de 20.000, por lo que no hay evidencia de convergencia en la parte final del entrenamiento.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas no disponibles: la instrucción textual está en inglés y con plantilla fija.
- Requiere respetar la clave de cámara `camera1`, el orden articular (`joint1`–`joint5`, `finger_left_joint`) y cargar los pre y post-procesadores del repositorio para normalizar y desnormalizar correctamente estado y acción.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/munn33b/dofbot_smolvla_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/munn33b/dofbot_pick_place
- Documentación de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/smolvla
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Backbone VLM: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Checkpoint base recomendado: https://huggingface.co/lerobot/smolvla_base

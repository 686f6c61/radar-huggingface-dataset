# arkojit1/dp_mjstackroy_lr2e-4_bs128_100k_100k

## Resumen

Diffusion Policy es un modelo de robótica entrenado desde cero por arkojit1 para la tarea de apilar un bloque rojo sobre uno amarillo en un entorno simulado MuJoCo con un brazo Franka (panda). Se trata de un checkpoint final (paso 100.000 de 100.000, equivalente a 149,5 épocas) de un entrenamiento realizado con LeRobot 0.7.0 sobre el dataset `arkojit1/mj_stack_red_on_yellow`, compuesto por 200 episodios a 50 Hz. El modelo tiene 286.974.474 parámetros, todos entrenables, y un tamaño de repositorio de 1,1 GB.

La arquitectura combina un codificador visual ResNet18 preentrenado en ImageNet (uno por cámara, con pooling spatial-softmax) que condiciona una U-Net convolucional 1D que desruidifica chunks de acciones mediante DDPM. Es relevante como ejemplo de aplicación de políticas de difusión a manipulación robótica de precisión con horizonte de predicción largo (56 acciones, 1,12 s a 50 Hz) y ejecución parcial (32 acciones, 0,64 s).

El modelo no lee la cadena de tarea (task string): al existir una única dirección de apilamiento en los datos, esa información no aporta nada. Está pensado para ser cargado con LeRobot 0.7 y desplegado junto con las tres cámaras del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy: ResNet18 por cámara + U-Net convolucional 1D con DDPM (100 timesteps de entrenamiento, predicción de epsilon) |
| Parametros totales | 286.974.474 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (1 frame de observación; horizonte de acción 56, ejecución 32) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje; el task string se ignora) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot 0.7.0 (diffusers 0.39) |
| Entrada de estado | observation.state 4-D: x, y, z del efector final + gripper |
| Salida de acción | action 4-D: [dx, dy, dz, gripper] (esquema cartesian_pos, sin rotación) |
| Camaras | observation.image.front, observation.image.wrist, observation.image.side (224x224, sin recorte) |
| Frecuencia de control | 50 Hz |

## Arquitectura y entrenamiento

El modelo sigue la receta de Diffusion Policy de LeRobot (`--policy.type=diffusion`). Cada una de las tres cámaras se procesa con un ResNet18 independiente inicializado con pesos de ImageNet y pooling spatial-softmax; las características resultantes, junto con el estado de 4 dimensiones, condicionan una U-Net convolucional 1D con dimensiones de bajada 512/1024/2048. La U-Net desruidifica un chunk de acciones con DDPM usando 100 timesteps de entrenamiento y predicción de epsilon. La política no consume el texto de la tarea.

El entrenamiento se realizó sobre 180 de los 200 episodios del dataset (el último 10 % de cada una de las 4 tareas se reservó para evaluación), con un batch global de 128 (16 por GPU en 8 x MI300X), optimizador Adam con LR pico 2e-4, betas (0,95, 0,999), weight decay 1e-6, schedule coseno con 500 pasos de warmup lineal y precisión fp32. La normalización es MIN_MAX para estado y acción y MEAN_STD para imágenes, con aumentos de imagen de LeRobot sobre los frames de entrenamiento. La pérdida de evaluación final es 0,0014 (MSE de epsilon sobre episodios retenidos) y la pérdida de entrenamiento 0,001; la evaluación seguía plana o descendiendo al final, sin señal de sobreajuste.

## Capacidades

- Generación de chunks de acciones de manipulación robótica: predice 56 acciones por forward pass y ejecuta 32 antes de volver a inferir.
- Control cartesiano de posición del efector final (dx, dy, dz) y apertura/cierre de pinza, sin control de rotación.
- Percepción visual multimodal mediante tres cámaras simultáneas (frontal, muñeca y lateral) a 224x224.
- Apilamiento de un bloque rojo sobre uno amarillo en el entorno simulado MuJoCo con Franka panda.
- Condicionamiento por estado propioceptivo de 4 dimensiones.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No soporta lenguaje: el task string se ignora y no hay capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control robótico.

## Casos de uso

- Evaluación de políticas de difusión en simulación: sirve como checkpoint de referencia para reproducir el entrenamiento de Diffusion Policy sobre el dataset `mj_stack_red_on_yellow` y comparar curvas de pérdida.
- Benchmark de manipulación de precisión: permite medir la tasa de éxito de apilamiento en MuJoCo con un brazo Franka y contrastarla con otras políticas entrenadas sobre los mismos episodios.
- Estudio de horizones de predicción: con horizonte 56 y ejecución 32, es útil para analizar el compromiso entre frecuencia de replanificación y estabilidad del control.
- Base para fine-tuning en tareas de apilamiento similares: al estar entrenado desde cero con pesos de ImageNet, puede adaptarse a nuevos colores u objetos con un dataset reducido.
- Validación de pipelines LeRobot 0.7: sirve para comprobar la carga del modelo con `DiffusionPolicy.from_pretrained` y la integración de las tres cámaras con sus nombres de clave del dataset.
- Investigación sobre condicionamiento visual multi-cámara: permite ablacionar el uso de las cámaras frontal, de muñeca y lateral en el rendimiento de la política.
- Docencia y demostraciones de diffusion policies: por su tamaño moderado (1,1 GB) y su naturaleza simulada, es adecuado para entornos académicos sin hardware robótico real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la pérdida de difusión (MSE de epsilon) sobre episodios retenidos: 0,0014 en el paso 100.000, con dispersión punto a punto de aproximadamente ±0,0003 al final del entrenamiento, y pérdida de entrenamiento de 0,001. El autor advierte explícitamente de que esta métrica no es una tasa de éxito de la tarea.

| Metrica | Valor |
|---|---|
| Eval loss (epsilon-MSE, 20 episodios retenidos) | 0,0014 |
| Train loss | 0,001 |
| Tasa de éxito de la tarea | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 287 M de parámetros en fp32 los pesos ocupan aproximadamente 1,1 GB, a los que se suma el estado de los tres ResNet18 y las activaciones de la U-Net.
- GPU de entrenamiento documentadas: 8 x AMD MI300X con batch 16 por GPU (batch global 128).
- GPU recomendadas para inferencia: cualquier GPU con suficiente VRAM para el grafo completo; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por tamaño de pesos podría caber en tarjetas con 8 GB o más, pero no hay datos publicados.
- Opciones de despliegue: LeRobot 0.7 con `DiffusionPolicy.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput: no disponibles; el control opera a 50 Hz con 32 acciones ejecutadas por inferencia (0,64 s), pero no se reporta el tiempo de cómputo por forward pass.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con otras políticas en la información proporcionada. Como referencia cualitativa, se puede situar frente a otras políticas de LeRobot, pero sin cifras verificables:

| Modelo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|
| arkojit1/dp_mjstackroy_lr2e-4_bs128_100k_100k | 286.974.474 | horizonte 56, ejecución 32 | no disponible | Hugging Face |
| Otras Diffusion Policy de LeRobot | no disponible | no disponible | no disponible | no disponible |
| Políticas ACT de LeRobot | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no lee la cadena de tarea: solo es válido para la dirección de apilamiento presente en los datos (rojo sobre amarillo).
- No comanda rotación: la acción se limita a traslación y pinza, lo que restringe su aplicabilidad a tareas que requieran orientación.
- Entrenado exclusivamente en simulación (MuJoCo con Franka panda): no hay evidencia de transferencia a un robot real (sim-to-real).
- La métrica reportada es pérdida de difusión, no tasa de éxito; no se puede inferir el rendimiento real de la tarea a partir de ella.
- Riesgo de sobreajuste al dataset concreto de 200 episodios y 4 formulaciones de tarea; la generalización a otros objetos o colores no está validada.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas no disponibles: el modelo no procesa lenguaje, por lo que no aplica soporte multilingüe.
- Requiere LeRobot 0.7.0 y diffusers 0.39; versiones distintas pueden romper la carga del checkpoint.
- Las tres cámaras deben pasarse con los nombres exactos del dataset (`observation.image.front`, `observation.image.wrist`, `observation.image.side`); un cambio de nombres o de resolución invalida la inferencia.
- Sin descargas ni likes en el momento de la consulta: no hay validación comunitaria del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arkojit1/dp_mjstackroy_lr2e-4_bs128_100k_100k
- Dataset de entrenamiento: https://huggingface.co/datasets/arkojit1/mj_stack_red_on_yellow
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Documentación de Diffusion Policy en LeRobot: https://huggingface.co/docs/lerobot/main/en/diffusion_policy
- Paper de Diffusion Policy: https://arxiv.org/abs/2303.04137
- Librería diffusers: https://github.com/huggingface/diffusers

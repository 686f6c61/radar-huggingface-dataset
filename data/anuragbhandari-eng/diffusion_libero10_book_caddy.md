# anuragbhandari-eng/diffusion_libero10_book_caddy

## Resumen

`diffusion_libero10_book_caddy` es una política de robótica basada en Diffusion Policy entrenada con LeRobot sobre una única tarea del benchmark LIBERO (`libero_10`, tarea 5): coger un libro y colocarlo en el compartimento trasero de un caddy. El modelo lo publica el usuario `anuragbhandari-eng` y se distribuye con licencia Apache 2.0 y formato `safetensors` dentro de la librería `lerobot`.

La política tiene 277.957.575 parámetros (unos 278 M) y no utiliza condicionamiento por lenguaje ni pesos preentrenados de robótica: solo los dos codificadores ResNet-18 de imagen parten de pesos ImageNet, mientras el resto de la red se entrena desde inicialización aleatoria. Se entrenó en una GPU de portátil (RTX 4050, 6 GB de VRAM) durante unas 13 horas y 80.000 pasos sobre 19 episodios de demostración (3.609 frames a 10 FPS).

Su relevancia es acotada pero útil: sirve como referencia reproducible de un pipeline completo de Diffusion Policy en LeRobot para una tarea concreta, con resultados de evaluación publicados (60 % de éxito en 10 rollouts) y comandos exactos de entrenamiento y evaluación. No es un modelo generalista: rinde 0/100 en las tareas de `libero_object` que nunca vio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy: dos codificadores ResNet-18 (uno por cámara) con spatial-softmax pooling (32 keypoints) + denoiser U-Net temporal 1-D (dims 512/1024/2048) con condicionamiento FiLM; DDPM con 100 timesteps de entrenamiento, schedule beta coseno al cuadrado y predicción de epsilon |
| Parametros totales | 277.957.575 (278 M, todos entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 2 pasos y chunk de acción de 64 pasos (se ejecutan 32 antes de replanificar) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica sin condicionamiento por lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot; tamaño del repo 1,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue el esquema Diffusion Policy (paper arXiv:2303.04137): procesa dos imágenes de cámara de 256×256 (`observation.images.image` de agentview y `observation.images.image2` de muñeca) y un vector de estado de 8 dimensiones (`observation.state`), y genera una acción de 7 dimensiones (`action`) mediante un denoiser U-Net temporal 1-D con condicionamiento FiLM. Cada cámara tiene su propio ResNet-18 inicializado con pesos ImageNet (`IMAGENET1K_V1`) y pooling spatial-softmax de 32 keypoints; el resto de la red se entrena desde cero. El proceso difusivo usa DDPM con 100 timesteps de entrenamiento, schedule beta coseno al cuadrado y predicción de epsilon. En inferencia, la política consume 2 pasos de observación y emite un chunk de 64 acciones, ejecutando 32 antes de replanificar.

El entrenamiento se realizó con LeRobot 0.5.2 sobre el dataset `HuggingFaceVLA/libero`, usando 19 de los 41 episodios de demostración de la tarea (episodios 27, 28, 47, 55, 61, 64, 81, 103, 104, 109, 111, 127, 133, 136, 141, 147, 154, 158 y 159), con 3.609 frames a 10 FPS. Configuración: 80.000 pasos, batch size 8, optimizador Adam, learning rate 0,0001, semilla 1000, en una RTX 4050 Laptop de 6 GB de VRAM durante unas 13 horas. La model card advierte de que entrenar sobre un subconjunto de episodios requiere un parche a LeRobot 0.5.2 (commit `287c823f`) para evitar un `IndexError` en `DatasetReader.get_item` con `EpisodeAwareSampler`; el parche mapea el índice global a la fila del dataset filtrado mediante `_absolute_to_relative_idx`.

## Capacidades

- Generación de trayectorias de acción robótica (7 dimensiones) a partir de observaciones visuales y de estado, con control tipo chunking (64 acciones generadas, 32 ejecutadas).
- Política de manipulación de un solo brazo sobre robot `panda` (Franka) con dos cámaras (agentview y muñeca).
- Aprendizaje por imitación de una única tarea: "pick up the book and place it in the back compartment of the caddy" (LIBERO `libero_10`, tarea 5).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes, razonamiento multi-paso ni planificación simbólica: es una política reactiva de imitación.
- No tiene capacidades multilingües ni condicionamiento por lenguaje.
- No dispone de modo de razonamiento (thinking), visión generalista ni audio; la visión se limita a las dos cámaras del entorno LIBERO.
- Evaluación en simulación LIBERO: 60 % de éxito (6/10 rollouts) en la tarea entrenada y 0/100 en las 10 tareas de `libero_object` no vistas.

## Casos de uso

- Reproducción de referencia de Diffusion Policy en LeRobot: sirve para validar un pipeline completo de entrenamiento y evaluación (`lerobot-train` y `lerobot-eval`) en una tarea LIBERO concreta, con comandos y configuración documentados.
- Evaluación comparativa de políticas de imitación en simulación: al tener un baseline con 60 % de éxito en `libero_10` tarea 5, permite comparar variantes (más episodios, condicionamiento por lenguaje, otros denoisers) sobre el mismo conjunto de semillas (1000-1009).
- Estudio de scaling de datos de demostración: la model card documenta el uso de 19 de 41 episodios, lo que lo convierte en un punto de partida para medir el efecto de ampliar el subconjunto de entrenamiento.
- Prototipado académico de manipulación con dos cámaras: el uso de dos ResNet-18 (agentview y muñeca) con spatial-softmax permite estudiar la aportación de la vista de muñeca en tareas de pick-and-place.
- Base para experimentos de transferencia y adaptación: al ser un checkpoint pequeño (278 M, repo de 1,1 GB), es viable hacer fine-tuning en GPUs de consumo (RTX 4050 de 6 GB) para nuevas tareas o variaciones del entorno.
- Validación de infraestructura de simulación robótica: el comando de evaluación con `MUJOCO_GL=egl` y LIBERO sirve para verificar entornos de simulación y dependencias antes de escalar a políticas mayores.
- Docencia y divulgación: ejemplo autocontenido de Diffusion Policy con arquitectura, dataset, hiperparámetros y resultados explícitos, útil para explicar imitación robótica sin depender de modelos fundacionales.

## Benchmarks y rendimiento

| Tarea | Suite | Trials | Éxitos | Tasa de éxito |
|---|---|---|---|---|
| pick up the book and place it in the back compartment of the caddy | libero_10 task 5 | 10 | 6 | 60 % |
| 10 tareas de `libero_object` (no vistas) | libero_object | 100 | 0 | 0 % |

Resultados por episodio en la tarea entrenada (1 = éxito): `[1, 0, 1, 1, 0, 1, 1, 0, 1, 0]`. Los 10 rollouts parten de los 10 primeros de los 50 estados iniciales predefinidos de LIBERO para esta tarea (semillas 1000 a 1009). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 278 M de parámetros en safetensors (repo de 1,1 GB) cabe holgadamente en GPUs de consumo de 6 GB o menos.
- GPU recomendadas: el entrenamiento se realizó en una RTX 4050 Laptop de 6 GB de VRAM; para inferencia en simulación LIBERO no se documenta un mínimo, pero el mismo perfil de GPU es suficiente.
- Cabe en GPU de consumo: sí, según el propio autor (RTX 4050, 6 GB).
- Opciones de despliegue: LeRobot (`lerobot-eval` con `--policy.path`), con el entorno LIBERO y `MUJOCO_GL=egl`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a una política de robótica).
- Latencia y throughput estimados: no disponibles. El bucle de control usa 2 pasos de observación, genera un chunk de 64 acciones y ejecuta 32 antes de replanificar, pero no se publican tiempos por paso ni FPS de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffusion_libero10_book_caddy (este modelo) | 278 M | 2 pasos de observación, chunk de 64 acciones (32 ejecutadas) | 60 % en libero_10 tarea 5 (10 rollouts); 0 % en libero_object | apache-2.0 | Hugging Face, librería lerobot |
| Diffusion Policy original (Chi et al., 2023) | no disponible | no disponible | no disponible en esta ficha | no disponible | paper arXiv:2303.04137 y código de referencia |
| Políticas LIBERO de referencia (p. ej. baselines del benchmark LIBERO) | no disponible | no disponible | no disponible en esta ficha | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas de la misma categoría; las filas anteriores solo reflejan lo que consta en la model card y en las referencias citadas.

## Limitaciones y advertencias

- Modelo de una sola tarea: fue entrenado únicamente para "pick up the book and place it in the back compartment of the caddy" y obtuvo 0/100 en las tareas de `libero_object`, por lo que no generaliza a tareas no vistas.
- Sin condicionamiento por lenguaje: no puede recibir instrucciones en texto ni adaptarse a variantes de la tarea mediante prompts.
- Sin preentrenamiento robótico: solo los ResNet-18 parten de pesos ImageNet; el resto se entrena desde cero, lo que limita la robustez frente a variaciones de apariencia o iluminación.
- Evaluación reducida: 60 % de éxito sobre solo 10 rollouts (6 aciertos), con alta incertidumbre estadística; no se reportan evaluaciones en entorno real.
- Sesgos conocidos: no se documentan sesgos específicos; al depender de un dataset de simulación LIBERO, hereda las limitaciones de distribución de ese simulador.
- Riesgo de fallo en producción: al ser una política de imitación sin mecanismos de seguridad, no es apta para uso en robots reales sin validación adicional y salvaguardas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y avisos de licencia; no obstante, el modelo depende de LeRobot (también de código abierto) y de pesos ImageNet de ResNet-18, cuyas condiciones deben verificarse por separado.
- Requisito de parche: reproducir el entrenamiento sobre un subconjunto de episodios exige un parche a LeRobot 0.5.2 (commit `287c823f`); sin él, el entrenamiento falla con `IndexError`.
- Nombre anterior del repositorio: el repo se llamó `diffusion_libero_object`, pero nunca se entrenó en la suite `libero_object`; hay que evitar confusiones al buscarlo.
- Idiomas: no aplica ni está disponible; no es un modelo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/anuragbhandari-eng/diffusion_libero10_book_caddy
- Resultados de evaluación: https://huggingface.co/anuragbhandari-eng/diffusion_libero10_book_caddy/blob/main/eval_info.json
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137 (arXiv:2303.04137)
- Dataset: https://huggingface.co/datasets/HuggingFaceVLA/libero
- LeRobot: https://github.com/huggingface/lerobot

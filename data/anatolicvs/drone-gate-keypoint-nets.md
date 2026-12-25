# anatolicvs/drone-gate-keypoint-nets

## Resumen

`anatolicvs/drone-gate-keypoint-nets` es una colección de redes neuronales de detección de puntos clave (keypoints) entrenadas para localizar las esquinas de puertas de competición de drones en imágenes. El modelo lo publica el usuario anatolicvs como parte de un estudio sobre el tamaño del conjunto de datos necesario para entrenar percepción en robótica: cada fichero del repositorio corresponde a un entrenamiento con un número concreto de imágenes y una semilla.

El modelo resuelve un subproblema de percepción dentro de una política de vuelo basada en visión: la política necesita saber dónde está la puerta para atravesarla, y estas redes extraen las cuatro esquinas de la puerta a partir de una imagen RGB. Técnicamente se trata de redes ResNet-18 adaptadas a regresión de keypoints, entrenadas **desde pesos aleatorios** sobre el dataset propio `anatolicvs/drone-gate-keypoints-mujoco`, generado con renders en MuJoCo usando el dron Skydio X2 del MuJoCo Menagerie.

Es relevante por su enfoque experimental: en lugar de publicar un único checkpoint, el autor publica los resultados de un barrido (sweep) de tamaño de datos con distintas semillas, lo que permite reproducir el estudio y analizar la curva de aprendizaje. Las ejecuciones que parten de pesos preentrenados en ImageNet no se publican por restricciones de licencia de ImageNet (uso no comercial únicamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (red convolucional para regresión de keypoints) |
| Parametros totales | no disponible (arquitectura ResNet-18 estándar, ~11,7 M en backbone) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen; no es modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoints de PyTorch (librería `pytorch`), con `backup.json` que lista SHA-256 de cada fichero |

## Arquitectura y entrenamiento

La red se basa en ResNet-18, una CNN residual de 18 capas, adaptada para predecir las coordenadas de las esquinas de una puerta de drone a partir de una imagen. La model card no detalla la cabeza de regresión ni la función de pérdida empleada; solo indica que son "ResNet-18 keypoint networks" entrenadas desde pesos aleatorios.

El entrenamiento se realizó sobre el dataset `anatolicvs/drone-gate-keypoints-mujoco`, compuesto por renders propios generados en MuJoCo con el modelo Skydio X2 del MuJoCo Menagerie. El estudio varía el número de imágenes de entrenamiento y la semilla; el nombre de cada fichero codifica el número de imágenes de entrenamiento y la semilla. Los trabajos se ejecutaron en clúster con Slurm (job 26188284, estado `finished`), con configuración en `slurms/drone_perception.sh` y código en `integrations/drone_mujoco/perception` del repositorio `anatolicvs/intelligentmachinevision`. No se menciona RLHF, DPO ni decodificación especulativa (no aplica).

## Capacidades

- Detección de keypoints: localiza las esquinas de puertas de competición de drones en imágenes RGB.
- Regresión de coordenadas 2D: salida orientada a la posición de las esquinas en el plano de la imagen.
- Percepción para robótica: pensada para alimentar una política de vuelo (ver `anatolicvs/x2-gate-ppo`).
- No soporta generación de texto, código ni matemáticas (es un modelo de visión puro).
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de capacidades multilingües (no procesa texto).
- No dispone de thinking mode, visión multimodal tipo VLM, audio ni vídeo.

## Casos de uso

- **Navegación autónoma de drones en circuitos de puertas**: la red estima las esquinas de la puerta a partir de la cámara del dron y alimenta la política de control (`x2-gate-ppo`) para orientar el paso por la puerta.
- **Investigación en tamaño de dataset para percepción robótica**: el barrido de checkpoints (distintas cantidades de imágenes y semillas) permite reproducción y análisis de curvas de aprendizaje, útil para decidir cuántos renders hacen falta antes de invertir en generación de datos.
- **Simulación y sim-to-real en MuJoCo**: al entrenarse íntegramente sobre renders de MuJoCo, encaja en pipelines de entrenamiento en simulación donde el objetivo es evaluar el efecto de la fidelidad del simulador en la detección de esquinas.
- **Etiquetado y verificación de keypoints en datasets sintéticos**: los checkpoints pueden usarse para pre-anotar o comprobar anotaciones de nuevas puertas en el pipeline de generación de datos antes del entrenamiento definitivo.
- **Benchmark de modelos de detección de keypoints en robótica**: al estar todo bajo Apache-2.0 y con `backup.json` de hashes, sirve como línea base reproducible frente a otras arquitecturas de keypoint detection.
- **Integración en pipelines de visión embarcada**: el tamaño reducido de ResNet-18 permite desplegar el modelo en hardware de vuelo con GPU o acelerador de bajo consumo, siempre que se exporte a un formato adecuado (el repositorio solo distribuye pesos PyTorch).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por arquitectura (ResNet-18, ~11,7 M de parámetros) sería del orden de cientos de MB en FP32, pero el dato no está confirmado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente; por tamaño del backbone, cabría en GPU de consumo, pero no hay confirmación del autor.
- Opciones de despliegue: solo se documenta la descarga con `hf download` y uso con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a una CNN de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| `anatolicvs/drone-gate-keypoint-nets` | Keypoints de esquinas de puerta | ResNet-18 | Apache-2.0 | Hugging Face y Kaggle |
| `anatolicvs/x2-gate-ppo` | Política de vuelo (PPO) para atravesar puertas | no disponible | no disponible | Hugging Face |
| Checkpoints con inicialización ImageNet del mismo autor | Keypoints de esquinas de puerta | ResNet-18 | Restringida (términos de ImageNet, no comercial) | No públicos |

No se conocen otros modelos comparables de detección de keypoints de puertas de drones en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con renders sintéticos de MuJoCo; el rendimiento en imágenes reales (sim-to-real) no está documentado.
- No se publican métricas de precisión ni benchmarks, por lo que el rendimiento cuantitativo es desconocido.
- No se publican los checkpoints entrenados con inicialización ImageNet, lo que impide comparar directamente con el autor en esa configuración.
- La model card no detalla sesgos, condiciones de iluminación, oclusión o dominios de prueba.
- Licencia Apache-2.0 permite uso comercial, siempre que se respeten las atribuciones; los inputs (renders propios y modelo Skydio X2 del MuJoCo Menagerie) son Apache-2.0.
- El repositorio pesa 1,5 GB y contiene 30 ficheros repartidos en tres directorios de `sweep`; conviene verificar los hashes de `backup.json` tras la descarga.
- Al ser un modelo de visión sin texto, no debe esperarse ningún comportamiento de modelo de lenguaje.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/anatolicvs/drone-gate-keypoint-nets
- Dataset de entrenamiento: https://huggingface.co/datasets/anatolicvs/drone-gate-keypoints-mujoco
- Código y lección: https://github.com/anatolicvs/intelligentmachinevision/tree/main/integrations/drone_mujoco/perception
- Modelo de política de vuelo relacionado: https://huggingface.co/anatolicvs/x2-gate-ppo
- MuJoCo Menagerie (Skydio X2): https://github.com/google-deepmind/mujoco_menagerie
- Copia en Kaggle: https://www.kaggle.com/models/aytacozkan/drone-gate-keypoint-nets

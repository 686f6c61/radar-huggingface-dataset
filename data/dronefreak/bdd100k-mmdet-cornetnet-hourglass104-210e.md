# dronefreak/bdd100k-mmdet-cornetnet-hourglass104-210e

## Resumen

CornerNet Hourglass-104 sobre BDD100K es un detector de objetos de una sola etapa basado en detección por puntos clave (keypoint-based), publicado en 2020 como baseline oficial del conjunto de datos BDD100K para la tarea de detección de objetos en escenas de conducción. Lo desarrolla el equipo de BDD100K (Fisher Yu et al., Berkeley DeepDrive) y esta réplica (mirror) la mantiene el usuario dronefreak en Hugging Face, con un entorno fijado y un script de inferencia propio para que el checkpoint siga siendo ejecutable en hardware y versiones de librerías actuales.

El modelo resuelve la detección de 10 clases de tráfico (persona, ciclista, coche, autobús, camión, bicicleta, moto, semáforo, señal de tráfico y tren) sobre imágenes de conducción diurna y nocturna. Emplea la arquitectura CornerNet, que sustituye las anchor boxes por la predicción de esquinas superior-izquierda e inferior-derecha emparejadas mediante corner pooling, con un backbone Hourglass-104. El checkpoint tiene 201 millones de parámetros y un tamaño de repositorio de 3,7 GB.

Su relevancia actual es fundamentalmente histórica y de referencia: sirve como punto de comparación para detectores modernos sobre BDD100K y como ejemplo reproducible de un baseline de 2020. No es un modelo de lenguaje ni un modelo multimodal generativo, sino un detector puro de visión por computador; no dispone de ventana de contexto textual ni de capacidades de razonamiento o generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CornerNet con backbone Hourglass-104 y corner pooling |
| Parametros totales | 201.088.948 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth original; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica; modelo de visión) |
| Licencia | BDD100K (uso educativo, investigación y sin ánimo de lucro) |
| Formato de pesos | safetensors (model.safetensors), .pth original, config.json, original_config.py |
| Tarea | Detección de objetos (10 clases de tráfico) |
| Dataset de entrenamiento | BDD100K train (70k imágenes) |
| Resolución de entrada | definida en el config (no se detalla en la información disponible) |
| Umbral de score por defecto | 0.3 en infer.py; 0.05 en la evaluación oficial |
| Máximo de cajas por imagen | 100 |

## Arquitectura y entrenamiento

CornerNet es un detector de una etapa que formula la detección como la predicción de pares de esquinas: para cada objeto se localiza la esquina superior-izquierda y la inferior-derecha, y se emparejan mediante un módulo de asociación (embedding de esquinas). El backbone es una red Hourglass-104, que combina resoluciones múltiples mediante conexiones residuales y módulos de hourglass apilados, y el módulo de corner pooling agrega información horizontal y vertical en las esquinas para mejorar la localización. El checkpoint tiene 201 millones de parámetros.

El entrenamiento se realizó sobre el split train de BDD100K (70.000 imágenes) durante 210 épocas, con optimizador Adam y learning rate 0,00025, con decaimiento en los pasos 180, batch de 24 (4 GPUs x 6 imágenes) y 611.310 iteraciones totales, finalizado el 2020-11-12 sobre GPUs Tesla P100-PCIE-16GB. No se registra inicialización del backbone (entrenado desde cero o inicializado dentro del config). El entorno original (PyTorch 1.6.0, CUDA 10.2, mmcv 1.1.5, mmdetection 2.5.0) no tiene kernels para GPUs actuales; la réplica fija torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2 y Python 3.10, la pila más reciente que ejecuta configs de la serie 2.x. Los pesos cargan con `torch.load(weights_only=True)`.

## Capacidades

- Detección de objetos en imágenes de escenas de conducción para 10 clases: persona, ciclista, coche, autobús, camión, bicicleta, moto, semáforo, señal de tráfico y tren.
- Inferencia sobre imagen individual, carpeta de imágenes, vídeo y webcam mediante `infer.py`.
- Exportación de detecciones en formato BDD100K mediante `--json out.json`.
- Ajuste del umbral de confianza con `--score-thr` (por defecto 0,3).
- Funcionamiento en CPU y en GPU (CUDA 11.8).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un detector de visión, no un modelo generativo.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la detección sobre imagen.

## Casos de uso

- Reproducción de baselines académicos: sirve para replicar el resultado de 24,5 mAP@50:95 sobre BDD100K val y comparar con detectores posteriores en papers de conducción autónoma, gracias a que la réplica fija el entorno y documenta la verificación de pesos.
- Análisis de escenas de tráfico diurnas y nocturnas: el modelo fue entrenado y evaluado sobre BDD100K, que incluye condiciones de iluminación variadas; se usaría para etiquetar o inspeccionar clips de vídeo con `infer.py drive.mov`.
- Prototipado de pipelines de detección en investigación: al ser un detector de una etapa con salida en formato BDD100K, encaja en flujos de experimentación que necesitan un detector de referencia rápido de desplegar (0,42 s/imagen en una RTX 4070 SUPER).
- Auditoría y docencia: la model card documenta la verificación de pesos (SHA-256), la comparación de cajas contra las predicciones originales y las limitaciones, lo que lo hace útil como caso de estudio de reproducibilidad en visión por computador.
- Detección en CPU para entornos sin GPU: con 17,3 s/imagen en 8 hilos de CPU, puede emplearse en pruebas puntuales o entornos de desarrollo sin acelerador.
- Generación de etiquetas preliminares para datasets propios de conducción: las detecciones exportadas en JSON de BDD100K pueden servir como preetiquetado que luego se revise manualmente, dado el umbral de confianza configurable.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre BDD100K val (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| AP (mAP@50:95) | 24,5 |
| AP50 | 44,7 |
| AP75 | 23,0 |
| APs (objetos pequeños) | 10,2 |
| APm (objetos medianos) | 29,8 |
| APl (objetos grandes) | 40,6 |

AP por clase (BDD100K val):

| Clase | AP |
|---|---|
| person | 25,7 |
| rider | 24,6 |
| car | 29,7 |
| bus | 39,9 |
| truck | 36,8 |
| bike | 20,6 |
| motor | 20,4 |
| traffic light | 18,0 |
| traffic sign | 29,3 |
| train | 0,0 |

Rendimiento de inferencia documentado: 0,42 s/imagen en una RTX 4070 SUPER y 17,3 s/imagen en 8 hilos de CPU, con umbral de score 0,05 y un máximo de 100 cajas por imagen.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 201 millones de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 0,8 GB, más el espacio de activaciones de Hourglass-104, que es el factor dominante.
- GPU recomendadas: el autor verificó en una RTX 4070 SUPER (CUDA 11.8, TF32 desactivado); el entrenamiento original usó Tesla P100-PCIE-16GB.
- Cabe en GPU de consumo: sí, el checkpoint se ha ejecutado en una RTX 4070 SUPER; no se documenta el consumo mínimo de VRAM.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2, torch 2.0.1 y Python 3.10, mediante el `infer.py` incluido; también hay requisitos para CPU (`env/requirements-cpu.txt`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 0,42 s/imagen en RTX 4070 SUPER y 17,3 s/imagen en 8 hilos de CPU, según el autor.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de otros detectores sobre BDD100K para establecer una comparativa rigurosa. Como referencia cualitativa de la misma categoría (detección de objetos en escenas de conducción con backbone pesado):

| Modelo | Parametros | Contexto/entrada | mAP@50:95 en BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CornerNet Hourglass-104 (este) | 201,1 M | imagen (resolución en config) | 24,5 | BDD100K (uso educativo/investigación) | Hugging Face (mirror) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La clase train obtiene AP 0,0 en la evaluación, por lo que el modelo no detecta trenes de forma fiable.
- Rendimiento bajo en objetos pequeños (APs 10,2) y en clases pequeñas como semáforo (18,0) y señal de tráfico (29,3).
- El autor advierte de que la verificación de cajas no es perfecta: 1.907 de 2.000 cajas idénticas en GPU y 1.906 en CPU frente a las predicciones originales, con 93 cajas no emparejadas y causa desconocida.
- Licencia BDD100K: uso educativo, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos y probablemente no está permitido sin autorización.
- No es un modelo generativo: no admite tool calling, agentes, razonamiento multi-paso ni conversación; cualquier caso de uso que requiera texto o interacción queda fuera de su alcance.
- El entorno original (mmdetection 2.5.0, PyTorch 1.6.0) no es ejecutable en GPUs actuales; hay que usar la pila fijada por la réplica y asumir posibles diferencias numéricas.
- No se documenta la composición exacta del dataset de entrenamiento ni la inicialización del backbone, lo que limita la reproducibilidad completa del entrenamiento.
- Riesgo de sesgo: al entrenarse solo con BDD100K, el modelo puede fallar en dominios distintos (otras ciudades, cámaras, condiciones meteorológicas no representadas).
- No se han publicado resultados de benchmarks independientes que verifiquen los valores declarados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-cornernet-hourglass104-210e
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-mmdet-cornernet-hourglass104-210e/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper BDD100K (CVPR 2020): no disponible en la información proporcionada
- Repositorio oficial de BDD100K: no disponible en la información proporcionada
- Servidor original de modelos BDD100K (deprecated): http://128.32.162.150/bdd100k/models/deprecated/detection/

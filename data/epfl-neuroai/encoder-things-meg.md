# epfl-neuroai/encoder-things-meg

## Resumen

`encoder-things-meg` es un modelo de codificación cerebral (brain encoding) desarrollado por el laboratorio NeuroAI de la EPFL que predice la respuesta MEG (magnetoencefalografía) de un sujeto ante una imagen. La salida tiene forma `(271 sensores, 130 muestras)`, correspondiente a 271 sensores CTF axial gradiometers desde 0 hasta 1,29 s tras la aparición del estímulo, muestreada a 100 Hz y normalizada (z-score) respecto a la línea base pre-estímulo de 100 ms. Por defecto devuelve la media de los cuatro participantes del dataset THINGS-MEG, que es la mejor estimación para una persona que no formó parte del estudio, aunque también ofrece predicciones individuales por participante.

El modelo se apoya en extractores visuales preentrenados (ResNet y ViT/DINOv2) y, en su variante más precisa, en la torre visual de Qwen3-VL-2B-Instruct. Sobre esas representaciones aprende un readout lineal que mapea características de imagen a actividad MEG. Todas las variantes se ajustaron con las 22.248 imágenes de entrenamiento de THINGS-MEG y se evaluaron sobre las 200 imágenes de test del benchmark. Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y código Python propio que requiere `trust_remote_code=True`.

Su relevancia actual radica en que participa en el THINGS-MEG benchmark de EPFL, un esfuerzo por estandarizar la predicción de respuestas neuronales a estímulos visuales y comparar modelos de visión de gran escala frente a encoders específicos. La revisión `v1.1` cambia el comportamiento por defecto: la salida excluye la respuesta evocada común (ERP) y devuelve la desviación respecto a ella, añadible con `erp=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de imagen (ResNet/ViT/DINOv2, y torre visual de Qwen3-VL-2B en la variante `accurate`) con readout lineal a espacio MEG; clase `encoder_things_meg` con código propio |
| Parametros totales | No disponible (el recuento del Hub no está verificado y no se debe inferir el tamaño de los pesos a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (es un modelo de regresión imagen-a-MEG, no un modelo autoregresivo de texto) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con archivos Python propios: `modeling.py` y dos wrappers de `transformers`) |

## Arquitectura y entrenamiento

El modelo es un encoder de imágenes que produce una representación por imagen y la proyecta mediante un readout lineal al espacio de respuestas MEG. Existen cuatro variantes con distinto coste y precisión:

- `efficient` (por defecto): ResNet-50 + ViT-S, descarga de 0,96 GB, 119 imágenes/s en una A100 (batch 32), 1,4 GiB de VRAM.
- `tiny`: ResNet-18 + ViT-S, 0,55 GB, 127 imágenes/s, 0,9 GiB.
- `cnn`: ResNet-152, 1,5 GB, 112 imágenes/s, 1,9 GiB.
- `accurate`: ResNet-152 + DINOv2-B + torre visual de Qwen3-VL-2B, 4,4 GB propios más 4,3 GB descargados de Qwen, 16 imágenes/s, 6,7 GiB.

Todas las variantes se ajustaron sobre las 22.248 imágenes de entrenamiento de THINGS-MEG y se evaluaron sobre las 200 imágenes de test, que son imágenes nuevas de conceptos presentes también en entrenamiento. El preprocesado objetivo sigue el de THINGS-MEG (Hebart et al., 2023): filtrado paso-banda 0,1–40 Hz, épocas de -0,1 a 1,3 s, z-score por época y sensor contra los 100 ms previos, reesampleo a 100 Hz conservando 0–1,29 s (130 muestras) y promediado de repeticiones. El modelo expone `model.features(images)`, que devuelve 128 valores por imagen (256 en `accurate`), pensado para ajustar un readout lineal propio sobre otras grabaciones o sistemas MEG distintos al CTF axial gradiometer usado en THINGS-MEG.

No se documentan datos sobre número de tokens, composición del dataset ni uso de RLHF o DPO, por lo que no están disponibles.

## Capacidades

- Predicción de respuesta MEG ante imágenes: salida `(271, 130)` por imagen, con 271 sensores y 130 muestras temporales (0 a 1,29 s a 100 Hz).
- Predicción media sobre los cuatro participantes (`subjects="all"` devuelve `(N, 4, 271, 130)` y `subjects=["P2"]` devuelve la predicción individual).
- Control del componente ERP: por defecto la salida excluye la respuesta evocada común; `erp=True` la reincorpora para obtener la respuesta tal como se registraría.
- Recuperación del ERP: `model.erp()` devuelve el ERP de entrenamiento (271, 130) y `model.erp(subjects="all", split="test")` el de cada participante sobre test.
- Extracción de características de imagen: `model.features(images)` devuelve 128 valores por imagen (256 en `accurate`) para ajustar readouts propios.
- Exposición de metadatos: `model.subjects`, `model.sensors` y `model.times` (0,0 a 1,29 s en pasos de 0,01 s).
- Procesamiento por lotes configurable (`batch_size`, por defecto 32) sobre GPU.
- Selección de variante en carga (`variant="tiny"`, `"cnn"`, `"accurate"`), descargando solo los pesos de la variante elegida.
- Ejecución sin `transformers` mediante `modeling.load(...)` y descarga por `snapshot_download`.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un modelo de regresión específico.

## Casos de uso

- Evaluación de modelos de visión como predictores del cerebro: usar `model.features(images)` para obtener representaciones de imagen y ajustar un readout lineal sobre un conjunto MEG propio, comparando qué arquitectura (CNN, ViT, DINOv2, modelo multimodal) predice mejor la actividad neuronal.
- Investigación sobre la organización temporal de la respuesta visual: analizar la salida `(271, 130)` a lo largo de los 1,29 s posteriores a la imagen para estudiar la dinámica de componentes tempranos y tardíos por sensor y grupo de sensores.
- Integración en el benchmark THINGS-MEG: generar predicciones sobre las 200 imágenes de test y calcular la correlación de Pearson normalizada por el noise ceiling, tal como define la métrica del líderboard.
- Replicación de estudios de neurociencia: para un nuevo participante, comparar la predicción media del modelo (que es la mejor conjetura para alguien fuera del dataset) con su propia grabación y estimar cuánto se desvía su respuesta del promedio poblacional.
- Selección de estímulos en experimentos futuros: usar el modelo como herramienta offline para explorar qué imágenes producen respuestas MEG predichas más diferenciadas antes de adquirir datos reales, reduciendo el coste del diseño experimental.
- Prototipado rápido de interfaces imagen-cerebro: la variante `tiny` (0,9 GiB de VRAM, 127 imágenes/s) permite iterar sobre pipelines de estimulación y predicción en una sola GPU de gama media.
- Análisis de variantes por restricciones de cómputo: elegir `cnn` cuando se prioriza un backbone convolucional de mayor capacidad (ResNet-152) sin el coste de Qwen, o `accurate` cuando la precisión de predicción es prioritaria sobre la velocidad.
- Docencia y reproducción: el paquete incluye `modeling.py` en PyTorch plano y dos wrappers de `transformers`, lo que facilita estudiar el pipeline completo (preprocesado, extracción de características y readout) en un entorno educativo.

## Benchmarks y rendimiento

Las puntuaciones que publica el autor corresponden a la correlación de Pearson entre respuesta predicha y registrada a través de las 200 imágenes de test, por sensor y punto temporal, dividida por su noise ceiling, promediada sobre los puntos con ceiling superior a 0,1 y luego sobre participantes.

| Variante | Redes de imagen | Test: readout propio | Readout promedio | Nuevo participante | Descarga | Imágenes/s (A100, batch 32) | VRAM |
|---|---|---|---|---|---|---|---|
| `efficient` (por defecto) | ResNet-50 + ViT-S | 0,504 | 0,363 | 0,246 | 0,96 GB | 119 | 1,4 GiB |
| `tiny` | ResNet-18 + ViT-S | 0,496 | 0,357 | 0,246 | 0,55 GB | 127 | 0,9 GiB |
| `cnn` | ResNet-152 | 0,509 | 0,367 | 0,246 | 1,5 GB | 112 | 1,9 GiB |
| `accurate` | ResNet-152 + DINOv2-B + Qwen3-VL-2B vision | 0,544 | 0,394 | 0,262 | 4,4 GB + 4,3 GB de Qwen | 16 | 6,7 GiB |

Como referencia, el líderboard del THINGS-MEG benchmark (arXiv:2611.36740) indica que el mejor modelo sin ajuste fino, Qwen3-VL-2B, obtiene 0,463; esa cifra es una media sobre siete grupos de sensores y no es directamente comparable con las puntuaciones de la tabla, que se calculan por sensor y punto temporal. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque no aplican a este modelo.

## Requisitos de hardware

- VRAM de inferencia: entre 0,9 GiB (`tiny`) y 6,7 GiB (`accurate`), según la tabla del autor para batch 32 en A100; `efficient` requiere 1,4 GiB y `cnn` 1,9 GiB.
- GPU recomendadas: el autor reporta medidas en una NVIDIA A100. Por su huella de memoria, las variantes `tiny`, `efficient` y `cnn` caben en GPU de consumo como RTX 3090 o RTX 4090 (24 GB) con margen amplio; `accurate` también cabe en 24 GB pero a 16 imágenes/s.
- Cabe en GPU de consumo: sí, todas las variantes; `tiny` y `efficient` podrían funcionar incluso en GPU con 4–8 GB según el batch, aunque el autor solo documenta medidas en A100.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `revision` fijada; ejecución sin `transformers` mediante `modeling.load(...)` con `safetensors` y `huggingface-hub`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son motores orientados a modelos generativos y este no lo es).
- Latencia y throughput: el autor publica imágenes/s extremo a extremo desde PIL en A100 con batch 32; no hay datos de latencia por imagen ni de throughput en otras GPU.
- Espacio en disco: el repositorio ocupa 7,4 GB; la descarga real depende de la variante y, en `accurate`, se suman 4,3 GB procedentes del repositorio de Qwen3-VL-2B en una revisión fijada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en THINGS-MEG | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `encoder-things-meg` (variante `accurate`) | Encoder de imagen + readout lineal | No disponible | No aplica | 0,544 (readout propio), 0,394 (promedio) | Apache 2.0 | Hugging Face, revisión v1.1 |
| `encoder-things-meg` (variante `efficient`) | Encoder de imagen + readout lineal | No disponible | No aplica | 0,504 (readout propio) | Apache 2.0 | Hugging Face |
| Qwen3-VL-2B-Instruct | Modelo de visión-lenguaje | 2B (etiqueta) | No disponible en la información proporcionada | 0,463 en el líderboard del benchmark (media sobre siete grupos de sensores, no directamente comparable) | No disponible en la información proporcionada | Repositorio Qwen/Qwen3-VL-2B-Instruct |
| Otros encoders de THINGS-MEG | Encoders de visión con readout | No disponible | No aplica | No disponible | No disponible | Líderboard en multimodal-brain-scaling.epfl.ch |

Las puntuaciones de `encoder-things-meg` y la de Qwen3-VL-2B no son directamente comparables porque la del líderboard agrega sobre siete grupos de sensores y las del modelo se calculan por sensor y punto temporal. No se dispone de más alternativas documentadas en la información proporcionada.

## Limitaciones y advertencias

- Las predicciones son específicas del dataset THINGS-MEG: si se aplican a grabaciones con otro preprocesado, otro sistema MEG o sensores no coincidentes con `model.sensors`, la salida no será directamente interpretable.
- En sistemas MEG distintos al CTF axial gradiometer no hay sensores correspondientes; el autor recomienda ajustar un readout propio sobre `model.features(images)`.
- Es necesario comprobar si existe un retardo constante entre los triggers del experimento y la aparición real de la imagen.
- El modelo se entrenó con 22.248 imágenes de THINGS-MEG y se evaluó sobre 200 imágenes de test que son imágenes nuevas de conceptos ya presentes en entrenamiento; no se documenta su generalización a conceptos completamente nuevos ni a otras modalidades.
- La salida predice la media de los cuatro participantes por defecto; para personas fuera del dataset la correlación esperada es de 0,246 en las variantes pequeñas y 0,262 en `accurate`, sensiblemente inferior a la del readout propio.
- La salida por defecto excluye el ERP (respuesta evocada común); si se necesita la respuesta tal como se registraría, hay que pasar `erp=True`. Este cambio se introdujo en `v1.1`; la revisión `v1` devolvía el ERP incluido con los mismos pesos.
- `trust_remote_code=True` ejecuta código Python del repositorio en la máquina del usuario; el propio autor recomienda revisar `modeling.py` y fijar la revisión.
- La variante `accurate` descarga pesos de Qwen3-VL-2B en la primera llamada, con un coste adicional de descarga (4,3 GB) y una velocidad siete u ocho veces menor que las demás.
- Sesgos conocidos: no se documentan; el modelo no genera texto y no se han publicado análisis de sesgo para THINGS-MEG.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero el readout puede extrapolar de forma poco fiable fuera de la distribución de imágenes del dataset.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar también las condiciones de los modelos base (ResNet, ViT, DINOv2 y Qwen3-VL-2B) reutilizados en el pipeline.
- No se documentan idiomas soportados porque la entrada es una imagen, no texto.
- Para producción, conviene comprobar el comportamiento en batch grande y entorno de ejecución real: el autor solo publica medidas en una A100 con batch 32.

## Enlaces

- Hugging Face: https://huggingface.co/epfl-neuroai/encoder-things-meg
- THINGS-MEG benchmark: https://multimodal-brain-scaling.epfl.ch
- Paper del benchmark: https://arxiv.org/abs/2611.36740
- Paper asociado: https://arxiv.org/abs/2411.05712
- Paper asociado: https://arxiv.org/abs/2511.21631
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Modelo base (ViT-S): https://huggingface.co/timm/vit_small_patch16_224.augreg_in21k_ft_in1k
- Modelo base (DINOv2-B): https://huggingface.co/timm/vit_base_patch14_dinov2.lvd142m

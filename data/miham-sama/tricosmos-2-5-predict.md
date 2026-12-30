# Miham-Sama/TriCosmos-2.5-predict

## Resumen

TriCosmos-2.5-predict es un modelo del mundo (*world model*) para conduccion autonoma desarrollado por Miham-Sama, que parte de Cosmos-Predict2.5-2B de NVIDIA y lo ajusta mediante LoRA sobre el conjunto DSERT-RoLL. Su tarea es predecir el futuro de una escena de trafico a partir de una ventana corta de observacion: recibe 5 fotogramas observados (0,5 s a 10 Hz) y genera los 20 fotogramas siguientes (2 s) de forma simultanea en tres sensores: RGB, termico y profundidad LiDAR.

La idea tecnica central es presentar los tres sensores como un unico video dispuesto en una rejilla 2x2 de tiles, de modo que el backbone de difusion de video aprende la dinamica conjunta de las tres modalidades en un mismo espacio de prediccion. Esta orientado expresamente a condiciones meteorologicas adversas (niebla, lluvia, nieve y noche), ambito donde los sensores visibles degradan su fiabilidad y la fusion con termico y LiDAR resulta critica.

El modelo es relevante porque ofrece una alternativa de codigo abierto (bajo licencia abierta de NVIDIA) para generacion de datos sinteticos y evaluacion de sistemas de percepcion en dominios de baja visibilidad, con un backbone de 2B parametros y un checkpoint de inferencia de 3,9 GB en bf16 que cabe en GPU de 48 GB o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video (Cosmos-Predict2.5-2B) con adaptadores LoRA para prediccion multimodal |
| Parametros totales | No disponible (el backbone es un modelo de 2B parametros; el numero exacto de parametros entrenables LoRA no se indica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en tokens; ventana de video de 5 fotogramas observados y 20 fotogramas predichos a 10 Hz (0,5 s -> 2 s) |
| Tipos de cuantizacion | bf16 (inferencia, 3,9 GB) y fp32 (ajuste fino, ~7,8 GB); no se documentan formatos GGUF, 8-bit ni 4-bit |
| Idiomas soportados | No disponibles (el modelo opera sobre video y un caption de texto; no se documenta multilingueidad) |
| Licencia | NVIDIA Open Model License (licencia heredada del modelo base) |
| Formato de pesos | PyTorch `.pt` (checkpoints EMA en bf16 y fp32); libreria `cosmos` |

## Arquitectura y entrenamiento

TriCosmos-2.5-predict se construye sobre Cosmos-Predict2.5-2B en su variante `post-trained` de NVIDIA, un modelo de difusion para generacion de video que combina un codificador de texto de gran tamano y un tokenizador de video. Sobre ese backbone se aplica un ajuste fino con LoRA (receta completa en `config/train_tri_lora.yaml`), alcanzando el paso de entrenamiento 500, que es el checkpoint tras el cual se reportan todos los resultados. El modelo se ejecuta a resolucion 1280x704.

El entrenamiento emplea DSERT-RoLL, un conjunto de datos reales de conduccion con RGB, termico y LiDAR sincronizados. La innovacion principal es la representacion de entrada: los tres sensores se concatenan como un unico video en una rejilla 2x2 de tiles, de modo que el modelo aprende a predecir las tres modalidades con un objective de difusion de video unico en lugar de tres cabezas o modelos separados. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (en un modelo de difusion de video, no seria el mecanismo habitual).

## Capacidades

- Prediccion de video multimodal: genera 20 fotogramas futuros (2 s a 10 Hz) de RGB, termico y profundidad LiDAR de forma conjunta a partir de 5 fotogramas observados (0,5 s).
- Generacion condicionada por texto: acepta un caption de texto que describe la escena (se incluye un ejemplo JSON con el caption exacto usado para una ventana de validacion).
- Operacion en meteorologia adversa: entrenado y evaluado en niebla, lluvia, nieve y conduccion nocturna.
- Generacion de datos sinteticos: produce secuencias futuras plausibles que pueden servir como aumentacion de datos o para simulacion.
- Inferencia image-to-video mediante la libreria `cosmos` y un notebook de Colab listo para ejecutar.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni thinking mode.

## Casos de uso

- Generacion de datos sinteticos para percepcion en climatologia adversa: a partir de clips reales cortos se generan futuros plausibles en nieve, lluvia o niebla, ampliando el dataset de entrenamiento de detectores y segmentadores sin necesidad de nuevas campanas de captura.
- Evaluacion de sistemas de fusion multisensor: al predecir RGB, termico y LiDAR de forma consistente, permite comprobar si un pipeline de fusion mantiene el rendimiento cuando la camara visible se degrada por baja visibilidad.
- Simulacion para planificadores de conduccion: las secuencias predichas de 2 s sirven como rollout corto de entorno para probar decisiones de planificacion en escenarios nocturnos o con precipitacion.
- Aumentacion de datasets para dominios nocturnos: ventanas reales de conduccion diurna o con buena visibilidad pueden transformarse en predicciones termicas y LiDAR que cubran condiciones menos representadas.
- Investigacion en world models multimodales: la representacion en rejilla 2x2 de tiles permite estudiar el alineamiento entre modalidades y la coherencia temporal en modelos de difusion de video.
- Relleno y extension de secuencias de sensores para calibracion y depuracion: si un sensor presenta caidas o ruido en una ventana, las predicciones conjuntas de las otras modalidades ofrecen una referencia coherente para detectar anomalias.
- Demostraciones y prototipos en entornos de investigacion: el notebook de Colab y los ejemplos incluidos permiten reproducir una comparativa lado a lado entre prediccion y video real en una GPU de 96 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de resultados y remite al preprint de arXiv, pero no incluye cifras de metricas (PSNR, FID, LPIPS u otras) en el material proporcionado, por lo que no se reproducen numeros.

## Requisitos de hardware

- VRAM minima para inferencia: al menos 48 GB, ya que el modelo de video de 2B se ejecuta junto con el codificador de texto de gran tamano y el tokenizador de video de Cosmos-Predict2.5 a 1280x704.
- GPU verificadas por el autor: NVIDIA RTX PRO 6000 Blackwell (96 GB, runtime G4 de Colab), NVIDIA H100 (80 GB) y NVIDIA A100 80 GB (esta ultima usada para los resultados del articulo).
- GPU no soportadas por memoria: Colab A100 (40 GB), L4 (22,5 GB) y T4 (15 GB) no son suficientes.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) segun los requisitos declarados.
- Tamano de pesos: 3,9 GB en bf16 para inferencia; ~7,8 GB en fp32 para ajuste fino. El repositorio completo ocupa 12,5 GB (incluye la carpeta `finetune-fp32/`, que puede omitirse con `ignore_patterns=["finetune-fp32/*"]`).
- Opciones de despliegue: libreria `cosmos`, notebook de Google Colab (`TriCosmos_inference.ipynb`) y descarga via Kaggle (`kagglehub`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, coherente con un modelo de difusion de video.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| TriCosmos-2.5-predict | Backbone de 2B (LoRA sobre Cosmos-Predict2.5-2B) | 5 fotogramas observados -> 20 predichos a 10 Hz | NVIDIA Open Model License | Hugging Face y Kaggle |
| nvidia/Cosmos-Predict2.5-2B | 2B | No disponible | NVIDIA Open Model License | Hugging Face (repositorio con gated access) |
| TriSmall Forecast Demo (Space) | No disponible (descrito como "small") | Misma tarea de prediccion | No disponible | Hugging Face Spaces (demo separada; no ejecuta TriCosmos) |

No se dispone de datos comparativos de rendimiento entre estas opciones en la informacion proporcionada. Otros world models de conduccion de la misma categoria no aparecen documentados en el material disponible.

## Limitaciones y advertencias

- El acceso al modelo base requiere una cuenta de Hugging Face con la licencia de `nvidia/Cosmos-Predict2.5-2B` aceptada: el tokenizador y el codificador de texto se cargan desde repositorios con control de acceso de NVIDIA.
- La licencia NVIDIA Open Model License es una licencia "other" con terminos propios; es necesario revisar sus condiciones antes de un uso comercial en produccion.
- La ventana de prediccion es corta: 2 s de futuro a 10 Hz. No esta disenado para predicciones de mayor horizonte temporal.
- El checkpoint de inferencia corresponde al paso de entrenamiento 500 con adaptadores LoRA; no se documenta el grado de sobreajuste ni la variabilidad entre semillas.
- No se detallan sesgos, sesgos de dominio ni la distribucion geografica del dataset DSERT-RoLL, por lo que la generalizacion fuera de ese dominio no esta caracterizada.
- No se reportan metricas cuantitativas en la model card proporcionada, lo que impide valorar la calidad de la prediccion frente a alternativas.
- El modelo necesita al menos 48 GB de VRAM, lo que excluye su ejecucion en GPU de consumo y en los runtime A100 de 40 GB, L4 y T4 de Colab.
- La licencia y los tags indican un modelo orientado a investigacion en conduccion autonoma; no se documentan mitigaciones de seguridad para despliegue en vehiculo real.
- No se documentan capacidades multilingues ni de texto libre; el texto se usa solo como caption de la escena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Miham-Sama/TriCosmos-2.5-predict
- Modelo base: https://huggingface.co/nvidia/Cosmos-Predict2.5-2B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Articulo del dataset DSERT-RoLL (arXiv): https://arxiv.org/abs/2604.03685
- Preprint del modelo (arXiv): https://arxiv.org/abs/2611.22669
- Publicacion en Kaggle: https://www.kaggle.com/models/mahfuzurmahimrahman/tricosmos-2.5-predict
- Dataset DSERT-RoLL: https://huggingface.co/datasets/jeongyh98/DSERT-RoLL
- Demo relacionada (modelo separado, no ejecuta TriCosmos): https://huggingface.co/spaces/kishor1123/TriSmall-Forecast-Demo

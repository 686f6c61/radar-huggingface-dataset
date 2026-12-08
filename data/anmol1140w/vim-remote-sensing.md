# ANMOL1140W/vim-remote-sensing

## Resumen

Vim-remote-sensing es un modelo de clasificación de imágenes de teledetección desarrollado por Anmol Srivastava (usuario `ANMOL1140W`) que combina un autoencoder enmascarado (MAE) con una arquitectura Vision Mamba (Vim/SatMamba) basada en modelos de espacio de estados. Está preentrenado de forma autosupervisada sobre imágenes satelitales RGB del dataset EuroSAT y afinado para clasificación de cobertura terrestre en 10 clases. El modelo resuelve la tarea de etiquetado automático de parches satelitales de 64 × 64 píxeles en categorías como bosque, cultivo, zona residencial o masa de agua.

La relevancia del modelo reside en su enfoque arquitectónico: sustituye la atención cuadrática del transformer por un modelo de espacio de estados con exploración cruzada en cuatro direcciones, lo que reduce el coste computacional manteniendo la capacidad de modelar dependencias espaciales. El autor reporta una precisión del 97,56 % en el conjunto de test retenido, superando en 3,18 puntos porcentuales a su contrapartida basada en ViT-MAE.

El modelo es pequeño (embedding de 192 dimensiones, 8 capas de encoder) y está pensado como prueba de concepto reproducible más que como modelo de producción a gran escala. Se distribuye con licencia Apache 2.0 e incluye código de entrenamiento, checkpoints y visualizaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Mamba (SSM) con encoder de 8 capas y decodificador MAE de 4 capas; exploración cruzada en 4 direcciones |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; 256 tokens por parche de 64 × 64 con patch_size=4) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pth` (checkpoints `model_best.pth` y `pretrain_best.pth`) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma MAE aplicado a Vision Mamba. La entrada son parches RGB de 64 × 64 píxeles normalizados con las medias y desviaciones de EuroSAT RGB. Durante el preentrenamiento se aplica un enmascarado aleatorio del 75 % de los tokens preservando el orden espacial (estilo SatMamba), y el encoder procesa únicamente los tokens visibles. El encoder consta de 8 capas de Vision Mamba con `embed_dim=192`, `d_state=16`, `d_conv=4`, factor de expansión 2 y RMSNorm, con embeddings posicionales 2D sin-cos fijos y exploración cruzada en cuatro direcciones para capturar contexto espacial bidireccional. El decodificador, de 4 capas y 96 dimensiones, se usa solo durante el preentrenamiento.

El preentrenamiento se ejecutó durante 100 épocas sobre los 21.600 parches de entrenamiento (split estratificado 80/10/10 de EuroSAT RGB), alcanzando una pérdida de validación de 0,4067 en la época 98. El afinamiento posterior duró 50 épocas y añadió una cabeza de clasificación `VimClassifier` (pooling medio de parches → LayerNorm → capa lineal de 192 a 10 clases). No se reporta uso de RLHF ni DPO, al tratarse de una tarea supervisada de clasificación. El entrenamiento se realizó en una NVIDIA GeForce RTX 3070 en RunPod.

## Capacidades

- Clasificación de imágenes satelitales RGB de 64 × 64 píxeles en 10 clases de cobertura terrestre: AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River y SeaLake.
- Aprendizaje autosupervisado mediante enmascarado y reconstrucción (MAE), lo que permite reutilizar el encoder preentrenado para otras tareas de teledetección.
- Extracción de representaciones visuales con un encoder Vision Mamba de 192 dimensiones.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la clasificación de imágenes.

## Casos de uso

- Monitorización de cambios en la cobertura terrestre: clasificar parches satelitales de una región a lo largo del tiempo para detectar deforestación, expansión urbana o cambios en cultivos, gracias a la clasificación en 10 clases de EuroSAT.
- Etiquetado automático de datasets de teledetección: usar el modelo para preanotar grandes volúmenes de imágenes satelitales y reducir el esfuerzo manual de anotación antes de un entrenamiento supervisado posterior.
- Filtrado y enrutamiento de imágenes en pipelines de observación de la Tierra: clasificar recortes de 64 × 64 píxeles para separar masas de agua, zonas industriales o vegetación antes de análisis más costosos.
- Investigación en arquitecturas SSM para visión: servir como referencia reproducible y comparable frente al baseline ViT-MAE del mismo autor para estudiar el impacto de Vision Mamba en teledetección.
- Prototipado de clasificadores de bajo coste: el tamaño reducido del encoder (192 dimensiones, 8 capas) permite desplegarlo en hardware modesto para pruebas de concepto y demos interactivas (el autor incluye una demo en Streamlit).
- Educación y reproducción de experimentos: el repositorio incluye código de entrenamiento, configuración y logs, lo que facilita reproducir el pipeline MAE + Mamba sobre EuroSAT en una sola GPU de consumo.
- Análisis de uso del suelo en agricultura: distinguir entre cultivos anuales, cultivos permanentes y pastos para estudios de planificación agraria a partir de parches satelitales.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre EuroSAT RGB (split estratificado 80/10/10: 21.600 / 2.700 / 2.700 imágenes):

| Etapa | Métrica | Inicio | Mejor | Final |
|---|---|---|---|---|
| Preentrenamiento (100 épocas) | Pérdida de validación | 2,3006 (ép. 1) | 0,4067 (ép. 98) | 0,4072 |
| Afinamiento (50 épocas) | Precisión de validación | 84,67 % (ép. 1) | 98,22 % (ép. 48) | 98,15 % |
| Afinamiento (50 épocas) | Pérdida de validación | 0,4279 (ép. 1) | 0,0736 (ép. 37) | 0,0840 |
| Afinamiento (50 épocas) | Macro F1 de validación | 0,8361 (ép. 1) | 0,9818 (ép. 48) | 0,9810 |
| Test retenido (2.700) | Precisión / Macro F1 | — | 97,56 % / 0,9749 | — |

Comparación con el baseline del mismo autor:

| Modelo | Mejor precisión de validación |
|---|---|
| ANMOL1140W/vim-remote-sensing (Vim-MAE) | 98,22 % |
| ANMOL1140W/mae-remote-sensing (ViT-MAE) | 95,04 % |

No se han publicado resultados en la información disponible frente a otros modelos externos de clasificación en EuroSAT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del encoder (8 capas, 192 dimensiones, parches de 64 × 64) se espera un consumo muy bajo, inferior a 1 GB en FP32, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: el autor entrenó en una NVIDIA GeForce RTX 3070; cualquier GPU con al menos 8 GB de VRAM debería ser suficiente para inferencia e incluso para reentrenamiento ligero.
- Cabe en GPU de consumo: sí, previsiblemente en modelos como RTX 3060, RTX 3070, RTX 4060 o superiores, dado el reducido tamaño del modelo.
- Opciones de despliegue: PyTorch nativo (carga vía `torch.load` y `build_classifier_from_config`), demo en Streamlit incluida en el repositorio del autor. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de visión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Precisión EuroSAT | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ANMOL1140W/vim-remote-sensing | Vision Mamba (SSM) + MAE | no disponible | 64 × 64 RGB | 97,56 % (test) | Apache 2.0 | Hugging Face |
| ANMOL1140W/mae-remote-sensing | ViT + MAE | no disponible | 64 × 64 RGB | 95,04 % (mejor validación) | no disponible | Hugging Face |
| SatMamba (Man Duc & Fukui, 2025) | SSM para teledetección | no disponible | no disponible | no disponible | no disponible | paper arXiv |
| RSMamba (Chen et al., 2024) | SSM para clasificación de teledetección | no disponible | no disponible | no disponible | no disponible | paper arXiv |

La comparación directa con SatMamba y RSMamba no es posible con los datos disponibles, ya que solo se referencian como trabajos relacionados sin resultados numéricos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre EuroSAT RGB con parches de 64 × 64 píxeles; no generaliza a otras resoluciones, sensores (multiespectrales, SAR) ni datasets sin reentrenamiento.
- El conjunto de evaluación es pequeño (2.700 imágenes de test) y procede del mismo dataset que el entrenamiento, por lo que la precisión reportada puede no trasladarse a imágenes satelitales reales con distintas condiciones atmosféricas, estacionales o de sensor.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas confiadas en clases visualmente similares (por ejemplo, Pasture frente a HerbaceousVegetation, o River frente a SeaLake).
- No se han publicado análisis de sesgos por región geográfica; EuroSAT está centrado en imágenes europeas, lo que puede limitar su validez global.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con documentación limitada sobre parámetros totales, cuantizaciones y latencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación externa de la comunidad.
- El modelo no incluye tokenizador ni procesamiento de texto; cualquier integración debe implementar el preprocesado de imágenes (normalización EuroSAT) por separado.
- Los checkpoints están en formato `.pth` de PyTorch y requieren cargar el código del repositorio (`models/factory.py`) para reconstruir la arquitectura, lo que añade complejidad frente a formatos estándar como safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANMOL1140W/vim-remote-sensing
- Repositorio de código, demo y logs: https://github.com/anmol1140w/vim-remote-sensing
- Baseline ViT-MAE del mismo autor: https://huggingface.co/ANMOL1140W/mae-remote-sensing
- Perfil del autor: https://huggingface.co/ANMOL1140W
- Vision Mamba (Zhu et al., 2024, ICML): https://arxiv.org/abs/2401.09417
- SatMamba (Man Duc & Fukui, 2025): https://arxiv.org/abs/2502.00435
- RSMamba (Chen et al., 2024): https://arxiv.org/abs/2403.19654
- Dataset EuroSAT en Kaggle: https://www.kaggle.com/datasets/apollo2506/eurosat-dataset

# ANMOL1140W/vim-remote-sensing

## Resumen

Vim-remote-sensing es un modelo de clasificación de imágenes satelitales desarrollado por Anmol Srivastava (ANMOL1140W) que combina un autoencoder enmascarado (MAE) con una arquitectura Vision Mamba (SSM de espacio de estados) en lugar del transformer ViT habitual. Se ha preentrenado de forma auto-supervisada sobre el conjunto EuroSAT RGB y posteriormente ajustado para clasificar 10 clases de cobertura del suelo (cultivos, bosque, carretera, zona urbana, río, etc.) a partir de parches de 64×64 píxeles.

La relevancia del modelo radica en que sustituye la atención cuadrática del ViT por un escaneo bidireccional de espacio de estados (4-way cross-scan), lo que reduce el coste computacional en imágenes y permite entrenar en una única GPU de consumo (RTX 3070). El autor reporta un 97,56 % de exactitud en el conjunto de test reservado, superando en 3,18 puntos porcentuales a su propio baseline ViT-MAE (95,04 %). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye pesos en formato estándar de la librería Transformers, sino checkpoints PyTorch propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Mamba (SSM bidireccional, 4-way cross-scan) con encoder MAE y cabeza de clasificación lineal |
| Parametros totales | no disponible (el repo indica 0.0 GB de tamaño; no se detalla el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 64×64 RGB con patch_size=4 (256 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints PyTorch `.pth` (`checkpoints/model_best.pth`, `checkpoints/pretrain_best.pth`) y `configs/config.yaml` |

## Arquitectura y entrenamiento

El modelo sigue un esquema MAE (Masked Autoencoder) adaptado a Vision Mamba. La entrada son parches RGB de 64×64 normalizados con las medias y desviaciones de EuroSAT (`mean=[0.344, 0.380, 0.408]`, `std=[0.203, 0.137, 0.116]`) y divididos en tokens de 4×4 (256 tokens). Durante el preentrenamiento se aplica un enmascarado aleatorio con `mask_ratio=0.75` que preserva el orden espacial de los tokens visibles y registra permutaciones de filas y columnas al estilo SatMamba. El encoder es un Vision Mamba de 8 capas con `embed_dim=192`, `d_state=16`, `d_conv=4`, `expand=2`, normalización RMSNorm y embeddings posicionales 2D sin-cos fijos; el decodificador es una versión ligera de 4 capas con `decoder_embed_dim=96`. La cabeza de clasificación (`VimClassifier`) hace mean pooling sobre los parches, aplica LayerNorm y una capa lineal de 192 a 10 clases.

El entrenamiento se realizó en una NVIDIA GeForce RTX 3070 (RunPod) con particiones estratificadas 80/10/10 de EuroSAT RGB (21.600 / 2.700 / 2.700 imágenes del dataset de Kaggle `apollo2506/eurosat-dataset`). El preentrenamiento duró 100 épocas (val loss de 2,3006 a 0,4067) y el ajuste fino 50 épocas (val accuracy de 84,67 % a 98,22 %). No se menciona el uso de RLHF, DPO ni datos adicionales fuera de EuroSAT. La innovación técnica principal es el uso de SSM bidireccional con escaneo en cuatro direcciones en lugar de self-attention, lo que reduce el coste respecto a ViT-MAE manteniendo el rendimiento.

## Capacidades

- Clasificación de imágenes satelitales RGB de 64×64 en 10 clases de cobertura del suelo: AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River y SeaLake.
- Aprendizaje auto-supervisado mediante MAE, lo que permite reutilizar el encoder preentrenado para otras tareas de teledetección.
- Representaciones visuales extraíbles (mean patch pooling) utilizables como features para tareas aguas abajo (se muestra una visualización t-SNE).
- No soporta generación de texto, tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (etiquetas think) ni de entrada de audio o vídeo.
- Inferencia sobre imágenes de resolución fija 64×64; no se documenta soporte para resoluciones mayores ni para otras bandas espectrales distintas de RGB.

## Casos de uso

- Clasificación automática de uso del suelo en imágenes Sentinel-2: el modelo asigna una de las 10 clases a cada parche de 64×64, adecuado para inventarios de cobertura terrestre a escala regional con la exactitud reportada del 97,56 %.
- Monitorización de cultivos agrícolas: distingue AnnualCrop, PermanentCrop, Pasture y HerbaceousVegetation, útil para seguimiento de campañas y estimación de superficies cultivadas.
- Detección de expansión urbana: las clases Residential, Industrial y Highway permiten cuantificar cambios en infraestructura a partir de series temporales de parches.
- Análisis de recursos hídricos: las clases River y SeaLake facilitan el seguimiento de masas de agua y cambios en cauces.
- Segmentación indirecta por mosaico: al clasificar parches independientes de 64×64 se puede construir un mapa de cobertura del suelo por teselado sobre imágenes de mayor tamaño.
- Investigación en modelos SSM para visión: el encoder preentrenado (`pretrain_best.pth`) sirve como punto de partida para experimentos de transferencia en otros datasets de teledetección.
- Evaluación comparativa de arquitecturas: el par de modelos Vim-MAE y ViT-MAE del mismo autor permite comparar SSM frente a transformer en condiciones de entrenamiento equivalentes.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre EuroSAT RGB (partición estratificada 80/10/10):

| Etapa | Metrica | Inicio | Mejor | Final |
|---|---|---|---|---|
| Preentrenamiento (100 epocas) | Val Loss | 2.3006 (ep 1) | 0.4067 (ep 98) | 0.4072 |
| Ajuste fino (50 epocas) | Val Accuracy | 84.67 % (ep 1) | 98.22 % (ep 48) | 98.15 % |
| Ajuste fino (50 epocas) | Val Loss | 0.4279 (ep 1) | 0.0736 (ep 37) | 0.0840 |
| Ajuste fino (50 epocas) | Val Macro F1 | 0.8361 (ep 1) | 0.9818 (ep 48) | 0.9810 |
| Test reservado (2.700) | Accuracy / Macro F1 | — | 97.56 % / 0.9749 | — |

Comparativa directa con el baseline ViT-MAE del mismo autor (`ANMOL1140W/mae-remote-sensing`): mejora de +3,18 puntos porcentuales en la mejor val accuracy (98,22 % frente a 95,04 %). No se han publicado resultados frente a otros modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con `embed_dim=192`, 8 capas y parches de 64×64 el modelo es muy pequeño y cabe holgadamente en cualquier GPU de consumo (estimación orientativa inferior a 1 GB en fp32, no confirmada por el autor).
- GPU recomendadas: el autor entrenó en una NVIDIA GeForce RTX 3070; para inferencia es suficiente cualquier GPU con al menos 4 GB de VRAM, o incluso CPU.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 3070, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). El uso es mediante PyTorch con `huggingface_hub.hf_hub_download`, `configs/config.yaml` y `checkpoints/model_best.pth`, además de un Space de demostración interactivo y una demo Streamlit en el repositorio de GitHub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Accuracy (EuroSAT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vim-remote-sensing (este) | Vision Mamba + MAE | 64×64 RGB | 97,56 % test / 98,22 % val | Apache 2.0 | Hugging Face (0 descargas) |
| mae-remote-sensing (ANMOL1140W) | ViT-MAE | 64×64 RGB | 95,04 % val | no disponible en la ficha | Hugging Face |
| Vision Mamba (Zhu et al., 2024) | Vim | variable | no disponible | no disponible | paper arXiv:2401.09417 |
| SatMamba (Man Duc & Fukui, 2025) | SSM para teledetección | variable | no disponible | no disponible | paper arXiv:2502.00435 |
| RSMamba (Chen et al., 2024) | SSM para clasificación RS | variable | no disponible | no disponible | paper arXiv:2403.19654 |

No se dispone de cifras de benchmarks de los papers de referencia en la información proporcionada, por lo que la comparación cuantitativa se limita al baseline ViT-MAE del mismo autor.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre EuroSAT RGB: no se ha validado en otros datasets de teledetección ni en imágenes multiespectrales o SAR, por lo que la generalización fuera de dominio es desconocida.
- Resolución de entrada fija de 64×64 píxeles; imágenes de mayor tamaño deben teselarse, lo que puede perder contexto espacial.
- Riesgo de sobreajuste al dominio EuroSAT y a su distribución de clases; no se reportan métricas por clase ni análisis de calibración.
- Sesgos potenciales derivados de la composición geográfica del dataset EuroSAT (predominantemente europeo); no se documenta evaluación de sesgos.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí existe riesgo de clasificaciones erróneas en clases confundibles (por ejemplo, Highway frente a Industrial o Pasture frente a HerbaceousVegetation).
- Licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantías ni documentación sobre datos de entrenamiento más allá de EuroSAT.
- Repositorio sin descargas ni validación de la comunidad (0 descargas, 0 likes); los resultados son auto-reportados por el autor y no han sido replicados de forma independiente.
- El repositorio indica un tamaño de 0.0 GB, lo que sugiere que los checkpoints pueden no estar subidos o que el cálculo de tamaño no los contabiliza; conviene verificar la disponibilidad de `checkpoints/model_best.pth` antes de integrarlo.
- No se documentan cuantizaciones ni formatos alternativos (ONNX, GGUF), lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANMOL1140W/vim-remote-sensing
- Space de demostración: https://huggingface.co/spaces/ANMOL1140W/vim-remote-sensing
- Repositorio de código y logs: https://github.com/anmol1140w/vim-remote-sensing
- Baseline ViT-MAE: https://huggingface.co/ANMOL1140W/mae-remote-sensing
- Perfil del autor: https://huggingface.co/ANMOL1140W
- Vision Mamba (Zhu et al., 2024): https://arxiv.org/abs/2401.09417
- SatMamba (Man Duc & Fukui, 2025): https://arxiv.org/abs/2502.00435
- RSMamba (Chen et al., 2024): https://arxiv.org/abs/2403.19654
- Dataset EuroSAT en Kaggle: https://www.kaggle.com/datasets/apollo2506/eurosat-dataset
- Matriz de confusión: https://huggingface.co/ANMOL1140W/vim-remote-sensing/resolve/main/visualizations/confusion_matrix.png
- Visualización t-SNE: https://huggingface.co/ANMOL1140W/vim-remote-sensing/resolve/main/visualizations/tsne.png

# ANMOL1140W/mae-remote-sensing

## Resumen

MAE-remote-sensing es un modelo de visión por computador para clasificación de cobertura terrestre en imágenes satelitales, desarrollado por Anmol Srivastava (usuario `ANMOL1140W`) y publicado bajo licencia Apache 2.0. Se trata de una implementación propia en PyTorch de un Masked Autoencoder (MAE) con backbone Vision Transformer (ViT), preentrenado de forma auto-supervisada sobre parches RGB de 64×64 píxeles del dataset EuroSAT y posteriormente afinado para una tarea de clasificación en 10 clases.

El modelo sigue la receta del artículo *Masked Autoencoders Are Scalable Vision Learners* (He et al., CVPR 2022): un encoder ViT enmascarado que procesa únicamente los parches visibles y un decoder ligero que reconstruye los parches ocultos durante el preentrenamiento. Tras el preentrenamiento, el encoder se acopla a una cabeza de clasificación lineal sobre el token `[CLS]`.

Es relevante como ejemplo reproducible y de bajo coste de un pipeline completo de auto-supervisión aplicado a teledetección, con código de entrenamiento público y métricas de validación verificadas (95,04 % de accuracy en el conjunto de validación de EuroSAT tras 50 épocas de fine-tuning). No obstante, se trata de un modelo de escala reducida (encoder de 6 capas y `embed_dim=128`) orientado a experimentación, no a producción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Masked Autoencoder (MAE) con encoder Vision Transformer (ViT) y decoder transformer ligero |
| Parametros totales | no disponible (encoder de 6 capas, `embed_dim=128`, `num_heads=8`, `mlp_ratio=4.0`; decoder de 4 capas, `decoder_embed_dim=64`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 64×64 píxeles RGB, `patch_size=4`, 256 tokens) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pth`; no se publican versiones cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoints/model_best.pth`), configuración en YAML (`configs/config.yaml`) |

## Arquitectura y entrenamiento

El modelo es un transformer de visión puro (no híbrido, sin componentes SSM ni atención lineal). El encoder consta de 6 capas con dimensión de embedding 128, 8 cabezas de atención, `mlp_ratio=4.0` y embeddings posicionales 2D sin-cos fijos. La entrada son parches de 64×64 píxeles RGB divididos en tokens de 4×4 píxeles, lo que produce 256 tokens por imagen. El decoder, usado solo durante el preentrenamiento enmascarado, tiene 4 capas, dimensión 64 y 4 cabezas. La cabeza de clasificación es un `ViTClassifier` que aplica una capa lineal de 128 a 10 clases sobre el token `[CLS]`.

El preentrenamiento se realizó desde cero (no se parte de pesos ImageNet) sobre imágenes EuroSAT RGB sin etiquetar, durante 100 épocas, alcanzando una pérdida de validación de reconstrucción de 0,2432 (partiendo de 0,4457). Posteriormente se afinó el encoder con la cabeza de clasificación durante 50 épocas, obteniendo una accuracy de validación del 95,04 % en la época 36 y una pérdida de validación final de 0,2239. No se documenta el número exacto de tokens de entrenamiento, la composición detallada del dataset más allá de EuroSAT RGB, ni el uso de RLHF/DPO (no aplicable en un modelo de visión). Tampoco se mencionan innovaciones como decodificación especulativa.

## Capacidades

- Clasificación de imágenes satelitales en 10 clases de cobertura terrestre: `AnnualCrop`, `Forest`, `HerbaceousVegetation`, `Highway`, `Industrial`, `Pasture`, `PermanentCrop`, `Residential`, `River` y `SeaLake`.
- Aprendizaje auto-supervisado mediante reconstrucción de parches enmascarados (preentrenamiento MAE), reutilizable como extractor de características.
- Extracción de representaciones visuales a partir del encoder ViT (token `[CLS]` o embeddings de parches).
- Inferencia sobre parches de 64×64 píxeles RGB; no admite otras resoluciones sin reentrenamiento o interpolación posicional.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni generación de texto.
- Sin capacidades multilingües, de audio ni de vídeo.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Clasificación de cobertura terrestre a escala de parche: dado un mosaico satelital, dividir en parches de 64×64 y etiquetar cada uno con una de las 10 clases de EuroSAT; útil para inventarios rápidos de uso del suelo en prototipos.
- Monitorización de deforestación: detectar parches clasificados como `Forest` frente a `AnnualCrop` o `Pasture` en series temporales de imágenes Sentinel-2 recortadas, comparando la evolución por teselas.
- Detección de expansión urbana: identificar parches `Residential` e `Industrial` en imágenes históricas para cuantificar el crecimiento de núcleos urbanos en estudios académicos.
- Análisis de masas de agua: localizar parches `River` y `SeaLake` para seguimiento de cauces y láminas de agua en cuencas concretas, como paso previo a un análisis más fino.
- Etiquetado asistido y aumento de datasets: usar el modelo como preetiquetador sobre imágenes sin anotar y revisar manualmente las predicciones, reduciendo el coste de anotación en nuevos dominios satelitales.
- Docencia y reproducción de investigación: servir como referencia didáctica de un pipeline MAE completo (preentrenamiento + fine-tuning) con código público y métricas verificadas, adecuado para cursos de auto-supervisión.
- Extracción de características para downstream: congelar el encoder y entrenar clasificadores ligeros (regresión, segmentación por parches) sobre los embeddings `[CLS]` en tareas de teledetección relacionadas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (validación sobre EuroSAT RGB):

| Etapa | Metrica | Inicio | Mejor | Final |
|---|---|---|---|---|
| Preentrenamiento (100 epocas) | Perdida de validacion | 0,4457 | 0,2432 | 0,2432 |
| Fine-tuning (50 epocas) | Accuracy de validacion | 64,78 % | 95,04 % (epoca 36) | 95,04 % |
| Fine-tuning (50 epocas) | Perdida de validacion | 0,9805 | 0,2034 | 0,2239 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no ser benchmarks aplicables a un modelo de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; el encoder de 6 capas con `embed_dim=128` y entrada de 64×64 píxeles ocupa del orden de decenas de megabytes en FP32, por lo que cabe holgadamente en cualquier GPU consumer (incluso integradas) y en CPU.
- GPU recomendadas: no requiere GPU dedicada; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para inferencia, aunque aceleran el entrenamiento y el fine-tuning.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM; también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un checkpoint PyTorch `.pth` con código propio, se despliega cargando el modelo vía `torch.load` y sirviéndolo con TorchServe, FastAPI o un script Python; no hay versiones GGUF, Ollama, vLLM ni TGI publicadas.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por parche en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAE-remote-sensing (este) | Encoder ViT 6 capas, `embed_dim=128` | 64×64 RGB, 256 tokens | 95,04 % accuracy validación EuroSAT | Apache 2.0 | Hugging Face + GitHub |
| MAE ViT-Base oficial (He et al.) | ~86 M (encoder) | 224×224 RGB, 196 tokens | No comparable directamente (preentrenado en ImageNet-1k) | MIT (código) / según pesos | GitHub oficial de Facebook Research |
| ViT-Base supervisado (ImageNet) | ~86 M | 224×224 RGB | No comparable (otro dataset) | Apache 2.0 (según checkpoint) | Hugging Face (google/vit-base-patch16-224) |

No se dispone de comparativas publicadas por el autor frente a otros modelos de teledetección (por ejemplo, ResNet-50 o Swin preentrenados en EuroSAT), por lo que la comparación cuantitativa con alternativas de la misma tarea no está disponible.

## Limitaciones y advertencias

- Modelo de escala muy reducida (6 capas, `embed_dim=128`); su capacidad de generalización fuera de EuroSAT es limitada y no se han evaluado dominios externos.
- Entrada fija de 64×64 píxeles RGB; imágenes de mayor resolución deben recortarse o redimensionarse, lo que puede degradar la precisión.
- Entrenado exclusivamente sobre EuroSAT RGB (10 clases de cobertura terrestre europea); no cubre otras taxonomías, sensores ni regiones geográficas.
- Riesgo de sobreajuste al dataset y de predicciones erróneas en parches ambiguos (transiciones urbano-rural, cultivos mixtos); no se documentan métricas de calibración ni matrices de confusión.
- No se han publicado análisis de sesgos; al ser un modelo visual, los sesgos potenciales provendrían de la distribución geográfica y estacional de EuroSAT.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación por la comunidad.
- El checkpoint se carga con `weights_only=False` en el ejemplo de uso, lo que implica riesgos de seguridad al deserializar archivos pickle de terceros; conviene auditar el archivo antes de cargarlo en producción.
- No hay versiones cuantizadas, ONNX ni integraciones con frameworks de serving estándar, lo que añade trabajo de ingeniería para desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANMOL1140W/mae-remote-sensing
- Demo interactiva (Space): https://huggingface.co/spaces/ANMOL1140W/mae-remote-sensing
- Código de entrenamiento y experimentos: https://github.com/anmol1140w/mae-remote-sensing
- Perfil del autor: https://huggingface.co/ANMOL1140W
- Artículo de referencia (He et al., 2022): https://arxiv.org/abs/2111.06377

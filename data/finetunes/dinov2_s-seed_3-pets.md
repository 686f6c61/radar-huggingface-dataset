# finetunes/dinov2_s-seed_3-pets

## Resumen

`dinov2_s-seed_3-pets` es un modelo de clasificación de imágenes obtenido mediante fine-tuning completo del backbone `facebook/dinov2-small` sobre el conjunto de datos `timm/oxford-iiit-pet`, que contiene 37 clases de razas de perros y gatos. Lo publica el usuario `finetunes` dentro de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, concebida para estudiar multiplicidad predictiva (predictive multiplicity), es decir, la variabilidad de las predicciones entre modelos entrenados de forma idéntica salvo por la semilla.

El modelo tiene 22.085.029 parámetros, emplea la arquitectura ViT (Vision Transformer) de DINOv2 y se distribuye en formato safetensors con licencia Apache 2.0. Su relevancia es metodológica más que de producto: sirve como referencia reproducible para analizar la dispersión de resultados en clasificación de imágenes y como punto de partida ligero para tareas de clasificación de mascotas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv2, backbone `facebook/dinov2-small` con nueva cabeza de clasificación |
| Parametros totales | 22.085.029 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`) y aplica un fine-tuning completo con una cabeza de clasificación nueva. La entrada es de 224 píxeles; durante el entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal, y en evaluación se redimensiona a 256 y se recorta al centro. Se entrenó durante 10 épocas con lote de 32, AdamW con tasa de aprendizaje 2e-05, decaimiento de peso 0.05 (no aplicado a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente de 1.0 y autocast bf16. No hubo selección de modelo: se publica el modelo tras la última época.

El conjunto de datos es `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), con particiones de entrenamiento y test. La semilla de fine-tuning (inicialización de la cabeza, aumentos de datos, dropout y orden de los datos) es la 3. El entrenamiento duró 1.2 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, en Python 3.13.18 sobre Linux. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se espera en la misma GPU y pila de software. El repositorio incluye el código, la configuración y el `uv.lock` en `training/`, así como `eval_logits.npy` con los logits de cada ejemplo de test en el orden del dataset.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos.
- Extracción de características visuales mediante el backbone DINOv2 subyacente.
- Inferencia directa con `pipeline("image-classification", ...)` de Transformers.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Clasificación de razas de mascotas en aplicaciones de consumo: el modelo puede etiquetar fotografías de perros y gatos entre 37 clases con una precisión de 0,9308 en el split de test, suficiente para filtros de organización o etiquetado automático en galerías.
- Estudio de multiplicidad predictiva: al ser una de cinco ejecuciones con semillas distintas, permite comparar los logits de `eval_logits.npy` entre semillas para cuantificar la dispersión de predicciones en ejemplos ambiguos.
- Línea base reproducible en investigación: el repositorio incluye código, configuración y `uv.lock`, lo que facilita replicar el experimento y comparar con otros backbones o hiperparámetros.
- Prototipado rápido de clasificadores visuales: con 22 millones de parámetros y un entrenamiento de 1,2 minutos en una GPU de consumo, sirve como plantilla para fine-tuning de DINOv2 en otros datasets de clasificación.
- Extracción de embeddings para búsqueda visual: el backbone DINOv2 puede reutilizarse para generar representaciones de imagen y construir índices de similitud en catálogos de mascotas.
- Validación de pipelines de evaluación: los logits por ejemplo y las métricas declaradas permiten verificar la coherencia de herramientas de evaluación (scikit-learn, datasets) en entornos de CI.

## Benchmarks y rendimiento

| Metrica | Valor | Split | Verificado |
|---|---|---|---|
| Accuracy | 0,9308 | test | no |
| Macro F1 | 0,9299 | test | no |

Datos declarados por el autor en el model-index de la model card sobre `timm/oxford-iiit-pet`, split `test`. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,1 GB en fp32 para los pesos (22 millones de parámetros); con activaciones y lote pequeño, menos de 1 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, y también en CPU para inferencia puntual.
- Opciones de despliegue: pipeline de Transformers, endpoints de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles; el entrenamiento completo de 10 épocas tardó 1,2 minutos en la RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dinov2_s-seed_3-pets` | 22.085.029 | imagen 224 px | accuracy 0,9308; macro F1 0,9299 (test) | Apache 2.0 | Hugging Face |
| `facebook/dinov2-small` | no disponible en la información | imagen 224 px | no disponible | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes` (seeds 0, 1, 2, 4) | no disponible en la información | imagen 224 px | no disponible | Apache 2.0 | Hugging Face (según la model card) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en las 37 clases de `timm/oxford-iiit-pet`; fuera de ese dominio sus predicciones no son fiables.
- Las métricas declaradas no están verificadas (`verified: false`).
- No hubo selección de modelo: se publica el estado tras la última época, lo que puede no ser óptimo para generalización.
- La reproducibilidad bit a bit solo está garantizada en la misma GPU y pila de software.
- No se documentan sesgos específicos, pero el dataset Oxford-IIIT Pet tiene una distribución concreta de razas que puede introducir sesgos en clases poco representadas.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del dataset de origen.
- Al ser un modelo de clasificación de imagen, no ofrece generación de texto, razonamiento ni soporte multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_3-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo

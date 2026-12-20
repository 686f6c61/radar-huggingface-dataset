# finetunes/dinov2_s-seed_2-pets

## Resumen

`dinov2_s-seed_2-pets` es un modelo de clasificación de imágenes obtenido mediante ajuste fino completo (full fine-tune) del backbone `facebook/dinov2-small` sobre el conjunto de datos `timm/oxford-iiit-pet`, que cubre 37 razas de perros y gatos. Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, variando únicamente la semilla de ajuste fino, con el objetivo de estudiar la multiplicidad predictiva (predictive multiplicity) en modelos de visión.

El modelo emplea la arquitectura ViT (Vision Transformer) de DINOv2 en su variante small, con 22.085.029 parámetros totales y una cabeza de clasificación nueva de 37 clases. Se entrenó durante 10 épocas con entradas de 224 px, AdamW con learning rate 2e-05, precisión bf16 y sin selección de modelo (se publica el estado tras la última época). El ajuste fino completo tardó 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti.

Su relevancia es metodológica más que de rendimiento: al fijar todos los factores salvo la semilla, el repositorio permite analizar la variabilidad de predicciones entre modelos equivalentes. Incluye `eval_logits.npy` con los logits de cada ejemplo de test en orden de dataset, lo que facilita estudios de desacuerdo entre semillas. La licencia Apache 2.0 y el formato safetensors lo hacen directamente desplegable con la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv2 small con cabeza de clasificación lineal |
| Parametros totales | 22.085.029 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` en el commit `ed25f3a31f01632728cabb09d1542f84ab7b0056` y aplica un ajuste fino completo con una cabeza de clasificación nueva para las 37 clases de `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`). El preprocesamiento usa imágenes de 224 px: durante entrenamiento, `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal; durante evaluación, redimensionado a 256 px y recorte central.

El entrenamiento consistió en 10 épocas con batch de 32, optimizador AdamW con learning rate 2e-05, weight decay 0.05 (no aplicado a sesgos ni normas), warmup del 10 % seguido de decaimiento coseno, recorte de gradiente de 1.0 y autocast en bf16. No se realizó selección de modelo: se publica el checkpoint tras la última época. La semilla de ajuste fino (inicialización de la cabeza, aumento de datos, dropout y orden de datos) es 2. Se habilitaron algoritmos deterministas, con igualdad bit a bit esperada solo en el mismo modelo de GPU y stack de software.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos del dataset Oxford-IIIT Pet.
- Extracción de características visuales mediante el backbone DINOv2 small, reutilizable para otras tareas de visión.
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de procesamiento de audio o vídeo.
- Reproducibilidad documentada: código, configuración y `uv.lock` en el directorio `training/` del repositorio.

## Casos de uso

- Clasificación de razas de mascotas en aplicaciones de consumo: el modelo alcanza 0.9327 de accuracy en test sobre 37 clases, suficiente para sugerir la raza de un perro o gato a partir de una fotografía en una app móvil o web.
- Estudio de multiplicidad predictiva: al ser una de cinco ejecuciones con distinta semilla y proporcionar `eval_logits.npy`, permite medir el desacuerdo entre modelos equivalentes y cuantificar la incertidumbre epistémica en clasificación visual.
- Evaluación de robustez y calibración: los logits por ejemplo de test facilitan el análisis de curvas de calibración, temperaturas y umbrales de confianza sin necesidad de reentrenar.
- Prototipado rápido de pipelines de visión: con 22 millones de parámetros y un repositorio de 0,1 GB, se puede desplegar en entornos con recursos limitados para validar flujos de clasificación antes de escalar a modelos mayores.
- Benchmarking de técnicas de ajuste fino: sirve como línea base reproducible (semilla, hiperparámetros y stack fijados) para comparar estrategias como LoRA, congelación parcial o aumento de datos.
- Filtrado y organización de datasets de imágenes de animales: el modelo puede etiquetar automáticamente imágenes de perros y gatos en conjuntos no etiquetados para tareas de curación de datos.
- Educación e investigación en visión por computador: el repositorio documenta versiones exactas de paquetes, hardware y commits, lo que lo convierte en un ejemplo didáctico de entrenamiento reproducible.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | timm/oxford-iiit-pet / test | 0.9327 |
| Macro F1 | timm/oxford-iiit-pet / test | 0.9319 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22 millones de parámetros, aproximadamente 88 MB de pesos) más el espacio de activaciones para una imagen de 224x224; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, endpoints de Hugging Face (etiqueta `endpoints_compatible`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador de imágenes de este tipo.
- Latencia y throughput estimados: no disponible; el autor solo reporta un tiempo de entrenamiento de 1,2 minutos para 10 épocas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_2-pets | 22,1 M | Imagen 224x224 | Accuracy 0.9327, macro F1 0.9319 | Apache 2.0 | Hugging Face |
| facebook/dinov2-small (backbone base) | 22,1 M | Imagen 224x224 | No disponible como clasificador de pets sin cabeza ajustada | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (seed 0-4) | 22,1 M | Imagen 224x224 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (repositorios hermanos) |

No se dispone de datos de benchmarks de alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo solo clasifica las 37 clases de razas de perros y gatos de Oxford-IIIT Pet; fuera de ese dominio sus predicciones no son fiables.
- Riesgo de alucinación controlado pero presente: al ser un clasificador, siempre asigna una de las 37 clases con una probabilidad, incluso ante imágenes que no corresponden a ninguna de ellas.
- Sesgos potenciales heredados del dataset Oxford-IIIT Pet (distribución de razas, condiciones de fotografía e iluminación) y del backbone DINOv2.
- Métricas no verificadas: los valores de accuracy y macro F1 están marcados como `verified: false` en el model-index.
- Sin selección de modelo: se publica el estado tras la última época, por lo que no hay garantía de que sea el mejor checkpoint de la curva de entrenamiento.
- Reproducibilidad bit a bit limitada al mismo modelo de GPU y stack de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1).
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones adicionales relevantes, pero el usuario debe verificar el cumplimiento de las condiciones del dataset original.
- No apto para tareas de generación de texto, razonamiento, código ni agentes; su única función es la clasificación de imágenes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_2-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Código de entrenamiento: directorio `training/` dentro del repositorio de Hugging Face (commit `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`)

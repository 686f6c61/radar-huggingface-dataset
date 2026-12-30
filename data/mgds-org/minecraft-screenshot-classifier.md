# mgds-org/minecraft-screenshot-classifier

## Resumen

Minecraft Screenshot Classifier es un clasificador binario de imágenes desarrollado por mgds-org para la plataforma comunitaria MGDS. Su tarea consiste en distinguir capturas de pantalla de juego de Minecraft de otras imágenes, incluidas capturas de otros videojuegos, interfaces, memes y skins. El modelo está pensado como un filtro de moderación o enrutamiento previo en un pipeline de procesamiento de imágenes.

Técnicamente se trata de una red convolucional ResNet18 inicializada con pesos preentrenados en ImageNet y ajustada en dos etapas sobre un conjunto de 13.517 imágenes depuradas. El checkpoint disponible (`resnet18_2026-12-28`) se distribuye como diccionario de estado de PyTorch con metadatos, no como modelo de Transformers, y la entrada esperada es una imagen RGB de 224 × 224 píxeles normalizada con las medias y desviaciones estándar de ImageNet.

Su relevancia es acotada pero práctica: con 11 millones de parámetros aproximados de ResNet18 y un coste de inferencia muy bajo, permite descartar rápidamente imágenes que no son capturas de Minecraft antes de pasar a etapas más costosas como un VLM o un sistema de moderación. La licencia MIT facilita su integración en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (CNN, red residual convolucional) |
| Parametros totales | no disponible en la model card (ResNet18 estándar: aproximadamente 11,7 millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de 224 × 224 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | diccionario de estado de PyTorch (`state_dict`) con metadatos; no es un modelo de Transformers |

## Arquitectura y entrenamiento

El modelo es una ResNet18 con cabeza de clasificación binaria. Se inicializó con pesos preentrenados en ImageNet y se entrenó en dos fases: primero la cabeza de clasificación y después la cabeza junto con el último bloque de la red. Las clases de salida, en orden, son `0: not_minecraft_screenshot` y `1: minecraft_screenshot`. El preprocesamiento de inferencia requiere convertir a RGB, redimensionar a 224 × 224 píxeles, escalar a [0, 1] y normalizar con la media `[0.485, 0.456, 0.406]` y la desviación estándar `[0.229, 0.224, 0.225]` de ImageNet.

El conjunto de entrenamiento contiene 10.814 imágenes (8.987 negativas y 1.827 positivas) y el de validación 2.703 (2.246 negativas y 457 positivas), tras eliminar duplicados. Las fuentes son Minecraft Gameplay Frames, Gameplay Images (la etiqueta Minecraft como clase positiva y el resto como negativa), ScreenSpot-Pro, Minecraft Memes y Minecraft Skins. El checkpoint publicado se seleccionó por menor pérdida de validación, en la primera época de ajuste fino. No se documenta uso de RLHF, DPO ni innovaciones técnicas adicionales más allá del ajuste en dos etapas.

## Capacidades

- Clasificación binaria de imágenes en dos clases: captura de Minecraft frente a cualquier otra imagen.
- Discriminación frente a capturas de otros videojuegos, interfaces de usuario, memes y skins de Minecraft.
- Entrada estandarizada de 224 × 224 píxeles RGB con normalización de ImageNet.
- Inferencia puramente visual mediante PyTorch; no requiere tokenizador ni procesador de texto.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni modos de pensamiento.
- No es multilingüe ni genera texto: no tiene capacidades lingüísticas.

## Casos de uso

- Filtrado previo de pipelines de visión: el clasificador descarta imágenes que no son capturas de Minecraft antes de enviarlas a un VLM o a un modelo de descripción más costoso, reduciendo el consumo de GPU en el pipeline.
- Moderación de contenido en comunidades de Minecraft: permite detectar y bloquear imágenes ajenas al juego subidas a un foro o servidor de la comunidad gracias a su precisión de 99,13% para la clase Minecraft en validación.
- Curación de datasets: clasificar grandes volúmenes de imágenes descargadas de repositorios públicos para separar automáticamente las capturas de Minecraft de las de otros juegos.
- Enrutamiento de imágenes en plataformas de subida: decidir si una imagen enviada por un usuario debe ir al módulo de Minecraft (galería, soporte, detección de bugs visuales) o a otro flujo.
- Detección de memes y skins fuera de tema: el entrenamiento incluye negativos específicos de memes y skins, lo que permite filtrar contenido que se parece a Minecraft pero no es una captura de juego.
- Control de calidad de datos en un equipo de investigación: verificar automáticamente que un lote de capturas etiquetadas como Minecraft cumple la definición antes de incorporarlo a un conjunto de entrenamiento o evaluación.
- Prototipado rápido en hardware modesto: con una ResNet18 y entradas de 224 × 224, el modelo puede ejecutarse en CPU o en GPU de consumo para validar conceptos de clasificación visual en cuestión de segundos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de validación de 2.703 imágenes:

| Metrica | Resultado |
|---|---:|
| Accuracy | 99,74% |
| Macro F1 | 99,54% |
| Precisión de Minecraft | 99,13% |
| Recall de Minecraft | 99,34% |
| F1 de Minecraft | 99,23% |

Matriz de confusión en validación:

| Clase real | Predicho: otro | Predicho: Minecraft |
|---|---:|---:|
| Otro | 2.242 | 4 |
| Minecraft | 3 | 454 |

No se han publicado comparaciones con otros modelos ni resultados sobre un conjunto de prueba independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una ResNet18 en FP32 ocupa aproximadamente 45 MB de pesos, por lo que el modelo cabe en cualquier GPU de consumo actual y también en CPU.
- GPU recomendadas: ninguna en concreto; funciona en CPU, RTX 4090, A100, H100 o incluso en GPU integradas. Para lotes grandes, cualquier GPU dedicada reduce el tiempo de procesamiento.
- Cabe en cualquier GPU de consumo, incluidas tarjetas de gama baja y portátiles.
- Opciones de despliegue: PyTorch nativo (el checkpoint es un `state_dict`), TorchScript o exportación a ONNX; no se publican pesos GGUF ni un formato listo para vLLM, TGI o Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables específicos para la tarea de detección binaria de capturas de Minecraft. Como alternativas generales de clasificación de imágenes se podría considerar cualquier ResNet18, ImageNet, pero ninguna está ajustada para esta tarea concreta.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mgds-org/minecraft-screenshot-classifier | ResNet18 (aprox. 11,7 M) | entrada 224 × 224 | accuracy 99,74% en validación | MIT | Hugging Face |
| ResNet18 estándar (TorchVision) | aprox. 11,7 M | entrada 224 × 224 | clasificación ImageNet, no ajustada a la tarea | BSD-3-Clause | TorchVision |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las métricas proceden del split de validación, no de un conjunto de prueba independiente.
- Gameplay Images no incluye identificadores de vídeo, por lo que es posible que haya fotogramas similares en entrenamiento y validación; el rendimiento real en sesiones nuevas podría ser inferior al reportado.
- El rendimiento puede variar con partidas nuevas, otras fuentes de imágenes, mods, shaders o capturas poco habituales.
- El clasificador puede aceptar imágenes no relacionadas o rechazar capturas válidas de Minecraft; no debe ser el único mecanismo de moderación o seguridad.
- No se documentan sesgos específicos, pero al ser un modelo binario entrenado con datos de comunidades concretas hereda sus posibles sesgos de composición.
- No hay información sobre idiomas, cuantizaciones ni latencias.
- La licencia es MIT, sin restricciones documentadas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mgds-org/minecraft-screenshot-classifier
- Checkpoint: https://huggingface.co/mgds-org/minecraft-screenshot-classifier/tree/main/resnet18_2026-12-28
- Dataset Minecraft Gameplay Frames: https://huggingface.co/datasets/mgds-org/minecraft-gameplay-frames
- Dataset Gameplay Images: https://huggingface.co/datasets/Bingsu/Gameplay_Images
- Dataset ScreenSpot-Pro: https://huggingface.co/datasets/Voxel51/ScreenSpot-Pro
- Dataset Minecraft Memes: https://huggingface.co/datasets/mgds-org/minecraft-memes-negatives
- Dataset Minecraft Skins: https://huggingface.co/datasets/mgds-org/minecraft-skins-negatives
- Estadísticas del dataset: https://huggingface.co/mgds-org/minecraft-screenshot-classifier/resolve/main/resnet18_2026-12-28/dataset_stats.json
- Historial de entrenamiento: https://huggingface.co/mgds-org/minecraft-screenshot-classifier/resolve/main/resnet18_2026-12-28/metrics.json
- Configuración de entrenamiento: https://huggingface.co/mgds-org/minecraft-screenshot-classifier/resolve/main/resnet18_2026-12-28/config.yaml

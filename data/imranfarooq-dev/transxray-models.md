# imranfarooq-dev/transxray-models

## Resumen

TransXray es un conjunto de pesos de clasificacion de imagenes de radiografia de torax publicados por el usuario imranfarooq-dev, orientados a la tarea binaria Normal / Neumonia. El repositorio agrupa tres checkpoints de la libreria timm: una linea base convolucional (ResNet-50) y dos transformers de vision (ViT-Base/16 y Swin-Tiny), lo que permite comparar enfoques de arquitectura sobre el mismo problema y el mismo dataset.

El modelo se entrena sobre el dataset publico Kaggle chest-xray-pneumonia y se distribuye como ficheros `state_dict` de PyTorch con una cabeza de dos clases. El repositorio ocupa aproximadamente 0,5 GB y se publica bajo licencia MIT. No es un modelo generativo ni multimodal: es un clasificador de imagen de proposito especifico, pensado como prototipo de investigacion.

Su relevancia radica en que ofrece pesos listos para usar en un pipeline de timm, con checksums verificables (`SHA256SUMS`), lo que facilita reproducir la comparativa CNN frente a transformer en clasificacion de radiografias. El autor advierte explicitamente de que no es un dispositivo medico ni sirve para diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet-50) y transformers de vision (ViT-Base/16, Swin-Tiny) via timm |
| Parametros totales | No disponible (depende del checkpoint: ResNet-50 ~25 M, ViT-Base/16 ~86 M, Swin-Tiny ~28 M, valores estimados de timm, no confirmados en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen 224x224 en ViT y Swin) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (clasificacion de imagen, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | `state_dict` de PyTorch (`.pth`); ficheros `resnet50.pth`, `vit_b16.pth`, `swin_t.pth` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El repositorio contiene tres arquitecturas de timm para clasificacion de imagen: `resnet50` como linea base convolucional, `vit_base_patch16_224` (Vision Transformer con parches de 16x16 y resolucion 224) y `swin_tiny_patch4_window7_224` (Swin Transformer con atencion en ventanas de 7x7). Cada fichero es un `state_dict` correspondiente a una cabeza de dos clases (Normal / Neumonia). No se especifica si los modelos se inicializaron con pesos preentrenados en ImageNet; la model card no detalla el regimen de preentrenamiento.

El entrenamiento se realizo sobre el dataset Kaggle chest-xray-pneumonia. No se indica en la informacion disponible el numero de imagenes, la resolucion de entrada durante el entrenamiento, el numero de epocas, la funcion de perdida, el optimizador ni si hubo aumentos de datos o tecnicas de regularizacion. Tampoco se documentan resultados de validacion ni metricas de rendimiento por checkpoint.

## Capacidades

- Clasificacion binaria de imagenes de radiografia de torax en las clases Normal y Neumonia.
- Inferencia con tres arquitecturas alternativas para comparar CNN frente a transformers de vision.
- Carga directa mediante timm y PyTorch a partir de `state_dict`.
- Verificacion de integridad de los pesos mediante el fichero `SHA256SUMS`.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No incluye modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Prototipo de investigacion en clasificacion de radiografias: usar los tres checkpoints para reproducir una comparativa CNN frente a transformer sobre el dataset de referencia y analizar diferencias de precision y coste computacional.
- Docencia y formacion en vision por computador: servir de ejemplo practico de carga de `state_dict` en timm y de evaluacion de modelos de clasificacion de imagen con dos clases.
- Linea base para proyectos de deteccion de neumonia: partir de `resnet50.pth` como referencia y comparar frente a `vit_b16.pth` y `swin_t.pth` antes de desarrollar un modelo propio.
- Validacion de pipelines de datos medicos: integrar el clasificador en un flujo de preprocesado de imagenes para comprobar el formato de entrada y salida esperado por timm.
- Benchmark interno de infraestructura: medir latencia y throughput de inferencia de ViT-Base/16 frente a ResNet-50 y Swin-Tiny en el hardware disponible.
- Estudio de robustez y sesgo: evaluar el comportamiento de los tres modelos ante variaciones de contraste, ruido o resolucion en imagenes de torax, como ejercicio academico.
- No debe emplearse en atencion al paciente ni en ningun flujo de decision clinica, segun la advertencia del propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Por tamano de arquitectura, ResNet-50 y Swin-Tiny caben holgadamente en 4-6 GB de VRAM en precision FP32; ViT-Base/16 requiere aproximadamente 8-12 GB en FP32 segun el tamano de lote, valores estimados y no confirmados en la model card.
- GPU recomendadas: no disponibles. Cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para inferencia de estos modelos por su tamano moderado.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 6 GB o mas de VRAM, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: carga via timm y PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TransXray (ResNet-50) | No disponible (~25 M estimado) | Imagen 224x224 | No disponible | MIT | Hugging Face, timm |
| TransXray (ViT-Base/16) | No disponible (~86 M estimado) | Imagen 224x224 | No disponible | MIT | Hugging Face, timm |
| TransXray (Swin-Tiny) | No disponible (~28 M estimado) | Imagen 224x224 | No disponible | MIT | Hugging Face, timm |

No se dispone de datos de rendimiento ni de modelos comparables externos documentados en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que es un prototipo de investigacion y que no es un dispositivo medico ni sirve para diagnostico clinico.
- No se publican metricas de validacion (exactitud, AUC, sensibilidad, especificidad), por lo que no es posible evaluar su calidad predictiva.
- No se detalla el preprocesamiento de entrada ni si los modelos usan pesos preentrenados en ImageNet, lo que dificulta reproducir el entrenamiento.
- Riesgo de sesgo por el dataset de origen (Kaggle chest-xray-pneumonia), cuya composicion, distribucion por clases y procedencia de las imagenes no se documenta en la model card.
- Riesgo de sobreajuste y de generalizacion limitada a poblaciones o equipos de radiografia distintos de los del dataset de entrenamiento.
- No hay informacion sobre calibracion de probabilidades ni sobre umbrales de decision recomendados.
- Licencia MIT: permite uso comercial, pero ello no exime de la responsabilidad regulatoria en ambito sanitario.
- No se especifican versiones de timm ni de PyTorch compatibles con los `state_dict`, lo que puede provocar errores de carga si cambian las claves de los modulos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/imranfarooq-dev/transxray-models
- Repositorio GitHub del proyecto: https://github.com/imranfarooq-dev/TransXray
- Dataset de referencia: Kaggle chest-xray-pneumonia (no se proporciona URL directa en la model card)
- Libreria timm: https://github.com/huggingface/pytorch-image-models

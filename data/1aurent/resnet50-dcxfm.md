# 1aurent/resnet50.dcxfm

## Resumen

`1aurent/resnet50.dcxfm` es el codificador de imagenes ResNet-50 del modelo fundacional DCXFM (Dense Chest X-ray Foundation Model), desarrollado por el grupo HKU MedAI (Fuying Wang y Lequan Yu) y portado a la libreria timm por el usuario 1aurent. DCXFM es un modelo vision-lenguaje entrenado con supervisión mixta (texto, etiquetas y mascaras de segmentacion) sobre radiografias de torax, orientado a tareas de prediccion densa como phrase grounding, segmentacion semantica zero-shot y clasificacion zero-shot.

Este repositorio concreto no contiene el modelo completo, sino unicamente el tronco del encoder de imagen (encoder-only), con la cabeza clasificadora eliminada (`num_classes=0`). Se trata por tanto de un extractor de caracteristicas de 23,56 millones de parametros que produce un vector de embedding por imagen de 512x512 pixeles, util como backbone para pipelines de vision medica.

Su relevancia radica en que expone, en un formato estandar y ligero (0,1 GB, safetensors, compatible con timm), los pesos de un encoder preentrenado especificamente sobre MIMIC-CXR mediante destilacion multimodal auto-supervisada, lo que facilita reutilizarlo en tareas downstream de radiologia sin necesidad de reproducir el pipeline de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (Bottleneck [3,4,6,3]), encoder-only, cabeza fc eliminada |
| Parametros totales | 23.561.152 (segun safetensors; la model card indica 25,6 M para el tronco) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de PyTorch/timm, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de imagen; el encoder de texto asociado, CXR-BERT, es en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano de entrada | 512 x 512 x 3 (escala de grises replicada a RGB) |
| Normalizacion | mean=[0,0,0], std=[1,1,1]; crop_mode="border", crop_pct=1.0 |
| Libreria | timm |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 clasica con bloque Bottleneck [3,4,6,3], stem conv1 7x7 con stride 2, batch norm, ReLU y maxpool, y un stride global de 32. El puerto a timm elimina la capa fully-connected final, de modo que la salida es un vector de caracteristicas por imagen en lugar de logits de clasificacion.

El preentrenamiento corresponde a la etapa 1 de DCXFM, denominada SDMP (self-distilled multimodal pretraining), realizada sobre radiografias de torax de MIMIC-CXR emparejadas con un encoder de texto CXR-BERT. El entrenamiento combina alineamiento contrastivo cross-modal suave con autodestilacion local-a-global, usando entradas de 512x512 con media 0 y desviacion 1. El checkpoint original es `stage1-epoch=11-step=5040.ckpt` (submodulo `img_encoder_student`), entrenado con PyTorch Lightning. El modelo completo DCXFM se entrena con supervisiones mixtas (texto, etiquetas y mascaras de segmentacion) para tareas de prediccion densa, aunque este repositorio solo incluye el encoder de imagen de la etapa 1.

## Capacidades

- Extraccion de embeddings de imagenes de radiografia de torax (una salida vectorial por imagen de 512x512).
- Backbone para clasificacion zero-shot de patologias toracicas cuando se combina con el resto del pipeline DCXFM.
- Soporte para tareas de prediccion densa (phrase grounding, segmentacion semantica zero-shot) al integrarse en el modelo completo.
- Integracion directa con timm: `timm.create_model("hf-hub:1aurent/resnet50.dcxfm", pretrained=True)`.
- Transformaciones de preprocesado resueltas automaticamente via `timm.data.resolve_model_data_config`.
- No soporta tool calling, function calling, agentes ni generacion de texto: es un encoder de vision puro.
- Capacidades multilingues: no aplica (no procesa texto).

## Casos de uso

- Extraccion de caracteristicas para clasificacion de patologias toracicas: usar el modelo como backbone congelado y entrenar una cabeza lineal sobre los embeddings de 512x512 para tareas como deteccion de neumonia o derrame pleural, aprovechando el preentrenamiento sobre MIMIC-CXR.
- Recuperacion de imagenes medicas por similitud: generar embeddings de un corpus de radiografias y construir un indice vectorial para busqueda de casos similares en un sistema de apoyo al diagnostico.
- Segmentacion semantica zero-shot: integrar el encoder en el pipeline completo DCXFM para segmentar estructuras o hallazgos descritos en texto sin reentrenamiento especifico.
- Phrase grounding en informes radiologicos: alinear regiones de la imagen con frases del informe mediante el modelo completo, usando este encoder como extractor de caracteristicas visuales.
- Preentrenamiento de modelos downstream con pocos datos: servir como inicializacion para tareas de vision medica donde el etiquetado es escaso, gracias a las representaciones aprendidas de forma auto-supervisada.
- Investigacion en representaciones multimodales: usar los embeddings como baseline en estudios de alineamiento vision-lenguaje sobre radiografias de torax.
- Filtrado y triaje de estudios: calcular embeddings para agrupar o priorizar radiografias en un flujo de revision radiologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas numericas (AUC, IoU, etc.) para este puerto concreto del encoder.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo (23,56 M de parametros, ~94 MB de pesos); con activaciones para lotes pequenos, menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para inferencia puntual.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: timm + PyTorch directamente, exportacion a ONNX o TorchScript, y servidores de inferencia genericos (TorchServe, Triton). No aplica vLLM/llama.cpp/Ollama por ser un modelo de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1aurent/resnet50.dcxfm | 23,56 M | 512x512 | Radiografia de torax (MIMIC-CXR) | MIT | Hugging Face (timm) |
| ResNet-50 ImageNet (timm) | ~25,6 M | 224x224 | Imagen natural | BSD/Apache segun variante | Hugging Face (timm) |
| RadImageNet ResNet-50 | ~25,6 M | variable | Imagen medica multimodal (CT, RM, ecografia) | Uso academico | Publicacion / pesos bajo solicitud |
| BiomedCLIP ViT-B/16 | ~86 M (visual) | 224x224 | Imagen medica general | MIT | Hugging Face |

La comparativa se limita a alternativas de backbone de vision medica; no se dispone de metricas comparativas publicadas para este checkpoint concreto.

## Limitaciones y advertencias

- Solo contiene el encoder de imagen de la etapa 1; no incluye el encoder de texto ni las cabezas de prediccion densa, por lo que no puede realizar por si solo tareas zero-shot del modelo DCXFM completo.
- Entrenado exclusivamente sobre radiografias de torax de MIMIC-CXR: no es adecuado para otras modalidades de imagen medica ni para imagenes naturales sin reentrenamiento.
- Riesgo de sesgo poblacional y de dominio derivado de la distribucion de MIMIC-CXR (pacientes de un unico centro, principalmente adultos en cuidados intensivos).
- No es un dispositivo medico: no debe usarse para diagnostico clinico sin validacion regulatoria y supervision profesional.
- Riesgo de sobreajuste a artefactos de adquisicion presentes en el dataset de entrenamiento.
- La licencia MIT permite uso comercial, pero el uso de datos derivados de MIMIC-CXR puede estar sujeto a las condiciones de acceso de PhysioNet.
- No procesa texto ni soporta conversacion; cualquier uso generativo requiere integrarlo en el pipeline completo.
- El numero de descargas (28) y likes (0) indica adopcion muy baja; no hay validacion independiente del puerto a timm.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1aurent/resnet50.dcxfm
- Repositorio oficial DCXFM: https://github.com/HKU-MedAI/DCXFM
- Paper (IEEE TMI 2025): https://doi.org/10.1109/TMI.2025.3589928
- Licencia del proyecto original: https://github.com/HKU-MedAI/DCXFM/blob/main/LICENSE
- Libreria timm: https://github.com/huggingface/pytorch-image-models

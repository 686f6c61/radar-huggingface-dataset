# arian88/ProtoGCN-ONNX

## Resumen

ProtoGCN-ONNX es una exportación a formato ONNX del modelo ProtoGCN, una red neuronal diseñada para el reconocimiento de acciones basado en esqueletos (skeleton-based action recognition). El modelo original fue desarrollado por Hongda Liu y coautores, y esta versión ONNX ha sido convertida por el usuario `arian88` a partir de los pesos entrenados publicados en `firework8/ProtoGCN`. El repositorio contiene seis checkpoints en FP32 ONNX que cubren distintos conjuntos de datos y formatos de esqueleto.

El modelo resuelve el problema de clasificar una acción humana a partir de una secuencia temporal de articulaciones corporales rastreadas. A diferencia de los modelos de visión tradicionales que operan sobre píxeles, ProtoGCN trabaja directamente sobre coordenadas de joints, lo que reduce el coste computacional y la dependencia de la calidad de la imagen. Es relevante para pipelines de análisis de vídeo donde ya existe un estimador de pose y se necesita clasificación de acciones ligera y desplegable en CPU.

La exportación incluye checkpoints para Kinetics-Skeleton (400 acciones, esqueleto 2D COCO17), FineGym (99 elementos de gimnasia, 2D COCO17), y NTU RGB+D 60 y 120 en sus variantes cross-subject, cross-view y cross-setup (60 y 120 acciones, esqueleto 3D NTU25). El tamaño del repositorio es de aproximadamente 0,1 GB, lo que refleja la ligereza del modelo en comparación con los transformers de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ProtoGCN (graph convolutional network sobre esqueletos, con prototipos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana temporal de observaciones (ejemplo: 90 frames, benchmark: 100 frames) |
| Tipos de cuantizacion | FP32 (todos los checkpoints ONNX usan pesos FP32) |
| Idiomas soportados | no disponible (modelo no linguistico; etiquetas en ingles) |
| Licencia | MIT (modelo); etiquetas FineGym bajo CC BY-NC 4.0 |
| Formato de pesos | ONNX (FP32) |

## Arquitectura y entrenamiento

ProtoGCN es una red convolucional sobre grafos (GCN) aplicada a secuencias de esqueletos humanos. El modelo procesa una ventana temporal de articulaciones y produce un vector de logits por clase para toda la ventana. La arquitectura incorpora mecanismos de prototipos (de ahí el nombre ProtoGCN) que, según el paper asociado (arXiv:2411.18941), buscan mejorar la representación de clases mediante prototipos aprendidos. El modelo original fue entrenado por Hongda Liu y coautores sobre los conjuntos de datos Kinetics-Skeleton, FineGym y NTU RGB+D 60/120, con configuraciones específicas de preprocesamiento para cada formato de esqueleto (2D COCO17 con 17 joints y confianza, o 3D NTU25 con 25 joints en coordenadas de cámara Kinect).

La exportación a ONNX fue realizada por `arian88` a partir de los checkpoints `j_1` (entrada conjunta) del modelo original. No se dispone de información sobre el número exacto de parámetros, la composición detallada del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). La innovación técnica destacable es la capacidad de operar sobre esqueletos en lugar de vídeo crudo, lo que permite inferencia en CPU con un coste muy reducido. El preprocesamiento incluye la selección del track con más frames observados, centrado en el joint SpineMid y padding con ceros para observaciones ausentes.

## Capacidades

- Clasificación de acciones humanas a partir de secuencias de esqueletos 2D (COCO17) o 3D (NTU25).
- Soporte para una o dos personas simultáneas en la misma ventana (el slot de persona no usado se rellena con ceros).
- Producción de un vector de logits por ventana temporal completa, indexable contra las etiquetas proporcionadas (400 clases Kinetics, 99 FineGym, 60 NTU60, 120 NTU120).
- Procesamiento de ventanas de longitud variable en la dimensión temporal (dimensión dinámica en ONNX).
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingües (no es un modelo de lenguaje).
- No incluye visión directa sobre píxeles; requiere un estimador de pose externo y un tracker de identidad.

## Casos de uso

- Análisis de vídeo de vigilancia: integrado tras un estimador de pose 2D, el checkpoint k400/j_1 permite clasificar acciones como "snorkeling" o "drinking water" en secuencias de 90-100 frames, útil para monitorización de espacios públicos sin enviar vídeo a la nube.
- Evaluación deportiva automatizada: el checkpoint finegym/j_1 clasifica 99 elementos de gimnasia a partir de esqueletos COCO17, permitiendo puntuar rutinas o detectar errores técnicos en tiempo casi real.
- Rehabilitación y fisioterapia: con el checkpoint ntu60_xsub/j_1 y un sensor Kinect o estimador 3D, se pueden reconocer 60 acciones (beber agua, sentarse, levantarse) para monitorizar ejercicios de pacientes en casa.
- Interacción humano-computador en entornos industriales: el modelo puede clasificar gestos y acciones de operarios (NTU120, 120 clases) para activar protocolos de seguridad o documentación automática de procesos.
- Anonimización y análisis de privacidad: al operar solo sobre esqueletos, permite analizar comportamiento en vídeo sin almacenar imágenes identificables, cumpliendo con requisitos de privacidad en espacios sensibles.
- Detección de caídas en residencias de mayores: usando el checkpoint NTU60 o NTU120 con un estimador 3D, se puede clasificar la acción "falling" y disparar alertas, con la ventaja de que el modelo corre en CPU y puede desplegarse en dispositivos edge.
- Investigación en visión por computador: como baseline ligero para experimentos de reconocimiento de acciones, gracias a su formato ONNX y a la disponibilidad de seis checkpoints con etiquetas ordenadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para estas exportaciones ONNX. La model card indica explícitamente que "Dataset accuracy and execution on CUDA or CoreML remain unmeasured for these exports". El paper original (arXiv:2411.18941) podría contener métricas del modelo ProtoGCN original, pero no se proporcionan en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; para GPU, el modelo es muy ligero (repo de 0,1 GB con seis checkpoints, cada uno probablemente en el rango de decenas de MB), por lo que cabría en cualquier GPU consumer con pocos GB de VRAM.
- GPU recomendadas: no disponible; el modelo está pensado para CPU con ONNX Runtime. Cualquier GPU NVIDIA (RTX 3060 o superior) podría ejecutarlo, pero no se han medido latencias.
- Cabe en GPU consumer: sí, por tamaño (no se especifica VRAM exacta).
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con ejemplos en Python usando `onnxruntime` y `numpy`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles. La model card indica que las ejecuciones verificadas en CPU produjeron resultados correctos, pero sin métricas de tiempo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de reconocimiento de acciones basado en esqueletos (como ST-GCN, CTR-GCN o PoseC3D). No se dispone de datos de rendimiento de esos modelos en este contexto para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El modelo requiere un estimador de pose y un tracker de identidad externos; no procesa vídeo ni imágenes directamente.
- La predicción cubre la ventana completa suministrada; no proporciona tiempos de inicio y fin de la acción. Aplicaciones que necesiten segmentación temporal deben implementarla aparte.
- El preprocesamiento para NTU (3D) centra la secuencia en el joint SpineMid del primer frame retenido, lo que puede afectar a ventanas en streaming si el origen cambia.
- La longitud de ventana del ejemplo es de 90 observaciones, mientras que el benchmark original usa 10 clips de 100 observaciones; no se ha validado el rendimiento con otras longitudes.
- No se han medido precisiones en estos exports ONNX; la accuracy del dataset original no está disponible en la información proporcionada.
- Las etiquetas de FineGym están bajo CC BY-NC 4.0, lo que restringe su uso comercial aunque el modelo sea MIT.
- El modelo no es lingüístico: no soporta idiomas, tool calling ni agentes. Cualquier uso en esos contextos es inadecuado.
- Riesgo de sesgos: al entrenarse con datasets como Kinetics y NTU, puede tener sesgos en la representación de acciones, géneros, edades o entornos culturales; no se documentan análisis de sesgo.
- Licencia MIT para el modelo, pero el uso comercial de las etiquetas FineGym requiere verificar la licencia CC BY-NC 4.0.

## Enlaces

- [Hugging Face: arian88/ProtoGCN-ONNX](https://huggingface.co/arian88/ProtoGCN-ONNX)
- [Modelo base: firework8/ProtoGCN](https://huggingface.co/firework8/ProtoGCN)
- [Paper arXiv:2411.18941](https://arxiv.org/abs/2411.18941)
- [Repositorio GitHub ProtoGCN](https://github.com/firework8/ProtoGCN)
- [Preprocesamiento upstream (pose_related.py)](https://github.com/firework8/ProtoGCN/blob/ddf7f274f9f5d9e45a2fcfeb299bfb3fd7c2303d/protogcn/datasets/pipelines/pose_related.py)
- [Sistema de coordenadas Kinect](https://learn.microsoft.com/en-us/previous-versions/windows/kinect/dn758354%28v%3Dieb.10%29)
- [Ejemplo Python en el repo](https://huggingface.co/arian88/ProtoGCN-ONNX/blob/main/example.py)

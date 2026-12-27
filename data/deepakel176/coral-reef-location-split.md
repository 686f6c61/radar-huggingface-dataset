# deepakel176/coral-reef-location-split

## Resumen

El repositorio deepakel176/coral-reef-location-split publica seis modelos de clasificacion de imagenes (MobileNetV2, ResNet18, EfficientNet-B0, ShuffleNetV2, CoralCNN-SE y DINOv2-ViT-S/14) entrenados para clasificar recortes de 224 x 224 pixeles centrados en un punto de un arrecife de coral en tres clases: coral sano, coral muerto o degradado y sustrato o CCA. Lo desarrolla el equipo Neural Nexus de la Amrita School of Computing (Chennai).

El problema que resuelve es el seguimiento automatico de la salud de los arrecifes a partir de fotografia submarina. La aportacion metodologica clave es que el conjunto de datos se divide agrupando por localizacion de muestreo, de modo que ninguna foto de test comparte sitio con el entrenamiento (0 de 370 fotos de test). Esto evita la fuga de informacion entre fotos del mismo arrecife, que infla artificialmente las metricas en este tipo de tareas.

El repositorio pesa 1,1 GB y contiene checkpoints de PyTorch (state_dict, historial de entrenamiento y media y desviacion tipica de los datos). Se publico el 26 de diciembre de 2026 y, en el momento de la consulta, no tiene descargas ni licencia declarada. Es relevante porque ofrece una linea base honesta y reproducible para clasificacion de imagenes de arrecifes con evaluacion por localizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamble de 6 modelos de vision: MobileNetV2, ResNet18, EfficientNet-B0, ShuffleNetV2, CoralCNN-SE (CNN con atencion SE) y DINOv2-ViT-S/14 (ViT) |
| Parametros totales | no disponible (no se indica por modelo; DINOv2-ViT-S/14 ronda 21-22 M, los CNN son de 1-12 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica: entrada de imagen de 224 x 224 pixeles |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision de entrenamiento) |
| Idiomas soportados | no disponible (tarea visual, sin texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch checkpoints (state_dict), con historial de entrenamiento y estadisticas de normalizacion (media y std) |

## Arquitectura y entrenamiento

El repositorio agrupa seis clasificadores de imagen independientes, no un unico modelo multimodal. Cinco son redes convolucionales (MobileNetV2, ResNet18, EfficientNet-B0, ShuffleNetV2 y una CNN propia denominada CoralCNN-SE, que incorpora bloques de Squeeze-and-Excitation) y el sexto es un Vision Transformer DINOv2-ViT-S/14. Las definiciones de modelo se encuentran en src/coral_model_defs.py del repositorio GitHub del equipo.

El entrenamiento se realizo sobre el dataset coral-reef-dataset de Kaggle, compuesto mayoritariamente por datos del Moorea Coral Reef LTER. La particularidad es la particion agrupada por localizacion de muestreo: 0 de las 370 fotos de test provienen de localizaciones vistas en entrenamiento. La evaluacion usa 6.000 puntos de test tras correccion de desplazamiento de priors con el parametro tau indicado por modelo, y el error de cobertura de coral vivo se mide sobre 150 cuadrantes completos. Cada modelo se entreno una sola vez con una semilla. No se documenta uso de RLHF ni DPO (tarea supervisada de clasificacion).

## Capacidades

- Clasificacion de imagenes de 224 x 224 en tres clases: coral sano, coral muerto o degradado y sustrato o CCA.
- Estimacion de cobertura de coral vivo a nivel de cuadrante mediante agregacion de predicciones por punto, con error absoluto medio de 4,10 a 5,59 puntos porcentuales segun modelo.
- Deteccion de coral muerto o degradado: el grupo incluye coral muerto, escombros, cesped de algas y macroalgas; recall de 0,669 a 0,800 segun modelo.
- Evaluacion robusta a generalizacion entre localizaciones (split agrupado por sitio).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en texto.
- No tiene capacidades multilingues ni de texto.
- No dispone de modo de razonamiento (no hay etiquetas think ni modo thinking).
- No hay vision de video ni audio.

## Casos de uso

- Monitorizacion de salud de arrecifes con transectos fotograficos: se pasan los recortes centrados en puntos de una cuadricula al clasificador y se agregan las predicciones en fracciones de coral sano, degradado y sustrato para cada cuadrante, obteniendo una estimacion de cobertura con error de 4-5 puntos porcentuales.
- Priorizacion de zonas de restauracion: a partir del recall alto de la clase degradada (hasta 0,800 con DINOv2), el modelo senala cuadrantes con coral muerto o cesped de algas que requieren intervencion antes que zonas estables.
- Analisis de series historicas de fotografia submarina: al procesar imagenes existentes de los mismos yacimientos y anos, el modelo permite estimar cambios en cobertura sin reanotacion manual.
- Deteccion de algas y macroalgas competidoras: la clase degradada incluye turf y macroalgas, por lo que sirve para cuantificar proliferacion de algas tras eventos de blanqueo o vertidos.
- Linea base de investigacion para validacion de modelos: la particion agrupada por localizacion lo convierte en referencia reproducible para comparar nuevos modelos de clasificacion de arrecifes bajo un criterio de generalizacion mas exigente.
- Herramienta de cribado en campanas de buceo cientifico: clasificacion rapida de miles de recortes para descartar imagenes sin coral vivo y reducir la carga de etiquetado manual.
- Despliegue en hardware modesto para procesamiento en el barco: variantes como MobileNetV2 o ShuffleNetV2 permiten ejecutar inferencia en CPU o GPU de consumo durante la propia salida de campo.

## Benchmarks y rendimiento

Los resultados publicados en la model card (6.000 puntos de test con correccion de prior, tau por modelo; error de cobertura sobre 150 cuadrantes):

| Modelo | Accuracy % | Macro-F1 | Recall coral muerto | MAE cobertura coral vivo (pp) | tau |
|---|---|---|---|---|---|
| MobileNetV2 | 85,88 | 0,823 | 0,669 | 5,59 | 0,1 |
| ResNet18 | 86,18 | 0,833 | 0,744 | 4,44 | 0,1 |
| EfficientNet-B0 | 87,47 | 0,841 | 0,682 | 4,30 | 0,0 |
| ShuffleNetV2 | 82,85 | 0,800 | 0,757 | 5,36 | 0,1 |
| CoralCNN-SE | 82,30 | 0,796 | 0,763 | 4,75 | 0,3 |
| DINOv2-ViT-S/14 | 85,57 | 0,833 | 0,800 | 4,10 | 0,0 |

No se han publicado resultados de benchmarks en la informacion disponible. Las metricas anteriores son internas de la tarea y no comparan con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: los CNN (MobileNetV2, ShuffleNetV2, EfficientNet-B0, ResNet18) requieren menos de 1 GB en fp32 para lotes pequenos; DINOv2-ViT-S/14 requiere aproximadamente 1-2 GB en fp32 a 224 x 224. No se han publicado medidas de VRAM exactas.
- GPU recomendadas: cualquier GPU NVIDIA con 4 GB o mas es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, pero el modelo es pequeno y no aprovechara la capacidad de las GPU de datacenter.
- Cabe en GPU de consumo: si, incluida cualquier RTX, GTX con 4 GB o incluso inferencia en CPU.
- Opciones de despliegue: inferencia nativa con PyTorch (formato state_dict); exportacion a ONNX o TorchScript y conversion a otros formatos no viene documentada. No se ofrecen pesos en GGUF ni integracion directa con llama.cpp u Ollama (son modelos de imagen, no de lenguaje). vLLM y TGI no son aplicables a esta tarea.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Accuracy / Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientNet-B0 (este repo) | ~5,3 M (dato de arquitectura comun) | 224 x 224 | 87,47 % / 0,841 | no disponible | Hugging Face |
| ResNet18 (este repo) | ~11,7 M (dato de arquitectura comun) | 224 x 224 | 86,18 % / 0,833 | no disponible | Hugging Face |
| DINOv2-ViT-S/14 (este repo) | ~21-22 M (dato de arquitectura comun) | 224 x 224 | 85,57 % / 0,833 | no disponible | Hugging Face |
| Otros modelos de clasificacion de arrecifes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican modelos comparables publicados para la misma tarea de clasificacion en los tres grupos con particion por localizacion en la informacion disponible.

## Limitaciones y advertencias

- Cada modelo se entreno una sola vez con una sola semilla, por lo que no hay estimacion de varianza ni intervalos de confianza.
- Entrenamiento y test comparten los mismos yacimientos y anos: no es una prueba en un arrecife nuevo ni en un ano nuevo, pese a la particion agrupada por localizacion.
- La clase Dead / Degraded agrupa coral muerto, escombros, cesped de algas y macroalgas, lo que limita la granularidad del diagnostico.
- Riesgo de sobreajuste al tipo de imagen de Moorea Coral Reef LTER y al dominio de fotografia subacuatica tamano 224 x 224; no hay validacion fuera de ese dominio.
- Sesgos potenciales por distribucion de clases en el dataset fuente y por la correccion de prior con tau fijado manualmente; un tau distinto en produccion cambia las metricas de accuracy, F1 y recall.
- Sin licencia declarada: no se pueden dar garantias de uso comercial; hay que consultar al autor antes de desplegar.
- No se documenta robustez frente a turbidez, iluminacion artificial o cambios de camara, habituales en despliegues de campo.
- Riesgo de alucinacion no aplica (clasificador discriminativo), pero si de clasificacion erronea sistematica en clases minoritarias.
- Repositorio sin descargas ni validacion por la comunidad; solo 1 like a la fecha de consulta.

## Enlaces

- Hugging Face: https://huggingface.co/deepakel176/coral-reef-location-split
- Repositorio GitHub (definiciones de modelo): https://github.com/Deepak-EL/Team-No.-2-Neural-Nexus
- Dataset de Kaggle: https://www.kaggle.com/datasets/jxwleong/coral-reef-dataset

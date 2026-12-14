# imbenjita/BrainTumorClassifier

## Resumen

BrainTumorClassifier es un modelo de clasificacion de imagenes medicas desarrollado por el usuario de Hugging Face imbenjita. Clasifica cortes de resonancia magnetica (MRI) cerebral en cuatro categorias: glioma, meningioma, tumor pituitario y ausencia de tumor. El modelo se distribuye como un pipeline de dos etapas que combina un segmentador SegFormer-B5 (encoder Mix Transformer con decoder All-MLP) afinado para segmentacion binaria tumor/fondo, y un clasificador ConvNeXt-Base que recibe la imagen RGB junto con el mapa de tumor predicho como cuarto canal.

El entrenamiento se realizo sobre el conjunto de datos BRISC 2025 de imagenes T1-weighted, con una estrategia orientada a minimizar falsos negativos: perdida de entropia cruzada ponderada por clase mas una perdida de deteccion asimetrica donde un tumor clasificado como "no tumor" cuesta 5 veces mas que una falsa alarma, y una regla de decision de minimo coste esperado en lugar de argmax simple. El repositorio ocupa 0,3 GB y esta etiquetado como demostracion de investigacion, no como dispositivo medico.

La relevancia actual radica en su enfoque de coste asimetrico y su interpretabilidad mediante Grad-CAM y SHAP, que lo convierten en un caso de estudio util para desarrolladores e investigadores interesados en clasificacion medica con requisitos de sensibilidad alta y trazabilidad de decisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: SegFormer-B5 (segmentacion) + ConvNeXt-Base (clasificacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | other |
| Formato de pesos | no disponible (checkpoints .pt referenciados en la model card: seg_best.pt, cls_pred_seg_best.pt, cls_gt_seg_best.pt) |

## Arquitectura y entrenamiento

El modelo emplea un pipeline de dos etapas. La primera etapa es un SegFormer-B5 (partiendo de `nvidia/segformer-b5-finetuned-ade-640-640`, con encoder Mix Transformer y decoder All-MLP) afinado como segmentador binario tumor/fondo con el encoder congelado, que produce un mapa de probabilidad de tumor por pixel. La segunda etapa es un ConvNeXt-Base (partiendo de `facebook/convnext-base-224`) que recibe como entrada el escaneo RGB mas el mapa de tumor como cuarto canal; las tres primeras etapas estan congeladas y las caracteristicas de la ultima etapa se agrupan y pasan a una cabeza lineal.

El entrenamiento se realizo sobre el dataset BRISC 2025 (T1-weighted). La funcion de perdida combina entropia cruzada ponderada por clase con una perdida de deteccion asimetrica en la que un tumor clasificado como "no tumor" penaliza 5 veces mas que una falsa alarma. La regla de decision es de minimo coste esperado: un corte se clasifica como `no_tumor` solo cuando P(no_tumor) supera aproximadamente 0,83; en caso contrario se asigna el tipo de tumor mas probable. Se eliminaron imagenes de entrenamiento identicas byte a byte a imagenes de test o repetidas dentro de train mediante SHA-256 para evitar fuga de datos. La validacion se extrajo de train en bloques de 20 indices consecutivos por clase y plano, una heuristica porque el dataset no tiene identificadores de paciente. El test es el split oficial de BRISC (1.000 cortes). Existen dos variantes: `pred_seg` (modelo principal, usa el mapa de tumor predicho por SegFormer, no requiere mascara en inferencia) y `gt_seg` (cota superior, usa la mascara experta, requiere mascara).

## Capacidades

- Clasificacion de cortes de MRI cerebral en cuatro clases: glioma, meningioma, tumor pituitario y no tumor.
- Segmentacion binaria tumor/fondo mediante SegFormer-B5, con mapa de probabilidad por pixel.
- Clasificacion con mascara predicha (`pred_seg`) o con mascara experta (`gt_seg`).
- Regla de decision sensible al coste (minimo coste esperado) para priorizar sensibilidad de tumor.
- Interpretabilidad mediante Grad-CAM y SHAP.
- Soporte de tres planos anatomicos: axial, coronal y sagital.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision).

## Casos de uso

- Triaje de resonancias en investigacion: el modelo puede prefiltrar cortes de MRI para priorizar la revision por un radiologo, gracias a su sensibilidad del 100% en deteccion tumor/no tumor en el split de test.
- Estudio de clasificacion con coste asimetrico: util como referencia de implementacion de perdidas asimetricas y reglas de decision de minimo coste en proyectos de investigacion medica.
- Analisis de interpretabilidad: Grad-CAM y SHAP permiten generar mapas de atencion para auditar que regiones del corte influyen en la prediccion, en un contexto de investigacion.
- Evaluacion de segmentacion asistida: la variante `gt_seg` sirve para medir la cota superior del clasificador cuando la localizacion del tumor es perfecta, comparandola con `pred_seg`.
- Docencia y prototipado: el pipeline de dos etapas (segmentador + clasificador con canal extra) es un ejemplo didactico de fusion de informacion visual en clasificacion medica.
- Benchmarking de modelos de vision medica: los resultados por clase y por plano anatomico permiten comparar futuros modelos sobre el split oficial de BRISC.
- No debe usarse para diagnostico clinico ni para tomar decisiones medicas, segun la propia model card.

## Benchmarks y rendimiento

Resultados en el split oficial de test de BRISC (1.000 cortes: 254 glioma, 306 meningioma, 300 pituitary, 140 no tumor; 398 axial, 305 coronal, 297 sagittal), con regla de decision sensible al coste:

| Metrica (test) | `pred_seg` (solo escaneo) | `gt_seg` (escaneo + mascara real) |
|---|---|---|
| Accuracy | 95,9 | 96,7 |
| Macro F1 | 96,3 | 97,1 |
| Sensibilidad de tumor (tumor vs no tumor) | 100,0 (860/860) | 100,0 (860/860) |
| Especificidad (no tumor correctos) | 98,6 (138/140) | 100,0 (140/140) |
| Falsos negativos | 0 | 0 |
| Falsas alarmas | 2 | 0 |

Resultados por clase (test, regla sensible al coste):

| Clase | `pred_seg` precision | `pred_seg` recall | `pred_seg` F1 | `gt_seg` precision | `gt_seg` recall | `gt_seg` F1 |
|---|---|---|---|---|---|---|
| glioma | 96,7 | 92,9 | 94,8 | 97,1 | 91,3 | 94,1 |
| meningioma | 94,1 | 93,1 | 93,6 | 92,5 | 97,1 | 94,7 |
| pituitary | 95,2 | 100,0 | 97,6 | 99,3 | 99,3 | 99,3 |
| no_tumor | 100,0 | 98,6 | 99,3 | 100,0 | 100,0 | 100,0 |

Accuracy por plano anatomico (test):

| Plano | Cortes | `pred_seg` accuracy | `gt_seg` accuracy |
|---|---|---|---|
| Axial | 398 | 95,7 | 98,2 |
| Coronal | 305 | 96,4 | 95,1 |
| Sagittal | 297 | 95,6 | 96,3 |

La sensibilidad de tumor fue del 100% en todos los planos para ambas variantes. El error mas comun es glioma frente a meningioma, en ambas direcciones. En este test, la regla sensible al coste y el argmax simple dieron predicciones identicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 0,3 GB, lo que sugiere que el modelo puede cargarse en GPUs de consumo, pero no se especifica el uso de memoria en inferencia.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no se indica explicitamente, aunque el tamano del repo de 0,3 GB es compatible con GPUs de consumo).
- Opciones de despliegue: libreria `transformers` (pipeline `image-classification`), endpoints compatibles segun los tags del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La model card no incluye comparativas con otros clasificadores de tumores cerebrales ni con otros modelos de vision medica. No disponible.

## Limitaciones y advertencias

- La model card indica explicitamente: "Research demo, not a medical device. Do not use this model to diagnose or to make clinical decisions." No debe emplearse en diagnostico ni en decisiones clinicas.
- La licencia es "other"; no se detallan los terminos concretos, por lo que el uso comercial requiere revisar la licencia completa del repositorio.
- El dataset no tiene identificadores de paciente; la separacion de validacion es heuristica y cortes del mismo paciente pueden aparecer en train y validacion, lo que puede inflar las metricas de validacion.
- El error mas frecuente es la confusion entre glioma y meningioma en ambas direcciones.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el modelo puede producir clasificaciones erroneas en cortes fuera de la distribucion de entrenamiento (por ejemplo, otras modalidades o secuencias no T1-weighted).
- La variante `gt_seg` requiere una mascara experta en inferencia, por lo que no es desplegable de forma autonoma.
- No se especifican sesgos demograficos ni de adquisicion (equipo, protocolo) en la informacion disponible.
- No se proporcionan datos de cuantizacion ni de rendimiento en hardware concreto.

## Enlaces

- Hugging Face: https://huggingface.co/imbenjita/BrainTumorClassifier
- Demo en vivo (Space): https://huggingface.co/spaces/imbenjita/Brain_Tumor_Classification_Segformer-ConvNext
- Paper BRISC 2025: https://arxiv.org/abs/2506.14318
- Modelo base del segmentador: https://huggingface.co/nvidia/segformer-b5-finetuned-ade-640-640
- Modelo base del clasificador: https://huggingface.co/facebook/convnext-base-224

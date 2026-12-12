# Cyrex567/planktoscope-unet

## Resumen

PlanktoScope multi-task U-Net (v1) es un modelo de visión por computador desarrollado por el usuario Cyrex567 para la plataforma PlanktoScope, un instrumento de bajo coste para el análisis de muestras de plancton. El modelo combina segmentación de imagen y clasificación en una sola red: recibe un recorte de un organismo individual y devuelve tanto una máscara de píxeles que delimita el organismo como una etiqueta entre 279 clases de plancton (incluyendo categorías no biológicas como "artefacto", "burbuja", "mal enfoque" y "detrito"). La máscara se utiliza para calcular el biovolumen del organismo.

Arquitectónicamente es una U-Net con codificador EfficientNet-Lite0 preentrenado en ImageNet, un decodificador de segmentación y una cabeza de clasificación conectada a las características más profundas. Trabaja con entradas de 224 x 224 píxeles y se distribuye en tres formatos: ONNX float32 (21 MB), RKNN INT8 para la NPU RK3588 del dispositivo Rock 5B, y pesos PyTorch para reentrenamiento. La relevancia del modelo radica en su orientación a despliegue en hardware de borde de bajo consumo dentro de un instrumento científico abierto.

El modelo está pensado para ejecutarse en la propia caja PlanktoScope: un detector localiza organismos en cada fotograma y este modelo procesa un recorte por organismo. Incluye un mecanismo de rechazo calibrado que marca como "unclassified" los recortes con confianza inferior a 0,7532, lo que en validación retiene el 90 % de los recortes y eleva su precisión del 94,8 % al 98,1 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con codificador EfficientNet-Lite0 (timm tf_efficientnet_lite0), decodificador de segmentación y cabeza de clasificación |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 x 224 x 3) |
| Tipos de cuantizacion | float32 (ONNX) e INT8 (RKNN) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | other (los conjuntos de datos de entrenamiento tienen sus propias licencias) |
| Formato de pesos | ONNX (opset 13), RKNN, PyTorch state_dict (.pt) |

## Arquitectura y entrenamiento

El modelo es una U-Net multitarea construida con `segmentation-models-pytorch`. El codificador es `tf_efficientnet_lite0` inicializado con pesos de ImageNet; el decodificador U-Net produce la máscara de segmentación y una cabeza de clasificación opera sobre las características más profundas para generar los 279 logits de clase. La entrada es de 224 x 224 x 3 en RGB, normalizada con media (123.675, 116.28, 103.53) y desviación (58.395, 57.12, 57.375) de ImageNet. El modelo ONNX exportado (opset 13) reproduce las salidas de PyTorch con una diferencia máxima de 0,00002.

El entrenamiento se realizó durante 20 épocas con batch de 256, optimizador AdamW (lr 0,001, weight decay 0,0001). La función de pérdida combina entropía cruzada con label smoothing 0,1 para la clasificación y 0,5 veces (BCE + Dice) para la máscara. Los datos provienen de una compilación de conjuntos públicos de imágenes de plancton (FlowCamNet, WHOI, SYKE IFCB 2022, MedPlanktonSet, un conjunto sin lentes e imágenes de PlanktoScope), conservando clases con al menos 80 imágenes. Las máscaras de entrenamiento no fueron anotadas manualmente: se generaron mediante umbralización por diferencia de fondo, excluyendo del cálculo de la pérdida de máscara aquellos recortes donde la regla no funcionaba bien.

## Capacidades

- Clasificación de imágenes de plancton en 279 clases, incluyendo categorías de rechazo como artefacto, burbuja, mal enfoque y detrito.
- Segmentación de instancias a nivel de píxel: genera una máscara binaria del organismo para el cálculo de biovolumen.
- Clasificación multitarea en una sola pasada: máscara y etiqueta se obtienen simultáneamente del mismo forward.
- Mecanismo de rechazo calibrado: devuelve "unclassified" cuando la probabilidad máxima es inferior a 0,7532.
- Salida top-5 con probabilidades para inspección o ensembles posteriores.
- Inferencia en NPU RK3588 (Rock 5B) mediante el formato RKNN INT8, con normalización integrada.
- Exportación a ONNX ejecutable en onnxruntime, OpenCV DNN o TensorRT.
- Pesos PyTorch reentrenables para ajuste fino de la cabeza de clasificación con imágenes propias.

## Casos de uso

- Monitorización automatizada de plancton en campo: el modelo se ejecuta en la NPU del Rock 5B dentro de la caja PlanktoScope, clasificando y segmentando organismos en tiempo de captura sin necesidad de conexión a la nube.
- Cálculo de biovolumen y biomasa: la máscara de segmentación permite estimar el área del organismo en píxeles, que combinada con la escala óptica da el biovolumen, un parámetro clave en estudios de ecología marina.
- Control de calidad de imágenes de instrumentos ópticos: las clases "artefacto", "burbuja", "mal enfoque" y "detrito" permiten filtrar automáticamente recortes no válidos antes del análisis biológico.
- Investigación en ecosistemas acuáticos: clasificación de muestras de FlowCam, IFCB y otros instrumentos para estudios de biodiversidad y floraciones algales.
- Despliegue en hardware de borde de bajo consumo: el formato RKNN INT8 permite inferencia local en dispositivos con NPU, útil en boyas o estaciones remotas sin infraestructura de cómputo.
- Ajuste fino con datos locales: los pesos PyTorch y el script `finetune_classifier.py` permiten reentrenar la cabeza de clasificación con unas pocas centenas de imágenes anotadas de una cámara concreta, adaptando el modelo a condiciones de iluminación y contraste específicas.
- Integración en pipelines de análisis con ONNX: el modelo puede incorporarse en flujos de procesamiento por lotes con onnxruntime o OpenCV DNN para analizar archivos históricos de imágenes.

## Benchmarks y rendimiento

Resultados en el split de validación (10 % de cada clase, máximo 300 recortes por clase):

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 94,8 % |
| Top-5 accuracy | 99,6 % |
| Macro F1 (279 clases) | 0,935 |
| Macro F1 (recortes con confianza) | 0,974 |
| Mask IoU | 0,875 |

Comparación float32 vs INT8 en NPU (300 recortes de test):

| Metrica | Valor |
|---|---|
| Coincidencia de clase top-1 | 99 % |
| IoU entre máscaras | 0,976 |

Con el umbral de rechazo de 0,7532, se retiene el 90 % de los recortes, la precisión sube del 94,8 % al 98,1 % y el 68 % de los errores quedan en el 10 % rechazado.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el archivo ONNX float32 ocupa 21 MB, por lo que la inferencia cabe en cualquier GPU con más de ~1 GB de memoria.
- GPU recomendadas: cualquier GPU moderna sirve; para producción en servidor, A100, H100 o RTX 4090 son sobredimensionadas para este modelo. El destino principal es la NPU RK3588 del Rock 5B.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (GTX 1050, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: onnxruntime, OpenCV DNN, TensorRT, rknn-toolkit-lite2 (NPU RK3588), PyTorch con segmentation-models-pytorch y timm.
- Latencia y throughput: no disponible en la información proporcionada. El modelo está diseñado para ejecutarse por recorte individual en la caja PlanktoScope.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo es específico del dominio del plancton y de la plataforma PlanktoScope; no se han identificado alternativas directas con las que comparar parámetros, contexto o rendimiento en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PlanktoScope U-Net (v1) | no disponible | no aplica (visión) | other | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio de entrenamiento restringido: los resultados de validación corresponden a recortes de los instrumentos presentes en los datos de entrenamiento. En la cámara propia de la caja PlanktoScope, la mayoría de recortes salen como "unclassified" porque las imágenes son más suaves y tienen aproximadamente la mitad de contraste que las de entrenamiento.
- Las máscaras de entrenamiento no fueron anotadas manualmente, sino generadas por umbralización de diferencia de fondo; esto puede introducir sesgos en la segmentación para organismos con bordes poco definidos o fondos no uniformes.
- Riesgo de confusión entre clases visualmente similares: con 279 clases, la precisión top-1 del 94,8 % implica errores en aproximadamente 1 de cada 20 recortes; el umbral de rechazo mitiga pero no elimina este riesgo.
- Licencia "other": los conjuntos de datos de entrenamiento tienen sus propias licencias, lo que impide determinar a priori las restricciones de uso comercial. Es necesario revisar las licencias de cada conjunto de origen.
- El modelo no procesa texto ni lenguaje; no dispone de capacidades multilingües ni de tool calling.
- El rendimiento en nuevos instrumentos o condiciones de iluminación no está garantizado sin reentrenamiento de la cabeza de clasificación.
- No se han publicado datos de latencia ni throughput en la información disponible, lo que dificulta planificar despliegues a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/Cyrex567/planktoscope-unet
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.

# Cyrex567/planktoscope-unet

## Resumen

PlanktoScope multi-task U-Net (v1.1) es un modelo de vision por computador desarrollado por el usuario Cyrex567 que resuelve dos tareas simultaneas sobre recortes de organismos planctonicos: clasificacion en 279 clases (incluyendo categorias no biologicas como "artefact", "bubble", "bad focus" y "detritus") y segmentacion binaria mediante una mascara de pixeles que se usa para estimar el biovolumen. El modelo se integra en el dispositivo PlanktoScope, un microscopio de bajo coste basado en una placa Rock 5B con NPU RK3588, donde un detector localiza organismos en cada fotograma y este modelo procesa un recorte por organismo.

La arquitectura combina un encoder EfficientNet-Lite0 preentrenado en ImageNet con un decoder U-Net para la mascara y una cabeza de clasificacion sobre las caracteristicas mas profundas. La entrada es de 224 x 224 pixeles en formato uint8 RGB y el modelo se distribuye en tres formatos: ONNX float32 (21 MB), RKNN INT8 para la NPU RK3588 y pesos PyTorch para reentrenamiento. Su relevancia radica en que demuestra un flujo completo de despliegue en hardware embebido para analisis de plancton, con cuantizacion INT8 que mantiene el 99 % de coincidencia en la clase predicha frente al modelo float.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-Lite0 (encoder) + U-Net decoder + cabeza de clasificacion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224 x 224 x 3) |
| Tipos de cuantizacion | float32 (ONNX y PyTorch), INT8 (RKNN) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | other (los datasets de origen tienen licencias propias) |
| Formato de pesos | ONNX, RKNN, PyTorch state_dict |

## Arquitectura y entrenamiento

El modelo es una red multi-tarea con encoder `tf_efficientnet_lite0` de `timm` inicializado con pesos de ImageNet, un decoder U-Net que produce la mascara de segmentacion y una cabeza de clasificacion conectada a las caracteristicas mas profundas del encoder. La entrada es de 224 x 224 pixeles con normalizacion ImageNet integrada en los ficheros ONNX y RKNN (media 123.675, 116.28, 103.53; desviacion 58.395, 57.12, 57.375). El entrenamiento se realizo durante 20 epocas con batch 256, optimizador AdamW (lr 0.001, weight decay 0.0001) y una funcion de perdida compuesta: entropia cruzada con label smoothing 0.1 para la clasificacion mas 0.5 veces (BCE + Dice) para la mascara.

Los datos provienen de una compilacion de conjuntos publicos de imagenes de plancton (FlowCamNet, WHOI, SYKE IFCB 2022, MedPlanktonSet, un conjunto sin lentes e imagenes de PlanktoScope), filtrando clases con al menos 80 imagenes. Las mascaras de entrenamiento son automaticas, no dibujadas a mano, lo que condiciona la interpretacion del IoU reportado. No se menciona el numero total de tokens ni el volumen exacto de imagenes de entrenamiento.

## Capacidades

- Clasificacion de recortes de organismos planctonicos en 279 clases, incluyendo categorias de artefactos ("artefact", "bubble", "bad focus", "detritus").
- Segmentacion binaria por pixel que produce una mascara utilizable para estimar biovolumen.
- Gestion de incertidumbre mediante umbral de rechazo: si la probabilidad top es inferior a 0.7532, el modelo devuelve "unclassified" junto con la mejor conjetura y la confianza.
- Salida con top-5 de clases y probabilidades.
- Inferencia por lotes en ONNX (cualquier tamano de batch) y por lotes de 16 en el envoltorio `predict.py`.
- Ejecucion en NPU RK3588 mediante `rknn-toolkit-lite2` con el fichero RKNN INT8 (batch 1).
- Verificacion de integridad: `PlanktonUNet` comprueba los hashes SHA-256 de `classes.json` y del modelo contra `model_info.json` antes de arrancar.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).

## Casos de uso

- Monitorizacion automatica de plancton en campo: el modelo se ejecuta en la NPU RK3588 de una Rock 5B integrada en un PlanktoScope, clasificando cada organismo detectado en tiempo real sin necesidad de conexion a la nube, lo que permite desplegar estaciones de muestreo autonomo en entornos marinos o de agua dulce.
- Estimacion de biovolumen y biomasa: la mascara de segmentacion por pixel permite calcular el area proyectada del organismo, que combinada con la escala del microscopio da una estimacion de biovolumen; es util para estudios de productividad primaria y floraciones algales.
- Control de calidad de imagenes de microscopia: las clases "bad focus", "bubble" y "artefact" permiten filtrar automaticamente fotogramas o recortes defectuosos antes de analisis posteriores, reduciendo falsos positivos en pipelines de investigacion.
- Clasificacion de muestras en laboratorio con ONNX Runtime: el fichero ONNX float32 de 21 MB se ejecuta en cualquier entorno con `onnxruntime` o OpenCV DNN, lo que facilita integrar el modelo en scripts de analisis de datos existentes en un portatil o servidor sin GPU.
- Reentrenamiento con imagenes propias: los pesos PyTorch (`unet_multitask.pt`) y el script `finetune_classifier.py` del codigo del PlanktoScope permiten ajustar la cabeza de clasificacion con unas pocas centenas de recortes etiquetados de una camara concreta, corrigiendo la perdida de confianza observada con camaras de menor contraste.
- Deteccion de especies indicadoras o toxicas: al clasificar en 279 clases con top-5 y umbral de rechazo, el modelo puede marcar posibles especies de interes (por ejemplo, cianobacterias o dinoflagelados) para revision humana, enviando a "unclassified" los casos dudosos.
- Educacion y ciencia ciudadana: el modelo y el script `predict.py` permiten a usuarios sin experiencia en vision por computador clasificar recortes de plancton desde un portatil, facilitando talleres y proyectos de ciencia ciudadana.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de validacion (10 % de cada clase, maximo 300 recortes por clase):

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 94.8 % |
| Top-5 accuracy | 99.6 % |
| Macro F1 (279 clases) | 0.935 |
| Macro F1 en recortes con confianza | 0.974 |
| Mask IoU (frente a mascaras automaticas) | 0.875 |
| Coincidencia top-1 RKNN INT8 vs float (300 recortes) | 99 % |
| IoU de mascaras RKNN INT8 vs float | 0.976 |

Con el umbral de rechazo de 0.7532, el modelo conserva el 90 % de los recortes, sube la accuracy de ese subconjunto del 94.8 % al 98.1 % y concentra el 68 % de los errores en el 10 % rechazado. No se han publicado comparaciones con otros modelos de clasificacion de plancton en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero ONNX float32 ocupa 21 MB, por lo que la huella en memoria es muy reducida (del orden de decenas de MB incluyendo activaciones a 224 x 224).
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecutarse en CPU via ONNX Runtime, en NPU RK3588 via RKNN o en cualquier GPU compatible con ONNX Runtime, OpenCV DNN o TensorRT.
- Cabe en GPU consumer: si, con enorme margen; cualquier GPU con soporte ONNX Runtime o TensorRT puede ejecutarlo, aunque el modelo no esta optimizado para GPU de escritorio.
- Opciones de despliegue: ONNX Runtime, OpenCV DNN, TensorRT (via exportacion desde ONNX), RKNN Toolkit Lite 2 en Rock 5B / RK3588, y PyTorch para reentrenamiento.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de clasificacion de plancton en la informacion proporcionada. Como referencia estructural, el modelo se apoya en EfficientNet-Lite0, un backbone ligero disenado para dispositivos moviles, pero no se han encontrado en la model card comparaciones con alternativas como clasificadores especificos de plancton o backbones genericos tipo ResNet o MobileNet.

## Limitaciones y advertencias

- Sesgos y dominio: las metricas de validacion corresponden a recortes de los instrumentos presentes en los datos de entrenamiento; en la camara propia del PlanktoScope la mayoria de recortes salen como "unclassified" porque las imagenes son mas blandas y con aproximadamente la mitad de contraste.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea en clases poco representadas; el umbral de rechazo mitiga parcialmente este riesgo.
- Mascaras de entrenamiento automaticas: el IoU de 0.875 se mide frente a mascaras automaticas, no frente a contornos dibujados a mano; no se ha medido la fidelidad de esas mascaras respecto al contorno real del organismo.
- Licencia: el modelo se publica como `other` porque los conjuntos de datos de origen tienen sus propias licencias; es necesario revisar las condiciones de cada dataset antes de uso comercial o redistribucion.
- Contexto y formato: la entrada esta fija a 224 x 224 con letterbox; recortes mal encuadrados o con margenes inadecuados pueden degradar la clasificacion.
- Integridad de versiones: el envoltorio `PlanktonUNet` rechaza arrancar si los hashes no coinciden con `model_info.json`, lo que obliga a mantener juntos modelo y ficheros de clases de la misma version.
- Sin soporte multilingue ni de texto: es un modelo exclusivamente de vision; no debe usarse para tareas fuera de clasificacion y segmentacion de recortes de plancton.

## Enlaces

- Hugging Face: https://huggingface.co/Cyrex567/planktoscope-unet
- Repositorio del proyecto PlanktoScope (mencionado en la model card, sin URL explicita): no disponible
- Paper o publicacion asociada: no disponible
- Demo o espacio interactivo: no disponible

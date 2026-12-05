# hectorvh/gpradar-hyperbola-yolo

## Resumen

GPRadar hyperbola detector es un modelo de deteccion de objetos basado en YOLO11n, desarrollado por hectorvh como parte del prototipo GPRadar, una herramienta de procesado y deteccion de radar de penetracion terrestre (GPR). El modelo detecta reflexiones hiperbolicas producidas por objetivos enterrados, como tuberias y cavidades, en imagenes de B-scan de GPR. Se trata de un detector de una sola clase (`target`) entrenado sobre imagenes reales de B-scan en escala de grises.

El modelo parte del checkpoint COCO de YOLO11n y se ajusta finamente sobre datos reales, sin preentrenamiento sintetico. La entrada es una imagen de B-scan en escala de grises replicada a 3 canales y redimensionada a 224 px. Se distribuye en dos formatos: `best.pt` para uso con la libreria Ultralytics y `best.onnx` para inferencia en CPU sin PyTorch.

Su relevancia radica en abordar una tarea de geofisica aplicada con un modelo compacto y desplegable en entornos sin GPU, aunque se trata de un prototipo de investigacion con un conjunto de datos real pequeno (156 imagenes de entrenamiento y 83 de test) y sin validacion de campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 224 x 224 px) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en punto flotante via `.pt` y `.onnx`) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y ONNX (`best.onnx`, opset 12) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11n de Ultralytics, un detector de objetos de una etapa con backbone convolucional y cabeza de deteccion. La salida de la version ONNX es un tensor de 1 x 5 x 1029, con coordenadas de caja (cx, cy, w, h) y puntuacion en pixeles de la entrada de 224 px; el grafo no incluye NMS, que debe aplicarse externamente. La paridad entre `best.pt` y `best.onnx` se verifico sobre 20 imagenes de entrenamiento con entrada cuadrada (`rect=False`), obteniendo cajas y puntuaciones identicas.

El entrenamiento se realizo exclusivamente con datos reales (configuracion `A_f100_seed2`, semilla 2, 100% de las etiquetas reales), partiendo del checkpoint COCO. Los datos provienen de Mojahid et al. (2025), un conjunto de imagenes de perfiles GPR publicado en Mendeley Data. Se usaron solo las 285 imagenes originales, excluyendo las copias aumentadas para evitar fuga de datos; las imagenes de cavidad y utilidad se etiquetaron a mano con la clase unica `target`, y las imagenes intactas actuan como negativos. Los casi duplicados se agruparon y se mantuvieron en el mismo split, con una division 70% entrenamiento / 30% test estratificada por clase a nivel de grupo. Las 83 imagenes de test quedaron bloqueadas y se usaron una sola vez tras finalizar el entrenamiento.

El proyecto tambien experimento con preentrenamiento sintetico mediante B-scans gprMax (escenas de campo a 400 MHz) antes del ajuste fino con datos reales. El resultado no mejoro la deteccion: la diferencia (sintetico + real menos solo real) fue de -0,026 y -0,024 mAP@0.5 al 25% y 100% de las etiquetas reales, con intervalos bootstrap del 95% que incluyen el cero. Un modelo entrenado solo con datos sinteticos alcanzo 0,16 mAP@0.5 sobre imagenes reales.

## Capacidades

- Deteccion de reflexiones hiperbolicas en imagenes de B-scan de GPR, con una unica clase `target` que agrupa utilidades enterradas y cavidades.
- Procesamiento de imagenes de B-scan en escala de grises, replicadas a 3 canales y redimensionadas a 224 x 224 px.
- Inferencia en CPU sin PyTorch mediante el modelo ONNX con onnxruntime.
- Inferencia con GPU o CPU mediante la libreria Ultralytics con el checkpoint `best.pt`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No procesa archivos de radar en bruto; requiere imagenes de B-scan preprocesadas.

## Casos de uso

- Deteccion asistida de tuberias enterradas: el modelo localiza reflexiones hiperbolicas compatibles con utilidades en B-scans preprocesados, sirviendo como primera pasada para priorizar la revision por parte de un geofisico.
- Identificacion preliminar de cavidades y huecos: aunque con menor recall (aproximadamente 0,51), el modelo puede senalar candidatos a cavidad en imagenes de B-scan para su inspeccion posterior.
- Despliegue en equipos de campo sin GPU: la version ONNX permite ejecutar la inferencia en CPU con onnxruntime, integrable en portatiles o dispositivos de campo.
- Preprocesado por lotes en pipelines de geofisica: el modelo puede procesar lotes de imagenes de B-scan para generar candidatos de deteccion que alimenten herramientas de interpretacion.
- Prototipado e investigacion en deteccion GPR: sirve como base de referencia para comparar tecnicas de deteccion, preprocesado o aumento de datos en estudios academicos.
- Integracion en la herramienta GPRadar: el checkpoint se usa dentro del prototipo GPRadar para el procesado y la deteccion de B-scans, como componente de un flujo mas amplio.
- Evaluacion de estrategias de entrenamiento: el modelo y sus resultados documentados permiten reproducir experimentos sobre preentrenamiento sintetico y su efecto en datos reales.

## Benchmarks y rendimiento

Conjunto de test bloqueado: 83 imagenes reales. Recall y falsos positivos a confianza 0,25 e IoU 0,5.

| Configuracion | mAP@0.5 (media ± desv., 3 semillas) | Recall utilidad | Recall cavidad | FP por imagen |
|---|---|---|---|---|
| Solo real, 100% etiquetas (configuracion de este modelo) | 0,756 ± 0,042 | 0,90 | 0,51 | 0,55 |

Este checkpoint (semilla 2) por si solo: mAP@0.5 = 0,786, mAP@0.5:0.95 = 0,438.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo es YOLO11n con entrada de 224 x 224 px, por lo que cabe holgadamente en cualquier GPU de consumo. No se proporciona una cifra exacta de VRAM.
- GPU recomendadas: cualquier GPU moderna; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, al tratarse de un modelo compacto de deteccion con entrada pequena.
- Opciones de despliegue: Ultralytics con `best.pt` (GPU o CPU) y onnxruntime con `best.onnx` (CPU, sin PyTorch).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos de deteccion de hiperbolas en GPR en la informacion disponible. Como referencia de categoria, el modelo se basa en YOLO11n de Ultralytics, pero no se aportan datos comparativos con otras variantes YOLO ni con detectores especializados en GPR.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPRadar hyperbola YOLO11n | no disponible | 224 x 224 px | mAP@0.5 = 0,786 (semilla 2); 0,756 ± 0,042 (3 semillas) | AGPL-3.0 | Hugging Face |
| Alternativas de deteccion GPR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conjunto de datos real pequeno (156 imagenes de entrenamiento y 83 de test), con incertidumbre amplia en los resultados.
- Las cavidades son el caso dificil, con recall de aproximadamente 0,5; las cavidades reales suelen aparecer como grupos de arcos en lugar de una hiperbola unica.
- La frecuencia de antena de los datos de entrenamiento no esta registrada; el rendimiento con otras antenas, suelos o configuraciones de adquisicion es desconocido.
- Espera imagenes de B-scan preprocesadas similares al conjunto de entrenamiento; no procesa archivos de radar en bruto.
- Es un prototipo de investigacion no validado para uso de campo ni para localizacion de utilidades en entornos criticos de seguridad.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso comercial y distribucion, siguiendo la licencia de Ultralytics.
- Las puntuaciones pueden diferir ligeramente entre `best.pt` y `best.onnx` (hasta aproximadamente 0,01 en 20 imagenes de entrenamiento), ya que Ultralytics rellena solo a multiplos de 32 mientras que el ONNX usa una entrada cuadrada fija de 224 x 224.
- No se dispone de informacion sobre sesgos especificos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hectorvh/gpradar-hyperbola-yolo
- Repositorio GPRadar: https://github.com/hectorvh/GPRadar
- Resultados del conjunto de test bloqueado: https://github.com/hectorvh/GPRadar#results-locked-test-set-83-real-images-3-seeds-per-setting
- Dataset (Mojahid et al., 2025), Mendeley Data: https://doi.org/10.17632/ww7fd9t325.1
- DOI del modelo en Hugging Face: 10.57967/hf/11716

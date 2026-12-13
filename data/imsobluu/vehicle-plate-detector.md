# imsobluu/vehicle-plate-detector

## Resumen

Vehicle Plate Detector es un modelo de deteccion de objetos de una sola clase especializado en matrículas de vehículos, publicado por el usuario imsobluu en Hugging Face. Se trata de una adaptacion del detector Ultralytics YOLOv8n, fine-tuneado y exportado a formato ONNX para su ejecucion con ONNX Runtime sobre CPU. El modelo devuelve cajas delimitadoras en coordenadas de pixel (formato xyxy) junto con puntuaciones de confianza, sin realizar reconocimiento optico de caracteres (OCR) sobre la matrícula detectada.

El modelo se distribuye en dos variantes de cuantizacion: INT8 (por defecto, 3.322.185 bytes) y FP32 (12.112.829 bytes). La entrada es un tensor Float32 en formato NCHW de dimensiones [1, 3, 320, 320], lo que lo hace ligero y apto para entornos con recursos limitados. El autor lo marca explicitamente como candidato experimental para evaluacion offline, y advierte de que la precision en produccion y la latencia extremo a extremo no han sido verificadas de forma independiente.

Su relevancia actual es limitada pero concreta: cubre la etapa de localizacion de matrículas dentro de pipelines de vision artificial (por ejemplo, como paso previo a un OCR), y lo hace con un artefacto ONNX pequeno, reproducible mediante sumas de verificacion SHA256 y ejecutable en CPU. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y el propio autor reconoce que el entrenamiento fue muy breve (tres epocas), por lo que debe tratarse como un punto de partida y no como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (Ultralytics), detector de una sola clase, exportado a ONNX |
| Parametros totales | no disponible (YOLOv8n base; el artefacto FP32 ocupa 12.112.829 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 320x320) |
| Tipos de cuantizacion | INT8 (por defecto) y FP32 |
| Idiomas soportados | no disponible (no procesa texto; sin OCR) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (models/vehicle-plate-detector-int8.onnx y models/vehicle-plate-detector-fp32.onnx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv8n, la variante "nano" de la familia YOLOv8 de Ultralytics, un detector de objetos de una sola etapa basado en una red convolutional con cuello de tipo PAN-FPN y cabecera de prediccion densa. El modelo se ha especializado en una unica clase (matrículas de vehículos) y se exporta a ONNX para ejecutarse con ONNX Runtime en CPU, configurado con un hilo intra-operador y un hilo inter-operador. La entrada es fija: Float32, NCHW, [1, 3, 320, 320], y el llamador debe proporcionar pixeles ya orientados correctamente, ya que la rotacion EXIF no se gestiona internamente.

El entrenamiento consistio en un fine-tuning de solo tres epocas sobre 1.978 ejemplos con etiquetas cribadas, a partir de un checkpoint adaptado para deteccion de matrículas (VRP). Tras el ajuste se aplico cuantizacion estatica INT8. Los datos de procedencia incluyen el dataset Vehicle Registration Plates v1 de Augmented Startups (CC BY 4.0) para el checkpoint base y Thailand License Plates v1 de CMU (CC BY 4.0) para el fine-tuning, con etiquetas de deteccion convertidas. El repositorio no incluye los datos de entrenamiento ni el estado del optimizador, solo un resumen de entrenamiento y los artefactos de inferencia. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo por otra parte ajeno a un detector de objetos.

## Capacidades

- Deteccion de matrículas de vehículos como caja delimitadora en coordenadas de pixel (xyxy) con puntuacion de confianza asociada.
- Deteccion de una unica clase: no distingue tipos de matrícula, paises ni formatos.
- Ejecucion en CPU mediante ONNX Runtime, sin requerir GPU.
- Dos variantes de precision (INT8 y FP32) para equilibrar tamano y exactitud.
- Entrada de imagen de tamano fijo 320x320 en Float32 NCHW.
- No incluye OCR: no lee ni transcribe los caracteres de la matrícula.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingues ni modo de razonamiento (thinking mode): es un modelo puramente visual.
- No procesa audio ni video de forma nativa; solo fotogramas individuales.

## Casos de uso

- Preprocesado para OCR de matrículas: el detector localiza la matrícula en la imagen y recorta la region para pasarla a un motor OCR independiente; su salida xyxy en pixeles facilita ese recorte directo.
- Control de acceso en aparcamientos: integrado en una camara fija, detecta la matrícula del vehículo que entra y activa el pipeline de reconocimiento; la variante INT8 de 3,3 MB permite desplegarlo en dispositivos de borde.
- Peajes y lectura automatica en carretera: como primer estadio de un sistema de lectura de matrículas, filtrando fotogramas sin matrícula antes de invocar un OCR mas costoso.
- Analisis forense o de videovigilancia offline: procesamiento por lotes de imagenes archivadas para localizar matrículas y priorizar la revision manual, dado su caracter experimental y su bajo coste computacional.
- Prototipado rapido en investigacion: servir de baseline reproducible (con verificacion SHA256) para comparar con otros detectores de matrículas en experimentos academicos.
- Aplicaciones moviles o embebidas: al ejecutarse en CPU con ONNX Runtime y un artefacto de pocos megabytes, puede integrarse en apps de movil o dispositivos ARM para tareas de deteccion local sin conexion.
- Validacion de pipelines de vision: usar el modelo como componente de prueba en un sistema mayor (por ejemplo, un servicio de gestion de flotas) antes de sustituirlo por un detector entrenado con mas datos y epocas.

## Benchmarks y rendimiento

El autor reporta una unica evaluacion sobre el subconjunto de validacion VRP de 320 imagenes, con la variante INT8, umbral de puntuacion > 0,05 e IoU >= 0,50:

| Metrica | Valor |
|---|---|
| Verdaderos positivos (TP) | 318 |
| Falsos positivos (FP) | 17 |
| Falsos negativos (FN) | 9 |
| Precision (TP / (TP + FP)) | ~0,949 |
| Recall (TP / (TP + FN)) | ~0,973 |

Estas cifras miden unicamente localizacion (no reconocimiento de caracteres) y no se comparan con otros modelos en la informacion disponible. No se han publicado resultados de benchmarks estandar (COCO, MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la configuracion documentada, que usa ONNX Runtime en CPU; en GPU, el artefacto INT8 (3,3 MB) y el FP32 (12,1 MB) son triviales de cargar.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100, H100) podria ejecutarlo, pero el modelo esta pensado para CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos de borde o moviles, dado el tamano del artefacto.
- Opciones de despliegue: ONNX Runtime (CPU, configurado con un hilo intra-op y uno inter-op); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- Latencia y throughput estimados: no disponibles; el autor indica que la latencia extremo a extremo no ha sido verificada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A modo orientativo estructural, se puede contrastar con otras variantes de la misma familia y con detectores genericos:

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vehicle Plate Detector (este modelo) | no disponible (YOLOv8n) | 320x320 fija | no aplica | AGPL-3.0 | Hugging Face, ONNX |
| YOLOv8n generico (Ultralytics) | ~3,2 M | variable | no aplica | AGPL-3.0 | GitHub / Ultralytics |
| YOLOv8s generico (Ultralytics) | ~11,2 M | variable | no aplica | AGPL-3.0 | GitHub / Ultralytics |
| Thai Plate Detector (proyecto origen) | no disponible | no disponible | no aplica | no disponible | GitHub |

Los datos de parametros de YOLOv8n y YOLOv8s corresponden a la familia base de Ultralytics y no a este fine-tuning concreto; no se han publicado comparativas de precision entre este modelo y alternativas en la informacion disponible.

## Limitaciones y advertencias

- Modelo marcado como experimental por el propio autor: la precision en produccion y la latencia extremo a extremo no han sido verificadas de forma independiente.
- Entrenamiento muy breve (tres epocas sobre 1.978 ejemplos), lo que limita la robustez y la generalizacion a dominios no vistos.
- La evaluacion reportada mide solo localizacion (cajas), no la lectura correcta de caracteres; no hay OCR integrado.
- El umbral de puntuacion usado en la evaluacion (> 0,05) es muy bajo y puede inflar los falsos positivos en escenarios reales.
- No distingue tipos ni paises de matrícula; solo detecta la clase generica "matrícula".
- No gestiona la rotacion EXIF: el llamador debe proporcionar la imagen ya orientada, lo que puede provocar fallos silenciosos si se omite.
- Entrada de tamano fijo 320x320: matrículas muy pequenas o imagenes de alta resolucion pueden requerir redimensionado que degrade la deteccion.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el codigo fuente derivado; revisar implicaciones antes de integrarlo en productos propietarios.
- Los materiales de terceros (datasets de Roboflow bajo CC BY 4.0) mantienen sus propias licencias y requisitos de atribucion.
- Riesgo de sesgo por la composicion del dataset de entrenamiento (predominio de matrículas tailandesas y del dataset de Augmented Startups), lo que puede reducir el rendimiento en otros formatos regionales.
- Repositorio sin descargas ni likes y sin datos de entrenamiento ni estado del optimizador: dificil de auditar o reproducir el entrenamiento.
- No debe usarse para decisiones automatizadas sin etiquetas independientes, tal como advierte el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imsobluu/vehicle-plate-detector
- Repositorio GitHub del proyecto: https://github.com/imsobluu/vehicle-plate-detector
- Proyecto origen Thai Plate Detector: https://github.com/imsobluu/thai-plate-detector
- Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Dataset Vehicle Registration Plates v1 (Augmented Startups, CC BY 4.0): https://universe.roboflow.com/augmented-startups/vehicle-registration-plates-trudk/dataset/1
- Dataset Thailand License Plates v1 (CMU, CC BY 4.0): https://universe.roboflow.com/cmu-tbqef/thailand-license-plates-uzyyl
- Licencia AGPL-3.0: https://huggingface.co/imsobluu/vehicle-plate-detector/blob/main/LICENSE
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

# imsobluu/cargo-area-detector

## Resumen

Cargo Area Detector es un detector de objetos de una sola clase desarrollado por el usuario imsobluu (sin organizacion corporativa identificada) y publicado en Hugging Face bajo el identificador imsobluu/cargo-area-detector. Su funcion es localizar regiones de carga de vehiculos en imagenes, devolviendo cajas xyxy en espacio de pixeles junto con puntuaciones de confianza. El modelo se distribuye en formato ONNX y esta pensado para ejecutarse con ONNX Runtime sobre CPU.

Tecnicamente deriva de Ultralytics YOLOv8n, un detector de la familia YOLO de escala "nano", adaptado mediante fine-tuning desde un checkpoint previo orientado a deteccion de matricula tailandesa (Thai Plate Detector). La entrada es un tensor Float32 en formato NCHW de dimensiones [1, 3, 256, 256], y se ofrecen dos exportaciones: una cuantizada a int8 (3.307.005 bytes) y otra en fp32 (12.097.694 bytes). El autor lo marca explicitamente como experimental y candidato para evaluacion offline.

Su relevancia actual es limitada: se trata de un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, sin datos de benchmarks publicos y con la precision en produccion y la latencia extremo a extremo declaradas como no verificadas por el propio autor. Resulta util como ejemplo de pipeline de adaptacion y cuantizacion estatica sobre YOLOv8n, no como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (Ultralytics), detector de una sola clase |
| Parametros totales | no disponible (pesos exportados: 12.097.694 bytes en fp32; 3.307.005 bytes en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | int8 (estatica, exportacion por defecto) y fp32 |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional de deteccion de objetos YOLOv8n, la variante mas pequena de la familia YOLOv8 de Ultralytics, configurada para una unica clase (region de carga). El modelo parte de un checkpoint denominado VRP (Vehicle Registration Plates) y se adapto durante seis epocas sobre 1.457 ejemplos con etiquetas filtradas ("screened labels"). Tras el fine-tuning se aplico cuantizacion estatica INT8, que es la exportacion por defecto del repositorio. El checkpoint base se entreno originalmente con el dataset Vehicle Registration Plates v1 de Augmented Startups (Roboflow), bajo licencia CC BY 4.0.

La entrada es Float32 NCHW [1, 3, 256, 256]; el autor indica que el llamante debe aportar pixeles ya orientados correctamente, ya que la rotacion EXIF no se gestiona internamente. El runtime de referencia es ONNX Runtime en CPU con un hilo intra-op y un hilo inter-op. El repositorio incluye un resumen de entrenamiento y los artefactos de inferencia, pero no los datos de entrenamiento ni el estado del optimizador. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, logicas por otra parte en un detector convolucional.

## Capacidades

- Deteccion de objetos de una sola clase: localiza regiones de carga de vehiculos y devuelve cajas xyxy en espacio de pixeles con puntuaciones de confianza.
- Inferencia en CPU mediante ONNX Runtime, sin dependencia de GPU.
- Exportacion cuantizada int8 para reducir huella (aproximadamente 3,3 MB frente a 12,1 MB en fp32).
- Entrada de imagen fija a 256x256 pixeles en formato Float32 NCHW.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento, vision generativa, audio ni otras capacidades especiales.
- El propio autor advierte que la deteccion de region por si sola no permite establecer la presencia de un paquete.

## Casos de uso

- Preprocesado en pipelines de vision industrial: usar el detector como etapa de localizacion de la zona de carga antes de un segundo modelo (por ejemplo, un clasificador de presencia de paquete), aprovechando su salida de cajas xyxy como region de interes.
- Evaluacion offline de modelos de deteccion: servir como candidato experimental en un banco de pruebas para comparar variantes int8 y fp32 en terminos de precision y latencia antes de adoptar un detector en un sistema mayor.
- Prototipado rapido en entornos sin GPU: al ejecutarse con ONNX Runtime en CPU y ocupar apenas unos megabytes, permite integrar deteccion de regiones en portatiles o entornos de CI sin aceleradores.
- Filtrado previo en sistemas de conteo o registro de vehiculos: la deteccion de la region de carga puede emplearse para recortar la zona relevante y reducir el coste computacional de etapas posteriores de analisis.
- Docencia y reproduccion de pipelines de cuantizacion: el repositorio documenta el flujo de fine-tuning y cuantizacion estatica INT8, util como ejemplo didactico de adaptacion de YOLOv8n a una clase nueva.
- Verificacion de integridad de artefactos: el repositorio incluye un fichero SHA256SUMS y un script de inferencia, lo que facilita su uso en pruebas de reproducibilidad y validacion de despliegues ONNX.
- Base para un detector de matricula o region ampliado: al derivar de Thai Plate Detector, puede servir de punto de partida para reentrenar sobre un dataset propio de regiones de carga con etiquetas independientes.

## Benchmarks y rendimiento

El unico dato de evaluacion disponible en la informacion proporcionada es el holdout de desarrollo agrupado del propio autor, con 371 imagenes, umbral de confianza mayor que 0,25 e IoU mayor o igual que 0,50, sobre la variante INT8:

| Metrica | Valor |
|---|---|
| Conjunto de evaluacion | Holdout de desarrollo agrupado, 371 imagenes |
| Variante evaluada | INT8, score > 0,25, IoU >= 0,50 |
| Verdaderos positivos (TP) | 291 |
| Falsos positivos (FP) | 64 |
| Falsos negativos (FN) | 10 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, COCO mAP u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la configuracion de referencia, que se ejecuta en CPU con ONNX Runtime.
- Huella en disco: aproximadamente 3,3 MB para la variante int8 y 12,1 MB para la variante fp32.
- GPU recomendadas: no disponibles; el autor no documenta ejecucion en GPU. Cualquier GPU compatible con ONNX Runtime (CUDA o TensorRT) podria ejecutar el modelo, pero no se han publicado cifras.
- Cabe en cualquier GPU de consumo e incluso en CPU modesta: el modelo es de escala nano y entrada de 256x256.
- Opciones de despliegue: ONNX Runtime (CPU, configuracion documentada con un hilo intra-op y un hilo inter-op); otros runtimes compatibles con ONNX no estan documentados por el autor.
- Latencia y throughput estimados: no disponibles; el autor declara que la latencia extremo a extremo permanece sin verificar.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas evaluadas en la misma informacion, por lo que la comparacion cuantitativa no esta disponible. A modo orientativo, se comparan caracteristicas estructurales con otras variantes de la familia YOLOv8, si bien no se han publicado metricas de este detector frente a ellas:

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cargo Area Detector (YOLOv8n adaptado) | no disponible (12,1 MB fp32) | Imagen 256x256 | AGPL-3.0 | Hugging Face, ONNX |
| YOLOv8n original (Ultralytics) | no disponible en esta ficha | Imagen configurable | AGPL-3.0 | Repositorio Ultralytics |
| Thai Plate Detector (origen de los pesos) | no disponible en esta ficha | no disponible | no disponible en esta ficha | GitHub imsobluu |

## Limitaciones y advertencias

- Estado experimental: el autor lo etiqueta como candidato para evaluacion offline; la precision en produccion y la latencia extremo a extremo no estan verificadas.
- Volumen de entrenamiento reducido: solo seis epocas sobre 1.457 ejemplos, lo que limita la generalizacion.
- Rendimiento modesto en el holdout propio: 64 falsos positivos frente a 291 verdaderos positivos y 10 falsos negativos, con umbral de confianza 0,25 e IoU 0,50.
- La deteccion de region no equivale a presencia de paquete: el autor advierte explicitamente que no debe usarse para decisiones automaticas sin etiquetas independientes.
- Entrada rigida de 256x256 y gestion manual de la rotacion EXIF: el llamante debe aportar pixeles ya orientados.
- Sin datos de sesgos conocidos ni de robustez ante dominios distintos al de entrenamiento; no disponibles.
- Restriccion de licencia: AGPL-3.0 implica obligaciones de copyleft fuerte, incluida la publicacion del codigo fuente de modificaciones y, en el caso de uso en red, de la obra derivada; conviene revisar su compatibilidad con el producto antes de un uso comercial.
- Materiales de terceros: los pesos base derivan de un dataset CC BY 4.0 y del proyecto Ultralytics bajo AGPL-3.0; se deben respetar sus condiciones.
- Ausencia de datos de entrenamiento y estado del optimizador en el repositorio, lo que dificulta la reproducibilidad completa.
- Sin soporte documentado de GPU ni de otros runtimes distintos de ONNX Runtime en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imsobluu/cargo-area-detector
- Repositorio GitHub del proyecto: https://github.com/imsobluu/cargo-area-detector
- Thai Plate Detector (origen de los pesos adaptados): https://github.com/imsobluu/thai-plate-detector
- Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Dataset Vehicle Registration Plates v1 (Augmented Startups, Roboflow): https://universe.roboflow.com/augmented-startups/vehicle-registration-plates-trudk/dataset/1
- Licencia CC BY 4.0 del dataset base: https://creativecommons.org/licenses/by/4.0/
- Licencia AGPL-3.0 del modelo: https://huggingface.co/imsobluu/cargo-area-detector/blob/main/LICENSE

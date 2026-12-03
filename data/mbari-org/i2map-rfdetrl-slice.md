# MBARI-org/i2MAP-rfdetrl-slice

## Resumen

i2MAP-rfdetrl-slice es un detector de objetos basado en la arquitectura RF-DETR en su variante Large, entrenado por el Monterey Bay Aquarium Research Institute (MBARI) sobre imagenes del programa i2MAP (imaging to MAP). El modelo esta disenado para detectar objetos genericos en imagenes submarinas capturadas por vehiculos autonomos subacuaticos (AUV) en trayectorias de transecto, y se ha concebido explicitamente para su uso en modo de inferencia por teselas (sliced inference), por ejemplo mediante la libreria SAHI.

El modelo resuelve un problema concreto de vision submarina: las imagenes de AUV de alta resolucion contienen objetos de pequeno tamano y gran variabilidad, por lo que un detector de un solo paso sobre la imagen completa pierde recision. Al emplearse como primera etapa de un pipeline de dos fases (detectar y luego clasificar), el modelo localiza regiones candidatas que posteriormente pueden procesarse con un clasificador especializado. Su entrenamiento abarca 21.594 imagenes positivas con 37.262 cajas anotadas y 5.398 imagenes negativas, distribuidas en 73 inmersiones i2MAP realizadas entre 2016 y 2023 en la bahia de Monterey, California, a profundidades de entre 100 y 1.000 metros.

Se publica bajo licencia Apache 2.0, con pesos en formato ONNX y checkpoints PyTorch (`.pth`), y una unica clase de deteccion (`object`). Es relevante para la comunidad de vision submarina y para pipelines de procesamiento automatizado de grandes volumenes de imagen cientifica, donde el coste computacional y la capacidad de ejecutar inferencia sobre teselas son factores criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Large (transformer detector, variante Large) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX y checkpoints PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`rfdetrl-20161128.onnx`) y PyTorch (`.pth`) |
| Clases | 1 (`object`) |
| Epocas de entrenamiento | 30 |
| Tamano del repositorio | 0,4 GB |
| Tarea (pipeline) | object-detection |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos basado en transformer (familia DETR, con el prefijo "rf" asociado a Roboflow) que combina un backbone de extraccion de caracteristicas con un decoder transformer para la prediccion de cajas y clases. La variante Large emplea un backbone de mayor capacidad que las variantes Small y Medium, lo que se traduce en mayor precision a costa de mas computo. El modelo se entrena durante 30 epocas y produce una unica clase de salida (`object`), lo que lo convierte en un detector de proposito general para la primera etapa de un pipeline de dos fases.

Los datos de entrenamiento provienen de imagenes i2MAP de MBARI: 21.594 imagenes positivas con 37.262 cajas anotadas y 5.398 imagenes negativas, procedentes de 73 inmersiones entre 2016 y 2023 en la bahia de Monterey, a profundidades de 100 a 1.000 metros. El conjunto de datos no se publica porque contiene material no publico. El modelo se ha disenado para inferencia por teselas (por ejemplo, con SAHI) sobre imagenes de AUV de alta resolucion en movimiento, de modo que se aplica sobre recortes de 704 x 704 pixeles con un 20 % de solapamiento. No se documentan en la informacion disponible detalles sobre el dataset de preentrenamiento del backbone, el uso de RLHF/DPO (no aplica a un detector) ni innovaciones adicionales de decodificacion especulativa.

## Capacidades

- Deteccion de objetos genericos en imagenes submarinas de AUV (una unica clase: `object`).
- Inferencia por teselas (sliced inference) compatible con SAHI, pensada para imagenes de alta resolucion.
- Funciona como primera etapa de un pipeline de dos fases (detectar y luego clasificar).
- Exportacion a ONNX para despliegue en entornos con runtime ONNX.
- Checkpoints PyTorch para uso con el backend RF-DETR de SAHI.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision multimodal, audio ni otras capacidades generativas.

## Casos de uso

- Procesamiento por lotes de imagenes de AUV de alta resolucion: el modelo se aplica sobre teselas de 704 x 704 con 20 % de solapamiento mediante SAHI, lo que permite localizar objetos pequenos que se perderian en una inferencia sobre la imagen completa.
- Primera etapa de un pipeline detectar-clasificar: el detector propone regiones candidatas que despues se recortan y se pasan a un clasificador especializado, reduciendo el coste de la clasificacion al limitarla a las regiones de interes.
- Analisis de transectos de AUV en campanas oceanograficas: al estar entrenado sobre 73 inmersiones i2MAP en la bahia de Monterey, es adecuado para censar objetos en imagenes de transecto de profundidad media (100-1.000 m).
- Preetiquetado asistido para anotacion cientifica: las detecciones sirven como propuestas iniciales que los anotadores revisan, acelerando la construccion de nuevos conjuntos de datos submarinos.
- Despliegue en entornos con ONNX Runtime: la exportacion ONNX permite ejecutar la inferencia en infraestructura heterogenea (CPU o GPU) sin depender de PyTorch.
- Control de calidad y deteccion de artefactos en imagenes de AUV: el modelo puede marcar regiones anomalas o de interes antes de un analisis manual, priorizando la revision humana.
- Investigacion en vision submarina: sirve como linea base reproducible (licencia Apache 2.0) para comparar detectores en tareas de imagenes de aguas profundas.

## Benchmarks y rendimiento

Metricas de validacion publicadas en la model card (mejor checkpoint):

| Metrica | Valor |
|---|---|
| val/F1 | 0,7609 |
| val/mAP_50 | 0,8145 |
| val/mAP_50_95 | 0,5049 |
| val/mAP_75 | 0,5569 |
| val/precision | 0,7841 |
| val/recall | 0,7649 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del tamano del backbone Large y del tamano de tesela (704 x 704), pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible; la model card solo menciona `device="cuda:0"` o `"cpu"` en el ejemplo de SAHI.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el checkpoint PyTorch y el ONNX podrian ejecutarse en GPU de consumo, pero no se aportan requisitos minimos.
- Opciones de despliegue: SAHI con backend RF-DETR (`model_type="roboflow"`, `model="RFDETRLarge"`), ONNX Runtime para el archivo `rfdetrl-20161128.onnx`, y PyTorch para los checkpoints `.pth`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros detectores comparables en la informacion proporcionada (ni resultados de benchmarks cruzados ni especificaciones de alternativas como RF-DETR Small/Medium, YOLO u otros detectores DETR). Por tanto, la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| i2MAP-rfdetrl-slice | no disponible | no aplica | mAP_50 0,8145 (validacion propia) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con imagenes i2MAP de la bahia de Monterey (100-1.000 m de profundidad); el rendimiento fuera de esa distribucion (otras regiones, profundidades o condiciones de iluminacion) no esta validado.
- Una sola clase (`object`): no distingue categorias; requiere una segunda etapa de clasificacion para identificar que es cada deteccion.
- Disenado para inferencia por teselas; usarlo sobre la imagen completa puede degradar notablemente la precision en objetos pequenos.
- El conjunto de entrenamiento no se publica por contener datos no publicos, lo que limita la reproducibilidad y la auditoria del modelo.
- Riesgo de falsos positivos y negativos inherente a un detector con F1 de validacion de 0,7609 y recall de 0,7649; en produccion conviene fijar umbrales de confianza y validar sobre datos propios.
- No se documentan sesgos especificos, pero al ser un detector de una unica clase y de un dominio muy concreto, su comportamiento esta fuertemente condicionado por el dominio.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar el cumplimiento en despliegues de produccion.
- No apto para tareas de lenguaje, razonamiento, agentes ni generacion; es exclusivamente un detector de objetos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MBARI-org/i2MAP-rfdetrl-slice
- Programa i2MAP de MBARI: https://www.mbari.org/technology/i2map/
- SAHI (Slicing Aided Hyper Inference): no se proporciona URL en la informacion disponible
- RF-DETR (Roboflow): no se proporciona URL en la informacion disponible

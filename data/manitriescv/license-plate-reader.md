# manitriesCV/License-Plate-Reader

## Resumen

License-Plate-Reader es un modelo de deteccion de objetos basado en YOLOv8n, desarrollado por el usuario manitriesCV y publicado en Hugging Face bajo licencia MIT. Su proposito es localizar matriculas de vehiculos en imagenes y, segun la model card, devolver el numero de matricula contenido en la imagen. El modelo parte de los pesos preentrenados de YOLOv8n (la variante "nano" de la familia Ultralytics) y se ha ajustado sobre un conjunto de datos de matriculas alemanas.

La relevancia del modelo es practica y acotada: se trata de un detector ligero, entrenado con solo 600 imagenes y 39 epocas, pensado para prototipos, demos o pipelines de vision por computador de bajo coste. No es un modelo de lenguaje ni un sistema OCR completo; la deteccion de la region de la matricula es su funcion principal, y cualquier lectura del texto depende de componentes adicionales no incluidos en el repositorio.

El modelo esta etiquetado para ingles, ocupa un espacio de repositorio practicamente nulo (0.0 GB segun Hugging Face) y acumula 119 descargas y 1 "like" en el momento de la consulta. Es, por tanto, un artefacto pequeno y de nicho, adecuado para integraciones rapidas con la libreria Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (CNN de deteccion de objetos, familia Ultralytics) |
| Parametros totales | no disponible (YOLOv8n ronda los 3,2 M de parametros, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (formato nativo de Ultralytics, habitualmente FP32/FP16 y exportable a ONNX/TensorRT) |
| Idiomas soportados | en (etiqueta declarada; el modelo procesa imagenes, no texto) |
| Licencia | MIT |
| Formato de pesos | pesos Ultralytics `.pt` (referenciados como `best.pt` en la model card) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv8n, una red neuronal convolucional de una sola etapa disenada para deteccion de objetos en tiempo real. YOLOv8 combina un backbone CSPDarknet con un cuello PAN-FPN y una cabeza de deteccion desacoplada; la variante "n" es la mas pequena de la familia y prioriza velocidad y bajo consumo de recursos frente a precision en escenarios complejos.

El ajuste fino se realizo sobre el dataset "german-license-plates", compuesto por 600 imagenes, durante 39 epocas, partiendo de los pesos preentrenados de YOLOv8n. La model card no detalla la composicion exacta del dataset, la resolucion de entrada, el optimizador, la tasa de aprendizaje ni si se aplicaron tecnicas de aumento de datos. Tampoco se menciona el uso de RLHF, DPO ni innovaciones tecnicas adicionales, algo esperable en un detector convolucional de este tipo.

## Capacidades

- Deteccion de matriculas de vehiculos en imagenes, devolviendo las cajas delimitadoras correspondientes.
- Salida del numero de matricula segun la model card, aunque el repositorio no documenta el componente OCR que realiza la lectura del texto.
- Integracion directa con la libreria Ultralytics mediante la API `YOLO("best.pt")`.
- Inferencia sobre imagenes individuales con guardado de resultados (`save=True`).
- Etiquetado para ingles, aunque al operar sobre imagenes el idioma no condiciona la inferencia.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision multimodal generativa, audio ni modo "thinking".

## Casos de uso

- Control de acceso en parkings: el modelo puede localizar la matricula de un vehiculo en la imagen de una camara de entrada y pasar la region detectada a un OCR externo para validar el acceso. Su ligereza permite ejecutarlo en dispositivos de borde.
- Prototipos de aparcamiento inteligente: integrado en un pipeline con Ultralytics, permite identificar rapidamente la posicion de la matricula en capturas de camaras fijas para su posterior lectura.
- Demos y pruebas de concepto: el modelo incluye una demo publica en Streamlit, lo que facilita validar el comportamiento antes de invertir en un sistema en produccion.
- Preprocesado para pipelines OCR: al recortar la region de la matricula, reduce el area que debe procesar un motor OCR como Tesseract o EasyOCR, mejorando la relacion senal-ruido del texto.
- Analisis de imagenes en movilidad y trafico: util para experimentar con deteccion de matriculas en fotografias de vehiculos en entornos controlados y con buena iluminacion.
- Educacion y experimentacion: sirve como ejemplo practico de ajuste fino de YOLOv8 sobre un dataset propio, util en cursos de vision por computador o talleres de Ultralytics.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor:

| Metrica | Valor |
|---|---|
| mAP50 | 0.99246 |
| mAP50-95 | 0.68575 |
| Precision | 0.97529 |
| Recall | 0.97071 |

No se han publicado comparaciones con otros modelos en la informacion disponible. Conviene interpretar estas cifras con cautela: proceden de un dataset de solo 600 imagenes y no se especifica el conjunto de validacion ni el split empleado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; YOLOv8n es un modelo de pocos millones de parametros que cabe holgadamente en GPUs de gama baja y en CPU.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM es suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo (GTX 1050 en adelante, RTX 2050/3050/4050/4060, etc.) e incluso en dispositivos de borde tipo Raspberry Pi o Jetson.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics; tambien puede servirse con FastAPI o Streamlit como en la demo del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica, YOLOv8n suele procesar decenas de imagenes por segundo en GPU de consumo, pero no se aporta medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| License-Plate-Reader (este) | no disponible (YOLOv8n) | no aplica | mAP50 0.992, mAP50-95 0.686 | MIT | Hugging Face |
| YOLOv8n preentrenado (COCO) | ~3,2 M (dato externo, no confirmado) | no aplica | mAP50-95 ~37 en COCO (referencia externa) | AGPL-3.0 (Ultralytics) | Ultralytics |
| YOLOv8s / YOLOv8m | mayor que YOLOv8n | no aplica | mayor precision, menor velocidad | AGPL-3.0 (Ultralytics) | Ultralytics |

No se dispone de datos de benchmarks de modelos alternativos especificos de deteccion de matriculas en la informacion proporcionada; la comparativa con la familia YOLOv8 se ofrece como referencia de categoria.

## Limitaciones y advertencias

- El modelo funciona mejor con buena iluminacion e imagenes de resolucion media o alta; puede fallar con formatos de matricula poco habituales, rotaciones extremas o imagenes de baja calidad, segun reconoce el autor.
- Entrenado con solo 600 imagenes de matriculas alemanas: la generalizacion a otros paises, formatos o condiciones de captura es limitada y no esta validada.
- La model card afirma que devuelve el numero de matricula, pero el repositorio no documenta el componente OCR; en la practica, la lectura del texto requerira un motor adicional.
- Riesgo de falsos positivos y negativos en escenarios con oclusiones, reflejos o matriculas parcialmente visibles.
- Posibles sesgos derivados del dataset de entrenamiento (iluminacion, angulos, tipos de vehiculo y formato aleman).
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de Ultralytics para los pesos base, que se distribuyen bajo AGPL-3.0 en su version original.
- El modelo no incluye garantias de precision en produccion; se recomienda validarlo con datos propios antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/manitriesCV/License-Plate-Reader
- Demo en vivo (Streamlit): https://license-plate-reader-4s5i7djwdykuq42yxieqmz.streamlit.app
- Ultralytics (libreria y documentacion): https://docs.ultralytics.com
- Repositorio Ultralytics en GitHub: https://github.com/ultralytics/ultralytics

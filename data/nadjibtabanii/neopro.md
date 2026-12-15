# nadjibtabanii/neopro

## Resumen

NeoPro es un modelo de deteccion de objetos basado en YOLO11s, entrenado por el usuario nadjibtabanii para la identificacion de tornillos (screws). Se distribuye a traves de Hugging Face bajo la libreria Ultralytics y el pipeline object-detection, con pesos en formato PyTorch (.pt) y exportaciones a ONNX, TFLite (FP32 e INT8) y NCNN. El repositorio ocupa 4,9 GB e incluye checkpoints, metricas, configuracion de entrenamiento y un script de inferencia de ejemplo.

El modelo se entreno durante 50 epocas sobre una GPU Tesla T4 con un tamano de imagen de 800 px, partiendo del checkpoint yolo11s.pt. Los resultados reportados en validacion son muy altos: precision 0,9857, recall 0,9945, mAP50 0,9969 y mAP50-95 0,9795. En el conjunto de test final se obtienen precision 0,9944, recall 0,9931, mAP50 0,9957 y mAP50-95 0,9830, con una robustez notable frente a variaciones de color (mAP50 de 0,9841 en escala de grises y 0,9950 con canales invertidos).

Su relevancia es acotada: se trata de un modelo de nicho para inspeccion visual de tornillos, no un modelo de lenguaje. La licencia AGPL-3.0 de Ultralytics y el origen de los datos de entrenamiento (iFixit, CC BY-NC-SA 3.0) restringen su uso comercial sin licencia Enterprise.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics, red convolucional de deteccion de objetos en una etapa) |
| Parametros totales | no disponible (checkpoint base yolo11s.pt) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; tamano de entrada imgsz=800) |
| Tipos de cuantizacion | FP32 (PyTorch/ONNX/TFLite), INT8 (TFLite) |
| Idiomas soportados | no aplica (deteccion de objetos, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (codigo y pesos Ultralytics); datos de entrenamiento CC BY-NC-SA 3.0 |
| Formato de pesos | PyTorch (.pt), ONNX, TFLite (FP32 e INT8), NCNN |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11s de Ultralytics, una red convolucional de deteccion de objetos en una sola etapa con cabeza de prediccion anclaje-libre. Se parte del checkpoint preentrenado yolo11s.pt y se ajusta durante 50 epocas con imagenes de 800 px sobre una Tesla T4. El conjunto de datos es `nadjibtabanii/nneo` (firma `8bc6c6c7df1b`), derivado de datos de iFixit bajo licencia CC BY-NC-SA 3.0, centrado en la deteccion de tornillos.

El autor reporta evaluaciones adicionales de robustez al color: el modelo mantiene un mAP50 de 0,9841 sobre imagenes en escala de grises y de 0,9950 al invertir canales (rojo a azul), lo que sugiere que la deteccion no depende criticamente del color del tornillo. Se sugiere un umbral de confianza de 0,855 para inferencia. No se detalla en la informacion disponible si hubo aumentos de datos, tecnicas de regularizacion o ajuste fino de hiperparametros mas alla de los valores por defecto de Ultralytics.

## Capacidades

- Deteccion de objetos de la clase tornillo (screws) en imagenes.
- Localizacion con cajas delimitadoras y puntuaciones de confianza.
- Inferencia en multiples formatos: PyTorch, ONNX, TFLite (FP32 e INT8) y NCNN.
- Ejecucion en dispositivos de borde gracias a las exportaciones TFLite y NCNN.
- Robustez frente a variaciones de color (escala de grises y canales invertidos).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Inspeccion visual en linea de produccion: el modelo detecta tornillos en imagenes de camara industrial con mAP50-95 de 0,9830 en test, adecuado para control de calidad automatizado en cadenas de montaje.
- Inventario y conteo de tornillos: con recall de 0,9931, permite contar piezas en bandejas o contenedores mediante inferencia por lotes sobre imagenes fijas.
- Clasificacion de piezas en almacenes: integrado en pipelines de vision con ONNX Runtime o NCNN para separar tornillos de otros componentes en fotos de inventario.
- Despliegue en dispositivos de borde: las exportaciones TFLite INT8 y NCNN permiten ejecutar la deteccion en Raspberry Pi, moviles o microcontroladores con NPU, sin depender de GPU.
- Asistencia en reparacion y desmontaje: el modelo puede localizar tornillos en fotografias de equipos (origen de datos iFixit) para guiar procesos de desmontaje documentados.
- Automatizacion de catalogacion de repuestos: procesar lotes de imagenes de piezas para etiquetar tornillos y alimentar bases de datos de recambios.
- Prototipado rapido en investigacion: el ejemplo `final/inference_example.py` y los formatos exportados facilitan pruebas de concepto en entornos academicos no comerciales.

## Benchmarks y rendimiento

| Metrica | Validacion (ultima epoca) | Test final |
|---|---|---|
| Precision | 0,9857 | 0,9944 |
| Recall | 0,9945 | 0,9931 |
| mAP50 | 0,9969 | 0,9957 |
| mAP50-95 | 0,9795 | 0,9830 |

| Variante de robustez (test mAP50) | Valor |
|---|---|
| Color original | 0,9957 |
| Escala de grises | 0,9841 |
| Canales invertidos (rojo a azul) | 0,9950 |

Umbral de confianza sugerido: 0,855. No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- Entrenamiento realizado en una GPU Tesla T4 (16 GB VRAM) con imgsz=800 y 50 epocas.
- Inferencia en PyTorch: cabe en GPU consumer con 4-8 GB VRAM para YOLO11s a 800 px; tambien ejecutable en CPU con latencia mayor.
- Inferencia en ONNX Runtime: apta para CPU y GPU consumer (RTX 3060, RTX 4090, etc.).
- Inferencia en TFLite INT8 y NCNN: disenada para dispositivos de borde (Raspberry Pi, moviles, NPU).
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, TensorFlow Lite / LiteRT, NCNN; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un detector de objetos).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeoPro (este modelo) | YOLO11s | no disponible | imgsz=800 | AGPL-3.0 + datos CC BY-NC-SA 3.0 | Hugging Face (nadjibtabanii/neopro) |
| YOLO11s preentrenado (Ultralytics) | YOLO11s | no disponible | configurable (por defecto 640) | AGPL-3.0 / Enterprise | Ultralytics y Hugging Face |
| YOLOv8s (Ultralytics) | YOLOv8s | no disponible | configurable | AGPL-3.0 / Enterprise | Ultralytics y Hugging Face |

No se dispone de benchmarks comparativos publicados frente a estos u otros detectores en la informacion proporcionada. La diferencia principal de NeoPro es el ajuste especifico a la clase tornillo con metricas de validacion y test reportadas.

## Limitaciones y advertencias

- Entrenado exclusivamente para la clase tornillo; no generaliza a otras clases de objetos.
- Los datos de entrenamiento provienen de iFixit bajo CC BY-NC-SA 3.0, lo que restringe el uso a fines no comerciales salvo acuerdo adicional.
- Los pesos y el codigo Ultralytics estan bajo AGPL-3.0; el uso comercial requiere licencia Enterprise de Ultralytics.
- Riesgo de sobreajuste al dominio de las imagenes de iFixit: el rendimiento en fotografias de tornillos con condiciones de iluminacion, fondo o angulos muy distintos no esta verificado.
- No se reportan sesgos especificos ni evaluaciones de alucinacion (no aplica a un detector, pero si el riesgo de falsos positivos y falsos negativos).
- El umbral de confianza sugerido (0,855) es una recomendacion del autor; en produccion conviene recalibrarlo segun el coste de errores.
- El repositorio ocupa 4,9 GB, lo que puede ser excesivo para despliegues ligeros si solo se necesita un formato exportado.
- No hay informacion sobre el numero de imagenes del dataset ni sobre la distribucion de clases.

## Enlaces

- Hugging Face: https://huggingface.co/nadjibtabanii/neopro
- Dataset referenciado: `nadjibtabanii/nneo` (firma `8bc6c6c7df1b`, en Hugging Face)
- Documentacion de Ultralytics YOLO11: no disponible en la informacion proporcionada
- Paper de YOLO11: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada

# arianaanna/parking-vehicle-orientation

## Resumen

`arianaanna/parking-vehicle-orientation` es un detector de objetos de dos clases basado en YOLO26, desarrollado por el usuario arianaanna y publicado en Hugging Face, que determina si cada vehículo presente en una imagen de vigilancia de aparcamiento muestra su parte delantera (`front`) o trasera (`rear`) hacia la cámara. El modelo devuelve la caja delimitadora del vehículo completo junto con la etiqueta de orientación, y se distribuye en dos variantes de distinto tamaño: `yolo26n` (unos 5,4 MB en pesos PyTorch, 9,6 MB en ONNX) y `yolo26s` (unos 20,3 MB).

El problema que resuelve es la clasificación de orientación en escenas de parking con cámaras fijas, un paso previo habitual en tareas de control de accesos, análisis de flujo de vehículos o verificación de matrículas. La relevancia actual radica en que ofrece un modelo pequeño, con licencia AGPL-3.0 y métricas publicadas sobre un conjunto de validación propio, entrenado con 140 imágenes de 14 cámaras de un mismo aparcamiento y con una separación temporal de los datos para evitar fuga entre fotogramas adyacentes.

No se trata de un modelo de lenguaje ni de un modelo multimodal generativo: es un detector puramente visual, por lo que las secciones de arquitectura, capacidades y benchmarks se centran en visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (familia Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible (no se publican recuentos de parametros; se indica el tamano de los pesos: 5,4 MB en `yolo26n` y 20,3 MB en `yolo26s`) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; tamano de entrada recomendado `imgsz=960`) |
| Tipos de cuantizacion | no disponible (se distribuye en PyTorch `.pt` y exportacion ONNX en FP32/FP16 sin detallar; no se documentan variantes INT8) |
| Idiomas soportados | zh, en (solo aplica a la documentacion; las clases son `front` y `rear`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) y `.onnx` (solo para `yolo26n`, entrada 960x960) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26 de Ultralytics, una arquitectura de deteccion de una etapa que predice cajas y clases en un unico pase hacia delante. Se entrenaron dos variantes partiendo de los pesos preentrenados `yolo26n.pt` y `yolo26s.pt`, con las mismas hiperparametros: 100 epocas, batch 16, paciencia 30, optimizador automatico, tasa de aprendizaje inicial 0,01, `close_mosaic` 10, semilla 0, precision mixta (AMP) y tamano de entrada 960x960. El entrenamiento se realizo con Ultralytics 8.4.161 sobre una NVIDIA RTX 3090.

El conjunto de datos consta de 140 imagenes de 1920x1080 procedentes de 14 camaras fijas de un mismo aparcamiento, con 898 cajas anotadas en total (558 de clase `front` y 340 de clase `rear`). La particion es temporal: 112 imagenes y 722 cajas para entrenamiento (primeros 8 dias de cada camara) y 28 imagenes y 176 cajas para validacion (ultimos 2 dias), lo que evita la fuga entre fotogramas contiguos. No se documenta el uso de tecnicas de refuerzo como RLHF ni DPO, algo ajeno a un detector visual. No se incluyen imagenes, videos ni anotaciones en el repositorio por motivos de privacidad; solo se publican curvas agregadas y matrices de confusion en la carpeta `metrics/`.

## Capacidades

- Deteccion de objetos de dos clases: `0 = front` (parte delantera visible) y `1 = rear` (parte trasera visible).
- Devuelve la caja delimitadora del vehiculo completo, no un recorte de la parte delantera o trasera.
- Inferencia sobre imagenes individuales y lotes mediante la libreria Ultralytics, tanto en Python como por linea de comandos.
- Exportacion a ONNX (disponible para `yolo26n`, entrada 960x960) para ejecucion con onnxruntime u otros motores compatibles.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje; es exclusivamente un modelo de vision.
- No incorpora modo de razonamiento, audio ni otras modalidades.

## Casos de uso

- Control de accesos en aparcamientos: el detector permite identificar si un vehiculo entra de frente o de espaldas a la camara, informacion util para decidir si se ha situado en el sentido correcto de la via o para activar barreras y sistemas de registro.
- Analisis de flujo y ocupacion: combinando la orientacion con la posicion en la escena se puede estimar la direccion de circulacion en pasillos y detectar maniobras en contra del sentido permitido.
- Verificacion previa al reconocimiento de matricula: al conocer si el vehiculo muestra su parte trasera, se puede seleccionar la camara o el recorte adecuado para el OCR de la matricula, que suele estar en la parte posterior en muchos paises.
- Auditoria de plazas de aparcamiento: en parkings con plazas en bateria, la orientacion ayuda a comprobar si los vehiculos estan estacionados correctamente o si invaden carriles.
- Integracion con el modelo complementario de tipo de vehiculo (`arianaanna/parking-vehicle-type`): ejecutando ambos detectores por separado y emparejando cajas por IoU (umbral recomendado >= 0,5) se obtiene simultaneamente el tipo (coche, camion, furgoneta) y la orientacion.
- Monitorizacion en tiempo real en el borde: con la variante `yolo26n` y la exportacion ONNX, el modelo puede ejecutarse a unos 7 ms por imagen en una RTX 3090 (unos 140 FPS), lo que permite procesar varias camaras a la vez en un servidor modesto.
- Filtrado de eventos en sistemas de videovigilancia: la orientacion sirve como condicion previa para descartar falsos positivos en alertas de entrada o salida, reduciendo el numero de eventos que llegan a un operador humano.

## Benchmarks y rendimiento

Metricas publicadas por el autor sobre el conjunto de validacion (28 imagenes, 176 cajas):

| Variante | Mejor epoca | Precision | Recall | mAP50 | mAP50-95 | Epoca 100 (mAP50 / mAP50-95) |
|---|---|---|---|---|---|---|
| `yolo26n` | 85 | 0,938 | 0,937 | 0,958 | 0,890 | 0,937 / 0,868 |
| `yolo26s` | 82 | 0,915 | 0,896 | 0,957 | 0,895 | 0,946 / 0,875 |

Desglose por clase de `yolo26n` (revalidacion con los pesos subidos, RTX 3090, `imgsz=960`, Ultralytics 8.4.161):

| Clase | Instancias | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| all | 176 | 0,938 | 0,937 | 0,959 | 0,890 |
| front | 120 | 0,962 | 0,933 | 0,976 | 0,917 |
| rear | 56 | 0,913 | 0,940 | 0,941 | 0,863 |

Velocidad medida para `yolo26n` en RTX 3090 con `imgsz=960`: 2,5 ms de preprocesado, 3,5 ms de inferencia y 1,0 ms de postprocesado, aproximadamente 7 ms por imagen (unos 140 FPS). No se publica la velocidad de `yolo26s`. No hay comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los pesos (5,4 MB en `yolo26n`, 20,3 MB en `yolo26s`) y el tamano de entrada 960x960, el consumo es bajo y cabe en cualquier GPU con al menos 2-4 GB de VRAM.
- GPU recomendadas: el autor valida sobre NVIDIA RTX 3090; variantes como A100, H100, RTX 4090 o RTX 3060 son igualmente validas para inferencia.
- Cabe en GPU de consumo: si, en cualquier GPU moderna con 4 GB o mas de VRAM; tambien es viable en CPU para procesamiento por lotes no critico en latencia.
- Opciones de despliegue: Ultralytics (Python y CLI), ONNX Runtime mediante la exportacion `best.onnx` de `yolo26n`, y otros motores compatibles con ONNX como TensorRT u OpenVINO (no documentados por el autor).
- Latencia y throughput: unos 7 ms por imagen (aprox. 140 FPS) para `yolo26n` en RTX 3090 con `imgsz=960`. No se publican datos para `yolo26s` ni para CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `arianaanna/parking-vehicle-orientation` (`yolo26n`) | Detector YOLO26, 2 clases | 5,4 MB (ONNX 9,6 MB) | Entrada 960x960 | mAP50-95 0,890 | AGPL-3.0 | Hugging Face |
| `arianaanna/parking-vehicle-orientation` (`yolo26s`) | Detector YOLO26, 2 clases | 20,3 MB | Entrada 960x960 | mAP50-95 0,895 | AGPL-3.0 | Hugging Face |
| `arianaanna/parking-vehicle-type` | Detector YOLO26, 3 clases (car/truck/van) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| YOLO26 preentrenado (Ultralytics) | Detector generico COCO | no disponible | Configurable | No especifico para orientacion | AGPL-3.0 / Enterprise | Ultralytics |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a tamano, licencia y disponibilidad.

## Limitaciones y advertencias

- Escenario unico: los datos proceden de un unico aparcamiento con 14 camaras fijas; no se ha validado la generalizacion a otras instalaciones, angulos de camara o condiciones de iluminacion.
- Conjunto de datos muy pequeno: solo 140 imagenes y 176 cajas en validacion; las metricas presentan fluctuaciones entre epocas y conviene revalidar con datos propios antes de desplegar.
- Comparacion entre variantes no concluyente: `yolo26n` y `yolo26s` se entrenaron de forma independiente, sin multiples semillas ni validacion cruzada; la diferencia de en torno a 0,5 puntos de mAP50-95 no debe sobreinterpretarse.
- Significado de la orientacion: `front` y `rear` indican que parte del vehiculo es visible hacia la camara, no la orientacion absoluta ni la direccion cardinal del vehiculo.
- Riesgo de alucinacion en deteccion: como cualquier detector, puede producir falsos positivos en vehiculos parcialmente ocultos, lejanos o con iluminacion adversa; el autor recomienda `imgsz=960` y `conf=0.25`, ya que bajar a 640 degrada notablemente los resultados en vehiculos pequenos.
- Restriccion de licencia: AGPL-3.0 impone obligaciones de liberacion de codigo en productos derivados; para uso comercial en productos cerrados es necesario obtener una licencia enterprise de Ultralytics.
- Uso previsto: solo investigacion y asistencia; no es adecuado para escenarios criticos de seguridad.
- No se incluyen imagenes ni anotaciones en el repositorio por motivos de privacidad, lo que dificulta la reproduccion exacta de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianaanna/parking-vehicle-orientation
- Modelo complementario de tipo de vehiculo: https://huggingface.co/arianaanna/parking-vehicle-type
- Ultralytics (framework): https://github.com/ultralytics/ultralytics

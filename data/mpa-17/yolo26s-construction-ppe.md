# mpa-17/yolo26s-construction-ppe

## Resumen

yolo26s-construction-ppe es un modelo de deteccion de objetos derivado de YOLO26 en su variante "s" (small), afinado por el usuario mpa-17 para detectar equipos de proteccion individual (EPI) en obras de construccion. Concretamente localiza cascos, chalecos reflectantes, personas y, de forma explicita, personas sin casco y personas sin chaleco, lo que permite construir sistemas de alerta de cumplimiento de seguridad en tiempo real.

El modelo parte de los pesos `yolo26s.pt` de Ultralytics y se ha reentrenado sobre el dataset publico `Francesco/construction-safety-gsnvb` (procedente de Roboflow 100, licencia CC BY 4.0). Se distribuye en dos formatos: pesos PyTorch (`best.pt`, 19,4 MB) y exportaciones ONNX en FP32 (`best-fp32.onnx`, 36,4 MB) y FP16 (`best-fp16.onnx`, 18,3 MB), todas evaluadas a 640x640.

Su relevancia practica esta en que ofrece una linea base lista para produccion con metricas auditadas sobre un split de test aislado (119 imagenes): mAP50 de 0,915 y mAP50-95 de 0,508 en FP32, con una latencia de 5,9 ms por imagen en una Tesla T4 usando la variante FP16. La licencia AGPL-3.0 condiciona fuertemente su uso comercial, aspecto que se detalla mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 variante small (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 640x640) |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX), FP16 (ONNX); INT8 evaluado pero no distribuido |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), ONNX FP32 (`best-fp32.onnx`), ONNX FP16 (`best-fp16.onnx`) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una sola etapa perteneciente a la familia YOLO26 de Ultralytics, en su variante small. La entrada es un tensor de 1x3x640x640 en RGB escalado a [0, 1] y con letterboxing a 640x640; la salida de la exportacion ONNX es `output0` con forma 1x9x8400, donde las cuatro primeras componentes son el centro x, centro y, ancho y alto de la caja en pixeles de entrada y las cinco restantes son las puntuaciones de las cinco clases. Requiere NMS por clase con IoU 0,7.

El ajuste fino se realizo sobre el dataset `Francesco/construction-safety-gsnvb` con sus splits oficiales: 997 imagenes de entrenamiento (995 tras auditoria), 90 de validacion y 119 de test. La auditoria redujo ligeramente el numero de cajas (de 6386 a 6380 en train y de 715 a 714 en test) y aplico una comprobacion de fuga de datos que no confia en los nombres de fichero, ya que Roboflow renombra cada exportacion y una misma foto puede aparecer en dos splits con nombres distintos. No se especifican en la informacion disponible el numero de tokens, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un detector de vision). Tampoco se detalla el numero de epocas ni los hiperparametros de entrenamiento.

## Capacidades

- Deteccion de objetos en imagenes de obra con cinco clases: `helmet` (casco), `no-helmet` (sin casco), `no-vest` (sin chaleco), `person` (persona) y `vest` (chaleco).
- Deteccion explicita de incumplimientos de seguridad (personas sin casco o sin chaleco), lo que permite generar alertas directas sin post-procesado logico adicional.
- Inferencia en tiempo real: 5,9 ms por imagen (168 FPS) en Tesla T4 con ONNX FP16 y 10,2 ms (98 FPS) con PyTorch FP32.
- Ejecucion en CPU: 230,5 ms (4,3 FPS) con ONNX FP32 en un Xeon a 2 GHz con 2 hilos, sin VNNI.
- Soporte de exportacion a ONNX Runtime, y recomendaciones del autor para TensorRT (FP16/INT8 en GPU NVIDIA) y OpenVINO INT8 (CPU e iGPU Intel).
- Integracion con la libreria Ultralytics (`YOLO(...)` y `model.predict`), asi como uso con ONNX Runtime puro.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Monitorizacion de cumplimiento de EPI en obra: el modelo detecta en cada fotograma si una persona lleva casco y chaleco, y las clases `no-helmet` y `no-vest` permiten disparar alertas sin logica adicional. Con 168 FPS en T4 es viable procesar varias camaras en tiempo real.
- Control de acceso a zonas de riesgo: integrado en un pipeline de video, se puede impedir la entrada a zonas de obra a quien no lleve el equipo reglamentario, usando las detecciones de `person` y las clases de incumplimiento.
- Analisis forense de imagenes historicas: dado su bajo coste computacional (230 ms en CPU), permite procesar lotes grandes de fotografias de obra en servidores sin GPU para auditorias de seguridad posteriores.
- Generacion automatica de informes de seguridad: las detecciones por clase y por imagen (por ejemplo, 232 cascos y 89 personas sin chaleco en el split de test) se pueden agregar para producir metricas de cumplimiento por obra y por periodo.
- Despliegue en dispositivos de borde: la variante ONNX FP16 (18,3 MB) cabe en dispositivos con recursos limitados y permite inferencia local en camaras IP o unidades de computo de bajo consumo.
- Prototipado rapido de sistemas de vision para construccion: al estar disponible en PyTorch y ONNX con metricas auditadas, sirve como linea base para comparar futuros ajustes finos o modelos propios.
- Preetiquetado de datasets: el modelo puede generar cajas candidatas sobre nuevas imagenes de obra para acelerar el etiquetado humano, con la advertencia de revisar manualmente las clases minoritarias.

## Benchmarks y rendimiento

Resultados sobre el split de test aislado (119 imagenes), evaluados a 640x640 con el validador de Ultralytics (conf=0,001, IoU=0,7, batch 1):

| Variante | Tamano (MB) | mAP50 | mAP50-95 | Delta mAP50-95 vs FP32 [IC 95%] | Precision | Recall | T4 ms (FPS) | CPU 2 hilos ms (FPS) |
|---|---|---|---|---|---|---|---|---|
| PyTorch FP32 | 19,4 | 0,915 | 0,508 | — | 0,928 | 0,853 | 10,2 (98) | 349,5 (2,9) |
| ONNX FP32 | 36,4 | 0,915 | 0,508 | +0,000 [+0,000 ... +0,000] | 0,928 | 0,853 | 11,0 (91) | 230,5 (4,3) |
| ONNX FP16 | 18,3 | 0,915 | 0,508 | -0,001 [-0,002 ... +0,001] | 0,928 | 0,853 | 5,9 (168) | 239,9 (4,2) |
| ONNX INT8 U8U8 (no distribuido) | 11,0 | 0,913 | 0,512 | +0,004 [-0,008 ... +0,011] | 0,885 | 0,886 | — | 269,2 (3,7) |
| ONNX INT8 Ultralytics (referencia) | 9,8 | 0,904 | 0,508 | -0,000 [-0,024 ... +0,011] | 0,906 | 0,858 | — | 427,5 (2,3) |
| ONNX INT8 dinamico (referencia) | 10,6 | 0,804 | 0,410 | -0,099 [-0,130 ... -0,050] | 0,803 | 0,771 | — | 354,4 (2,8) |

Resultados por clase con PyTorch FP32 en test:

| Clase | Instancias | Imagenes | Precision | Recall | AP50 | AP50-95 | IC 95% AP50-95 |
|---|---|---|---|---|---|---|---|
| helmet | 232 | 117 | 0,938 | 0,918 | 0,946 | 0,538 | 0,496 - 0,582 |
| no-helmet | 11 | 6 | 1,000 | 0,715 | 0,884 | 0,367 | 0,298 - 0,576 |
| no-vest | 89 | 51 | 0,882 | 0,839 | 0,852 | 0,444 | 0,367 - 0,521 |
| person | 241 | 115 | 0,911 | 0,938 | 0,953 | 0,658 | 0,614 - 0,708 |
| vest | 141 | 74 | 0,909 | 0,854 | 0,939 | 0,534 | 0,493 - 0,578 |
| Todas | 714 | 119 | 0,928 | 0,853 | 0,915 | 0,508 | 0,482 - 0,560 |

Nota del autor: la clase `no-helmet` solo tiene 11 instancias en test, por lo que su AP debe tomarse como indicativa. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (19,4 MB en FP32) y la entrada 640x640, la huella de memoria es muy reducida y cabe en cualquier GPU consumer moderna.
- GPU recomendadas: Tesla T4 (medida de referencia del autor, 5,9 ms con ONNX FP16); cualquier GPU NVIDIA con soporte de TensorRT para FP16 o INT8.
- GPU consumer: si, el modelo cabe en cualquier GPU consumer actual (RTX 4090, RTX 3060, etc.), aunque no se proporcionan latencias especificas para ellas.
- CPU: funciona en CPU sin GPU; 230,5 ms por imagen con ONNX FP32 en un Xeon a 2 GHz con 2 hilos sin VNNI. El autor recomienda INT8 con pesos int8 (U8S8) en CPUs con VNNI/AMX (Intel Cascade Lake o posterior, AMD Zen 4 o posterior) y OpenVINO INT8 en CPUs e iGPU Intel.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime (FP32 y FP16), TensorRT (FP16/INT8 en NVIDIA) y OpenVINO (INT8 en Intel). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Throughput: 98 FPS en T4 con PyTorch FP32, 168 FPS con ONNX FP16 y 91 FPS con ONNX FP32; en CPU, entre 2,3 y 4,3 FPS segun variante.
- Advertencia del autor: las latencias dependen del chip concreto; conviene construir y verificar una variante optimizada en el hardware objetivo y revalidar la precision sobre imagenes retenidas, ya que los kernels INT8 difieren entre CPUs.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones con otros modelos de deteccion de EPI ni con otras variantes de YOLO. Como referencia estructural, el modelo se apoya en YOLO26s de Ultralytics, pero no se dispone de sus metricas ni de las de alternativas como YOLOv8 o YOLOv11 en este dominio concreto, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- La clase `no-helmet` cuenta con solo 11 instancias en test (6 imagenes), por lo que su AP50-95 de 0,367 tiene un intervalo de confianza amplio (0,298 - 0,576) y debe tratarse como indicativa.
- El modelo se entrena y evalua exclusivamente sobre el dataset `construction-safety-gsnvb`; su generalizacion a otras obras, condiciones de iluminacion, camaras o paises no esta validada.
- Riesgo de falsos negativos en la deteccion de incumplimientos: el recall de `no-helmet` es 0,715, inferior al del resto de clases, lo que puede dejar pasar personas sin casco.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso comercial o la distribucion de servicios basados en el modelo requieren revisar el cumplimiento de la licencia, y puede no ser adecuada para productos propietarios sin asesoramiento legal.
- Las variantes INT8 no se distribuyen: el autor indica que en su CPU de referencia no superaron el umbral de velocidad (0,84x frente a ONNX FP32) y que la exportacion INT8 estandar de Ultralytics es mas lenta (428 ms frente a 230 ms) porque solo cuantiza entradas de Conv/MatMul.
- El rendimiento depende del hardware: las latencias medidas en T4 y en un Xeon concreto no son extrapolables a otros chips sin revalidacion.
- No dispone de capacidades de texto, razonamiento, tool calling ni multilingues; cualquier sistema que lo integre debe aportar esa logica externamente.
- No se detallan sesgos demograficos ni de otro tipo en la informacion disponible, aunque al ser un detector de personas conviene auditar el rendimiento por subgrupos antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mpa-17/yolo26s-construction-ppe
- Dataset de origen: https://huggingface.co/datasets/Francesco/construction-safety-gsnvb
- Repositorio de Ultralytics: no disponible en la informacion proporcionada
- Paper de YOLO26: no disponible en la informacion proporcionada
- Demo o espacio interactivo: no disponible en la informacion proporcionada

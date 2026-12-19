# CERES-Sorbonne/cropy-photo-nano

## Resumen

Cropy Photo Nano es un detector de objetos YOLO11n desarrollado por CERES-Sorbonne, un grupo de investigacion de la Sorbona, para la extraccion automatica de fotografias en digitalizaciones de documentos patrimoniales. El modelo devuelve una caja delimitadora por fotografia, excluyendo elementos de soporte como ecores, paspartus, cartones, leyendas o miras. Forma parte del proyecto Cropy, una herramienta de escaneo y recorte de fondos documentales.

El modelo se basa en la arquitectura YOLO11n (la variante nano de Ultralytics) y se distribuye en dos formatos: ONNX (10 MB) y PyTorch `.pt` (5,3 MB). Trabaja con una unica clase (`photo`) y una resolucion de entrada de 1024 px, lo que le permite detectar tanto fotografias grandes como vistas estereoscopicas o tarjetas de visita en una misma pagina. Su relevancia radica en que automatiza una tarea de recorte que tradicionalmente requiere revision manual en proyectos de digitalizacion de patrimonio cultural, con un coste computacional muy bajo (aproximadamente 45 ms por imagen en CPU).

La licencia es AGPL-3.0, derivada de los pesos de YOLO11 de Ultralytics, lo que condiciona su uso en productos propietarios. El modelo se ha entrenado especificamente sobre el corpus de la Bibliotheque nationale de France (BnF), por lo que su generalizacion a otros fondos requiere validacion y, previsiblemente, ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), deteccion de objetos en una etapa |
| Parametros totales | No disponible (variante nano de YOLO11; el modelo card no indica cifra exacta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (se distribuye en FP32/ONNX y `.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de vision; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (10 MB) y PyTorch `.pt` (5,3 MB) |
| Resolucion de entrada | 1024 px |
| Clases | 1 (`photo`) |
| Libreria | Ultralytics |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11n de una sola etapa, la variante nano de la familia YOLO11 de Ultralytics, orientada a inferencia en tiempo real con un coste computacional reducido. Se entreno durante 150 epocas con `imgsz=1024` y mosaico activado, partiendo de los pesos `yolo11n.pt`. La salida es una caja por fotografia en coordenadas de imagen, sin clasificacion adicional ni segmentacion.

El conjunto de entrenamiento consta de 1089 digitalizaciones del corpus de la BnF, anotadas y revisadas en la propia herramienta Cropy: 1237 cajas y 54 imagenes negativas. La composicion cubre daguerrotipos, autocromos, tarjetas de visita, albumes, estereoscopias, tiradas montadas, panoramas, periodicos y libros ilustrados. La anotacion sigue reglas especificas: solo la fotografia sin leyenda; para daguerrotipos, el interior de la abertura del marco; una caja por fotografia en planchas y una por vista en estereoscopias. La validacion se realizo sobre 100 imagenes de carpetas completas mantenidas aparte (129 cajas), con resultados de precision 0,99, recall 1,00 y mAP50-95 de 0,98. El propio autor advierte que el conjunto es pequeno y cercano al de entrenamiento, por lo que estas cifras probablemente sobreestiman el rendimiento en otros fondos.

No se documenta el uso de tecnicas como RLHF, DPO ni decodificacion especulativa, al tratarse de un modelo de vision. Tampoco se detalla la composicion exacta del dataset mas alla de la descripcion por tipos de documento.

## Capacidades

- Deteccion de fotografias en digitalizaciones de documentos patrimoniales, devolviendo una caja delimitadora por imagen.
- Exclusion de elementos de soporte: ecores, paspartus, cartones, leyendas manuscritas o impresas y miras.
- Deteccion de multiples fotografias en una misma pagina (albumes de tarjetas de visita, planchas estereoscopicas, paginas de libros ilustrados).
- Manejo de imagenes negativas: ecores vacios y medallas no generan deteccion.
- Deteccion de daguerrotipos en ecrin, devolviendo solo la abertura del marco.
- Deteccion de autocromos y tiradas con esquinas cortadas.
- Integracion directa con la libreria Ultralytics mediante `YOLO(..., task="detect")`.
- Uso en la herramienta Cropy (menu Recadrage, importacion del `.onnx`).
- Inferencia en CPU con ONNX Runtime (aproximadamente 45 ms por imagen en un Intel Core Ultra 7).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Digitalizacion masiva de fondos fotograficos en bibliotecas y archivos: el modelo detecta automaticamente cada fotografia en una pagina escaneada y devuelve su caja, permitiendo recortar y catalogar sin revision manual inicial. Es adecuado por su bajo coste (45 ms por imagen en CPU) y su entrenamiento especifico sobre documentos patrimoniales.
- Procesamiento de albumes de tarjetas de visita: detecta una caja por fotografia en paginas con multiples imagenes pequenas, gracias a la resolucion de entrada de 1024 px y al entrenamiento con este tipo de material.
- Tratamiento de planchas estereoscopicas: identifica cada vista por separado, lo que facilita la separacion de pares estereoscopicos en flujos de digitalizacion.
- Recorte de tiradas montadas con leyenda o mira: el modelo excluye explicitamente leyendas y miras, devolviendo solo el area de la fotografia, lo que reduce el postprocesado manual.
- Integracion en pipelines de Cropy: el `.onnx` se importa directamente en el menu Recadrage de la herramienta, de modo que el modelo actua como motor de recorte dentro del flujo de trabajo existente del proyecto.
- Preprocesado para entrenamiento de modelos de vision: las cajas generadas pueden usarse para recortar fotografias y construir datasets de patrimonio cultural para otras tareas (clasificacion, descripcion, etc.).
- Filtrado de imagenes negativas en digitalizaciones: al no detectar ecores vacios ni medallas, el modelo puede servir para descartar paginas sin fotografias en un lote de escaneos.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con ONNX Runtime y ocupar 10 MB, es viable en estaciones de trabajo sin GPU en archivos y bibliotecas.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los del conjunto de validacion propio (100 imagenes, 129 cajas):

| Metrica | Valor |
|---|---|
| Precision | 0,99 |
| Recall | 1,00 |
| mAP50-95 | 0,98 |
| Velocidad | ~45 ms por imagen en CPU (ONNX Runtime, Intel Core Ultra 7) |

No se han publicado resultados de benchmarks estandar (COCO, etc.) ni comparaciones con otros modelos en la informacion disponible. El autor advierte que el conjunto de validacion es pequeno y proximo al de entrenamiento, por lo que estas cifras sobreestiman el rendimiento en otros fondos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano del modelo (5,3 MB en `.pt`, 10 MB en `.onnx`) y la resolucion de 1024 px, el consumo es minimo y cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo esta disenado para funcionar en CPU (45 ms por imagen en Intel Core Ultra 7 con ONNX Runtime).
- Cabe en GPU consumer: si, con margen amplio; cualquier GPU con unos pocos GB de VRAM es suficiente.
- Opciones de despliegue: Ultralytics (Python), ONNX Runtime, y la herramienta Cropy (importacion del `.onnx`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: aproximadamente 45 ms por imagen en CPU con ONNX Runtime (Intel Core Ultra 7). No se publican cifras para GPU.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia estructural, el modelo se basa en YOLO11n de Ultralytics, por lo que comparte arquitectura y licencia AGPL-3.0 con el resto de la familia YOLO11, pero no se dispone de datos comparativos de rendimiento frente a otras variantes (YOLO11s, YOLO11m) ni frente a otros detectores aplicados a patrimonio cultural.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cropy Photo Nano | No disponible (YOLO11n) | No aplica | mAP50-95 0,98 en validacion propia | AGPL-3.0 | Hugging Face |
| YOLO11n (base Ultralytics) | No disponible en la informacion | No aplica | No disponible | AGPL-3.0 | Ultralytics |
| Otros detectores de patrimonio | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Cajas rectas: una fotografia ovalada o inclinada se recorta con algo de soporte alrededor.
- Las ilustraciones pequenas dentro de texto pueden pasarse por alto, y la frontera entre fotografia y grabado no siempre se respeta en periodicos.
- Los mapas geograficos se detectan como imagenes.
- Un objeto fotografiado en angulo puede no detectarse (el autor muestra un ecrin inclinado sin deteccion).
- Entrenado sobre un unico corpus (BnF): en otros fondos es necesario revisar los resultados y ajustar el modelo con unas decenas de imagenes corregidas.
- El conjunto de validacion es pequeno y proximo al de entrenamiento, por lo que las metricas publicadas sobreestiman el rendimiento real.
- Licencia AGPL-3.0: impone obligaciones de copyleft en productos derivados; el uso en productos propietarios requiere evaluacion legal.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de falsos positivos o negativos en la deteccion, especialmente en fondos no vistos durante el entrenamiento.
- No se documentan sesgos especificos, pero el entrenamiento sobre un unico corpus implica un sesgo hacia el tipo de documentos y condiciones de digitalizacion de la BnF.
- El modelo solo detecta la clase `photo`; no clasifica el tipo de fotografia ni extrae metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/CERES-Sorbonne/cropy-photo-nano
- Repositorio Cropy / Scanneur: https://github.com/CERES-Sorbonne/Scanneur
- Scripts de entrenamiento YOLO: https://github.com/CERES-Sorbonne/Scanneur/tree/main/scripts-yolo
- Ultralytics (libreria base): https://github.com/ultralytics/ultralytics
- Bibliotheque nationale de France (corpus de imagenes de ejemplo): https://www.bnf.fr

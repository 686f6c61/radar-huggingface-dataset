# kenantabak/yolo26s-thermal-human-canine-detection-tr

## Resumen

El modelo `yolo26s-thermal-human-canine-detection-tr` es un detector de objetos en tiempo real desarrollado por Kenan Tabak dentro de la plataforma EVREN (SSYZ), entrenado sobre la arquitectura Ultralytics YOLO26 Small para la deteccion de personas y perros en imagenes de camaras termicas (infrarrojas). Resuelve el problema de la vigilancia y busqueda nocturna o con baja visibilidad, donde la vision RGB convencional falla, ofreciendo un detector binario especializado en dos clases: `person` y `dog`.

Se trata de un modelo de vision por computador de proposito especifico, no de un modelo de lenguaje: no genera texto ni razona, sino que localiza y clasifica objetos en imagenes de 640 x 640 px. Su relevancia practica reside en el nicho de aplicaciones de seguridad fronteriza, busqueda y rescate y monitorizacion medioambiental con UAVs equipados con camaras termicas, un escenario con escasez de modelos publicos ajustados y con licencia permisiva.

El modelo se distribuye en formatos PyTorch, ONNX y TFLite, con un peso de 18,5 MB, y declara un mAP@50 del 97,92 % y un F1 del 94,02 % sobre el conjunto de validacion del dataset propietario de EVREN. La licencia CC BY 4.0 permite uso comercial con atribucion, si bien el framework Ultralytics subyacente es AGPL-3.0, lo que introduce un caveat legal relevante que se detalla mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26 Small (`yolo26s`), detector de objetos denso one-stage |
| Parametros totales | no disponible (peso de 18,5 MB en `best.pt`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 640 x 640 px) |
| Tipos de cuantizacion | no disponible (se ofrecen exportaciones ONNX y TFLite, sin detalle de precision) |
| Idiomas soportados | tr, en (etiquetas de clase y documentacion) |
| Licencia | CC BY 4.0 para los pesos; framework Ultralytics bajo AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), ONNX (`best.onnx`), TFLite (`best.tflite`) |

## Arquitectura y entrenamiento

La arquitectura es YOLO26 Small de Ultralytics, un detector one-stage de la familia YOLO orientado a inferencia en tiempo real. El modelo opera sobre imagenes de 640 x 640 px y produce directamente cajas delimitadoras y etiquetas de clase para dos categorias (`person` y `dog`). No se dispone de informacion publica sobre el backbone exacto, el numero de parametros ni las capas del modelo en la informacion proporcionada.

El entrenamiento se realizo sobre el dataset `Termal Kamera İnsan ve Köpek Tespiti (2 Sınıf)` (version v1.0), clasificado como Grade A por EVREN, con optimizador `auto`, programacion de learning rate coseno y AMP activado. La model card indica una duracion de entrenamiento de 0,031 GPU-horas sobre una NVIDIA H200 o A100, con la mejor puntuacion en la epoca 50 de 50. No se documenta el volumen de imagenes del dataset, la composicion exacta ni si hubo tecnicas de aumento de datos o ajuste fino adicional.

## Capacidades

- Deteccion de objetos en imagenes termicas (infrarrojas) con dos clases: `person` y `dog`.
- Funcionamiento en condiciones de baja visibilidad, noche o vision degradada, al operar sobre informacion termica.
- Inferencia en tiempo real sobre imagenes de 640 x 640 px, adecuada para video o flujos de UAV.
- Exportacion a ONNX y TFLite para despliegue en entornos edge y moviles.
- Integracion con la libreria Ultralytics (`YOLO(...).predict(...)`), con parametros de umbral de confianza e IoU.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- Capacidades multilingues limitadas a las etiquetas de clase y la documentacion en turco e ingles.

## Casos de uso

- Vigilancia fronteriza nocturna: el detector se aplica a secuencias de camaras termicas fijas para localizar intrusos (`person`) en condiciones de baja visibilidad, donde un detector RGB convencional fallaria.
- Busqueda y rescate con UAV: integrado en un dron con camara termica, permite localizar personas perdidas en terreno abierto o de noche, con deteccion en tiempo real a 640 x 640 px.
- Proteccion de fauna y ganado: la clase `dog` (y por extension canidos) permite monitorizar presencia de animales en entornos rurales o detectar perros asilvestrados en zonas sensibles.
- Seguridad perimetral industrial: deteccion de intrusiones humanas en instalaciones criticas durante la noche, con un modelo ligero de 18,5 MB desplegable en dispositivos edge.
- Monitorizacion medioambiental: conteo y seguimiento de canidos y personas en estudios de campo mediante imagenes termicas, aprovechando la exportacion ONNX para pipelines de analisis.
- Despliegue en dispositivos empotrados: la exportacion TFLite permite ejecutar el modelo en hardware de bajo consumo (Raspberry Pi, moviles, camaras inteligentes) para alertas locales sin conexion.
- Prototipado rapido en investigacion: al ser un modelo pequeno y con licencia permisiva, sirve como base para ajuste fino en nuevos datasets termicos de dos clases.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor declarado |
|---|---|
| mAP@50 (%) | 97,92 |
| mAP@50-95 (%) | 0,00 en el model-index; 76,74 en la tabla de la model card |
| F1 Score (%) | 94,02 |
| Precision (%) | 94,06 |
| Recall (%) | 94,31 |
| Mejor epoca | 50 / 50 |

Rendimiento por clase declarado en la model card:

| Clase | AP@50 (%) | Precision (%) | Recall (%) | F1 (%) |
|---|---:|---:|---:|---:|
| `dog` | 99,50 | 95,86 | 100,00 | 97,88 |
| `person` | 96,35 | 92,25 | 88,16 | 90,16 |

Nota: existe una discrepancia entre el valor de mAP@50-95 registrado en el model-index (0,00) y el de la tabla de la model card (76,74). No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del peso (18,5 MB) y la arquitectura YOLO26 Small, la huella de memoria es reducida y cabe en GPUs de gama baja.
- GPU recomendadas: el autor cita NVIDIA H200 y A100 para el entrenamiento (0,031 GPU-horas); para inferencia no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: previsiblemente si (RTX 4090, RTX 3060 y similares), aunque no se aportan cifras de VRAM ni de latencia.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, TFLite Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Entrada | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| yolo26s-thermal-human-canine-detection-tr | YOLO26 Small (termico) | 2 (`person`, `dog`) | 640 x 640 | 97,92 % (declarado) | CC BY 4.0 (pesos) / AGPL-3.0 (framework) | Hugging Face |
| YOLO11 (Ultralytics, generico) | Detector one-stage | 80 (COCO) | 640 x 640 | no disponible aqui | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLOv8 (Ultralytics, generico) | Detector one-stage | 80 (COCO) | 640 x 640 | no disponible aqui | AGPL-3.0 | Ultralytics / Hugging Face |

No se dispone de datos de benchmarks comparativos directos con otros detectores termicos en la informacion proporcionada; la comparacion con YOLO11 y YOLOv8 se limita a la categoria y la licencia, ya que operan sobre dominios distintos (RGB generico frente a termico binario).

## Limitaciones y advertencias

- Modelo de proposito especifico: solo detecta dos clases (`person` y `dog`); no reconoce otras categorias ni realiza tareas de segmentacion, generacion o razonamiento.
- Rendimiento declarado por el autor y no verificado de forma independiente; el mAP@50-95 presenta una discrepancia interna (0,00 frente a 76,74) que conviene contrastar.
- Sesgo de dominio: entrenado sobre un unico dataset termico de EVREN; el rendimiento puede degradarse en camaras con distinta respuesta espectral, rango de temperatura, altitud o climatologia.
- Riesgo de falsos positivos y negativos en condiciones extremas (niebla densa, lluvia, oclusiones, objetos con temperatura similar al fondo).
- Recall de la clase `person` (88,16 %) inferior al de `dog` (100 %), lo que puede implicar perdidas de deteccion de personas en escenarios criticos.
- Restricciones de licencia: los pesos son CC BY 4.0 (uso comercial permitido con atribucion), pero el framework Ultralytics es AGPL-3.0, lo que puede imponer obligaciones de copyleft en productos derivados; conviene revisar la compatibilidad legal antes de un despliegue comercial.
- No se documenta el tamano ni la composicion del dataset de entrenamiento, lo que dificulta evaluar la representatividad y el sobreajuste.
- No apto para tareas de identificacion biometrica ni para sustituir la supervision humana en decisiones de seguridad critica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/yolo26s-thermal-human-canine-detection-tr
- Pagina del modelo en EVREN (PRODUCTION): https://evren.ssyz.org.tr/models/u19979974710e/termal-insan-ve-kopek-tespiti
- Dataset de entrenamiento en EVREN: https://evren.ssyz.org.tr/datasets/u19979974710e/termal-kamera-insan-ve-kopek-tespiti-2-sinif
- Perfil del desarrollador en EVREN: https://evren.ssyz.org.tr/users/u19979974710e
- Catalogo de datasets de vision por computador turca en Hugging Face: https://huggingface.co/datasets/kenantabak/evren-turkish-computer-vision-316-datasets

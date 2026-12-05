# iaac-maai/day4-team1-building-defect-detector

## Resumen

El modelo `day4-team1-building-defect-detector` es un detector de objetos basado en YOLO26n, desarrollado por el equipo 1 del curso AI Methods I del IAAC MaAI (2026/27), formado por Amelia, Jerome, Kazuko y Sahil. Su funcion es localizar defectos en fotografias y videos de paredes y techos: grietas, grietas escalonadas en fabrica de ladrillo, moho, pintura descascarillada y filtraciones de agua. Devuelve, para cada defecto, una caja delimitadora, una clase y una confianza. Esta pensado como herramienta de precribado para inspectores de edificios, gestores de instalaciones y estudiantes, de modo que las imagenes que requieren revision humana aparezcan primero.

El modelo parte de los pesos `yolo26n.pt` preentrenados por Ultralytics sobre COCO y se afina sobre 2.060 imagenes etiquetadas de defectos. Con 2,5 millones de parametros y 5,4 GFLOPs, es un detector de tipo nano disenado para ejecutarse sin GPU dedicada. En el pipeline del autor se combina con un filtro de lineas de grieta y con MobileSAM para convertir las cajas en mascaras de segmentacion.

Su relevancia practica esta en el equilibrio entre coste computacional minimo y utilidad en un dominio muy especifico: detecta con fiabilidad las dos clases de grieta (recall 0,92 para `crack` y 0,74 para `stairstep_crack` a confianza 0,15) y ofrece un rendimiento mucho mayor que una linea base de vision clasica basada en OpenCV. Las clases de defectos superficiales son experimentales y no deben usarse para recuento ni medicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26n (detector de objetos, familia YOLO) |
| Parametros totales | 2,5 millones (2,4 M tras fusion de capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada RGB redimensionada a 640 x 640 px) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `model.pt` (Ultralytics, 5,5 MB) |
| Tarea | Deteccion de objetos (cajas, clases y confianzas) |
| Modelo base | `yolo26n.pt` preentrenado en COCO |
| Coste computacional | 5,4 GFLOPs |
| Dataset de ajuste | 2.060 imagenes etiquetadas de defectos (origen: `senthilsk/crack_detection_dataset`) |
| Clases | `crack`, `mold`, `peeling_paint`, `stairstep_crack`, `water_seepage` |
| Version de libreria | ultralytics 8.4.190, torch 2.14.1, Python 3.12 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26n de Ultralytics, una red convolucional de una sola etapa que predice cajas, clases y confianzas en un unico paso. La variante nano tiene 2,5 millones de parametros (2,4 M tras la fusion de capas de inferencia) y un coste de 5,4 GFLOPs por imagen de 640 x 640 pixeles. Se parte de los pesos `yolo26n.pt` preentrenados sobre COCO, que cubre 80 clases cotidianas sin ningun tipo de defecto constructivo, y se realiza un ajuste fino supervisado sobre 2.060 imagenes etiquetadas de defectos de edificacion.

La model card no detalla la composicion exacta del dataset de ajuste, el numero de epocas ni si se aplicaron tecnicas de aumento de datos mas alla del pipeline estandar de Ultralytics. El repositorio incluye `results.csv` con el registro de entrenamiento (una fila por epoca) y `experiments.csv` con la comparacion de tres ejecuciones sobre validacion, pero esos datos no se reproducen en la informacion disponible. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector visual. La innovacion principal del trabajo no esta en la arquitectura, sino en el ajuste de un modelo nano a un dominio especifico y en el pipeline posterior con MobileSAM para obtener mascaras a partir de las cajas.

## Capacidades

- Deteccion de objetos en imagenes RGB de cualquier tamano, con redimensionado interno a 640 x 640 px.
- Localizacion de grietas (`crack`) con recall 0,92 y precision 0,71 a umbral de confianza 0,15 sobre el conjunto de test.
- Localizacion de grietas escalonadas en fabrica (`stairstep_crack`) con recall 0,74 y precision 0,60 en las mismas condiciones.
- Deteccion experimental de moho (`mold`), filtraciones de agua (`water_seepage`) y pintura descascarillada (`peeling_paint`), con rendimiento bajo y no apto para recuento.
- Procesamiento de video: el repositorio incluye tres videos anotados (`video_*.mp4`) que demuestran el uso sobre recorridos grabados.
- Integracion con MobileSAM en el pipeline del autor para convertir cajas en mascaras de segmentacion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.
- No dispone de modo de pensamiento, vision multimodal generativa ni audio.

## Casos de uso

- Precribado de inspecciones de edificios: dado un lote de fotografias de una inspeccion, el modelo ordena las imagenes por presencia y confianza de grietas, de modo que el inspector revisa primero las que probablemente contienen defectos estructurales. Es adecuado porque su recall en `crack` es alto (0,92) y el coste por imagen es minimo.
- Revision de recorridos en video: aplicado fotograma a fotograma sobre un video de paredes y techos, genera una lista de marcas temporales con posibles grietas para que el tecnico localice los puntos a inspeccionar in situ.
- Triaje en gestion de instalaciones: un facility manager puede procesar cientos de fotos de mantenimiento y priorizar las que muestran grietas o posibles danos superficiales, reduciendo el tiempo de revision manual.
- Generacion de mascaras para documentacion: combinado con MobileSAM, las cajas de grieta se convierten en mascaras que pueden superponerse a la imagen original para informes de patologia.
- Docencia y prototipado: al ser un modelo nano de 5,5 MB, sirve como ejemplo reproducible de ajuste fino de YOLO a un dominio especifico en cursos de vision por computador, con un pipeline completo disponible en GitHub.
- Despliegue en dispositivo sin GPU: con aproximadamente 30 ms por imagen en una CPU de portatil de gama alta (AMD Ryzen AI 9 HX 375), puede integrarse en aplicaciones de campo o en portatiles de inspeccion sin tarjeta grafica dedicada.
- Filtro previo en plataformas de gestion de activos: integrado como paso de preprocesado, marca automaticamente las imagenes con grietas detectadas y las envia a un flujo de revision cualificada.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de 446 imagenes, segun la model card:

| Modelo (test, 446 imagenes) | Recall de grieta | Precision de grieta | Recall, todas las clases | mAP50 |
|---|---|---|---|---|
| Linea base: YOLO26s preentrenado en COCO, sin ajuste | 0,00 | 0,00 | 0,00 | 0,00 |
| Linea base: detector de grietas basado en reglas (OpenCV black-hat + Otsu) | 0,45 | 0,41 | 0,34 | No disponible |
| Este modelo (confianza 0,15) | 0,92 | 0,71 | 0,81 | 0,46 |

Precision media por clase en el conjunto de test (AP50):

| Clase | AP50 |
|---|---|
| `crack` | 0,93 |
| `stairstep_crack` | 0,77 |
| `mold` | 0,29 |
| `water_seepage` | 0,28 |
| `peeling_paint` | 0,05 |

Recall y precision por clase a umbral 0,15:

| Clase | Recall | Precision |
|---|---|---|
| `crack` | 0,92 | 0,71 |
| `stairstep_crack` | 0,74 | 0,60 |
| `mold` | 0,33 | 0,32 |
| `water_seepage` | 0,29 | 0,39 |
| `peeling_paint` | 0,21 | 0,17 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (2,5 M de parametros, 5,5 MB de pesos) la huella es minima y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor reporta unos 2 ms por imagen en una RTX 5080 de portatil; cualquier GPU NVIDIA moderna (RTX 3060 en adelante) o equivalente deberia ofrecer latencias del mismo orden.
- CPU: aproximadamente 30 ms por imagen en un AMD Ryzen AI 9 HX 375; CPUs mas antiguas o ligeras seran mas lentas pero el modelo nano sigue siendo usable sin GPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con soporte CUDA.
- Opciones de despliegue: Ultralytics (libreria `ultralytics`, formato `model.pt`); no se mencionan exportaciones a ONNX, TensorRT, OpenVINO, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector visual de este tipo.
- Latencia y throughput: aproximadamente 2 ms por imagen en RTX 5080 de portatil y 30 ms por imagen en CPU de gama alta; el throughput agregado no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en el dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (YOLO26n ajustado) | 2,5 M | Imagen 640 x 640 px | mAP50 0,46; recall de grieta 0,92 | AGPL-3.0 | Hugging Face |
| YOLO26s preentrenado en COCO (sin ajuste) | No disponible | Imagen 640 x 640 px | 0,00 en todas las metricas del test de defectos | AGPL-3.0 (Ultralytics) | Ultralytics |
| Detector de grietas basado en reglas (OpenCV black-hat + Otsu) | No aplica | Imagen | Recall de grieta 0,45; precision 0,41; recall global 0,34 | No disponible | Codigo propio del autor |

No se dispone de datos comparativos con otros detectores ajustados a defectos de edificacion en la informacion proporcionada.

## Limitaciones y advertencias

- No realiza ninguna evaluacion de seguridad estructural: no informa del ancho, profundidad, causa ni peligrosidad de una grieta.
- No debe sustentar decisiones legales, de seguro, venta o alquiler sin revision de una persona cualificada; "sin deteccion" significa "no encontrado", nunca "sin defecto".
- Las clases `mold`, `water_seepage` y `peeling_paint` son experimentales: a menudo senalan la zona correcta pero con el tipo equivocado, y ningun umbral les proporciona un recall util. Deben tratarse conjuntamente como una unica alerta de "posible dano superficial".
- No es fiable para contar o medir defectos superficiales individuales.
- Rendimiento degradado en imagenes muy distintas al entrenamiento: vistas de dron o satelite, imagenes termicas, nocturnas, fachadas lejanas, o materiales como madera, metal o vidrio.
- No debe usarse para monitorizar personas.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial en servicios en red requiere liberar el codigo fuente derivado bajo la misma licencia; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- Riesgo de alucinacion en sentido amplio: falsos positivos y cajas fragmentadas en defectos superficiales (el moho y la pintura descascarillada se dividen en mas cajas que las etiquetas reales), y falsos negativos en filtraciones de agua.
- Es un modelo de vision sin capacidades de texto, razonamiento ni multilingues; no admite tool calling ni uso como agente.
- No se documentan sesgos de genero, raza o cultura por tratarse de un detector de defectos, pero el dataset de ajuste (2.060 imagenes de origen unico) puede no representar la variedad de materiales, iluminacion y geografias reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/day4-team1-building-defect-detector
- Repositorio del pipeline completo en GitHub: https://github.com/iaac-maai/group1_day4_assignment
- Dataset de origen: https://huggingface.co/datasets/senthilsk/crack_detection_dataset
- Imagen de predicciones frente a etiquetas reales: https://huggingface.co/iaac-maai/day4-team1-building-defect-detector/resolve/main/predictions_vs_truth.png
- Grafico de precision media por clase: https://huggingface.co/iaac-maai/day4-team1-building-defect-detector/resolve/main/per_class_ap.png

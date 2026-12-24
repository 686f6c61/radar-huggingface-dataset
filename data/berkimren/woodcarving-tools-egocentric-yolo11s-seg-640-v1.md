# berkimren/woodcarving-tools-egocentric-yolo11s-seg-640-v1

## Resumen
woodcarving-tools-egocentric-yolo11s-seg-640-v1 es un modelo de segmentacion de instancias basado en Ultralytics YOLO11s-SEG, entrenado para detectar y segmentar tres herramientas tradicionales de talla de madera (formon o chisel, gubia o gouge y mazo o mallet) en imagenes egocentricas de 1920x1080. Lo desarrolla el usuario berkimren como linea base (baseline) para un dominio muy especifico de patrimonio cultural, partiendo de pesos preentrenados en COCO.

El modelo resuelve un problema de vision por computador de nicho: la identificacion automatica de herramientas de talla en videos o imagenes capturadas desde una perspectiva en primera persona, algo relevante para documentacion etnografica, digitalizacion de oficios tradicionales y asistencia mediante vision. Se entrena durante hasta 100 epocas a 640 px sobre un conjunto muy pequeno de 30 fotogramas egocentricos con 367 poligonos anotados.

Su relevancia actual es limitada pero ilustrativa: sirve como ejemplo de adaptacion de un detector-segmentador ligero (variante "s" de YOLO11) a un dominio especializado con datos escasos, y aporta una referencia reproducible de metricas en un conjunto publico bajo licencia CC BY 4.0. Es, por tanto, un punto de partida mas que un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11s-SEG (detector-segmentador de instancias de una etapa, CNN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrada de 640 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos, generados con Ultralytics YOLO); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | best.pt (Ultralytics checkpoints) |

## Arquitectura y entrenamiento
Se trata de una variante YOLO11s-SEG, arquitectura de segmentacion de instancias en una sola etapa de la familia Ultralytics YOLO11. El sufijo "s" indica la variante pequena (small) de la familia, y "seg" indica que la cabeza de prediccion produce mascaras de segmentacion ademas de las cajas delimitadoras. Se parte de pesos preentrenados en COCO y se ajusta a 640 px durante hasta 100 epocas en una unica GPU.

Los datos de entrenamiento provienen del dataset berkimren/woodcarving-tools-egocentric-yoloseg (CC BY 4.0, DOI 10.5281/zenodo.23601252), compuesto por 30 fotogramas egocentricos de 1920x1080 con 367 poligonos: 127 de chisel (formon), 210 de gouge (gubia) y 30 de mallet (mazo). El conjunto original no tiene particion, por lo que se dividio por video con semilla 42, resultando en 23 muestras de entrenamiento y 7 de validacion. Los poligonos COCO se convirtieron al formato YOLO. El entrenamiento se realizo en la plataforma EVREN. No se documenta uso de RLHF ni tecnicas de alineacion, que no aplican a este tipo de modelo.

## Capacidades
- Segmentacion de instancias y deteccion de cajas delimitadoras para tres clases: chisel, gouge y mallet.
- Trabajo sobre imagenes egocentricas (perspectiva en primera persona) de resolucion de entrada 640 px.
- Inferencia sobre imagenes individuales o flujos de video mediante la libreria Ultralytics.
- Extraccion de mascaras por instancia y cajas, utiles para conteo, localizacion y analisis por clase.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de vision puro).
- Sin capacidades multilingues, de texto, audio ni de modo "thinking".

## Casos de uso
- Documentacion etnografica de oficios tradicionales: el modelo identifica y segmenta las herramientas usadas durante la talla en grabaciones egocentricas, facilitando el etiquetado automatico asistido de archivos audiovisuales de artesanos.
- Analisis de videos de formacion en talla de madera: permite contabilizar y localizar en el encuadre que herramientas se usan y cuando, como apoyo a la revision de tutoriales o material docente.
- Linea base para investigacion en deteccion de herramientas en patrimonio cultural: ofrece metricas de referencia verificables sobre un conjunto publico para comparar metodos posteriores.
- Preetiquetado inteligente (pre-anotacion) en pipelines de anotacion: el modelo sugiere cajas y mascaras que un anotador humano corrige, reduciendo el coste de crear nuevos datasets del dominio.
- Sistemas de asistencia en primera persona para artesanos o estudiantes: con un dispositivo de captura egocentrica, el modelo puede indicar que herramienta esta en uso o instar a su localizacion en el campo visual (uso experimental).
- Analisis de seguridad y organizacion de banco de trabajo: detectar la presencia y ubicacion de herramientas afiladas o mazos en el area de trabajo en entornos de taller.
- Investigacion en segmentacion con datos escasos: ejemplo de ajuste fino de YOLO11s-SEG con pocas muestras y particion por video para estudiar el impacto del tamano del conjunto en la calidad de segmentacion.

## Benchmarks y rendimiento

Resultados de validacion declarados por el autor (no verificados) en el conjunto "Traditional woodcarving tool segmentation: chisel, gouge, mallet (3 classes)":

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 57,06 % | 53,9 % |
| mAP@50-95 | 37,19 % | 36,0 % |
| Precision | 81,1 % | 79,3 % |
| Recall | 46,6 % | 45,7 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| mallet | 91,6 % | 46,2 % | 85,7 % |
| gouge | 51,9 % | 42,4 % | 65,7 % |
| chisel | 27,3 % | 35,3 % | 31,2 % |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores (mAP de caja y mascara por conjunto y clase).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; por ser una variante YOLO11s-SEG a 640 px, se espera un consumo moderado propio de modelos pequenos de Ultralytics, pero no hay medida publicada.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se hizo en 1 GPU sin especificar el modelo.
- Compatibilidad con GPU de consumo: previsiblemente si, dada la categoria "small" de YOLO11, aunque no se confirma en la documentacion disponible.
- Opciones de despliegue: libreria Ultralytics (Python), con carga de best.pt mediante huggingface_hub y ultralytics.YOLO. No se documentan exportaciones a otros formatos (ONNX, TensorRT, GGUF, etc.).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| woodcarving-tools-egocentric-yolo11s-seg-640-v1 | Segmentacion de instancias (3 clases de herramientas de talla) | no disponible | 640 px | box mAP@50 57,1 %; mask mAP@50 53,9 % | AGPL-3.0 | Hugging Face (berkimren) |
| YOLO11s-SEG preentrenado en COCO (Ultralytics) | Segmentacion de instancias COCO (80 clases) | no disponible | 640 px | no disponible en la informacion | AGPL-3.0 / licencia enterprise | Ultralytics |
| Modelos de segmentacion genericos (p. ej. SAM) | Segmentacion promptable sin clases fijas | no disponible en la informacion | variable | no disponible | varias (no comparado aqui) | distintos repositorios |

No se dispone de datos comparativos adicionales en la informacion proporcionada; las alternativas citadas se incluyen como referencia de categoria, sin numeros verificados.

## Limitaciones y advertencias
- Conjunto de datos muy pequeno: 30 fotogramas y 367 poligonos, con solo 7 muestras de validacion; los resultados tienen alta incertidumbre estadistica.
- El rendimiento por clase es muy desigual: chisel AP@50 27,3 % y recall 31,2 %, lo que limita su uso fiable para esa clase; mallet tiene buen AP@50 pero recall de caja bajo (46,2 %), lo que indica falsos negativos frecuentes.
- Riesgo de sobreajuste al contexto egocentrico y a las condiciones concretas de captura del dataset; la generalizacion a otros talleres, iluminaciones, camaras o angulos no esta validada.
- Las metricas estan declaradas por el autor (verified: false) y no han sido verificadas de forma independiente.
- Licencia AGPL-3.0 en los pesos: el uso comercial puede requerir una licencia enterprise de Ultralytics; es un caveat importante para integracion en productos.
- Los datos de entrenamiento son CC BY 4.0, por lo que se debe citar a los autores del dataset (Partarakis, N., & Protopapadakis, E., 2026).
- No hay informacion sobre sesgos de genero, etnia o contextuales, ni sobre robustez ante oclusiones o movimiento en video.
- No es un modelo de lenguaje ni un asistente conversacional; su salida es exclusivamente de vision (cajas y mascaras).

## Enlaces
- [Hugging Face: berkimren/woodcarving-tools-egocentric-yolo11s-seg-640-v1](https://huggingface.co/berkimren/woodcarving-tools-egocentric-yolo11s-seg-640-v1)
- [Dataset: berkimren/woodcarving-tools-egocentric-yoloseg](https://huggingface.co/datasets/berkimren/woodcarving-tools-egocentric-yoloseg)
- [DOI del dataset (Zenodo)](https://doi.org/10.5281/zenodo.23601252)
- [Entrenamiento en plataforma EVREN](https://evren.ssyz.org.tr/models/u9f8927a84422/geleneksel-ahsap-oymacilik-aletleri-bolutleme-yolo11s-seg)
- [Ultralytics YOLO11](https://github.com/ultralytics/ultralytics)

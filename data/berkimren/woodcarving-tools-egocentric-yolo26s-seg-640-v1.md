# berkimren/woodcarving-tools-egocentric-yolo26s-seg-640-v1

## Resumen

woodcarving-tools-egocentric-yolo26s-seg-640-v1 es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, entrenado a partir de pesos preentrenados en COCO para segmentar tres clases de herramientas de talla de madera tradicional: cincel (chisel), gubia (gouge) y mazo (mallet). Lo desarrolla el usuario berkimren y esta orientado a patrimonio cultural y vision egocentrica (camara en primera persona).

El modelo se entrena a 640 px durante hasta 100 epocas sobre un conjunto de datos muy pequeno (30 fotogramas egocentricos de 1920x1080 con 367 poligonos anotados), por lo que debe considerarse una linea base experimental mas que un modelo listo para produccion. Su interes radica en servir de punto de partida reproducible para tareas de documentacion y analisis de oficios artesanales, con pesos y pipeline de entrenamiento publicados.

La relevancia actual es limitada pero concreta: demuestra el flujo completo (dataset en Hugging Face, pesos Ultralytics, evaluacion declarada) para segmentacion de herramientas en contexto egocentrico, un nicho poco cubierto por los modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), segmentacion de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | no aplica (vision; sin etiquetas de idioma) |
| Licencia | AGPL-3.0 (pesos); datos CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

Se trata de una red convolucional de deteccion y segmentacion de instancias de la familia YOLO, en su variante S (small) con cabeza de segmentacion (SEG), entrenada a resolucion de 640 px. El entrenamiento parte de pesos preentrenados en COCO y se ejecuta durante hasta 100 epocas en una unica GPU sobre la plataforma EVREN.

El conjunto de datos de entrenamiento contiene 30 fotogramas egocentricos de 1920x1080 con 367 poligonos: 127 de cincel, 210 de gubia y 30 de mazo. No existe particion oficial en el origen, por lo que se realizo una division por video con semilla 42, resultando en 23 muestras de entrenamiento y 7 de validacion. Los poligonos en formato COCO se convirtieron a formato YOLO. No se documenta el uso de tecnicas como RLHF, aumento de datos avanzado o decodificacion especulativa.

## Capacidades

- Segmentacion de instancias de tres clases: cincel, gubia y mazo.
- Deteccion con cajas delimitadoras (box) y mascaras (mask) por instancia.
- Inferencia sobre imagenes de camara egocentrica (primera persona) a 640 px.
- Ejecucion mediante la libreria Ultralytics con `model.predict(...)`.
- No dispone de generacion de texto, razonamiento, codigo ni capacidades multilingues.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No incluye modo de vision generativo, audio ni otras modalidades.

## Casos de uso

- Documentacion de patrimonio cultural: el modelo permite anotar automaticamente herramientas de talla en grabaciones de talleres artesanales, facilitando catalogos y archivos digitales de oficios tradicionales.
- Analisis de videos egocentricos de artesanos: al estar entrenado sobre imagenes en primera persona, puede segmentar herramientas mientras el operario las maneja, apoyando estudios de ergonomia y flujo de trabajo.
- Indexacion y busqueda de material audiovisual: las mascaras y cajas generadas permiten etiquetar fotogramas para busqueda por herramienta en archivos de video.
- Prototipado academico en vision por computador: sirve como linea base reproducible (dataset, pesos y metricas publicadas) para comparar metodos de segmentacion en dominios de baja disponibilidad de datos.
- Sistemas de asistencia aumentada para aprendices: superponer detecciones de herramientas en tiempo real sobre la vista de la camara como apoyo educativo en formacion de talla.
- Control de calidad en pipelines de anotacion: usar las detecciones como preanotaciones que luego revisa un humano, reduciendo el coste de etiquetado en proyectos de patrimonio.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de validacion `berkimren/woodcarving-tools-egocentric-yoloseg`:

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 50,5 % | 53,5 % |
| mAP@50-95 | 25,3 % | 33,6 % |
| Precision | 47,6 % | 46,8 % |
| Recall | 33,2 % | 41,0 % |

Rendimiento por clase (AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| mallet | 65,0 % | 65,2 % | 57,1 % |
| gouge | 50,4 % | 61,8 % | 51,4 % |
| chisel | 29,1 % | 0,0 % | 0,0 % |

En el model-index oficial solo se declaran las metricas de caja: mAP@50 = 0,50543 y mAP@50-95 = 0,25319. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tratarse de una variante YOLO S a 640 px, la huella es reducida (orden de 1-2 GB), aunque el dato no esta confirmado en la model card.
- GPU recomendadas: cualquier GPU con soporte CUDA; el entrenamiento se realizo en 1 GPU (modelo concreto no disponible).
- Compatibilidad con GPU de consumo: si, previsiblemente en RTX 3060/4060/4090 y similares, aunque no se documenta.
- Opciones de despliegue: libreria Ultralytics (`YOLO(...).predict`), exportacion a otros formatos via Ultralytics (no documentada en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Como referencias de categoria podrian considerarse otras variantes YOLO-SEG de Ultralytics (por ejemplo YOLOv8-SEG o YOLO11-SEG), pero no hay datos de rendimiento en este dominio para comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| woodcarving-tools-egocentric-yolo26s-seg-640-v1 | no disponible | no aplica | mAP@50 box 50,5 % | AGPL-3.0 | Hugging Face |
| Alternativas YOLO-SEG generales | no disponible | no aplica | no disponible en este dominio | AGPL-3.0 | Ultralytics |

## Limitaciones y advertencias

- Dataset muy pequeno: 30 fotogramas y 367 poligonos, con solo 7 muestras de validacion; las metricas tienen alta varianza y no son fiables para extrapolar a produccion.
- La clase `chisel` presenta Precision y Recall de 0,0 % en la evaluacion por clase, pese a un AP@50 del 29,1 %; el modelo practicamente no detecta cinceles.
- Sesgo de dominio: entrenado exclusivamente con imagenes egocentricas de 1920x1080 de un unico origen; el rendimiento puede degradarse con otras camaras, iluminacion o encuadres.
- Riesgo de falsos positivos y negativos elevado dado el bajo recall global (33,2 % en caja).
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO; el uso comercial requiere licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- No hay informacion sobre sesgos demograficos ni sobre cuantizacion o exportacion a formatos ligeros.
- Metricas no verificadas (`verified: false` en el model-index); deben tomarse como declaraciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/woodcarving-tools-egocentric-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/woodcarving-tools-egocentric-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.23601252
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/geleneksel-ahsap-oymacilik-aletleri-bolutleme-yolo26s-seg
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics

# berkimren/wound-healing-scratch-assay-yolo26s-seg-640-v1

## Resumen

El modelo `wound-healing-scratch-assay-yolo26s-seg-640-v1`, publicado por el usuario `berkimren`, es un modelo de segmentación de instancias basado en la arquitectura Ultralytics YOLO26S-SEG, entrenado específicamente para delimitar el area de la herida (la zona sin celulas) en ensayos de scratch (wound healing assay) a partir de imagenes de microscopia en campo claro. Resuelve un problema concreto de analisis de imagen biomedica: la cuantificacion automatizada de la migracion celular, tarea que normalmente se realiza de forma manual o con umbrales de intensidad poco robustos.

El modelo se ha afinado desde pesos preentrenados en COCO a una resolucion de 640 px durante un maximo de 100 epocas sobre una unica GPU, trabajando con una unica clase (`wound`) sobre imagenes de celulas endoteliales y de la linea SKOV-3. Su relevancia inmediata es practica: ofrece un baseline reproducible y publico para pipelines de high-content screening en laboratorio, con metricas reportadas de mAP@50 del 91,5 % en cajas y 91,9 % en mascaras.

Al ser un modelo especializado de vision, no es un modelo de lenguaje: no tiene ventana de contexto, no genera texto y no soporta multiples idiomas. Su utilidad se mide en calidad de mascara, velocidad de inferencia y encaje en el flujo de trabajo de microscopia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (variante S, segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos nativos ultralytics; exportaciones a ONNX/TensorRT no documentadas en la ficha) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento bajo CC BY 4.0 |
| Formato de pesos | `best.pt` (formato nativo de Ultralytics) |
| Biblioteca de inferencia | ultralytics |
| Pipeline | image-segmentation |
| Resolucion de entrenamiento | 640 px |
| Numero de clases | 1 (`wound`) |
| Repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26S-SEG de Ultralytics, un detector de una sola etapa con rama de segmentacion para producir mascaras de instancia por objeto. Se ha afinado desde pesos preentrenados en COCO, a 640 px, durante hasta 100 epocas y en una sola GPU. No se documentan innovaciones tecnicas adicionales en la ficha mas alla del propio pipeline Ultralytics.

Los datos de entrenamiento provienen del dataset `berkimren/wound-healing-scratch-assay-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.23453791), compuesto por 1.363 imagenes de campo claro y 1.350 poligonos anotados para la clase `wound`; 150 imagenes con herida cerrada quedan sin etiquetar. Se mantiene el split v3 de la fuente (903 / 213 / 247 imagenes de entrenamiento, validacion y test), con las imagenes SKOV-3 divididas por pocillo fisico para evitar fuga de datos. El entrenamiento se ejecuto en la plataforma EVREN.

## Capacidades

- Segmentacion de instancias de la zona de herida (clase unica `wound`) en imagenes de microscopia en campo claro, devolviendo cajas y mascaras.
- Inferencia sobre imagenes a 640 px mediante la API `YOLO.predict` de Ultralytics.
- Deteccion de la region de herida a partir de imagenes anotadas de celulas endoteliales y de la linea SKOV-3.
- Capacidades de procesamiento por lotes y exportacion derivadas de la propia libreria Ultralytics (no documentadas especificamente en la model card).
- No dispone de capacidades de generacion de texto, razonamiento linguistico, codigo, matematicas, tool calling, agentes ni vision multimodal generalista.

## Casos de uso

- Cuantificacion automatizada de ensayos de scratch: el modelo segmenta el area de herida en cada imagen de campo claro y permite calcular el porcentaje de cierre a lo largo del tiempo, sustituyendo el trazado manual.
- Screening de farmacos que inhiben o aceleran la migracion celular: integrar la inferencia en un pipeline de high-content screening para medir el area de herida por pocillo y comparar condiciones experimentales.
- Analisis de lineas celulares especificas: entrenado con imagenes de celulas endoteliales y SKOV-3, es adecuado para reproducir protocolos de wound healing sobre esas lineas y con distribucion de pocillos similar.
- Control de calidad en laboratorio: usar las mascaras y confidencias como señal de consistencia en la adquisicion de imagenes de microscopia, detectando pocillos mal enfocados o con herida no visible.
- Generacion de anotaciones asistidas: emplear las mascaras predichas como punto de partida para anotar nuevas imagenes del mismo tipo, reduciendo el coste de etiquetado.
- Docencia e investigacion en imagen biomedica: baseline reproducible (AGPL-3.0, dataset CC BY 4.0) para comparar tecnicas alternativas de segmentacion o de aumentado de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 91,5 % | 91,9 % |
| mAP@50-95 | 69,7 % | 74,6 % |
| Precision | 89,1 % | 89,2 % |
| Recall | 85,0 % | 85,5 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| wound | 91,5 % | 91,8 % | 83,8 % |

Dataset de evaluacion: Wound area segmentation in scratch assays (endothelial and SKOV-3 cells, 1 class), tipo `berkimren/wound-healing-scratch-assay-yoloseg`. Los valores `box mAP@50` y `box mAP@50-95` aparecen ademas en el model-index con los valores 0,91492 y 0,69666.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; por la variante S y la resolucion de 640 px es habitual que el modelo requiera menos de 4 GB, pero no se aporta dato confirmado.
- GPU recomendadas: no disponible; el autor solo indica que el entrenamiento se ejecuto en una unica GPU sin especificar modelo.
- Encaje en GPU de consumo: no confirmado en la ficha; por tamano de la variante YOLO26S-SEG es probable que quepa en GPU de consumo modernas, pero no hay dato publicado.
- Opciones de despliegue: mediante la libreria Ultralytics (Python) cargando `best.pt`; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wound-healing-scratch-assay-yolo26s-seg-640-v1 | YOLO26S-SEG | no disponible | no aplica | AGPL-3.0 | Hugging Face |
| YOLO11-SEG (Ultralytics, fine-tuning) | YOLO11-SEG | no disponible en la ficha | no aplica | AGPL-3.0 | Ultralytics HUB |
| Mask R-CNN de referencia (dataset fuente) | Mask R-CNN | no disponible | no aplica | no disponible | referenciado en Zenodo (DOI 10.5281/zenodo.23453791) |
| Segment Anything (SAM) con prompting | Transformer vision | no disponible | no aplica | no disponible | Meta |

Los modelos de referencia del dataset fuente se mencionan en la ficha ("The models of the source record are not included") sin especificar su arquitectura ni sus metricas. No se dispone de una comparativa de rendimiento entre alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en un unico tipo de tarea (segmentacion del area de herida) y una unica clase (`wound`); no debe extrapolarse a otras clases, modalidades o escalas de microscopia.
- Las 150 imagenes con herida cerrada del dataset estan sin etiquetar; este tipo de imagenes puede afectar al comportamiento del modelo en condiciones de cierre completo.
- El recall reportado (83,8 % para la clase `wound`) indica margen de mejora en la deteccion de instancias.
- Los resultados de benchmark son declarados por el autor y no estan verificados (`verified: false`).
- Riesgo de sobreajuste a las condiciones de adquisicion del dataset de entrenamiento (iluminacion, aumento, linea celular, densidad de siembra).
- Licencia AGPL-3.0 en los pesos: el uso comercial exige una licencia Enterprise de Ultralytics; el incumplimiento tiene implicaciones legales.
- Los datos de entrenamiento son CC BY 4.0: se debe citar a los autores del dataset en trabajos derivados.
- No se documentan sesgos especificos, pero al tratarse de un dataset con dos lineas celulares concretas la generalizacion a otras lineas es incierta.
- No hay informacion sobre cuantizacion ni despliegue en entornos de produccion; el autor solo proporciona un ejemplo de inferencia en Python.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/wound-healing-scratch-assay-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/wound-healing-scratch-assay-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.23453791
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/cizik-testinde-yara-alani-bolutleme-yara-iyil-yolo26s-seg

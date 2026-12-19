# clenivaldo/YOLO_Models_for_Electrophoresis

## Resumen

`clenivaldo/YOLO_Models_for_Electrophoresis` es un repositorio de pesos entrenados de deteccion de objetos basados en la familia YOLO, especializados en el analisis de imagenes de geles de electroforesis. Lo desarrolla el autor de Hugging Face clenivaldo (C. P. Da Silva y colaboradores, segun la referencia cientifica de la model card) y resuelve un problema concreto de bioinformatica: localizar y clasificar automaticamente bandas, marcadores moleculares y pocillos en imagenes de gel, tareas que habitualmente se realizan de forma manual o con umbralado de imagen poco robusto.

El repositorio agrupa checkpoints de siete arquitecturas YOLO distintas (v5, v6, v7, v8, v9, v10 y v11), lo que permite comparar variantes sobre el mismo dominio con un unico pipeline de inferencia basado en Ultralytics. El modelo entrenado con mejor rendimiento reportado es YOLOv11, con un mAP del 95,0 % sobre cinco clases de objeto (B, L, M, P y Pc). El tamano total del repositorio es de 1,3 GB, coherente con el almacenamiento conjunto de multiples checkpoints.

Es relevante ahora porque ofrece una alternativa reproducible y de codigo abierto (sin licencia declarada en el repositorio, lo que conviene verificar) frente a pipelines ad hoc de analisis de geles, y porque la model card documenta parametros de inferencia concretos (confianza 0,5, IoU 0,4, imagen 416 px) y un script de ejemplo listo para ejecutar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deteccion de objetos YOLO (variantes v5, v6, v7, v8, v9, v10 y v11) |
| Parametros totales | no disponible (depende de la variante; no se especifica) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; entrada de imagen) |
| Licencia | no disponible |
| Formato de pesos | checkpoints `.pt` de PyTorch/Ultralytics (p. ej. `yolov11.pt`, `yolov8.pt`, `best.pt`) |

Parametros de inferencia documentados en la model card:

| Parametro | Valor |
|---|---|
| Umbral de confianza | 0,5 |
| Umbral IoU | 0,4 |
| Tamano de imagen de entrada | 416 px |
| Numero de clases | 5 (B, L, M, P, Pc) |

Clases de objeto:

| Clase | Descripcion |
|---|---|
| B | Banda (band) |
| L | Region de marcador (marker region) |
| M | Marcador individual (individual marker) |
| P | Region de pocillo (well region) |
| Pc | Pocillo individual (individual well) |

## Arquitectura y entrenamiento

Los modelos son detectores de objetos de una etapa de la familia YOLO (You Only Look Once), en sus variantes v5 a v11. Cada checkpoint corresponde a una arquitectura distinta entrenada sobre el mismo dominio de imagenes de geles de electroforesis, con cinco clases de salida orientadas a la identificacion de bandas, regiones de marcador, marcadores individuales, regiones de pocillo y pocillos individuales. La model card no detalla el backbone concreto, el numero de parametros por variante ni si se emplearon tecnicas como attention lineal, decodificacion especulativa o reparametrizacion, por lo que esos datos deben considerarse no disponibles.

Tampoco se documentan el numero de imagenes de entrenamiento, la composicion del dataset, el esquema de aumentado de datos ni si hubo etapas de ajuste fino o validacion cruzada. La unica informacion cuantitativa sobre el entrenamiento es la tabla de mAP experimental por variante (seccion de benchmarks). La referencia cientifica asociada es Da Silva, C. P. et al. (2025), *Detection and Analysis of Electrophoresis Gels Using YOLO*, IEEE Transactions on Computational Biology and Bioinformatics, con DOI 10.1109/TCBBIO.2025.3605844, que es donde deberia consultarse la metodologia completa de entrenamiento.

## Capacidades

- Deteccion de objetos en imagenes de geles de electroforesis con cinco clases: bandas (B), regiones de marcador (L), marcadores individuales (M), regiones de pocillo (P) y pocillos individuales (Pc).
- Inferencia sobre imagenes RGB mediante el pipeline de Ultralytics (`YOLO(...).predict(...)`), con control de umbral de confianza, umbral IoU y tamano de imagen.
- Salida con anotaciones visuales y guardado de resultados en disco (`save=True`, directorio de proyecto y nombre de prediccion configurables).
- Intercambio de variantes de arquitectura (v5 a v11) cambiando la ruta del checkpoint, lo que permite comparar modelos sobre las mismas imagenes.
- Descarga programatica de pesos desde Hugging Face Hub con `hf_hub_download`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes, multilingue, thinking mode, audio ni video: es exclusivamente un detector de objetos de dominio especifico.

## Casos de uso

- Cuantificacion de bandas en geles de electroforesis: el modelo detecta las bandas (clase B) y sus cajas delimitadoras, lo que permite contar bandas por carril y estimar intensidades o posiciones relativas de forma automatizada en lugar de revisar el gel a ojo.
- Analisis de marcadores moleculares: las clases L (region de marcador) y M (marcador individual) permiten localizar la escalera de pesos moleculares y sus bandas constituyentes, paso previo para calibrar el tamano de las bandas de las muestras.
- Localizacion de pocillos de carga: las clases P y Pc identifican la region de pocillos y cada pocillo individual, lo que facilita alinear cada carril con su muestra y automatizar el mapeo pocillo-banda.
- Control de calidad en laboratorio: ejecutar el detector sobre cada gel recien imageado para comprobar que se han cargado todos los pocillos y que las bandas esperadas aparecen, marcando geles anómalos para revision manual.
- Procesamiento por lotes de archivos historicos: con el script de inferencia y `hf_hub_download`, se puede recorrer un directorio de imagenes de gel y generar anotaciones y recuentos de forma reproducible, util para digitalizar series experimentales antiguas.
- Comparativa de arquitecturas YOLO en un dominio cientifico: el repositorio incluye checkpoints de v5 a v11, por lo que un investigador puede evaluar que variante ofrece mejor relacion precision-coste computacional en su propio conjunto de geles antes de fijar una arquitectura en produccion.
- Integracion en pipelines de bioinformatica: la salida de Ultralytics (cajas, clases y confianzas) puede convertirse a JSON o CSV y encadenarse con herramientas de analisis posteriores (calculo de pesos moleculares, densitometria) sin intervencion manual.
- Docencia y prototipado: el ejemplo `yolo.py` de la model card sirve como plantilla minima para ensenar deteccion de objetos aplicada a imagenes cientificas con dependencias reducidas (Ultralytics, Pillow, huggingface_hub).

## Benchmarks y rendimiento

La model card reporta resultados experimentales de mAP (%) por variante de arquitectura:

| Modelo | mAP (%) |
|---|---:|
| YOLOv5 | 92,2 |
| YOLOv6 | 94,6 |
| YOLOv7 | 94,3 |
| YOLOv8 | 94,8 |
| YOLOv9 | 94,6 |
| YOLOv10 | 93,8 |
| YOLOv11 | 95,0 |
| YOLOv12 | 90,9 |

YOLOv11 obtiene el mAP mas alto reportado (95,0 %). No se especifica en la informacion disponible el conjunto de validacion, el desglose de mAP por clase, ni metricas de precision/recall, latencia o throughput. Tampoco se indica si los valores proceden de un split interno o de un conjunto externo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al ser modelos YOLO de deteccion con entrada de 416 px, el consumo es bajo en terminos relativos, pero no se publican cifras por variante.
- GPU recomendadas: no disponible. Cualquier GPU compatible con PyTorch y Ultralytics deberia poder ejecutar la inferencia; no se indican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente si, dado el tipo de modelo y el tamano de entrada, pero la model card no lo confirma ni indica que GPU de consumo se ha probado.
- Opciones de despliegue: el flujo documentado es Python 3.9+, PyTorch y Ultralytics, con carga de checkpoints `.pt` mediante `YOLO(str(MODEL_PATH))`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos). Tampoco se documenta exportacion a ONNX, TensorRT u otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas frente a otros detectores de objetos aplicados a geles de electroforesis. La unica comparativa interna es entre las propias variantes YOLO incluidas en el repositorio:

| Modelo | mAP (%) reportado | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| YOLOv5 | 92,2 | no disponible | no aplica | no disponible | incluido en el repo |
| YOLOv6 | 94,6 | no disponible | no aplica | no disponible | incluido en el repo |
| YOLOv7 | 94,3 | no disponible | no aplica | no disponible | incluido en el repo |
| YOLOv8 | 94,8 | no disponible | no aplica | no disponible | incluido en el repo |
| YOLOv9 | 94,6 | no disponible | no aplica | no disponible | incluido en el repo |
| YOLOv10 | 93,8 | no disponible | no aplica | no disponible | incluido en el repo |
| YOLOv11 | 95,0 | no disponible | no aplica | no disponible | incluido en el repo |
| YOLOv12 | 90,9 | no disponible | no aplica | no disponible | incluido en el repo |

Alternativas externas de la misma categoria (detectores de objetos de proposito general o especializados en imagenes cientificas) no se han evaluado en la informacion proporcionada, por lo que no se ofrece comparativa con ellas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al estar entrenado sobre un dominio muy especifico (geles de electroforesis), el rendimiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion; la model card no reporta matrices de confusion ni curvas precision-recall por clase.
- Limitaciones de contexto o idioma: no aplica (modelo de vision). La resolucion de entrada documentada es de 416 px; el comportamiento con imagenes de mayor resolucion o geles de baja calidad no se especifica.
- Restricciones de licencia: la licencia no esta declarada en el repositorio, por lo que el uso comercial no puede asumirse como permitido sin consultar al autor o la publicacion asociada. Cada variante YOLO puede ademas estar sujeta a la licencia de su implementacion original (Ultralytics y proyectos YOLO de terceros), que no se detalla aqui.
- Compatibilidad de checkpoints: la propia model card advierte de que cada checkpoint debe ser compatible con la implementacion instalada y que algunas versiones de YOLO pueden requerir dependencias o procedimientos de carga especificos.
- Reproducibilidad: no se documentan el dataset, los hiperparametros de entrenamiento ni el split de validacion, lo que dificulta reproducir los mAP reportados.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; conviene validar los pesos antes de usarlos en produccion.
- Sin cuantizacion ni formatos alternativos documentados: no hay indicacion de pesos en GGUF, ONNX o TensorRT, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/clenivaldo/YOLO_Models_for_Electrophoresis
- Publicacion cientifica (DOI): https://doi.org/10.1109/TCBBIO.2025.3605844
- Registro en PubMed: https://pubmed.ncbi.nlm.nih.gov/40902059/

# berkimren/grassland-plants-uav-gheorghieni-yolo26s-seg-640-v1

## Resumen

`grassland-plants-uav-gheorghieni-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, publicado por el usuario `berkimren`, para identificar generos de plantas de pradera en imagenes aereas capturadas con dron en Gheorghieni (Transilvania, Rumania). Resuelve una tarea de vision por computador aplicada a ecologia y agricultura: delimitar con mascaras poligonales individuos vegetales de ocho generos distintos sobre ortomosaicos y fotografias UAV de alta resolucion.

El modelo se entrena a partir de pesos preentrenados en COCO, a una resolucion de entrada de 640 px y durante un maximo de 100 epocas sobre una unica GPU. Su relevancia actual es limitada y de caracter experimental: el propio autor lo describe como una linea base (baseline) y no como un detector terminado, con metricas de validacion bajas (mAP@50 de caja del 13,3 % y de mascara del 12,3 %). Aun asi, resulta util como punto de partida reproducible para quien trabaje en segmentacion de vegetacion con datos UAV y quiera comparar arquitecturas o estrategias de entrenamiento sobre el mismo conjunto de datos anotado (88 fotografias y 6.548 poligonos).

El repositorio ocupa 0,0 GB (solo contiene el peso `best.pt` y ficheros de configuracion), no registra descargas ni likes en el momento de la consulta y fue creado y actualizado el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (detector single-stage con rama de segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible (formato de pesos PyTorch `best.pt`) |
| Idiomas soportados | no disponible (no aplica; salida de 8 clases de generos vegetales) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (compatible con el cargador de Ultralytics) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Ultralytics YOLO26S-SEG, una familia de detectores de una sola etapa con cabezal dual de cajas y mascaras para segmentacion de instancias. El tamaño `S` corresponde a la variante pequena de la familia YOLO26. La entrada de inferencia y de entrenamiento esta fijada a 640 px, coherente con la resolucion practica de los recortes derivados de fotografia UAV. No se han publicado detalles sobre el numero exacto de capas, canales, parametros totales ni sobre la funcion de perdida o el uso de tecnicas como asignacion dinamica de etiquetas o decodificacion especulativa.

El entrenamiento parte de pesos preentrenados en COCO y se ejecuta hasta 100 epocas en una sola GPU sobre la plataforma EVREN (`evren.ssyz.org.tr`). El conjunto de datos es `berkimren/grassland-plants-uav-gheorghieni-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.25230909), compuesto por 88 fotografias de dron de alta resolucion y 6.548 poligonos anotados. La particion es por bloques contiguos segun el momento de captura (70 imagenes para entrenamiento y 18 para validacion), ya que el dataset original no define un split. El autor no documenta el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo esperable en un modelo de vision supervisado. Tampoco se detalla si hubo aumento de datos, mixup, mosaic o tecnicas especificas de AMP.

## Capacidades

- Segmentacion de instancias de vegetacion en imagenes UAV: devuelve cajas, mascaras y etiquetas de clase para cada individuo detectado.
- Clasificacion en 8 generos vegetales: `Pimpinella_sp.`, `Equisetum_sp.`, `Matricaria_sp.`, `Erigeron_sp.`, `Sonchus_sp.`, `Cirsium_sp.`, `Mentha_sp.` y `Centaurea_sp.`.
- Inferencia directa con la libreria Ultralytics a traves de `YOLO(...).predict(imgsz=640)`.
- Extraccion de metricas por imagen y por clase (cajas, mascaras, confianza y NMS) para postprocesado en pipelines agronomicos.
- Capacidad limitada de generalizacion: las clases `Mentha_sp.` y `Centaurea_sp.` obtienen AP@50 del 0 %, por lo que en la practica el modelo solo detecta de forma fiable `Pimpinella_sp.` (AP@50 = 47,4 %) y parcialmente `Equisetum_sp.` y `Matricaria_sp.` (en torno al 13 %).
- No dispone de soporte de tool calling, generacion de texto, razonamiento multietapa ni capacidades multilingues: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Cartografia piloto de vegetacion en praderas: el modelo puede generar mascaras preliminares de generos vegetales sobre ortomosaicos UAV para revision manual por un botanico. Dado su bajo recall, debe usarse como preetiquetado asistido y no como salida final.
- Preanotacion para nuevos datasets: al devolver mascaras en formato Ultralytics, es posible integrarlo en un flujo de etiquetado semiautomatico (por ejemplo con CVAT o Label Studio) y acelerar la creacion de datasets adicionales en otras localizaciones.
- Deteccion selectiva de `Pimpinella_sp.`: es la unica clase con AP@50 cercano al 50 %, por lo que tiene sentido en estudios centrados en este genero donde la precision alcanza el 48,8 % y el recall el 54,1 %.
- Linea base de investigacion: util para comparar tecnicas de segmentacion (resolucion de entrada, backbone, aumentos de datos, epocas) sobre el mismo dataset de Gheorghieni antes de invertir en modelos mas grandes.
- Uso docente y demostraciones de YOLO-SEG: por su sencillez de carga con `ultralytics` y su tamano reducido, sirve para ilustrar flujos de entrenamiento e inferencia de segmentacion de instancias en imagenes aereas.
- Monitorizacion de biodiversidad con supervision humana: en escenarios de explotacion ecologica donde un operador valida manualmente cada mascara, el modelo aporta un primer cribado valido, siempre que se documente la tasa de fallos observada.
- Analisis de cobertura en parcelas con `Pimpinella_sp.`: combinando las mascaras con la georreferenciacion de la imagen se puede estimar superficie ocupada, aunque la fiabilidad es baja fuera de la clase dominante.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 13,3 % | 12,3 % |
| mAP@50-95 | 6,8 % | 5,3 % |
| Precision | 20,6 % | 20,0 % |
| Recall | 16,0 % | 14,8 % |

Resultados por clase (caja, segun la model card):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Pimpinella_sp. | 47,4 % | 48,8 % | 54,1 % |
| Equisetum_sp. | 13,2 % | 24,3 % | 18,9 % |
| Matricaria_sp. | 13,0 % | 23,4 % | 11,8 % |
| Erigeron_sp. | 10,7 % | 14,3 % | 19,8 % |
| Sonchus_sp. | 9,1 % | 31,6 % | 8,7 % |
| Cirsium_sp. | 6,4 % | 13,5 % | 9,0 % |
| Mentha_sp. | 0,0 % | 100,0 % | 0,0 % |
| Centaurea_sp. | 0,0 % | 0,0 % | 0,0 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Para una variante `S` de YOLO-SEG a 640 px, la inferencia en FP32 es habitual en tarjetas con 4-6 GB, pero este dato no esta confirmado por el autor.
- GPU de entrenamiento: 1 GPU, modelo no especificado; el entrenamiento se realizo en la plataforma EVREN.
- Compatibilidad con GPU de consumo: previsiblemente si en tarjetas con 6 GB o mas (GTX 1660 Ti, RTX 3060, RTX 4060), aunque el autor no aporta mediciones.
- Opciones de despliegue: la libreria `ultralytics` (carga directa de `best.pt`), exportacion a ONNX/TorchScript/OpenVINO/TensorRT mediante la API de Ultralytics (no documentada en la ficha). No se menciona soporte directo para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos comparativos publicados en la informacion disponible. Como referencia generica, cualquier modelo de la familia YOLO-SEG (por ejemplo YOLOv8-SEG o YOLO11-SEG de Ultralytics) comparte arquitectura, licencia AGPL-3.0 y flujo de despliegue con este modelo, pero no se dispone de comparativas especificas sobre el dataset de Gheorghieni.

| Modelo | Parametros | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grassland-plants-uav-gheorghieni-yolo26s-seg-640-v1 | no disponible | 640 px | mAP@50 caja 13,3 % / mascara 12,3 % | AGPL-3.0 | Hugging Face |
| YOLOv8-SEG / YOLO11-SEG (Ultralytics) | no disponible | configurable (640 px habitual) | no comparado en este dataset | AGPL-3.0 | libreria Ultralytics |
| Otros modelos de segmentacion de vegetacion UAV | no disponible | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo: el propio autor advierte que las metricas son bajas y que debe tratarse como linea base, no como detector terminado. mAP@50 de caja del 13,3 % y de mascara del 12,3 %; mAP@50-95 de 6,8 % en caja.
- Dos clases sin rendimiento: `Mentha_sp.` y `Centaurea_sp.` obtienen AP@50 = 0 %, por lo que en la practica el modelo no las detecta.
- `Mentha_sp.` muestra una precision del 100 % con recall del 0 %: cualquier metrica aparentemente alta de esa clase es un artefacto del desbalance y no debe interpretarse como capacidad real.
- Riesgo alto de falsos positivos y falsos negativos (precision 20,6 % y recall 16,0 % globales).
- Sesgo geografico y de dominio: el modelo se ha entrenado exclusivamente con imagenes de Gheorghieni (Transilvania); el propio autor separa el sitio de Angofa por tener una lista de clases distinta. No hay evidencia de generalizacion a otras regiones, altitudes, iluminaciones o camaras.
- Sin validacion cruzada: la particion es por bloques contiguos segun el momento de captura (70 train / 18 val), lo que puede inflar o sesgar la estimacion de rendimiento si condiciones de captura similares aparecen en ambos conjuntos.
- Restriccion de licencia: los pesos se distribuyen bajo AGPL-3.0 por haberse generado con Ultralytics YOLO. Cualquier uso comercial exige licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0: es obligatorio citar a Martinovici, D. P. (2026), DOI 10.5281/zenodo.25230909.
- No se han publicado cuantizaciones (INT8, FP16, GGUF), ni mediciones de latencia o memoria; cualquier despliegue en produccion debe validarse localmente.
- Repositorio sin traccion (0 descargas y 0 likes al momento de la consulta), lo que limita la probabilidad de mantenimiento o soporte de la comunidad.
- No se especifica la version exacta de Ultralytics con la que se entrenaron los pesos; incompatibilidades entre versiones pueden afectar la carga de `best.pt`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/grassland-plants-uav-gheorghieni-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/grassland-plants-uav-gheorghieni-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.25230909
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-goruntulerinde-cayir-bitki-cinsleri-bolut-yolo26s-seg-0269f9

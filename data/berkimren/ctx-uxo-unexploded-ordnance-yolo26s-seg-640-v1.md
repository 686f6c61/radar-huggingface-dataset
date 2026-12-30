# berkimren/ctx-uxo-unexploded-ordnance-yolo26s-seg-640-v1

## Resumen

ctx-uxo-unexploded-ordnance-yolo26s-seg-640-v1 es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, publicado por el usuario berkimren, especializado en la deteccion y segmentacion de municiones sin explosionar (UXO, unexploded ordnance) en 12 clases. Resuelve el problema de identificar restos de municion en fotografias, un paso previo a la retirada segura en escenarios de desminado humanitario y desactivacion de explosivos (EOD).

El modelo parte de pesos preentrenados en COCO y se ha ajustado a 640 px durante un maximo de 100 epocas sobre una unica GPU, empleando el dataset CTX-UXO (3.520 imagenes, 15.449 poligonos en 12 clases). Es relevante porque ofrece una linea base reproducible y abierta para una tarea con muy pocos modelos publicos especificos, aunque sus resultados en clases raras son claramente insuficientes para uso operativo.

La arquitectura es una red convolucional de segmentacion de instancias de la familia YOLO (Ultralytics YOLO26S-SEG), con salidas simultaneas de cajas y mascaras. El modelo se distribuye bajo licencia AGPL-3.0 y no incluye informacion sobre parametros, contexto ni idiomas, que no aplican o no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (segmentacion de instancias, variante S de la familia YOLO26) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato .pt de Ultralytics; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase estan en ingles en minusculas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch .pt (Ultralytics), archivo best.pt |
| Biblioteca | ultralytics |
| Tarea (pipeline) | image-segmentation |
| Resolucion de entrenamiento | 640 px |
| Numero de clases | 12 |

## Arquitectura y entrenamiento

Se trata de una red de segmentacion de instancias de la familia YOLO26 de Ultralytics, en su variante S (small) y con cabeza de segmentacion (SEG). El entrenamiento parte de pesos preentrenados en COCO y se ejecuta durante hasta 100 epocas a 640 px de resolucion sobre una unica GPU. El modelo produce, para cada instancia detectada, una caja delimitadora y una mascara de segmentacion, con 12 clases de salida: grenade, mortar_bomb, projectile, cartridge_magazine, rocket, aviation_bomb, rpg, cartridge, sea_mine, fuse, antisubmarine_bomb y landmine.

Los datos de entrenamiento provienen del dataset CTX-UXO (berkimren/ctx-uxo-unexploded-ordnance-yoloseg, CC BY 4.0, DOI 10.5281/zenodo.17052675), que contiene 3.520 fotografias y 15.449 poligonos. El reparto original se mantiene (2.461 / 530 / 529 imagenes de train/val/test). Las clases mas representadas son projectile (6.121 poligonos), grenade (4.269) y mortar_bomb (3.399); las menos representadas son sea_mine (5) y antisubmarine_bomb (6). Los nombres de clase se pasaron a minusculas y las imagenes se reescalaron a 1.280 px en el lado mayor. La model card advierte de que 58 de las 1.059 imagenes de validacion y test son casi identicas a alguna imagen de entrenamiento, por lo que puede haber fuga de datos. No se documentan fases de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos con cajas delimitadoras en imagenes, con 12 clases de municiones sin explosionar.
- Segmentacion de instancias: genera una mascara por objeto detectado, ademas de la caja.
- Clasificacion de la clase de municion entre las 12 categorias del dataset CTX-UXO.
- Inferencia sobre imagenes individuales a traves de la API de Ultralytics (`model.predict("image.jpg", imgsz=640)`).
- Capacidad de ejecucion en GPU unica durante el entrenamiento (el autor indica 1 GPU, hasta 100 epocas).
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, modo thinking, vision generativa y audio: no disponibles (es un modelo de vision puro, no un modelo de lenguaje).
- Entrada de imagen con reescalado a 640 px en inferencia.

## Casos de uso

- Apoyo a la priorizacion de reconocimiento en desminado humanitario: el modelo segmenta y clasifica objetos candidatos aUXO en fotografias de campo, permitiendo a los equipos ordenar las areas a inspeccionar primero. Es adecuado por su salida de mascaras por instancia y su ligereza (variante S), aunque solo como apoyo, nunca para decisiones de seguridad.
- Documentacion automatica de hallazgos en informes de EOD: las cajas y mascaras generadas se pueden incrustar en informes para ilustrar la posicion y morfologia de los objetos detectados, facilitando la revision por parte de especialistas.
- Prefiltrado en pipelines de analisis de imagenes aereas o de dron: el modelo sirve como primer filtro para descartar imagenes sin objetos de interes antes de enviarlas a revision humana o a modelos de mayor resolucion.
- Generacion de conjuntos de datos etiquetados de forma asistida: las predicciones pueden usarse como borrador inicial de etiquetas en nuevas imagenes, que despues se corrigen manualmente, acelerando la anotacion de nuevos datos de desminado.
- Prototipos de investigacion en vision aplicada a defensa: sirve como linea base reproducible (dataset y superparametros publicados) para comparar mejoras en deteccion de UXO con arquitecturas mas grandes o con tecnicas de aumento de datos.
- Formacion y simulacion en entornos academicos: el modelo permite construir demostraciones de deteccion de municiones en asignaturas de vision por computador o de gestion de riesgos, usando las etiquetas en ingles del dataset.
- Analisis retrospectivo de archivos fotograficos de zonas afectadas por conflictos: se puede ejecutar en lote sobre carpetas de imagenes para localizar y contar objetos de las clases mas fiables (grenade, mortar_bomb, projectile) y generar estadisticas descriptivas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el dataset CTX-UXO (12 clases), segun la model card:

| Metrica | Caja (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 44,0 % (0,44013) | 41,1 % |
| mAP@50-95 | 33,1 % (0,33083) | 30,4 % |
| Precision | 62,3 % | 56,0 % |
| Recall | 49,5 % | 46,6 % |

Desglose por clase (AP@50, precision, recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| grenade | 93,4 % | 86,1 % | 90,5 % |
| mortar_bomb | 84,5 % | 55,6 % | 88,1 % |
| projectile | 83,3 % | 54,4 % | 88,2 % |
| cartridge_magazine | 66,6 % | 51,8 % | 69,6 % |
| rocket | 52,4 % | 100,0 % | 31,9 % |
| aviation_bomb | 43,5 % | 26,2 % | 72,7 % |
| rpg | 31,4 % | 63,0 % | 25,0 % |
| cartridge | 27,4 % | 23,1 % | 29,0 % |
| sea_mine | 24,9 % | 22,2 % | 100,0 % |
| fuse | 12,2 % | 46,6 % | 10,5 % |
| antisubmarine_bomb | 2,8 % | 100,0 % | 0,0 % |
| landmine | 0,0 % | 100,0 % | 0,0 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Las especificaciones de la variante YOLO26S-SEG no se incluyen en la informacion proporcionada; por su tamano (variante S) se espera que quepa en GPUs de consumo, pero no hay datos confirmados.
- GPU recomendadas: no disponible. El autor indica que el entrenamiento se realizo en 1 GPU, sin especificar el modelo.
- Cabe en GPU de consumo: no disponible con datos confirmados; la variante S de la familia YOLO es de tamano reducido y, en general, la familia YOLO en variantes S suele ejecutarse en GPUs de consumo, pero esta afirmacion no consta en la informacion del modelo.
- Opciones de despliegue: Ultralytics YOLO en Python (`YOLO(...).predict(...)`), a traves de la libreria `ultralytics`; no se documentan exportaciones a otros formatos (ONNX, TensorRT, OpenVINO) ni despliegue con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ctx-uxo-unexploded-ordnance-yolo26s-seg-640-v1 | YOLO26S-SEG (segmentacion de instancias, 12 clases UXO) | no disponible | 640 px (entrenamiento e inferencia) | AGPL-3.0 (pesos) | Hugging Face, 0 descargas, 0 likes |
| CTX-UXO dataset | Dataset de referencia (no es un modelo) | no aplica | 3.520 imagenes, 12 clases | CC BY 4.0 | Hugging Face + Zenodo |
| Modelo de deteccion de UXO alternativo | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; no es posible crear una comparativa numerica con alternativas de la misma categoria.

## Limitaciones y advertencias

- Resultados no fiables en clases raras: sea_mine (5 poligonos), antisubmarine_bomb (6 poligonos) y landmine presentan metricas nulas o muy bajas (AP@50 de 24,9 %, 2,8 % y 0,0 % respectivamente). La model card indica explicitamente que los resultados en clases raras no son fiables.
- Fuga de datos: 58 de las 1.059 imagenes de validacion y test son casi identicas a alguna imagen de entrenamiento, lo que puede inflar las metricas reportadas; las cifras deben interpretarse con cautela.
- No apto para decisiones de seguridad en el terreno: la model card advierte que el modelo no debe usarse para decisiones de seguridad sobre el terreno. Es un modelo de apoyo a la revision humana, no un sistema operativo de desminado.
- Riesgo de alucinacion y falsos positivos: precision global del 62,3 % (caja) y 56,0 % (mascara); en clases como aviation_bomb la precision cae al 26,2 % y en rpg al 25,0 %.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 porque se produjeron con Ultralytics YOLO; el uso comercial requiere una licencia enterprise de Ultralytics. El dataset de entrenamiento es CC BY 4.0 y obliga a citar a los autores (Craioveanu & Stamatescu, 2025).
- Dependencia de la libreria Ultralytics: la carga y la inferencia se realizan con `ultralytics` y `huggingface_hub`; no se documentan formatos alternativos exportados.
- Dominio muy especifico: la calidad de las predicciones depende de que las imagenes se parezcan a las del dataset CTX-UXO (resolucion, condiciones de captura, tipo de municiones); no se ha validado en otros dominios.
- Modelo reciente y sin adopcion publica: 0 descargas y 0 likes en el momento de la consulta; escasa trazabilidad y ausencia de resultados de terceros.
- Idiomas y sesgos no documentados: la model card no describe sesgos conocidos ni limitaciones linguisticas.
- Parametros y requisitos de hardware no documentados: no se ofrecen cifras de parametros ni de latencia, lo que dificulta comparar costes de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/ctx-uxo-unexploded-ordnance-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/ctx-uxo-unexploded-ordnance-yoloseg
- Dataset original (Zenodo, DOI 10.5281/zenodo.17052675): https://doi.org/10.5281/zenodo.17052675
- Pagina de entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/patlamamis-muhimmat-bolutleme-ve-tanima-ctx-u-yolo26s-seg
- Referencia de cita: Craioveanu, G. M., & Stamatescu, G. (2025). CTX-UXO: A Comprehensive Dataset for Detection and Identification of UneXploded Ordnances. Zenodo. https://doi.org/10.5281/zenodo.17052675 (CC BY 4.0).

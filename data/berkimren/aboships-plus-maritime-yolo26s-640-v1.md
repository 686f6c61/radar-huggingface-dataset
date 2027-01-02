# berkimren/aboships-plus-maritime-yolo26s-640-v1

## Resumen

aboships-plus-maritime-yolo26s-640-v1 es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado por berkimren para la deteccion de embarcaciones desde una plataforma movil (USV, buques de vigilancia o vigilancia costera). Parte de pesos preentrenados en COCO y se ha ajustado durante hasta 100 epocas a 640 px sobre el dataset ABOships-PLUS, un conjunto de imagenes capturadas desde un barco de pasajeros cerca de Turku (Finlandia).

El modelo resuelve la deteccion de cuatro clases maritimas concretas: ship, stationary (objetos fijos como boyas), sailboat y powerboat. Su relevancia radica en que los pesos estan listos para tareas de vigilancia maritima, evitacion de colisiones y sistemas de navegacion autonoma, aunque las metricas publicadas (mAP@50 de 0,69851) indican un rendimiento de linea base mas que de produccion critica.

Se distribuye en formato Ultralytics (.pt) con licencia AGPL-3.0, lo que condiciona su uso comercial sin licencia enterprise de Ultralytics. El tamano "S" de la familia YOLO26 y la resolucion de 640 px lo situan en el rango de modelos rapidos y desplegables en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una sola etapa basado en CNN, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos .pt en punto flotante; compatibles con exportacion a FP16/INT8 mediante Ultralytics, aunque no se documenta) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | .pt (Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de una sola etapa orientado a deteccion en tiempo real. Se inicializa desde pesos preentrenados en COCO y se ajusta con un entrenamiento supervisado de hasta 100 epocas a una resolucion de entrada de 640 px, ejecutado en una unica GPU sobre la plataforma EVREN.

Los datos de entrenamiento provienen del dataset ABOships-PLUS: 4.189 imagenes de 1280x720 px grabadas desde una camara situada en un barco de pasajeros cerca de Turku (Finlandia), con 16.626 cajas etiquetadas en cuatro clases (ship: 7.642; sailboat: 4.020; powerboat: 3.643; stationary: 1.321). Las imagenes se capturaron en 13 dias y el split es por dia (2.927 / 620 / 642 imagenes de entrenamiento, validacion y prueba). Segun la model card, los objetos muy pequenos fueron eliminados de las etiquetas por los autores originales y la cubierta del propio barco es visible en la parte inferior de cada imagen. No se documenta el uso de RLHF, DPO ni tecnicas especificas de aumento de datos mas alla del pipeline estandar de Ultralytics.

## Capacidades

- Deteccion de objetos en imagenes en cuatro clases maritimas: ship, stationary (boyas y objetos fijos), sailboat y powerboat.
- Inferencia a 640 px con cajas delimitadoras, implicitamente con puntuaciones de confianza y clases por deteccion (salida estandar de Ultralytics).
- Integracion directa en el ecosistema Ultralytics (`YOLO(...).predict(...)`) y exportacion a formatos de despliegue soportados por dicha libreria.
- Aplicable a imagenes individuales, video o flujo de camara (capacidad derivada del pipeline de Ultralytics YOLO, no documentada explicitamente en la model card).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues.
- No se documenta modo "thinking", vision multimodal adicional ni audio.

## Casos de uso

- Vigilancia costera automatizada: procesar imagenes de camaras fijas en puertos o litoral para detectar y clasificar embarcaciones (ship, sailboat, powerboat) y objetos fijos como boyas, empleando el modelo en un pipeline de deteccion continua a 640 px.
- Evitacion de colisiones en USV (vehiculos de superficie no tripulados): el modelo se entrenó con imagenes tomadas desde una embarcacion en movimiento, por lo que es adecuado para detectar otras embarcaciones en el campo de vision del USV y alimentar un modulo de planificacion de trayectoria.
- Conciencia situacional en puentes de mando: sistemas de asistencia que resaltan buques y veleros cercanos en tiempo real para operadores humanos, aprovechando la inferencia rapida de un modelo "S".
- Monitorizacion de trafico maritimo en travesias: analisis post-proceso de grabaciones de viaje para contar y clasificar embarcaciones por tramo horario y ruta.
- Investigacion y docencia en vision por computador: linea base reproducible con pesos publicos y dataset documentado (DOI Zenodo) para experimentos de deteccion en dominio maritimo.
- Sistemas de defensa y seguridad portuaria: deteccion de embarcaciones no autorizadas o anomalas en zonas restringidas, con la advertencia de que la licencia AGPL-3.0 condiciona el despliegue comercial.
- Benchmarking de modelos de deteccion en dominios especificos: comparar variantes YOLO o tecnicas de ajuste sobre el mismo split por dia del dataset ABOships-PLUS.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), evaluados sobre el dataset ABOships-PLUS (4 clases):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,69851 (69,9 %) |
| box mAP@50-95 | 0,34362 (34,4 %) |
| Precision | 71,2 % |
| Recall | 65,2 % |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| ship | 73,9 % | 72,0 % | 71,5 % |
| stationary | 73,5 % | 81,4 % | 64,5 % |
| sailboat | 69,5 % | 64,7 % | 67,2 % |
| powerboat | 59,2 % | 65,3 % | 55,4 % |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K y similares no aplican a un detector de objetos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; para un modelo YOLO de tamano "S" a 640 px se espera un consumo modesto (tipicamente inferior a 2 GB en FP16), pero el dato no esta confirmado por el autor.
- GPU recomendadas: no documentadas. Por tamano (variante S) y resolucion (640 px), cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090; el entrenamiento se realizo en 1 GPU sin especificar el modelo.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM; el dato exacto no esta publicado.
- Opciones de despliegue: libreria Ultralytics (`ultralytics` + `huggingface_hub` para descargar `best.pt`), con exportacion a los formatos que soporta Ultralytics (ONNX, TensorRT, TFLite, etc., no documentados en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencias de la misma familia y tarea, cabria situar otras variantes de YOLO (YOLO26 n/s/m/l/x, YOLOv8, YOLO11) y detectores de embarcaciones ajustados sobre ABOships-PLUS, pero no se dispone de datos de rendimiento de esos modelos en esta ficha.

| Modelo | Parametros | Contexto | mAP@50 (ABOships-PLUS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aboships-plus-maritime-yolo26s-640-v1 | no disponible | no aplica | 0,69851 (declarado) | AGPL-3.0 | Hugging Face |
| Otras variantes YOLO26 | no disponible | no aplica | no disponible | AGPL-3.0 / Enterprise | Ultralytics |
| Otros detectores maritimos sobre ABOships | no disponible | no aplica | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el dataset se capturo siempre en la misma ruta cerca de Turku (Finlandia) y desde la misma embarcacion; el modelo puede generalizar peor a otras geografias, condiciones de iluminacion, climas o tipos de camara.
- La cubierta del propio barco es visible en la parte inferior de todas las imagenes de entrenamiento, lo que puede inducir falsos positivos o dependencia de ese contexto visual.
- Los objetos muy pequenos fueron eliminados de las etiquetas originales, por lo que el modelo no esta entrenado para detectar embarcaciones lejanas o de pocos pixeles.
- Riesgo de confusion entre clases: powerboat obtiene el peor rendimiento (AP@50 de 59,2 %, recall 55,4 %), lo que sugiere confusion con sailboat o ship en escenas dificiles.
- El split por dia evita fuga de dias entre conjuntos, pero la ruta repetida cada dia limita la validez de la evaluacion como estimacion de generalizacion.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- El modelo es una linea base de 100 epocas en 1 GPU; sus metricas (mAP@50-95 de 0,34362) no son adecuadas para sistemas de seguridad critica sin validacion adicional en el dominio de despliegue.
- No se documentan cuantizaciones, latencias ni requisitos de hardware verificados, lo que obliga a medir el rendimiento real antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/aboships-plus-maritime-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/aboships-plus-maritime-yolo
- DOI del dataset ABOships-PLUS: https://doi.org/10.5281/zenodo.10469672
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/deniz-aracindan-gemi-ve-tekne-tespiti-aboship-yolo26s

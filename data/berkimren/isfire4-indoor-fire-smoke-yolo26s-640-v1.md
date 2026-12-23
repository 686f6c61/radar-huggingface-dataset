# berkimren/isfire4-indoor-fire-smoke-yolo26s-640-v1

## Resumen

`isfire4-indoor-fire-smoke-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26 en su variante "s" (small), entrenado para la deteccion de fuego y humo en interiores sobre el conjunto de datos ISFire-4 en su version "minimal" de cuatro clases. Lo publica el usuario de Hugging Face `berkimren` como linea base reproducible, partiendo de pesos preentrenados en COCO y entrenando a 640 px durante hasta 100 epocas en una sola GPU.

El problema que aborda es la deteccion temprana de incendios en espacios cerrados, distinguiendo cuatro categorias visuales: `white_gray_smoke`, `blue_fire`, `yellow_orange_fire` y `black_smoke`. Es relevante porque ofrece un punto de partida ligero y bien documentado para sistemas de vigilancia y seguridad contra incendios, con metricas de validacion publicadas por clase.

El modelo se distribuye como pesos `best.pt` para la libreria Ultralytics y se apoya en un dataset de 5.001 imagenes y 7.507 cajas anotadas. Su licencia AGPL-3.0 (heredada de Ultralytics) condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO, deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | `.pt` (Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de la familia YOLO26 de Ultralytics, en variante "s" (small), configurado para inferencia a 640 px. El entrenamiento parte de pesos preentrenados en COCO y se ejecuta durante hasta 100 epocas en una unica GPU sobre la plataforma EVREN. No se detallan en la informacion disponible innovaciones tecnicas adicionales (como decodificacion especulativa o atencion lineal), ya que no aplican a un detector de objetos.

Los datos de entrenamiento provienen del dataset `berkimren/isfire4-indoor-fire-smoke-yolo` (CC BY 4.0, DOI 10.5281/zenodo.23597694), con 5.001 imagenes y 7.507 cajas: `black_smoke` (986), `blue_fire` (2.171), `white_gray_smoke` (1.747) y `yellow_orange_fire` (2.603). El split original se mantiene en 3.091 / 1.262 / 648 imagenes, con reorganizacion en carpetas `images`/`labels` y eliminacion de tres imagenes duplicadas byte a byte. No se indica si hubo tecnicas de aumento de datos, RLHF/DPO (no aplica) u otras optimizaciones.

## Capacidades

- Deteccion de objetos en imagenes: localizacion y clasificacion de cuatro clases de fuego y humo en interiores.
- Distincion por color/tipo: `white_gray_smoke`, `blue_fire`, `yellow_orange_fire` y `black_smoke`.
- Inferencia a 640 px mediante la API de Ultralytics (`model.predict(..., imgsz=640)`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni modo "thinking".
- No se documentan capacidades de audio ni de video, aunque el pipeline de deteccion puede aplicarse fotograma a fotograma.

## Casos de uso

- Vigilancia de incendios en interiores: el modelo puede procesar fotogramas de camaras fijas a 640 px y activar alertas cuando detecta `blue_fire`, `yellow_orange_fire` o cualquiera de los dos tipos de humo, gracias a su ligereza y a las metricas por clase publicadas.
- Sistemas de alarma temprana en edificios industriales: integrado en un pipeline de vision por computador que monitoriza naves y almacenes, aprovechando la deteccion de `black_smoke` y `white_gray_smoke` como indicadores previos a la llama.
- Monitorizacion de cocinas y espacios comerciales: deteccion de `yellow_orange_fire` y humo en entornos con iluminacion variable, donde el modelo ofrece 70,1 % de AP@50 en la clase de llama amarilla/naranja.
- Analisis post-incidente: revision de grabaciones archivadas para localizar el inicio de un fuego o humo, usando el modelo como filtro de fotogramas candidatos.
- Control de calidad de datos de seguridad: uso del detector para preetiquetar imagenes nuevas y acelerar la anotacion en proyectos de vision.
- Prototipado academico y de investigacion: linea base reproducible (pesos COCO, 100 epocas, 1 GPU) para comparar arquitecturas YOLO26 frente a otros detectores en tareas de seguridad.
- Integracion en sistemas de emergencia con notificacion: el detector puede alimentar un modulo de alertas que envie avisos cuando la confianza supere un umbral configurable.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,79935 (79,9 %) |
| box mAP@50-95 | 0,52486 (52,5 %) |
| Precision | 86,2 % |
| Recall | 72,1 % |

Desglose por clase (validacion):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| white_gray_smoke | 93,3 % | 93,0 % | 90,1 % |
| blue_fire | 83,6 % | 85,4 % | 77,4 % |
| yellow_orange_fire | 70,1 % | 75,2 % | 63,1 % |
| black_smoke | 69,6 % | 80,4 % | 59,9 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser un modelo YOLO26S a 640 px, es previsible que sea ligero, pero no se confirma.
- GPU recomendadas: no disponible; el entrenamiento se realizo en 1 GPU sin especificar modelo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: Ultralytics (libreria oficial) mediante `YOLO(...)` y `model.predict`; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia de categoria, este modelo compite con otros detectores YOLO (por ejemplo, variantes YOLOv8/YOLO11 de Ultralytics) y detectores genericos como Faster R-CNN o DETR, pero no se dispone de metricas de esos modelos sobre el mismo dataset ISFire-4 para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el rendimiento es desigual por clase, con `black_smoke` (69,6 % AP@50) y `yellow_orange_fire` (70,1 %) claramente por debajo de `white_gray_smoke` (93,3 %).
- Riesgo de alucinacion: propio de un detector de objetos; pueden producirse falsos positivos y falsos negativos, especialmente con recall del 72,1 %.
- Limitaciones de contexto o idioma: no aplica idioma; el modelo esta entrenado exclusivamente para escenas de interior y las cuatro clases definidas, por lo que no debe esperarse buen rendimiento en exteriores u otros tipos de fuego/humo.
- Restricciones de licencia: los pesos son AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen cita a los autores (Sozol & Mondal, 2026).
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las metricas no estan verificadas (`verified: false`); conviene validar el modelo en el dominio objetivo antes de desplegarlo en sistemas criticos de seguridad.
- No se documentan pruebas de robustez frente a condiciones adversas (humo denso, poca luz, oclusiones) ni calibracion de umbrales.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/berkimren/isfire4-indoor-fire-smoke-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/isfire4-indoor-fire-smoke-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.23597694
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/ic-mekanda-yangin-ve-duman-tespiti-isfire-4-m-yolo26s
- Articulo relacionado (FireNet-D5, PLoS ONE): Sozol, M. S., & Mondal, M. R. (2026). FireNet-D5: A genetic algorithm-optimized architecture with BiFPN and SE attention for multi-class indoor fire and smoke detection. PLoS ONE, 21(11), e0362869.

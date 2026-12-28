# berkimren/goat-icaerus-uav-yolo11s-1280-v1

## Resumen

El modelo `goat-icaerus-uav-yolo11s-1280-v1`, publicado por el usuario berkimren, es un detector de objetos basado en Ultralytics YOLO11S entrenado especificamente para detectar cabras y pequenos rumiantes en imagenes capturadas por drones. El entrenamiento parte de pesos preentrenados en COCO y se ejecuta a una resolucion de 1280 pixeles durante hasta 200 epocas sobre una sola GPU.

El modelo resuelve un problema concreto de vision por computador en entornos agropecuarios y de gestion de pastos: la localizacion y conteo automatico de pequenos rumiantes a vista de dron, donde los objetivos son pequenos, aparecen agrupados y la perspectiva es aerea. Su relevancia practica reside en unas metricas de validacion altas sobre el dataset especifico (mAP@50 del 98,7 % y precision del 95,7 %) y en su publicacion abierta en Hugging Face con pesos descargables.

Al ser un YOLO11 variante "s" (small) y de una sola clase, no es un modelo de lenguaje: no dispone de parametros activos, contexto de texto ni capacidad multilingue. La arquitectura, los datos y las metricas se detallan a continuacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics), red neuronal convolucional de deteccion de objetos en una sola etapa |
| Parametros totales | no disponible (variante "s" de YOLO11; el autor no publica el recuento) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no gestiona texto) |
| Tipos de cuantizacion | no disponible (pesos en Precision flotante de entrenamiento; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponibles (no aplica: modelo de deteccion de imagenes) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (archivo `best.pt` de Ultralytics) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO11 en su variante "s" (small), una red convolucional de una sola etapa orientada a la deteccion de objetos en tiempo real. El autor indica que el entrenamiento parte de pesos YOLO11S preentrenados en COCO y se realiza a 1280 px de resolucion de entrada durante hasta 200 epocas en una unica GPU. No se documentan innovaciones tecnicas adicionales (decodificacion es decision del pipeline de Ultralytics, no una aportacion propia del modelo).

Los datos de entrenamiento provienen del dataset `berkimren/goat-icaerus-uav-yolo`, con licencia CC BY 4.0 y DOI asociado al conjunto original de imagenes de dron y anotaciones de cabras/pequenos rumiantes publicado en Zenodo (Lebreton et al., 2025). El detalle de composicion y particion del dataset no esta disponible en la informacion proporcionada. El entrenamiento se llevo a cabo en la plataforma EVREN. La deteccion se limita a una unica clase, `sheep`, segun la tabla por clase de la model card.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron: localizacion mediante cajas delimitadoras de cabras y pequenos rumiantes, con una unica clase (`sheep`).
- Resolucion de entrada de 1280 px, adecuada para objetivos pequenos y tomas cenitales u oblicuas de gran extension.
- Salida estandar de Ultralytics: cajas, clases y confidencias, apta para postprocesado y conteo.
- Integracion con la libreria `ultralytics` de Python mediante `YOLO(...)` y `model.predict(imgsz=1280)`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de texto.
- No dispone de modo "thinking", vision generativa, audio ni otras capacidades multimodales mas alla de la deteccion de imagenes.

## Casos de uso

- Conteo automatico de ganado en pastos: el modelo detecta cada animal con cajas y permite agregar recuentos por imagen o por ortomosaico, sustituyendo conteos manuales sobre vuelos de dron.
- Monitorizacion de rebanos en explotaciones extensivas: procesar lotes de imagenes aereas para estimar numero y distribucion de animales y detectar cambios entre vuelos.
- Gestion de pastos y capacidad de carga: combinar los recuentos por parcela con datos de superficie para estimar densidad de carga animal.
- Seguimiento de fauna o ganado en terrenos de dificil acceso: aplicar el detector sobre imagenes capturadas por UAV en zonas de montana o pendientes donde el acceso a pie es costoso.
- Apoyo a tareas de busqueda y localizacion: en escenarios de extravio o control de movimientos, ejecutar el modelo sobre vuelos planificados para localizar individuos.
- Integracion en pipelines de vision aerea empresariales: cargar `best.pt` con `ultralytics` y encadenar deteccion, extraccion de recuentos y exportacion a paneles o bases de datos dentro de un sistema de gestion agraria.
- Investigacion en vision por computador con UAV: servir como baseline YOLO11S reproducible a 1280 px sobre un dataset publico con DOI, para comparar futuros detectores en el mismo dominio.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validacion del dataset `berkimren/goat-icaerus-uav-yolo` (no verificados externamente):

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 0,98706 (98,7 %) |
| mAP@50-95 (box) | 0,76686 (76,7 %) |
| Precision | 95,7 % |
| Recall | 97,7 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| sheep | 98,7 % | 95,7 % | 97,7 % |

No se han publicado resultados de benchmarks frente a modelos alternativos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser un YOLO11S a 1280 px el consumo es modesto, pero el autor no publica medida.
- GPU recomendadas: no disponibles; el entrenamiento se realizo sobre una unica GPU sin especificar modelo.
- Cabe en GPU de consumo: no confirmado por el autor; por tamano de la variante "s" es previsible que funcione en GPU de gama media, pero no hay dato publicado.
- Opciones de despliegue: libreria `ultralytics` (Python); exportaciones habituales de Ultralytics no documentadas en esta ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros detectores del mismo dominio ni con otras variantes de YOLO11. No disponible.

## Limitaciones y advertencias

- Restriccion de licencia: los pesos estan bajo AGPL-3.0 porque se produjeron con Ultralytics YOLO; el uso comercial requiere una licencia empresarial de Ultralytics.
- El dataset de entrenamiento tiene licencia CC BY 4.0 y exige citar a los autores originales (Lebreton et al., 2025, DOI 10.5281/zenodo.14929694).
- Una sola clase (`sheep`): no distingue especies ni categorias distintas de pequeno rumiante; cualquier animal fuera de esa clase no sera detectado.
- Dominio estrecho: rendimiento validado solo sobre imagenes de dron del dataset ICAERUS; el rendimiento en camaras de suelo, otras alturas, condiciones de luz o resoluciones distintas no esta documentado.
- Riesgo de falsos positivos y falsos negativos en imagenes aereas con oclusion, agrupamientos densos o vegetacion, no cuantificado fuera del conjunto de validacion.
- Metricas declaradas por el autor y marcadas como no verificadas (`verified: false`); conviene reproducirlas antes de usarlas en produccion.
- No se documentan sesgos especificos ni evaluacion de robustez ante condiciones meteorologicas o tipos de sensor.
- Almacenamiento del repo reportado como 0,0 GB, lo que puede indicar que los pesos no estan subidos o que el tamano no se ha registrado correctamente; conviene verificar la disponibilidad del archivo `best.pt` antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/goat-icaerus-uav-yolo11s-1280-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/goat-icaerus-uav-yolo
- DOI del dataset original (Zenodo): https://doi.org/10.5281/zenodo.14929694
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/dron-goruntulerinde-keci-ve-kucukbas-tespiti-yolo11s

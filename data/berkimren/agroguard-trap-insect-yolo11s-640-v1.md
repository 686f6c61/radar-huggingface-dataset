# berkimren/agroguard-trap-insect-yolo11s-640-v1

## Resumen

`agroguard-trap-insect-yolo11s-640-v1` es un detector de objetos basado en Ultralytics YOLO11S, afinado a 640 píxeles por el usuario berkimren para localizar y contar insectos genericos sobre la superficie de una trampa de campo (dispositivo AgroGuard RPI-01). Se trata de un modelo de una sola clase (`insect`), orientado al conteo y no a la identificacion de especies, entrenado a partir de pesos preentrenados en COCO durante hasta 100 epocas en una unica GPU.

El modelo resuelve un problema acotado pero operativo en agricultura de precision: convertir imagenes de trampas fisicas en recuentos de insectos, lo que permite monitorizar presion de plagas sin clasificacion taxonomica. La relevancia actual es limitada: el propio autor advierte de que las metricas son bajas y lo describe explicitamente como una linea base (baseline) y no como un detector terminado.

Tecnicamente es un YOLO11 de la variante "s" (small), con resolucion de entrenamiento e inferencia de 640 px y licencia AGPL-3.0 heredada de Ultralytics. El repositorio apenas ocupa espacio y las descargas y likes son cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, familia YOLO11, deteccion de objetos en una etapa, CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible (formato de pesos PyTorch `best.pt`; cuantizaciones INT8/FP16 no documentadas) |
| Idiomas soportados | no aplica (modelo de vision; etiqueta de clase unica `insect`) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`, libreria `ultralytics`) |
| Tarea | object-detection |
| Clases | 1 (`insect`) |
| Resolucion de entrenamiento | 640 px |

## Arquitectura y entrenamiento

Se emplea la arquitectura YOLO11S de Ultralytics, un detector de objetos en una sola etapa con backbone CNN y cabeza de prediccion anclada en multiples escalas, inicializado desde pesos preentrenados en COCO y reentrenado para deteccion de una unica clase. El entrenamiento se realizo a 640 px durante un maximo de 100 epocas sobre una sola GPU en la plataforma EVREN (`evren.ssyz.org.tr`).

El conjunto de datos, `berkimren/agroguard-trap-insect-yolo` (CC BY 4.0, DOI 10.5281/zenodo.23972919), consta de 100 imagenes diurnas de fotograma completo capturadas en trampas de campo, con 4.572 cajas verificadas manualmente de la clase `insect` y 7 imagenes verificadas como vacias. Se respeto la particion por dia de captura: 65 imagenes de entrenamiento, 16 de validacion y 19 de prueba. No se documentan tecnicas de aumento de datos, decodificacion especulativa ni innovaciones adicionales; el modelo se presenta como una linea base de referencia.

## Capacidades

- Deteccion de objetos en una unica clase: localiza instancias de `insect` mediante cajas delimitadoras.
- Conteo de insectos a partir de las detecciones devueltas (recuento de cajas por imagen).
- Inferencia sobre imagenes diurnas de fotograma completo de superficies de trampa.
- API de Ultralytics: `YOLO(...).predict("image.jpg", imgsz=640)` y visualizacion con `results[0].show()`.
- No soporta identificacion de especies, solo presencia y localizacion generica.
- No incluye tool calling, capacidades de agente, razonamiento multimodal ni procesamiento de lenguaje; es exclusivamente un modelo de vision.
- No se documentan capacidad para imagenes nocturnas, video en tiempo real ni clases adicionales.

## Casos de uso

- Monitorizacion de trampas en campo: el modelo procesa fotografias periodicas de la superficie de la trampa RPI-01 y devuelve un recuento de insectos, util como indicador de actividad de plagas en parcela.
- Automatizacion de recuento manual: sustituye el conteo visual realizado por tecnicos agricolas sobre imagenes archivadas, reduciendo el tiempo de revision aunque requiera validacion humana por la baja precision.
- Linea base para desarrollo interno: sirve como punto de partida para equipos que quieran reentrenar con mas datos, ajustar hiperparametros o cambiar de arquitectura y medir la mejora frente a 25,4 % de mAP@50.
- Prototipado de estaciones IoT agricolas: puede desplegarse junto a una camara y un modulo de captura para emitir alertas cuando el recuento supere un umbral, siempre con revision humana.
- Anotacion asistida: las cajas predichas pueden precargarse en herramientas de etiquetado para acelerar la creacion de nuevos conjuntos de datos, filtrando falsos positivos.
- Evaluacion de calidad de imagen en trampas: al comparar el recuento con la presencia real se puede detectar imagen borrosa, suciedad en la lente o encuadres incorrectos.
- Docencia y experimentacion en vision por computador aplicada a agricultura: ejemplo reproducible de flujo Ultralytics de extremo a extremo con dataset publico y DOI.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`) sobre el dataset `berkimren/agroguard-trap-insect-yolo`, tarea object-detection, clase unica `insect`:

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,25351 (25,4 %) |
| box mAP@50-95 | 0,11182 (11,2 %) |
| Precision | 38,0 % |
| Recall | 23,9 % |
| AP@50 clase `insect` | 25,3 % |
| Precision clase `insect` | 38,1 % |
| Recall clase `insect` | 23,9 % |

No se han publicado resultados adicionales de benchmarks en la informacion disponible; no hay comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion; para un YOLO11S a 640 px en FP32 la huella tipica es inferior a 2 GB, y en FP16 o INT8 se reduce aun mas, pero el autor no publica mediciones.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizo en una unica GPU de la plataforma EVREN sin detallar el modelo.
- GPU de consumo: por el tamano de la variante "s" y la resolucion 640, es previsible que quepa en GPUs de consumo como RTX 3060 o superiores, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: libreria `ultralytics` con pesos PyTorch (`best.pt`). No se documentan exportaciones a ONNX, TensorRT, OpenVINO, CoreML ni formatos GGUF.
- Latencia y throughput: no disponibles.
- Inferencia en CPU: no documentada.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| agroguard-trap-insect-yolo11s-640-v1 | Deteccion de objetos, 1 clase `insect` | no disponible | 640 px | mAP@50 25,4 %; mAP@50-95 11,2 % | AGPL-3.0 | Hugging Face (`berkimren`) |
| YOLO11S preentrenado en COCO (Ultralytics) | Deteccion de objetos, 80 clases | no disponible en la informacion | 640 px | no disponible en la informacion | AGPL-3.0 | Repositorio Ultralytics |
| Otros detectores especializados en insectos | Deteccion de objetos, 1+ clases | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo: el propio autor califica el modelo como linea base, con mAP@50 de 25,4 % y recall de 23,9 %, insuficiente para uso autonomo en produccion.
- Sesgos y dominio limitado: entrenado solo con 100 imagenes diurnas de una unica trampa (AgroGuard RPI-01); no hay evidencia de generalizacion a otras camaras, condiciones de iluminacion, superficies de trampa o densidades de insectos.
- Riesgo de alucinacion y falsos positivos: precision de 38 % implica que una parte mayoritaria de las detecciones no corresponde a insectos reales; tambien es probable que se pasen por alto insectos debido al recall de 23,9 %.
- No sirve para identificacion de especies: la unica clase es `insect`, segun advierte la model card.
- Licencia: los pesos se distribuyen bajo AGPL-3.0 por haberse generado con Ultralytics YOLO; el uso comercial requiere licencia Ultralytics Enterprise.
- Atribucion obligatoria de los datos: CC BY 4.0 exige citar a Zentrix Lab y Mancic, D. (2026), DOI 10.5281/zenodo.23972919.
- No documenta rendimiento en imagenes nocturnas, video o escenas de alta densidad.
- No hay validacion independiente: las metricas figuran como no verificadas (`verified: false`).
- Repositorio sin descargas ni likes: no hay evidencia de adopcion comunitaria ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/agroguard-trap-insect-yolo11s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/agroguard-trap-insect-yolo
- DOI del dataset en Zenodo: https://doi.org/10.5281/zenodo.23972919
- Ficha de entrenamiento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/tarla-tuzaginda-bocek-tespiti-ve-sayimi-agrog-yolo11s

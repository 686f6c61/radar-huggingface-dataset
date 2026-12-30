# berkimren/audid-aircraft-surface-defect-yolo11s-640-v1

## Resumen

El modelo `audid-aircraft-surface-defect-yolo11s-640-v1`, publicado por el usuario berkimren, es un detector de objetos basado en Ultralytics YOLO11S entrenado para localizar defectos en la superficie del fuselaje de aeronaves. Detecta tres clases concretas: abolladuras (dents), grietas (cracks) y remaches oxidados o ausentes (rusted/missing rivets). El problema que aborda es la inspeccion visual automatizada de superficies aeronauticas, un ambito donde la deteccion temprana de dano estructural reduce costes de mantenimiento y riesgo operativo.

Se trata de un baseline sencillo: parte de pesos preentrenados en COCO, se entrena a resolucion de 640 px durante hasta 100 epocas en una unica GPU y se evalua sobre un split aleatorio 70/20/10 del dataset AUDID-Public. El modelo obtiene un mAP@50 de 0,411 y un mAP@50-95 de 0,173, cifras modestas que lo situan como punto de partida reproducible mas que como solucion lista para produccion. Su relevancia actual es acotada: sirve como referencia del dataset AUDID-Public y como base para iteraciones posteriores (aumento de datos, resolucion superior, modelos mayores de la familia YOLO11 o ajuste de hiperparametros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, red de deteccion de objetos de una etapa) |
| Parametros totales | No disponible (la model card no indica el recuento de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision sin capacidades linguisticas) |
| Licencia | AGPL-3.0 para los pesos; datos de entrenamiento bajo CC BY 4.0 |
| Formato de pesos | `.pt` (checkpoint de Ultralytics; se descarga `best.pt` via `hf_hub_download`) |

## Arquitectura y entrenamiento

La arquitectura es YOLO11S de Ultralytics, un detector de objetos de una etapa con backbone y cuello convolucionales y cabecera de prediccion ancorless. El modelo se inicializa desde pesos preentrenados en COCO y se ajusta a 640 px de resolucion durante un maximo de 100 epocas en una sola GPU, como indica la model card. No se especifican hiperparametros adicionales (tamano de lote, optimizador, aumentaciones ni tasa de aprendizaje).

Los datos de entrenamiento provienen del dataset AUDID-Public (`berkimren/audid-aircraft-surface-defect-yolo`, licencia CC BY 4.0, DOI 10.5281/zenodo.24829138), con tres clases anotadas. La model card advierte de que el dataset no tiene particion oficial y que este archivo contiene 19 imagenes duplicadas exactas que pueden filtrar informacion entre splits; en la plataforma EVREN se eliminaron esas duplicadas, quedando 431 imagenes divididas en 301/86/44. El entrenamiento se realizo en EVREN. No consta uso de RLHF, DPO ni tecnicas de aprendizaje por refuerzo, ni innovaciones como attention lineal o decodificacion especulativa.

## Capacidades

- Deteccion de objetos en imagenes individuales de superficies de aeronaves, con salida de cajas delimitadoras y clases `rusted_missed_rivet`, `dent` y `crack`.
- Inferencia via API de Ultralytics: `YOLO(...).predict(ruta_imagen, imgsz=640)`, seguida de visualizacion con `.show()`.
- Compatibilidad con el ecosistema Ultralytics (entrenamiento, validacion, exportacion a otros formatos si se requiere).
- Insights cuantitativos por clase aportados por el autor (AP@50, precision y recall detallados mas abajo).
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, agentes, capacidades multilingues, vision multilabel generica ni modo de pensamiento. Es una red de deteccion pura.

## Casos de uso

- Inspeccion visual asistida de fuselajes en mantenimiento: el modelo procesa fotografias de la superficie y devuelve cajas con su clase (abolladura, grieta, remache), permitiendo priorizar revisiones humanas sobre las zonas marcadas. Apropiado como filtro inicial pese a su recall modesto (~43%).
- Generacion de alertas en preinspeccion de aeronaves remotamente pilotadas: integrado en un pipeline que ejecuta inferencia sobre frames capturados por camaras montadas en drones, sirve para orientar al tecnico hacia las regiones con mayor probabilidad de dano.
- Etiquetado asistido y arranque rapido de proyectos: al ser un baseline abierto, sirve como modelo inicial para preanotar nuevas imagenes del inventario, acelerando la construccion de datasets propios con clases ampliadas.
- Reproduccion academica del benchmark AUDID-Public: proporciona una linea base reproducible (mAP@50 = 41,1%) para comparar tecnicas de aumento de datos, transferencia o cambios de resolucion.
- Demostraciones educativas de deteccion de defectos industriales: ejemplo compacto y ejecutable en una sola GPU para cursos sobre inspeccion visual con YOLO, incluyendo el analisis de fuga entre splits por imagenes duplicadas.
- Analisis de sensibilidad de defectos en mantenimiento predictivo: si se le alimenta con secuencias temporales de fotografias de una misma superficie, las detecciones pueden registrarse para comprobar si una grieta o abolladura crece entre revisiones, aunque el modelo en si no realiza seguimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre AUDID-Public (validacion, cajas), `verified: false`:

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,41109 |
| box mAP@50-95 | 0,17261 |

Detalle global aportado por la model card:

| Metrica | Box |
|---|---|
| Precision | 46,1% |
| Recall | 42,9% |
| mAP@50 | 41,1% |
| mAP@50-95 | 17,3% |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| rusted_missed_rivet | 48,2% | 59,8% | 43,6% |
| dent | 40,2% | 54,0% | 43,5% |
| crack | 34,1% | 36,7% | 37,5% |

No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se especifican requisitos oficiales de VRAM; como referencia de familia, YOLO11S a 640 px suele ejecutarse en cualquier GPU con 2-4 GB de VRAM libre, aunque este valor no figura en la ficha del autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB, incluyendo RTX 3060, RTX 4060, RTX 4090, A100 o H100. La model card indica que el entrenamiento se realizo en una sola GPU (modelo no especificado).
- Cabe en GPU de consumo: para inferencia, si; el entrenamiento completo de 100 epocas en una unica GPU consumer (RTX 3060/4070) es viable pero lento si la resolucion de entrada es 640 px.
- Opciones de despliegue: Ultralytics Python API (principal, ver snippet de uso), Ultralytics CLI, y exportacion a formatos alternativos (ONNX, TensorRT, OpenVINO) si se requiere; la ficha no garantiza que esas exportaciones funcionen sin validacion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han aportado benchmarks comparativos con otros modelos en la informacion disponible. Las alternativas naturales de la misma familia ultralytics serian YOLO11n (version nano, mas rapida y menos precisa) y YOLO11m/l/x (mas grandes), pero no hay cifras de comparacion en la model card.

| Modelo | Parametros | Contexto | Rendimiento (mAP@50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| audid-aircraft-surface-defect-yolo11s-640-v1 | no disponible | no aplica | 0,411 en AUDID-Public | AGPL-3.0 (pesos), CC BY 4.0 (datos) | Hugging Face |
| Otros modelos de deteccion de defectos en AUDID | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento modesto: mAP@50 de 41,1% y mAP@50-95 de 17,3%, con precision global de 46,1% y recall de 42,9%. No apto como unico criterio de inspeccion sin validacion humana.
- Clases desequilibradas en calidad: la clase `crack` obtiene solo AP@50 = 34,1%, precision 36,7% y recall 37,5%, lo que implica un riesgo alto de falsos positivos y negativos en grietas.
- Fuga de datos en el dataset original: la propia model card advierte de 19 imagenes duplicadas exactas que pueden cruzar splits en el archivo publico; los resultados con el archivo de Hugging Face podrian diferir de los obtenidos en EVREN tras eliminar duplicados.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere licencia enterprise de Ultralytics; conviene revisarlo antes de integrarlo en productos o servicios de pago.
- Atribucion obligatoria de los datos (CC BY 4.0): si se distribuye el modelo o se publican resultados derivados, debe citarse a los autores de AUDID-Public, Yu, X. (2026), Zenodo DOI 10.5281/zenodo.24829138.
- Sesgos y generalizacion no evaluados: no se informa de composicion demografica, condiciones de iluminacion, angulos de captura ni tipos de aeronave usados; el modelo puede fallar fuera de la distribucion del dataset de entrenamiento.
- Sin cuantizacion documentada ni metricas de latencia, memoria o rendimiento en despliegue.
- Limitado a deteccion en imagenes; no realiza segmentacion, seguimiento temporal ni clasificacion de severidad del defecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/audid-aircraft-surface-defect-yolo11s-640-v1
- Dataset en Hugging Face: https://huggingface.co/datasets/berkimren/audid-aircraft-surface-defect-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24829138
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/audid-public-ucak-yuzeyi-hasar-tespiti-ezik-c-yolo11s
- Repositorio Ultralytics YOLO: https://github.com/ultralytics/ultralytics
- Documentacion YOLO11: https://docs.ultralytics.com/models/yolo11/

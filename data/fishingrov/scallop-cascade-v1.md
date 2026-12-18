# FishingROV/scallop-cascade-v1

## Resumen

FishingROV scallop cascade v1 es un sistema de vision por computador en cascada de dos etapas para la deteccion y clasificacion de vieiras (scallops) en imagenes de fondo marino capturadas por ROV. Lo desarrolla FishingROV y combina un detector transformer D-FINE-X, ajustado para maximizar el recall de propuestas, con un clasificador SwinV2-B a 384x384 que etiqueta cada recorte como king, queen, dead o not a scallop. La clase "not a scallop" actua como compuerta que descarta falsas propuestas del detector.

El modelo se publica como lanzamiento provisional de investigacion en diciembre de 2026 y no esta validado como herramienta de evaluacion de stocks pesqueros. Su relevancia radica en que aborda un problema real de monitorizacion marina con un pipeline reproducible: incluye los pesos en safetensors y ONNX, el codigo de inferencia en numpy y onnxruntime sin dependencia de PyTorch, el kit de reproduccion y las reglas de puntuacion. Sobre 5.642 fotogramas de test retenidos alcanza un object F1 de 0,4828 (precision 0,654, recall 0,383) con un intervalo de confianza del 95 % de 0,40 a 0,56.

El punto critico es la licencia: el clasificador es MIT, pero los pesos del detector D-FINE-X tienen terminos poco claros por derivar de un checkpoint preentrenado en Objects365, por lo que el autor recomienda usarlos solo para inspeccion y reproduccion, no en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de dos etapas: detector D-FINE-X (transformer) + clasificador SwinV2-B (timm `swinv2_base_window12to24_192to384`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada del detector 1x3x1280x1280, del clasificador 1x3x384x384) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors y ONNX opset 17 en precision original) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | MIT para el clasificador; terminos poco claros para los pesos del detector (`mit-classifier-detector-terms-unclear`) |
| Formato de pesos | safetensors y ONNX (opset 17, batch 1 y batch dinamico para el clasificador) |

## Arquitectura y entrenamiento

El pipeline es una cascada de deteccion y clasificacion. Cada fotograma de 1920x1080 se divide en dos paneles solapados de 1080x1080 (x 0-1080 y x 840-1920) que se reescalan a 1280x1280. El detector D-FINE-X se ejecuta sobre cada panel y las cajas se fusionan a traves de la costura con el modulo `lr_nms.py`. Despues se recorta un cuadrado ajustado alrededor de cada caja, se amplia un 1,15x y se centra en 384x384 para alimentar al clasificador SwinV2-B, que asigna una de cuatro clases: king, queen, dead o not a scallop. Las puntuaciones de detector y clasificador se combinan con una politica fija definida en `operating_point.json`, congelada el 17 de octubre de 2026 y ajustada unicamente sobre validacion de imagen fija.

El detector se ajusto fino a partir del checkpoint publico de D-FINE, preentrenado en Objects365 y COCO, con 4 clases (king, queen, dead, maybe scallop) y una configuracion de entrenamiento incluida en el repositorio (`dfine_x_1280_train_config.yml`). El clasificador parte de la variante SwinV2-B de timm con ventana 12->24 y resolucion 192->384. El ajuste de umbrales y de la politica de combinacion se realizo con Optuna sobre 1.490 fotogramas de validacion (`val_v1_proposals_2026-10-18.jsonl`), y el repositorio incluye el codigo para reproducir el tuning en unos 30 segundos en CPU. No se detalla el numero de tokens ni la composicion completa del dataset de entrenamiento en la informacion disponible.

## Capacidades

- Deteccion de objetos en imagenes submarinas con el detector D-FINE-X, con 4 clases: king, queen, dead y maybe scallop.
- Clasificacion de recortes en 4 clases (king, queen, dead, not a scallop), donde la ultima actua como filtro de falsos positivos.
- Fusion de detecciones entre paneles solapados mediante NMS adaptado a la costura (`lr_nms.py`).
- Combinacion configurable de puntuaciones detector-clasificador mediante `operating_point.json`, con posibilidad de reajustar para priorizar recall.
- Inferencia sin PyTorch ni pickle, solo con numpy, Pillow y onnxruntime (`example_infer.py`).
- Soporte de batch dinamico en el clasificador (`swinv2b_384_dynbatch.onnx`).
- No dispone de generacion de texto, tool calling, agentes, capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Monitorizacion de bancos de vieira con ROV: el pipeline procesa fotogramas de 1920x1080 dividiendolos en paneles y detecta king, queen y ejemplares muertos, lo que permite estimar densidad y composicion de la poblacion en transectos submarinos.
- Evaluacion de stocks pesqueros en fase de investigacion: el clasificador distingue entre especie viva (king/queen) y ejemplares muertos, dato util para estudios de mortalidad, siempre que se trate como resultado provisional y no como herramienta validada.
- Revision independiente de resultados cientificos: el repositorio incluye `REPRODUCE.md` y las salidas de referencia, de modo que un tercero puede re-puntuar las propuestas guardadas en segundos o reejecutar los modelos ONNX sobre las imagenes de Zenodo en aproximadamente una hora con una GPU.
- Prototipado de sistemas de vision submarina en CPU: al no depender de PyTorch ni de pickle y usar onnxruntime, el pipeline se puede desplegar en equipos modestos o en el propio vehiculo para inferencia embarcada.
- Ajuste de umbrales por caso de uso: `tuning/tune.py` permite reentrenar la politica de combinacion sobre propuestas de validacion guardadas para priorizar recall o precision segun la aplicacion (por ejemplo, censo exhaustivo frente a conteo conservador).
- Generacion de datasets etiquetados asistida: las propuestas del detector con sus probabilidades (`reference/test_v1.0_proposals_2026-11-18.jsonl`) sirven como punto de partida para revision humana y creacion de nuevos conjuntos de etiquetas en campanas de muestreo.
- Educacion e investigacion en vision marina: el codigo en numpy y onnxruntime y las reglas de puntuacion (`reproduce/scoring.py`, object F1 a IoU 0,30 y F1 por clase) facilitan la replicacion en cursos o proyectos academicos.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Object F1 (IoU 0,30) | 0,4828 | Sobre 5.642 fotogramas fijos de test del split `Test files` de Zenodo, con fondo vacio incluido |
| Precision | 0,654 | Mismo conjunto de test |
| Recall | 0,383 | Mismo conjunto de test |
| Intervalo de confianza 95 % | 0,40 - 0,56 | Re-muestreo por estaciones de muestreo completas |
| F1 por clase | no disponible en la informacion proporcionada | La regla de puntuacion esta en `reproduce/scoring.py` |

Los resultados corresponden al benchmark Test v1.0 con etiquetas revisadas por el autor. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 1,6 GB, lo que da una cota superior del orden de 1-2 GB para cargar ambos modelos en precision original.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor indica que una reejecucion completa sobre las imagenes de Zenodo tarda aproximadamente una hora en una GPU.
- Compatibilidad con GPU de consumo: si, cabe en GPUs de consumo actuales (por ejemplo, RTX 3060 o superiores) e incluso en equipos sin GPU mediante onnxruntime en CPU, ya que el tuning de umbrales se ejecuta en unos 30 segundos en CPU.
- Opciones de despliegue: onnxruntime (via `example_infer.py`), con pesos tambien en safetensors para cargar con las librerias originales de D-FINE y timm. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput: no disponibles; la unica referencia temporal es la reejecucion completa de test en aproximadamente una hora con una GPU.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia estructural, el sistema se apoya en dos modelos publicos conocidos: D-FINE-X como detector y SwinV2-B de timm como clasificador; sin embargo, no hay datos de rendimiento de esos modelos base sobre este conjunto de datos ni de otros cascadas de deteccion de vieiras.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FishingROV scallop cascade v1 | no disponible | no disponible (vision) | Object F1 0,4828 en test v1.0 | MIT (clasificador) / poco clara (detector) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia del detector poco clara: los pesos `dfine_x_1280.*` derivan de un checkpoint preentrenado en Objects365, cuyos terminos no estan claros; el autor desaconseja explicitamente usarlos en productos, servicios comerciales o cualquier despliegue que deba mantenerse. Solo deben usarse para inspeccion, reproduccion y comparacion.
- Lanzamiento provisional: es una release de investigacion de diciembre de 2026, no validada como herramienta de evaluacion de stocks pesqueros ni como sistema de censo.
- Incertidumbre amplia: el intervalo de confianza del 95 % del object F1 va de 0,40 a 0,56 al re-muestrear por estaciones de muestreo, lo que refleja variabilidad considerable entre estaciones.
- Recall bajo (0,383): el punto de operacion por defecto prioriza precision sobre exhaustividad, por lo que puede omitir una fraccion importante de ejemplares; es necesario reajustar umbrales si se busca censo completo.
- Riesgo de falsos positivos y confusion de clases: aunque la clase "not a scallop" filtra propuestas, la precision de 0,654 implica que aproximadamente un tercio de las detecciones positivas no coinciden con las etiquetas revisadas.
- Dependencia de etiquetas revisadas por el propio autor: los resultados se miden contra el benchmark Test v1.0 con etiquetas propias, y se invita a revision independiente; las etiquetas originales difieren de las revisadas.
- Plan de retrenamiento pendiente: el autor planea un reentrenamiento completo con licencia clara para el verano de 2027 si hay financiacion; hasta entonces no hay pesos del detector con terminos definidos.
- Sin soporte de idiomas ni texto: es un modelo exclusivamente de vision; no aplica a tareas de lenguaje.
- Entrada fija: el detector espera paneles de 1280x1280 y el clasificador recortes de 384x384, con un preprocesado especifico (division en paneles solapados, ampliacion 1,15x y recorte central) que debe respetarse para reproducir resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FishingROV/scallop-cascade-v1
- Dataset de imagenes revisadas: https://huggingface.co/datasets/FishingROV/scallop_zenodo_jpg_reviewed_v1
- Dataset de etiquetas revisadas: https://huggingface.co/datasets/FishingROV/scallop_reviewed_labels_v1
- Web del proyecto: https://fishingrov.com
- Contacto del autor: fishingROV@gmail.com
- Documentacion de reproduccion: `REPRODUCE.md` (incluido en el repositorio)
- Configuracion de inferencia: `operating_point.json` (incluido en el repositorio)
- Script de ejemplo: `example_infer.py` (incluido en el repositorio)

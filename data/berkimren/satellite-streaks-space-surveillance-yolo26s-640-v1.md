# berkimren/satellite-streaks-space-surveillance-yolo26s-640-v1

## Resumen

`satellite-streaks-space-surveillance-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para localizar trazas de satelites (satellite streaks) en imagenes de cielo nocturno de larga exposicion. Resuelve un problema concreto de vigilancia espacial y astronomia: identificar estelas luminosas dejadas por satelites en orbita baja sobre fotografias de camaras terrestres.

Es un modelo de una sola clase (`satellite_streak`) entrenado desde pesos preentrenados en COCO, con entrada de 640 px y hasta 100 epocas sobre una unica GPU. El conjunto de entrenamiento es pequeno (363 imagenes de 1.000x1.000 px, 417 cajas y 2 imagenes sin etiquetar), lo que lo convierte en una linea base reproducible mas que en un detector listo para produccion.

Su relevancia actual es doble: por un lado, aborda la creciente contaminacion por trazas de satelites en imagenes astronomicas; por otro, sirve como referencia abierta y replicable con licencia AGPL-3.0 para quien quiera partir de un detector funcional en este dominio y mejorarlo con mas datos o arquitecturas mas avanzadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una etapa, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (los pesos; uso comercial requiere licencia Enterprise de Ultralytics) |
| Formato de pesos | no disponible (la model card indica `best.pt`, formato nativo de Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una etapa con backbone y cabeza de deteccion propios de la familia YOLO. Se entrena a partir de pesos preentrenados en COCO, con tamano de imagen de entrada de 640 px y un presupuesto de hasta 100 epocas sobre una unica GPU. La model card no detalla hiperparametros, funcion de perdida ni si se aplico decodificacion especulativa o tecnicas de aumento adicionales; esos datos figuran como no disponibles.

Los datos de entrenamiento provienen del conjunto `berkimren/satellite-streaks-space-surveillance-yolo` (CC BY 4.0), derivado de un dataset publicado originalmente como test set (DOI 10.5281/zenodo.22721585). Contiene 363 imagenes de cielo nocturno de 1.000x1.000 px capturadas con camara terrestre, con 417 cajas etiquetadas y 2 imagenes sin etiquetas. Se aplico un suavizado ligero y un estiramiento de contraste para hacer visibles las trazas tenues. El split utilizado es 261/48/54 (train/validacion/test), agrupando imagenes similares en el mismo subconjunto. El entrenamiento se ejecuto en la plataforma EVREN.

## Capacidades

- Deteccion de objetos de una unica clase: `satellite_streak` (trazas de satelite en imagenes de cielo nocturno).
- Inferencia sobre imagenes de 640 px de resolucion de entrada con la libreria Ultralytics (`YOLO.predict(..., imgsz=640)`).
- Salida de cajas delimitadoras con puntuaciones de confianza y clase predicha.
- Integracion directa con el ecosistema Ultralytics (descarga de `best.pt` via `huggingface_hub`).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente de vision.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento ni de procesamiento de audio.

## Casos de uso

- Deteccion automatica de trazas de satelite en archivos de imagenes astronomicas: el modelo localiza cajas sobre trazas visibles en imagenes de larga exposicion, util para filtrar o catalogar contaminacion en observaciones de cielo nocturno.
- Auditoria de contaminacion luminosa en series de camaras terrestres: aplicar el detector a capturas nocturnas para cuantificar la frecuencia de trazas por noche y estimar su impacto en observaciones astronomicas.
- Linea base para investigacion en vigilancia espacial: al estar entrenado con un dataset publico y documentado, sirve como punto de partida reproducible para comparar arquitecturas (por ejemplo, detectores basados en transformadores o segmentadores spike-driven) sobre el mismo conjunto.
- Prefiltrado en pipelines de imagen astronomica: usar el detector como etapa rapida que descarte imagenes con trazas antes de procesos mas costosos de reduccion o astrometria.
- Prototipos de monitorizacion de orbita baja: en escenarios de defensa o seguimiento de objetos, un detector de trazas en camaras terrestres puede alimentar alertas preliminares, siempre como componente auxiliar y no como sistema de decision.
- Educacion y demostracion tecnica: ejemplo practico de ajuste fino de YOLO26S con un dataset pequeno y de una sola clase, replicable por desarrolladores que quieran aprender el flujo completo Ultralytics + Hugging Face.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,6625 (66,2 %) |
| box mAP@50-95 | 0,39485 (39,5 %) |
| Precision | 73,3 % |
| Recall | 58,3 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| satellite_streak | 65,4 % | 74,4 % | 56,7 % |

No se han publicado en la informacion disponible resultados de benchmarks comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general de la familia YOLO de talla S, la inferencia en FP16 suele requerir del orden de 1-2 GB, pero este dato no figura en la model card.
- GPU recomendadas: no especificadas. El entrenamiento se realizo sobre una unica GPU sin detallar el modelo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el tamano S de la familia YOLO suele caber en tarjetas consumer, pero no hay dato oficial en la ficha.
- Opciones de despliegue: la model card solo documenta inferencia con la libreria `ultralytics` en Python. No se mencionan exportaciones a ONNX, TensorRT, OpenVINO, ni despliegue con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de objetos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (detectores de trazas de satelite en imagenes de cielo nocturno) ni de resultados de benchmarks frente a alternativas. La model card cita como referencia el trabajo de Filimon y Danescu (2026) sobre segmentacion de trazas con transformadores spike-driven, pero no ofrece metricas comparativas.

| Modelo | Parametros | Contexto / entrada | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| satellite-streaks-space-surveillance-yolo26s-640-v1 | no disponible | 640 px | 66,2 % | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dataset muy pequeno (363 imagenes, 417 cajas) y con solo una clase: el modelo puede generalizar mal fuera de las condiciones de captura del conjunto (camara terrestre, 1.000x1.000 px, larga exposicion, suavizado y estiramiento de contraste aplicados).
- Algunas trazas muy tenues pueden no estar etiquetadas en los datos, lo que introduce ruido en la supervision y puede infravalorar el rendimiento real o provocar falsos negativos.
- Las cajas de trazas diagonales contienen mayoritariamente cielo vacio, lo que puede sesgar la localizacion precisa de la caja.
- Precision del 73,3 % y recall del 58,3 %: el recall es bajo, por lo que se perderan trazas debiles en escenarios reales. No es adecuado como unico sistema en aplicaciones criticas.
- Riesgo de falsos positivos ante estrellas brillantes, trazas de meteoros, ruido o artefactos de camara; no se documenta analisis de sesgos ni de robustez.
- Licencia AGPL-3.0 en los pesos: cualquier uso comercial requiere una licencia Enterprise de Ultralytics. Verificar implicaciones de copyleft en despliegues en red.
- El dataset de entrenamiento es CC BY 4.0; se debe citar a los autores (Filimon y Danescu, 2026, DOI 10.5281/zenodo.22721585) al usar el modelo.
- No se documenta calibracion de umbrales de confianza ni protocolo de evaluacion detallado (por ejemplo, umbral IoU, split de test), lo que dificulta la reproducibilidad exacta de las metricas.
- No hay datos de cuantizacion, exportacion a formatos optimizados ni soporte para inferencia en produccion fuera de Ultralytics.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/satellite-streaks-space-surveillance-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/satellite-streaks-space-surveillance-yolo
- DOI del dataset original: https://doi.org/10.5281/zenodo.22721585
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/gece-gokyuzunde-uydu-izi-tespiti-yolo26s
- Repositorio Ultralytics (libreria): https://github.com/ultralytics/ultralytics

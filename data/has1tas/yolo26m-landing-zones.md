# Has1tas/yolo26m-landing-zones

## Resumen

YOLO26m-landing-zones es un detector de objetos basado en la arquitectura YOLO26m de Ultralytics, ajustado para identificar zonas de aterrizaje marcadas en imagenes aereas dentro del contexto de la competicion TEKNOFEST. El modelo distingue cuatro clases: areas de aparcamiento de coches voladores (UAP) y areas de aterrizaje de ambulancias voladoras (UAI), tanto en su variante valida como en su variante marcada pero no apta para aterrizar (ocupada). Lo desarrolla el usuario Has1tas (tambien referenciado como 1at33) como parte de un pipeline de deteccion aerea.

Se trata de un checkpoint de deteccion de objetos de tipo YOLO, no de un modelo de lenguaje: no genera texto ni razona, sino que dibuja cajas delimitadoras sobre imagenes. Su relevancia es acotada y muy especifica: sirve como pieza de vision por computador en un proyecto de competicion sobre movilidad aerea urbana, con un dataset privado y pequeno. El checkpoint conserva los pesos entrenados y los metadatos de entrenamiento, y se distribuye con licencia AGPL-3.0.

El modelo esta pensado para imagenes aereas especificas de TEKNOFEST y no constituye un sistema certificado de seguridad de aterrizaje ni de respuesta a emergencias. Su valor practico depende de la evaluacion sobre datos propios del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m (archivo de arquitectura embebido `yolo26m.yaml`), detector de objetos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en formato nativo Ultralytics `.pt`) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (checkpoint Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de la familia YOLO26, en su variante de tamano "m", con la arquitectura definida en `yolo26m.yaml` y la version de Ultralytics 8.4.39 guardada en el checkpoint. Se entreno con imagenes de 640 px, tamano de lote 8 y 100 epocas solicitadas (el campo de epoca guardada aparece como -1, lo que indica checkpoint limpiado o desconocido). El checkpoint fue preparado eliminando el estado del optimizador y saneando rutas del sistema de archivos, conservando fecha, version, metricas e hiperparametros.

El entrenamiento se realizo sobre un dataset privado y pequeno que no se publica; su tamano exacto y la composicion del split no se pueden establecer a partir de los metadatos del checkpoint. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector de objetos. Las metricas de validacion almacenadas corresponden al split de validacion propio del proyecto, no a un benchmark independiente. No se reportan innovaciones tecnicas destacables mas alla del propio ajuste fino sobre la arquitectura YOLO26m.

## Capacidades

- Deteccion de objetos en imagenes aereas: dibuja cajas delimitadoras con clase y puntuacion de confianza.
- Clasificacion en cuatro clases: UAI (area de aterrizaje de ambulancia voladora), UAP (aparcamiento de coche volador), UAI_unsuitable y UAP_unsuitable (area presente pero no apta, por ejemplo ocupada).
- Inferencia en CPU sin necesidad de GPU NVIDIA, segun la model card.
- Exposicion programatica de cajas, IDs de clase y confianzas a traves de `results[0].boxes` en la API de Ultralytics.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, por su naturaleza de modelo de vision.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la deteccion sobre imagen.

## Casos de uso

- Deteccion de zonas de aterrizaje en imagenes de dron para competiciones TEKNOFEST: el modelo identifica areas UAI y UAP en fotogramas aereos, adecuado porque fue entrenado especificamente con ese tipo de imagenes y etiquetas.
- Preprocesado en pipelines de vision aerea: integrado con Ultralytics, puede ejecutarse sobre fotogramas de video para generar detecciones que alimenten etapas posteriores del pipeline companion del autor.
- Prototipado rapido en CPU: al funcionar sin GPU NVIDIA, permite validar la deteccion de zonas de aterrizaje en equipos de desarrollo modestos antes de escalar.
- Analisis de ocupacion de areas marcadas: las clases `*_unsuitable` permiten distinguir areas presentes pero no aptas, util para estudiar condiciones de ocupacion en imagenes de competicion.
- Investigacion academica sobre deteccion aerea de infraestructura de movilidad urbana: sirve como punto de partida para comparar con otros detectores sobre el mismo dominio.
- Evaluacion y ajuste fino propio: al ser un checkpoint Ultralytics, puede recargarse y reentrenarse sobre datasets propios de zonas de aterrizaje para adaptarlo a nuevas camaras o altitudes.
- Demostraciones y material docente sobre deteccion de objetos aerea: su API sencilla y la inferencia en CPU lo hacen manejable para ejemplos practicos.

## Benchmarks y rendimiento

Metricas de validacion almacenadas en el checkpoint (split de validacion propio del proyecto, no benchmark independiente):

| Metrica | Valor |
|---|---|
| Precision (B) | 0.79326 |
| Recall (B) | 0.66667 |
| mAP50 (B) | 0.8575 |
| mAP50-95 (B) | 0.48539 |
| val/box_loss | 1.21449 |
| val/cls_loss | 3.90734 |
| val/dfl_loss | 0.00741 |
| fitness | 0.48539 |

No se dispone de metricas por clase ni de comparacion con otros modelos en la informacion proporcionada. El autor indica que el modelo no detecto objetos en las tres imagenes de prueba disponibles a confianza 0.25, y que esto no constituye un resultado de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un YOLO de tamano "m" a 640 px, es ligero y probablemente cabe en GPUs de consumo, aunque no se aportan cifras.
- GPU recomendadas: no disponibles en la informacion; la model card confirma que la inferencia en CPU funciona sin GPU NVIDIA.
- Cabe en GPU de consumo: previsiblemente si, por el tamano "m" de la familia YOLO, aunque no se confirma con datos.
- Opciones de despliegue: Ultralytics (Python), con descarga via `huggingface_hub`; compatible con el ecosistema Ultralytics. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26m-landing-zones | Detector YOLO26m especializado | no disponible | no aplica | AGPL-3.0 | Hugging Face |
| yolo26s-aerial-uav (mismo autor) | Detector YOLO26s aereo | no disponible | no aplica | no disponible | Hugging Face |
| yolo12s-aerial-vehicle-person (mismo autor) | Detector YOLO12s aereo | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un dataset privado y pequeno no publicado; su tamano y composicion no se pueden verificar.
- Las imagenes y etiquetas especificas de competicion pueden no generalizar a nuevas camaras, altitudes, ubicaciones o condiciones de iluminacion.
- Objetos pequenos, oclusiones y escenas desconocidas pueden provocar detecciones perdidas o etiquetas incorrectas.
- Las metricas agregadas no garantizan el rendimiento por clase; no se almacenan metricas por clase.
- El modelo no detecto objetos en las tres imagenes de prueba disponibles a confianza 0.25.
- No es un sistema certificado de control de vuelo, respuesta a emergencias ni seguridad de aterrizaje; la deteccion de UAI/UAP no implica que un aterrizaje real sea seguro.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribucion; revisar compatibilidad antes de uso comercial.
- No se documentan sesgos especificos, pero al entrenarse con imagenes de un dominio acotado puede presentar sesgo hacia ese dominio.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de falsos positivos y falsos negativos en deteccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Has1tas/yolo26m-landing-zones
- Pesos: https://huggingface.co/1at33/yolo26m-landing-zones/blob/main/yolo26m-landing-zones.pt
- Metadatos del checkpoint: https://huggingface.co/1at33/yolo26m-landing-zones/blob/main/checkpoint_info.json
- Proyecto companion en GitHub: https://github.com/hasbitas/aerial-detection-pipeline
- Modelo relacionado yolo26s-aerial-uav: https://huggingface.co/1at33/yolo26s-aerial-uav
- Modelo relacionado yolo12s-aerial-vehicle-person: https://huggingface.co/1at33/yolo12s-aerial-vehicle-person

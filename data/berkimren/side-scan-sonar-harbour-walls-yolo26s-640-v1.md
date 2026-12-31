# berkimren/side-scan-sonar-harbour-walls-yolo26s-640-v1

## Resumen

`side-scan-sonar-harbour-walls-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, en su variante "s" (small), entrenado para una unica clase: la deteccion de muros de puerto (harbour walls) en imagenes de sonar de barrido lateral (side-scan sonar). Lo publica el usuario de Hugging Face berkimren y esta pensado como linea base (baseline) reproducible para tareas de inspeccion subacuatica y defensa.

El modelo parte de pesos preentrenados en COCO y se ha afinado a resolucion de 640 px durante un maximo de 100 epocas en una sola GPU sobre un conjunto de 2.960 imagenes de sonar con 4.227 cajas anotadas. Su relevancia radica en que ofrece un punto de partida abierto (pesos AGPL-3.0, datos CC BY 4.0) para un nicho con pocos modelos publicos: la vision por sonar, donde la disponibilidad de datos etiquetados es muy limitada.

La model card reporta un mAP@50 del 93,0 % y un mAP@50-95 del 62,6 % en validacion, cifras que deben interpretarse con cautela porque el autor declara que no estan verificadas y que el split comparte escenas de puerto entre entrenamiento, validacion y prueba. La licencia AGPL-3.0, heredada de Ultralytics YOLO, condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), deteccion de objetos en una etapa, variante small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision; etiquetas de clase en ingles: `wall`) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`.pt`, `best.pt`), cargable con la libreria `ultralytics` |

## Arquitectura y entrenamiento

Se trata de un detector de una etapa de la familia YOLO26 de Ultralytics, en la variante small (YOLO26S), con backbone y cabecera de deteccion de cajas delimitadoras estandar de la libreria. El autor lo describe como una linea base: se inicializa desde pesos preentrenados en COCO, se redimensiona la entrada a 640 px y se entrena hasta 100 epocas en una unica GPU. No se documentan innovaciones tecnicas adicionales, funciones de perdida personalizadas ni decodificacion especulativa.

El conjunto de entrenamiento es el dataset `berkimren/side-scan-sonar-harbour-walls-yolo` (CC BY 4.0, DOI 10.5281/zenodo.13692547), derivado del SWDD (Sonar Wall Detection Dataset). Contiene 2.960 imagenes de sonar, 4.227 cajas y 142 imagenes sin muro. Se combinaron los tres conjuntos de la fuente original (surface, clean y noisy; 893 imagenes) con uno de cada tres fotogramas del video de sonar; no se incluyen las imagenes adversariales ni las versiones aumentadas de la fuente. Las imagenes anchas se redujeron a 2.400 px. El split se hizo por bloques de fotogramas consecutivos, con 2.091 / 469 / 400 imagenes para entrenamiento, validacion y prueba, respectivamente. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de cajas delimitadoras de una unica clase (`wall`) en imagenes de sonar de barrido lateral.
- Salida estandar de Ultralytics: cajas, confianza y clase, con soporte de `predict()`, `show()` y post-procesado por NMS.
- Aplicable a imagenes sueltas o a flujos de video de sonar fotograma a fotograma, dado que parte del conjunto se construyo a partir de video.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas ni agentes: es exclusivamente un modelo de vision (object detection).
- Sin capacidades multilingues ni de tool calling. Etiqueta de clase unica en ingles (`wall`).
- No se documentan modos de pensamiento (thinking), audio ni segmentacion; solo deteccion de cajas.

## Casos de uso

- Inspeccion de infraestructura portuaria: procesamiento por lotes de imagenes de sonar para localizar muros de puerto y documentar su estado; el modelo esta afinado especificamente para la clase `wall` y funciona a 640 px, un tamano manejable para barridos de miles de imagenes.
- Cartografia subacuatica: integracion de las detecciones en un pipeline GIS para generar capas de muros detectados a partir de campanas de sonar, usando la salida de cajas y la confianza como filtro.
- Planificacion de dragados y mantenimiento: pre-filtrado automatico de campanas de sonar para priorizar imagenes con muros o estructuras proximas, reduciendo la revision manual.
- Deteccion de obstaculos para vehiculos o ROV subacuaticos: uso del detector sobre fotogramas de sonar de barrido lateral en tiempo casi real para marcar muros y estructuras en mapas de navegacion.
- Vigilancia y defensa portuaria: aplicacion en entornos costeros o de seguridad maritima donde interese inventariar muros, muelles y estructuras sumergidas; el autor etiqueta el modelo con el tag `defense`.
- Investigacion en vision por sonar: linea base reproducible para comparar arquitecturas o tecnicas de aumento de datos en un dominio con datos escasos, dado que el dataset y los pesos son abiertos.
- Evaluacion de calidad de datos de sonar: usar el detector como herramienta de control para detectar imagenes anomalas o etiquetas inconsistentes en nuevos conjuntos de sonar.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados; `verified: false` en el model-index):

| Metrica | Valor |
|---|---|
| Box mAP@50 | 93,0 % (0,93027) |
| Box mAP@50-95 | 62,6 % (0,62649) |
| Precision | 89,7 % |
| Recall | 88,7 % |
| AP@50 clase `wall` | 93,0 % |
| Precision clase `wall` | 89,8 % |
| Recall clase `wall` | 88,7 % |

Conjunto de evaluacion: validacion del dataset "Harbour wall detection in side-scan sonar (1 class)" (berkimren/side-scan-sonar-harbour-walls-yolo).

Advertencia del propio autor: el split divide por bloques de fotogramas consecutivos, el mismo puerto aparece en todos los splits y 88 de las 869 imagenes de validacion y prueba se parecen mucho a alguna imagen de entrenamiento. Esto implica que las metricas pueden sobreestimar el rendimiento en escenarios nuevos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Al ser un YOLO26S a 640 px, es un modelo pequeno de la familia YOLO, pero el autor no publica cifras de VRAM ni de memoria de entrenamiento.
- GPU recomendadas: el entrenamiento se realizo en una sola GPU, cuyo modelo no se especifica. Para inferencia, no se documenta hardware concreto.
- Cabe en GPU de consumo: no confirmado por datos publicados; no se indica ningun modelo concreto (RTX 4090, etc.).
- Opciones de despliegue: carga mediante `ultralytics` + `huggingface_hub` (ejemplo oficial con `hf_hub_download` y `YOLO("best.pt").predict(img, imgsz=640)`). No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni despliegue con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| side-scan-sonar-harbour-walls-yolo26s-640-v1 (este) | variante small de YOLO26 | imagen 640 px | mAP@50 93,0 %; mAP@50-95 62,6 % | AGPL-3.0 (pesos) | Hugging Face |
| Otros detectores YOLO de Ultralytics afinados en sonar | no disponible | no disponible | no disponible | AGPL-3.0 | no disponible |
| Modelos de deteccion genericos COCO (p. ej. YOLO26S base) | no disponible | sin restriccion de dominio | no disponible | AGPL-3.0 | Ultralytics |

No se dispone de otros modelos publicos de deteccion de muros en sonar de barrido lateral en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas de la misma tarea no esta disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos, heredada del uso de Ultralytics YOLO: el uso comercial exige una licencia Enterprise de Ultralytics. Es un caveat critico para produccion.
- Los datos de entrenamiento son CC BY 4.0: si se usa el modelo o sus derivados, debe citarse a los autores del dataset (Aubard, M., Antal, L., Madureira, M., F. Teixeira, L., & Abraham, E. (2024). SWDD: Sonar Wall Detection Dataset. Zenodo. DOI 10.5281/zenodo.13692547).
- Fuga de datos en el split: el mismo puerto aparece en entrenamiento, validacion y prueba, y 88 de las 869 imagenes de validacion y prueba se parecen mucho a imagenes de entrenamiento. Las metricas publicadas pueden no reflejar el rendimiento en puertos o campanas nuevas.
- Metricas no verificadas (`verified: false` en el model-index): son cifras declaradas por el autor.
- Modelo de una sola clase (`wall`): no detecta otros objetos subacuaticos (tuberias, cables, restos) ni clasifica el estado del muro.
- Sensibilidad al dominio: el entrenamiento mezcla imagenes surface, clean y noisy, pero no incluye imagenes adversariales ni aumentadas de la fuente; el rendimiento fuera de esas condiciones no esta documentado.
- Riesgo de falsos positivos y negativos en sonar con ruido, sombras acusticas o artefactos; el recall del 88,7 % implica que aproximadamente una de cada nueve cajas reales puede no detectarse.
- Sin informacion sobre sesgos, idioma (no aplica) ni limitaciones de contexto (no aplica): es un detector de imagenes.
- No se publican datos de VRAM, latencia ni throughput, lo que dificulta planificar el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/side-scan-sonar-harbour-walls-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/side-scan-sonar-harbour-walls-yolo
- Dataset original SWDD (Zenodo): https://doi.org/10.5281/zenodo.13692547
- Ficha del entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/yandan-taramali-sonarda-liman-duvari-tespiti-yolo26s
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics

# berkimren/buried-mines-thermal-uav-yolo11s-640-v1

## Resumen

`buried-mines-thermal-uav-yolo11s-640-v1` es un detector de objetos YOLO11S entrenado para localizar replicas de minas enterradas en imagenes termicas capturadas desde UAV. Lo publica el usuario `berkimren` como linea base de un proyecto de desminado humanitario y defensa: parte de pesos preentrenados en COCO, se entrena a 640 px durante hasta 100 epocas en una unica GPU y se evalua sobre un conjunto de 628 imagenes termicas de 336x256 px con 662 cajas anotadas.

El modelo resuelve una tarea de deteccion binaria de una sola clase (`mine`) sobre huellas termicas visibles de minas tipo legbreaker enterradas a 0-10 cm. Su interes practico es que ofrece un punto de partida reproducible y pequeno (familia YOLO11 en variante S) para validar pipelines de vision termica embarcada en drones antes de escalar a datasets mayores o modelos de mayor capacidad.

El rendimiento reportado es modesto: mAP@50 de 59,2 % y mAP@50-95 de 29,6 %, con precision del 75,1 % y recall del 57,5 %. El entrenamiento procede de una sola localizacion y el propio autor advierte de que no debe usarse para decisiones de seguridad sobre el terreno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, CNN de deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos `best.pt`; exportaciones a otros formatos no documentadas) |
| Idiomas soportados | no disponible (sin salida de texto) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `best.pt` (Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un YOLO11 en variante `s` (small) de Ultralytics, un detector de una etapa basado en CNN que predice cajas delimitadoras y clases directamente sobre la imagen de entrada. Se entrena a una resolucion de 640 px partiendo de pesos preentrenados en COCO, durante un maximo de 100 epocas y en una sola GPU. La tarea se ha configurado con una unica clase (`mine`), por lo que la cabeza de clasificacion opera sobre una salida binaria.

Los datos de entrenamiento provienen del dataset `berkimren/buried-mines-thermal-uav-yolo` (CC BY 4.0), derivado de Tenorio-Tamayo et al. (Mendeley Data, doi:10.17632/732ngnf4r3.4) con anotaciones de cajas anadidas por una de las fuentes citadas (LegBreaker-AD v2, Zenodo, doi:10.5281/zenodo.24889964). El conjunto contiene 628 imagenes termicas de 336x256 px, 662 cajas sobre replicas de minas enterradas a 0-10 cm y 71 imagenes sin mina. El split se diseno agrupando todos los fotogramas de un mismo vuelo y zona en un unico subconjunto, con division 442 / 100 / 86 (entrenamiento / validacion / prueba). No hay explosivos reales y todo procede de un unico emplazamiento. El entrenamiento se ejecuto en la plataforma EVREN (evren.ssyz.org.tr).

## Capacidades

- Deteccion de objetos de una sola clase (`mine`) en imagenes termicas de UAV.
- Localizacion mediante cajas delimitadoras sobre la huella termica de replicas de minas enterradas a poca profundidad (0-10 cm).
- Inferencia sobre imagenes de 336x256 px reescaladas a 640 px, tanto en lotes como en tiempo casi real en GPU.
- Discriminacion entre imagenes con mina e imagenes sin ella (71 imagenes del dataset no contienen ninguna mina).
- Exportacion potencial a formatos de inferencia Ultralytics (ONNX, TensorRT) mediante la libreria `ultralytics`; no se documenta en la tarjeta del modelo.
- No soporta generacion de texto, tool calling, agentes, razonamiento multimodal ni capacidades multilingues: es un detector puro.

## Casos de uso

- **Inspeccion termica post-vuelo de UAV**: pasar las capturas termicas de un vuelo a `model.predict` y obtener cajas con coordenadas en pixel que el operador revisa manualmente, gracias a la precision del 75,1 % reportada sobre el conjunto de validacion.
- **Precribado de zonas de alto riesgo en desminado humanitario**: usar el modelo como filtro previo que marca fotogramas candidatos antes de una inspeccion humana, reduciendo el volumen de imagenes que revisan los tecnicos.
- **Validacion de plataformas de deteccion termica**: sirve como linea base reproducible (640 px, 100 epocas, 1 GPU) frente a la cual medir mejoras de arquitectura o de cuantizacion en un dataset pequeno y bien documentado.
- **Investigacion academica sobre deteccion de minas con UAV**: el modelo y el dataset enlazado permiten reproducir experimentos y comparar tecnicas de aumentacion, resolucion o reentrenamiento con la misma particion 442 / 100 / 86.
- **Prototipos de carga util embarcada**: por el tamano de la variante YOLO11S, es candidato para pruebas de despliegue en un ordenador de a bordo de UAV con GPU discreta o acelerador externo.
- **Entrenamiento de modelos derivados**: las cajas y la configuracion documentadas sirven de arranque para reentrenar YOLO11 en variantes mayores (`m`, `l`) sobre el mismo dataset o uno ampliado con nuevos emplazamientos y condiciones meteorologicas.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 (caja) | 0,59215 |
| mAP@50-95 (caja) | 0,29589 |
| Precision | 75,1 % |
| Recall | 57,5 % |

Desglose por clase (unica clase `mine`):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| mine | 59,1 % | 72,9 % | 58,3 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la informacion proporcionada. Como referencia de la familia, un YOLO11S a 640 px suele requerir menos de 1 GB de VRAM en FP16, pero no es un dato publicado para este modelo concreto.
- **GPU recomendadas**: no se especifican en la tarjeta. El entrenamiento se realizo en una sola GPU de la plataforma EVREN, sin indicar el modelo.
- **GPU consumer**: por su tamano (variante S), es esperable que quepa en cualquier GPU consumer moderna con al menos 4 GB de VRAM, aunque el dato no esta confirmado en la documentacion.
- **Opciones de despliegue**: la tarjeta muestra el flujo de `ultralytics` en PyTorch (`YOLO(...).predict`). No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni soporte en vLLM/Ollama.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la informacion proporcionada; todos los campos de la comparativa quedan como no disponibles.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| buried-mines-thermal-uav-yolo11s-640-v1 | no disponible (variante YOLO11S) | 640 px | mAP@50 0,592 | AGPL-3.0 | Hugging Face |
| Alternativas de deteccion termica para UAV | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros detectores YOLO11 publicados | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Uso operativo prohibido por el autor**: el modelo se entrena solo con replicas enterradas a 0-10 cm en un unico emplazamiento y no con explosivos reales; la propia tarjeta advierte de que no debe emplearse para decisiones de seguridad sobre el terreno.
- **Recall bajo (57,5 %)**: se le escapa mas del 40 % de las minas en el conjunto de validacion, lo que lo hace inadecuado para tareas de deteccion con requisitos estrictos de sensibilidad.
- **Rendimiento modesto**: mAP@50-95 de 29,6 % y 100 epocas de entrenamiento en una sola GPU indican que el modelo es una linea base, no un sistema final.
- **Sesgo de dominio**: imagenes de un unico sitio, tipo de suelo y condiciones termicas; no se han evaluado escenarios de generalizacion a otros climas, altitudes, horarios o tipos de mina.
- **Entrada de baja resolucion**: las imagenes originales son de 336x256 px y se reescalan a 640 px, lo que introduce interpolacion y limita el detalle disponible para objetos pequenos.
- **Licencia AGPL-3.0**: los pesos se generaron con Ultralytics YOLO, por lo que cualquier uso comercial exige una licencia Enterprise de Ultralytics; la obligacion de compartir codigo derivado si se distribuye el modelo dificulta su integracion en productos propietarios.
- **Cita obligatoria de los datos**: los datos de entrenamiento son CC BY 4.0 y deben citarse los autores originales (Lee, H., 2026, Zenodo doi:10.5281/zenodo.24889964, derivado de Tenorio-Tamayo et al.).
- **Cero descargas y un solo like**: el repositorio no ha sido validado por terceros; los valores de mAP estan marcados como no verificados en el model-index.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/buried-mines-thermal-uav-yolo11s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/buried-mines-thermal-uav-yolo
- DOI del dataset anotado (LegBreaker-AD v2): https://doi.org/10.5281/zenodo.24889964
- DOI del origen de las imagenes (Tenorio-Tamayo et al.): https://doi.org/10.17632/732ngnf4r3.4
- Entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-termal-goruntulerinde-gomulu-mayin-tespit-yolo11s

# berkimren/realdirt-yolo26s-640-v1

## Resumen

`realdirt-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para identificar residuos (botellas de plastico, bolsas de plastico y carton) sobre la cinta transportadora de una planta de reciclaje. El modelo parte de pesos preentrenados en COCO y se afina durante 100 epocas a una resolucion de 640 px sobre el conjunto de datos RealDirt, con una unica GPU.

El objetivo es resolver una tarea de vision industrial muy concreta: la deteccion y clasificacion de residuos en linea de produccion, donde la variabilidad de formas, iluminacion y oclusion hace que los detectores genericos rindan de forma insuficiente. Con 0,0 GB de tamanio de repositorio y un unico artefacto `best.pt`, el modelo es ligero y desplegable en entornos de borde o GPU de gama media.

Su relevancia actual es limitada pero practica: sirve como linea base reproducible para pipelines de separacion automatizada de residuos y como ejemplo de fine-tuning de YOLO26 sobre un dataset abierto con licencia CC BY 4.0. No obstante, el rendimiento es modesto (mAP@50 de 0,5068) y la clase carton esta claramente infrarrepresentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), red de deteccion de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch, formato Ultralytics) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos YOLO26S de Ultralytics, una arquitectura de una etapa que predice cajas delimitadoras y clases directamente sobre la imagen en un unico pase. El modelo se inicializa con pesos preentrenados en COCO y se ajusta durante 100 epocas a 640 px sobre el dataset RealDirt, en una sola GPU. No se dispone de informacion sobre el numero exacto de tokens, composicion detallada del dataset ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas, mas alla de la particion aleatoria 70/20/10 (350/100/50 imagenes).

El conjunto de datos RealDirt (CC BY 4.0, DOI 10.5281/zenodo.12517610) contiene anotaciones para tres clases: `plast_bot`, `plast_bag` y `carton`. La clase `carton` cuenta solo con 180 cajas, lo que explica su bajo AP@50 (27,0%). El entrenamiento se realizo en la plataforma EVREN (version del dataset v1.0).

## Capacidades

- Deteccion de objetos en imagenes de cintas transportadoras de plantas de reciclaje.
- Clasificacion en tres clases: botella de plastico (`plast_bot`), bolsa de plastico (`plast_bag`) y carton (`carton`).
- Inferencia a 640 px con la API de Ultralytics (`model.predict`).
- Soporte de las utilidades estandar de Ultralytics: visualizacion de resultados, exportacion a otros formatos y ejecucion en GPU o CPU.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues.
- No dispone de modo de pensamiento (thinking mode), vision multimodal ni audio.

## Casos de uso

- **Separacion automatizada en planta de reciclaje**: el modelo puede integrarse en la linea de una cinta transportadora para detectar y localizar botellas, bolsas y carton en tiempo real, enviando las coordenadas al sistema de actuadores (brazos roboticos o sopladores) para su clasificacion.
- **Monitorizacion de calidad en la cinta**: usar las detecciones para estimar la composicion del flujo de residuos y detectar acumulaciones anormales de una clase concreta, gracias a la inferencia a 640 px y a la API de Ultralytics.
- **Etiquetado asistido de nuevos datos**: emplear el modelo como preanotador para acelerar la creacion de datasets propios de residuos, revisando manualmente las detecciones de baja confianza.
- **Prototipo de investigacion en vision industrial**: servir como linea base reproducible para comparar arquitecturas YOLO o estrategias de aumento de datos sobre el mismo dataset RealDirt.
- **Despliegue en borde en entornos con recursos limitados**: al ser un modelo YOLO26S ligero y con pesos en `best.pt`, puede ejecutarse en GPUs de gama media o en dispositivos con aceleracion, aunque no se han publicado datos de latencia.
- **Deteccion de carton en zonas de descarga**: pese a su bajo AP@50 (27,0%), puede usarse con umbrales de confianza conservadores para alertar de la presencia de carton en puntos concretos de la linea, siempre con revision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset RealDirt, split de validacion):

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 0,50681 (50,7%) |
| mAP@50-95 (box) | 0,3628 (36,3%) |
| Precision | 61,5% |
| Recall | 54,1% |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| `plast_bot` | 69,3% | 76,0% | 63,4% |
| `plast_bag` | 55,7% | 53,4% | 61,2% |
| `carton` | 27,0% | 53,5% | 38,5% |

Nota del autor: la clase `carton` tiene solo 180 cajas, lo que explica su bajo AP. No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros detectores) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la informacion proporcionada. Al ser un YOLO26S a 640 px, es esperable un consumo moderado, pero no se han publicado cifras.
- **GPU recomendadas**: no disponible. El entrenamiento se realizo en una unica GPU, pero no se especifica el modelo.
- **Compatibilidad con GPU de consumo**: no confirmada en la informacion disponible; por el tamanio del modelo (YOLO26S) es plausible que quepa en GPUs de consumo, pero no hay datos que lo verifiquen.
- **Opciones de despliegue**: la model card muestra uso via `ultralytics` y `huggingface_hub` (`YOLO(hf_hub_download(...))`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia cualitativa, podria compararse con otros detectores YOLO de la misma familia (YOLOv8s, YOLO11s) o con modelos de deteccion de residuos publicados, pero no hay cifras verificables en la informacion suministrada para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| realdirt-yolo26s-640-v1 | no disponible | no aplica | mAP@50 50,7% | AGPL-3.0 | Hugging Face |
| Alternativas YOLO de la misma familia | no disponible | no aplica | no disponible | AGPL-3.0 (Ultralytics) | no disponible |
| Otros detectores de residuos | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Sesgos y desequilibrio de clases**: la clase `carton` tiene solo 180 cajas, lo que provoca un AP@50 de 27,0% y un recall de 38,5%; es probable que el modelo falle con frecuencia en esa clase.
- **Riesgo de alucinacion y falsos positivos**: con una precision global del 61,5%, aproximadamente 4 de cada 10 detecciones positivas pueden ser incorrectas; en produccion conviene aplicar umbrales de confianza y revision humana.
- **Limitaciones de contexto e idioma**: no aplica idioma (modelo de vision); la resolucion de entrada es 640 px y no se ha evaluado con otras resoluciones.
- **Restricciones de licencia**: los pesos son AGPL-3.0 porque se produjeron con Ultralytics YOLO26 (AGPL-3.0). El uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- **Caveats para produccion**: el modelo se entreno con una particion aleatoria 70/20/10 sobre solo 500 imagenes; no hay validacion cruzada ni evaluacion en dominios distintos. La generalizacion a otras plantas, iluminaciones o tipos de cinta no esta verificada. No se han publicado datos de latencia ni de consumo de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/realdirt-yolo26s-640-v1
- Dataset RealDirt (DOI): https://doi.org/10.5281/zenodo.12517610
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/realdirt-yolo26s-640-v1

# kaio-compute/rf-detr-medium-wheat-heads

## Resumen

RF-DETR Medium ajustado para la deteccion de espigas de trigo en fotografias de campo. Lo desarrolla kaio-compute como ejemplo de vision por computador del proyecto Kaio Examples, partiendo de los pesos preentrenados de RF-DETR Medium de Roboflow, un detector de objetos en tiempo real basado en arquitectura DETR con backbone transformer. El modelo recibe una imagen RGB a 768 x 768 pixeles y devuelve, para cada espiga detectada, una caja delimitadora (formato xyxy en pixeles) y una puntuacion de confianza, con un umbral recomendado de 0,45.

El problema que resuelve es la localizacion y el conteo automatico de espigas en imagenes de campo, tarea central del Global Wheat Head Dataset 2021 y de la Global Wheat Challenge 2021. Su relevancia practica esta en la estimacion de densidad de espigas para fenotipado agricola y monitorizacion de cultivos, donde el conteo manual es lento y costoso. El modelo se entreno en una unica GPU T4 durante 197 minutos sobre 4.105 imagenes de entrenamiento con 166.644 espigas anotadas procedentes de 9 paises.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (detector DETR con backbone transformer, preentrenado en COCO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada fija de 768 x 768 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | .pth (PyTorch), fichero rf-detr-medium-wheat-heads.pth; tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un RF-DETR Medium de Roboflow, un detector de objetos en tiempo real de la familia DETR (transformer end-to-end) con backbone preentrenado en COCO. Se ajusto con todos los pesos entrenables, sin congelar el backbone, usando resolucion multi-escala de hasta 928 pixeles durante el entrenamiento y 768 pixeles en inferencia. El entrenamiento empleo 16 imagenes por paso (4 x 4 con acumulacion de gradientes), tasa de aprendizaje 1e-4, planificador ReduceLROnPlateau sobre el mAP de validacion y parada temprana tras 6 epocas sin mejora. El mejor mAP 50:95 de la media movil de los pesos (0,563) se alcanzo en la epoca 24.

Los datos proceden del Global Wheat Head Dataset 2021 (CC BY 4.0): 4.105 fotos de entrenamiento con 166.644 espigas de 9 paises y 1.026 fotos de validacion para seleccionar la epoca. El conjunto de test oficial son 18 sesiones de 6 paises, ninguno presente en entrenamiento y 3 de ellos paises nuevos. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa; se trata de un ajuste supervisado de deteccion con una unica ejecucion de entrenamiento.

## Capacidades

- Deteccion de objetos en imagenes RGB: devuelve cajas delimitadoras (x1, y1, x2, y2 en pixeles) y confianza por cada espiga de trigo.
- Conteo de espigas por imagen, con umbral de confianza ajustable (recomendado 0,45, elegido en validacion).
- Entrada a resolucion fija de 768 x 768 pixeles.
- Modelo de una sola clase (num_classes=1 en la API de inferencia).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector puro de vision.
- No dispone de modo thinking, vision multimodal general ni audio.

## Casos de uso

- Conteo de espigas en fenotipado agricola: procesar lotes de fotografias de parcelas y obtener el numero de espigas por imagen para estimar densidad de cultivo, con un umbral de 0,45 que equilibra falsos positivos y falsos negativos.
- Monitorizacion de ensayos de variedades: comparar densidad de espigas entre parcelas o tratamientos a partir de imagenes capturadas con camara o dron, usando las cajas xyxy para localizar zonas de mayor densidad.
- Automatizacion de pipelines de analisis de campo: integrar el modelo en scripts Python con rfdetr==1.13.2 sobre imagenes ya capturadas, evitando el conteo manual de miles de fotos.
- Estimacion de rendimiento preliminar: combinar el conteo de espigas por imagen con datos de superficie de la parcela para obtener una aproximacion de densidad antes de la cosecha.
- Control de calidad de anotaciones: usar las detecciones del modelo como preetiquetado para revisar o acelerar el etiquetado de nuevas imagenes de trigo en proyectos de vision.
- Investigacion en dominios nuevos: evaluar la transferencia del modelo a sesiones y paises no vistos, ya que el test oficial incluye 3 paises nuevos y el modelo obtiene 0,618 de ADA frente a 0,831 en validacion, lo que permite medir la brecha de dominio.
- Deteccion en imagenes densas: aunque con mayor tasa de error, el modelo puede usarse en fotos con mas de 80 espigas, donde los errores son principalmente espigas no detectadas (unas 20 por imagen en ese rango).

## Benchmarks y rendimiento

Metrica: ADA (Average Domain Accuracy) de la Global Wheat Challenge 2021, definida como TP / (TP + FP + FN) por foto a IoU 0,5, promediada por sesion. El test es el conjunto oficial GWHD 2021: 18 sesiones de 6 paises, ninguno en entrenamiento y 3 paises nuevos.

| Modelo | ADA validacion | ADA test [IC 95 %] |
|---|---|---|
| Este modelo (RF-DETR Medium, 768 px) | 0,831 | 0,618 [0,608, 0,627] |
| RF-DETR Nano, 384 px | 0,762 | 0,512 [0,502, 0,521] |
| Ganador de la Global Wheat Challenge 2021 (randomTeamName) | no disponible | 0,700 |

- Brecha de dominio: la validacion comparte sesiones con entrenamiento y alcanza 0,831; las sesiones nuevas del test bajan a 0,618.
- Errores en fotos densas: casi todos los errores de conteo son espigas no detectadas, unas 6 por imagen con menos de 40 espigas y unas 20 por imagen con mas de 80.
- Mejor mAP 50:95 en validacion (media movil de pesos): 0,563 en la epoca 24.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el fichero de pesos ocupa 0,1 GB en el repositorio, lo que sugiere un modelo compacto apto para GPU de consumo, pero no se da una cifra de VRAM.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una unica GPU T4.
- Cabe en GPU de consumo: no se confirma explicitamente, aunque el tamano del repositorio (0,1 GB) y el entrenamiento en T4 indican que es viable en GPUs de gama media; no hay datos de latencia ni throughput.
- Opciones de despliegue: libreria rfdetr (version 1.13.2) con PyTorch; carga de pesos mediante huggingface_hub.hf_hub_download y clase RFDETRMedium con resolution=768 y num_classes=1. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Entrada | ADA validacion | ADA test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Medium ajustado (este modelo) | 768 x 768 px | 0,831 | 0,618 | Apache-2.0 | Hugging Face (kaio-compute) |
| RF-DETR Nano | 384 x 384 px | 0,762 | 0,512 | Apache-2.0 (pesos RF-DETR) | Hugging Face / Roboflow |
| Ganador Global Wheat Challenge 2021 (randomTeamName) | no disponible | no disponible | 0,700 | no disponible | no disponible |

El modelo supera a RF-DETR Nano en ambas metricas (0,831 frente a 0,762 en validacion; 0,618 frente a 0,512 en test), a costa de una resolucion de entrada mayor. Queda por debajo del ganador de la Global Wheat Challenge 2021 en el test oficial (0,618 frente a 0,700), aunque se desconoce la arquitectura y el coste computacional de ese ganador.

## Limitaciones y advertencias

- Brecha de dominio: el rendimiento cae de 0,831 en validacion a 0,618 en test, porque el test incluye sesiones y paises nuevos; en campos nuevos el modelo es menos fiable.
- Fotos densas: con mas de 80 espigas por imagen se pierden unas 20 por imagen, casi todos los errores son falsos negativos.
- Una unica ejecucion de entrenamiento: los intervalos de confianza cubren fotos, no semillas, por lo que no se ha medido la variabilidad entre entrenamientos.
- Umbral fijo recomendado de 0,45; cambiarlo altera el equilibrio entre falsos positivos y falsos negativos y no se han publicado curvas de precision-recall.
- Modelo de una sola clase y de vision pura: no sirve para otras tareas ni para texto; no hay datos de cuantizacion ni de despliegue en edge.
- Licencia Apache-2.0 en los pesos, pero los datos de entrenamiento (Global Wheat Head Dataset 2021) son CC BY 4.0, lo que exige atribucion al usar el modelo en publicaciones o productos derivados.
- No se han publicado datos de sesgos, latencia, throughput ni requisitos de VRAM; cualquier uso en produccion requiere medir el rendimiento en el dominio concreto del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/kaio-compute/rf-detr-medium-wheat-heads
- Dataset: https://huggingface.co/datasets/kaio-compute/gwhd-2021-splits
- Repositorio RF-DETR: https://github.com/roboflow/rf-detr
- Ejemplo de vision por computador (Kaio Examples): https://github.com/Kaio-Compute/kaio-examples/tree/dev/cv-wheat-heads
- Script de entrenamiento: https://github.com/Kaio-Compute/kaio-examples/blob/dev/cv-wheat-heads/train.py
- Global Wheat Challenge 2021: https://www.aicrowd.com/challenges/global-wheat-challenge-2021
- Paper GWHD 2021: arXiv:2105.07660 (David, E., et al., 2021)
- Plataforma Kaio: https://kaion5.com

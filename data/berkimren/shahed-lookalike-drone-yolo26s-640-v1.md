# berkimren/shahed-lookalike-drone-yolo26s-640-v1

## Resumen

`shahed-lookalike-drone-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado a 640 px y publicado por el usuario `berkimren` en Hugging Face. Su tarea concreta es detectar una unica clase (`shahed_lookalike`): un fuselaje de ala fija que imita al dron Shahed-136, en el contexto de aplicaciones de contramedidas a sistemas aereos no tripulados (counter-UAS) y defensa aerea.

El modelo parte de pesos preentrenados en COCO y se ajusto durante hasta 100 epocas en una sola GPU. Su relevancia radica en que demuestra un flujo completo de extremo a extremo (dataset abierto con DOI en Zenodo, entrenamiento en la plataforma EVREN y publicacion de pesos y metricas) para una tarea de deteccion muy especifica y de interes defensivo, con resultados declarados de mAP@50 del 98,5 %.

El autor advierte explicitamente de una limitacion clave: la aeronave empleada como "look-alike" tiene la helice en el morro y difiere del Shahed-136 real en forma, color y textura, y en la mayoria de las imagenes aparece en tierra o transportada a mano, no en vuelo. Por tanto, no debe asumirse como un detector operativo de drones Shahed reales en vuelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26 (variante S, "YOLO26S"), deteccion de objetos, imagen de entrada de 640 px |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 (uso comercial requiere licencia Enterprise de Ultralytics) |
| Formato de pesos | `best.pt` (Ultralytics YOLO); libreria `ultralytics` |

## Arquitectura y entrenamiento

Modelo de vision para deteccion de objetos con backbone y cabezal YOLO26S de Ultralytics, inicializado desde pesos preentrenados en COCO y afinado a resolucion de 640 px. El detalle de capas, caracteristicas del backbone y mecanismo de asignacion de etiquetas no esta publicado en la informacion disponible.

El entrenamiento se realizo durante hasta 100 epocas en una sola GPU sobre la plataforma EVREN (SSYZ, Turquia). El dataset es `berkimren/shahed-lookalike-drone-yolo` (CC BY 4.0, DOI 10.5281/zenodo.20381302): 2.470 imagenes de un fuselaje Shahed-136 look-alike capturadas con dos camaras (SIYI ZR10 y ZED 2i), 2.271 cajas anotadas y 199 imagenes negativas (sin el objeto). Solo se emplea metraje real: se excluyen imagenes renderizadas y negativos descargados de la web, algunos con marcas de agua de banco de imagenes. Se tomo un fotograma de cada dos y se redujeron las imagenes a un maximo de 1.600 px. La particion mantiene juntos bloques de fotogramas consecutivos: 1.737 / 364 / 369 imagenes (entrenamiento / validacion / prueba). No se informa de uso de RLHF, DPO ni tecnicas de refuerzo, algo esperable en un modelo de deteccion.

## Capacidades

- Deteccion de una unica clase (`shahed_lookalike`) en imagenes de 640 px, con salida de cajas delimitadoras.
- Inferencia estandar via Ultralytics: `model.predict("image.jpg", imgsz=640)` y visualizacion con `results[0].show()`.
- Compatibilidad con el ecosistema Ultralytics (validacion, exportacion a otros formatos segun las herramientas de la libreria, aunque no se declaran formatos exportados concretos).
- Procesamiento de imagenes de dos camaras distintas (SIYI ZR10 y ZED 2i) empleadas en el entrenamiento.
- No dispone de capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, razonamiento multi-paso, multilingue, vision general ni audio.

## Casos de uso

- Validacion de pipelines de deteccion counter-UAS: como modelo de referencia y baseline para comparar arquitecturas o tamaños de entrada (por ejemplo, YOLO26S frente a variantes n/m/l) sobre el mismo dataset de fuselajes ala fija, dado que publica mAP y metricas por clase.
- Prototipado de vigilancia de perimetro con camaras fijas: deteccion de fuselajes look-alike en tierra o transportados a mano en imagenes de camaras como ZR10/ZED 2i, util para pruebas internas de sistemas de alerta.
- Investigacion academica reproducible: el dataset y el modelo tienen DOI y licencia de datos CC BY 4.0, lo que permite citar y reproducir experimentos en cursos y articulos sobre deteccion de objetos con pocas clases.
- Generacion de datos sinteticos y aumento de dataset: el modelo puede servir como etiquetador preliminar sobre metraje grabado para acelerar la anotacion de nuevas cajas (con revision humana obligatoria).
- Benchmarking interno en defensa: evaluacion rapida de un detector especializado de ala fija frente a modelos genericos de COCO en unescenario de una sola clase, midiendo precision y recall (96,3 % / 96,4 % declarados).
- Formacion y demostraciones: la API de Ultrailytics permite desplegar el modelo en una demo interactiva o notebook para explicar la metodologia (particion por bloques de fotogramas, inclusion de negativos, camaras duales).
- Pruebas de deteccion en tierra para logistica aeroportuaria: uso del detector para localizar fuselajes o maquetas estaticas en instalaciones cerradas, donde la aeronave se encuentra en suelo o trasladada manualmente.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente) sobre el split de validacion del dataset `berkimren/shahed-lookalike-drone-yolo` (1 clase):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,98512 (98,5 %) |
| box mAP@50-95 | 0,79802 (79,8 %) |
| Precision | 96,3 % |
| Recall | 96,4 % |

Metricas por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| shahed_lookalike | 98,5 % | 96,3 % | 96,4 % |

No se han publicado resultados de benchmarks en la informacion disponible frente a modelos comparables (MMLU, HumanEval, GSM8K u otros no aplican a un detector de objetos).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion publicada. Segun el tamaño de familia (S) y entrada de 640 px, se espera un modelo pequeno; no obstante, no se aportan cifras concretas.
- GPU recomendadas: no disponibles. El entrenamiento se realizo con 1 GPU de la plataforma EVREN sin especificar el modelo.
- Compatibilidad con GPU de consumo: es previsible que quepa en GPU de consumo de gama media (dado el tamaño S y 640 px), pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: libreria `ultralytics` (PyTorch) y descarga via `huggingface_hub`; no se mencionan exportaciones a ONNX, TensorRT, OpenVINO, vLLM, TGI ni formatos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea / clase | Tamano | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| shahed-lookalike-drone-yolo26s-640-v1 (este modelo) | Deteccion, 1 clase (Shahed-136 look-alike) | YOLO26S | 640 px | mAP@50 0,985; mAP@50-95 0,798 (declarados) | AGPL-3.0 | Hugging Face |
| Otro detector de ala fija / counter-UAS | Deteccion de drones ala fija | no disponible | no disponible | no disponible | no disponible | no disponible |
| YOLO26 base preentrenado en COCO | Deteccion general (80 clases COCO) | Familia YOLO26 | variable | no disponible en la informacion | AGPL-3.0 | Ultralytics |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (detectores de fuselajes Shahed-136 look-alike), por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, este modelo es un ajuste especializado de las arquitecturas YOLO26 de Ultralytics y comparte su licencia y ecosistema.

## Limitaciones y advertencias

- El dataset es muy especifico y presenta 2.470 imagenes mayoritariamente en tierra o con la aeronave en mano; el rendimiento en vuelo real no esta cubierto por la informacion publicada.
- El look-alike tiene helice en el morro y difiere del Shahed-136 real en forma, color y textura; el modelo no debe considerarse un detector operativo de aeronaves reales.
- Sesgos conocidos: no publicados de forma explicita. El dataset solo incluye metraje de dos camaras concretas y no incluye imagenes renderizadas ni negativos web, lo que puede reducir la generalizacion a nuevas condiciones (iluminacion, angulos, camaras, fondos).
- Riesgo de falsos positivos o alucinaciones de deteccion sobre objetos de forma similar; se recomienda umbral de confianza ajustado y revision humana en aplicaciones criticas.
- Contexto limitado al dominio de imagenes de 640 px y una unica clase; no se ofrecen datos de idioma porque no aplica.
- Licencia AGPL-3.0: el uso comercial de los pesos requiere una licencia Enterprise de Ultralytics; el codigo derivado debe cumplir las obligaciones de copyleft de AGPL-3.0.
- Los datos de entrenamiento son CC BY 4.0 y obligan a citar a los autores del dataset si se emplea el modelo en trabajos derivados.
- Metricas declaradas por el autor y marcadas como `verified: false` en el model-index; no han sido verificadas de forma independiente.
- Advertencia de uso responsable: el modelo tiene aplicaciones en defensa y contramedidas; su despliegue debe cumplir la normativa aplicable sobre sistemas militares y armas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/shahed-lookalike-drone-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/shahed-lookalike-drone-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.20381302
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/shahed-136-benzeri-sabit-kanatli-iha-tespiti-yolo26s
- Referencia de los autores del dataset: Andreas Hjorth Alifrangis y Alexander le Besq-Pierrard (2026), "Shahed-136 Look-alike Drone Detection Dataset — Multi-Camera Real and Synthetic Images", Zenodo, CC BY 4.0.

# dronefreak/brackish-yolo26n

## Resumen
`dronefreak/brackish-yolo26n` es un modelo de deteccion de objetos en imagenes subacuaticas obtenido mediante fine-tuning de Ultralytics YOLO26n sobre el conjunto de datos Brackish Underwater. Lo publica el usuario dronefreak con el flujo de trabajo DetectionBench y esta orientado a la identificacion de fauna marina y de aguas salobres: cangrejos, peces, peces pequenos, gambas, medusas y estrellas de mar.

El modelo es muy ligero (2,6 millones de parametros y 6,1 GFLOPs a 640 px) y esta pensado para inferencia en tiempo real en entornos con recursos limitados, como camaras submarinas fijas o vehiculos no tripulados. Sobre el split de test del dataset declara un mAP@50 del 98,95 % y un mAP@50-95 del 83,66 %, cifras competitivas dentro de la familia de detectores YOLO evaluados con la misma receta.

Su relevancia practica radica en que ofrece un punto de partida ya entrenado para monitorizacion ecologica subacuatica, con pesos en formato PyTorch (`best.pt`) y una integracion directa con la libreria `ultralytics`. La licencia AGPL-3.0 y las limitaciones de dominio (una unica camara y localizacion) condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (detector de objetos de una etapa, familia Ultralytics YOLO26) |
| Parametros totales | 2.525.132 (2,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el autor solo publica pesos PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase estan en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), etiquetado como `safetensors` en los tags del Hub |
| Coste computacional | 6,1 GFLOPs a 640 px |
| Tarea | Object detection |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLO26 |
| Dataset de entrenamiento | dronefreak/Brackish (Brackish Underwater, CC BY-SA 4.0) |

## Arquitectura y entrenamiento
Se trata de un detector de objetos de una etapa de la familia YOLO26 en su variante nano (n), la mas pequena de la gama. El modelo base es `Ultralytics/YOLO26`, descrito en el articulo arXiv:2606.03748 ("Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models"). No se detallan en la informacion disponible innovaciones especificas de la arquitectura interna (tipo de backbone, cabeza de deteccion o mecanismos de asignacion de etiquetas).

El fine-tuning se realizo con la receta de DetectionBench sobre el dataset Brackish Underwater: 500 epocas, paciencia de 100, batch de 32, resolucion de 640 px con preprocesado automatico, learning rate de 0,001 y semilla 0. El dataset contiene seis clases (crab, fish, jellyfish, shrimp, small_fish y starfish) y presenta un fuerte desbalance: `crab` (34,6 %) y `small_fish` (30,4 %) concentran cerca de dos tercios de las cajas anotadas, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son clases minoritarias. Aproximadamente el 15 % de las imagenes no contienen objetos anotados (frames solo de fondo, parte del diseno de visibilidad variable del dataset). Las imagenes fueron redimensionadas a 1920x1080 mediante una exportacion de terceros a Roboflow, por lo que la procedencia es de dos saltos respecto a la publicacion original.

## Capacidades
- Deteccion de objetos en imagenes subacuaticas en seis clases: `crab`, `fish`, `jellyfish`, `shrimp`, `small_fish` y `starfish`.
- Inferencia en tiempo real gracias a su tamano reducido (2,6 M de parametros, 6,1 GFLOPs a 640 px).
- Salida con cajas delimitadoras, etiquetas de clase y puntuaciones de confianza mediante la API de `ultralytics`.
- Ajuste del umbral de confianza en inferencia (`conf=0.25` en el ejemplo de la model card).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multimodales mas alla de la vision por computador.
- No se documenta soporte multilingue ni etiquetas en castellano.

## Casos de uso
- Monitorizacion ecologica continua con camara fija subacuatica: el modelo puede procesar el flujo de video de una camara sumergida para contar y clasificar fauna (peces, cangrejos, medusas) en tiempo real, aprovechando su bajo coste computacional (6,1 GFLOPs) para ejecutarse en hardware embebido junto a la camara.
- Estudio de biodiversidad en aguas salobres: permite automatizar el recuento de especies en grabaciones de larga duracion, sustituyendo el etiquetado manual y facilitando series temporales de presencia de especies.
- Analisis de desbalance de clases en investigacion: al incluir metricas por clase (por ejemplo, `jellyfish` con mAP@50-95 de 74,44 frente a `starfish` con 99,12), sirve como referencia para estudiar el impacto del desbalance en detectores ligeros.
- Prototipado rapido de sistemas de vigilancia marina: la integracion directa con `ultralytics` y `huggingface_hub` permite descargar los pesos y ejecutar `model.predict()` en pocas lineas, adecuado para validar hipotesis antes de invertir en modelos mayores.
- Base para fine-tuning en nuevos dominios: al ser un modelo nano ya entrenado en fauna subacuatica, puede reentrenarse con imagenes de otras camaras o localizaciones para adaptar el detector a un nuevo emplazamiento.
- Educacion y demostraciones de vision por computador: su tamano reducido y su ejemplo de uso reproducible lo hacen util en cursos y talleres sobre deteccion de objetos con YOLO.
- Integracion en plataformas de analisis de datos de drones o ROV: el modelo puede incrustarse en pipelines que procesen imagenes capturadas por vehiculos no tripulados para generar inventarios de fauna de forma automatica.

## Benchmarks y rendimiento
Resultados declarados por el autor en el split de test del dataset Brackish Underwater, evaluados con `ultralytics val` a 640 px (conf 0,001, IoU 0,7; precision y recall al mejor F1). Los valores no estan verificados por un tercero (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 98,95 |
| mAP@50-95 (%) | 83,66 |
| Precision (%) | 98,17 |
| Recall (%) | 97,23 |

Comparativa dentro del zoo de modelos Brackish Underwater publicado por el autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) |
|---|---:|---:|---:|---:|
| YOLOv8s | 99,30 | 85,65 | 99,36 | 98,53 |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 |
| YOLO26s | 99,10 | 85,77 | 99,45 | 97,83 |
| **YOLO26n (este modelo)** | **98,95** | **83,66** | **98,17** | **97,23** |
| YOLO11x | 98,89 | 86,30 | 98,84 | 98,25 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 |

Resultados por clase del modelo:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| crab | 99,49 | 91,15 |
| fish | 99,32 | 87,29 |
| jellyfish | 97,68 | 74,44 |
| shrimp | 99,40 | 76,94 |
| small_fish | 98,30 | 73,03 |
| starfish | 99,49 | 99,12 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; por el tamano del modelo (2,6 M de parametros) y los 6,1 GFLOPs a 640 px, es esperable que quepa en cualquier GPU consumer, aunque el dato exacto no esta documentado.
- GPU recomendadas: no disponible. Por el perfil del modelo (nano, 6,1 GFLOPs) es adecuado para GPUs modestas y hardware embebido, pero el autor no publica recomendaciones concretas.
- Cabe en GPU consumer: si, por el reducido numero de parametros y FLOPs, aunque no se detallan modelos concretos.
- Opciones de despliegue: `ultralytics` (libreria oficial, con `YOLO(...).predict()`), descarga de pesos via `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (%) | mAP@50-95 (%) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLO26n (este modelo) | 2,6 M | 98,95 | 83,66 | AGPL-3.0 | Hugging Face (`dronefreak/brackish-yolo26n`) |
| YOLO11n (Brackish) | no disponible | 98,87 | 83,27 | AGPL-3.0 (familia Ultralytics) | Zoo Brackish del autor |
| YOLOv8n (Brackish) | no disponible | 98,41 | 83,01 | AGPL-3.0 (familia Ultralytics) | Zoo Brackish del autor |
| YOLO26s (Brackish) | no disponible | 99,10 | 85,77 | AGPL-3.0 (familia Ultralytics) | Zoo Brackish del autor |

Dentro de la gama nano, YOLO26n supera a YOLO11n y YOLOv8n en mAP@50 y mAP@50-95, con un recall ligeramente superior (97,23 frente a 96,69 y 96,95). Frente a variantes mayores como YOLO26s o YOLOv8m, el modelo nano queda por detras en mAP@50-95 (83,66 frente a 85,77 y 86,04), lo que refleja el compromiso habitual entre tamano y precision.

## Limitaciones y advertencias
- Sesgos de dominio: todo el material procede de una unica camara fija situada a 9 metros de profundidad en el puente de Limfjords (Dinamarca). La generalizacion a otras camaras, localizaciones o tipos de agua (salobre frente a marina o dulce) no ha sido evaluada.
- Desbalance de clases severo: `crab` (34,6 %) y `small_fish` (30,4 %) dominan el conjunto, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son raras; la precision en clases minoritarias se mide sobre muy pocos ejemplos y puede ser menos fiable.
- Riesgo de falsos positivos y negativos en escenas con poca visibilidad: aproximadamente el 15 % de las imagenes no contienen objetos anotados, y el dataset se diseno con visibilidad variable, lo que puede afectar a la deteccion en condiciones de turbidez.
- Procedencia de datos en dos saltos: el dataset se convirtio a formato YOLO mediante una exportacion de terceros a Roboflow, no directamente desde la publicacion original de video anotado; las imagenes fueron redimensionadas a 1920x1080 en ese proceso.
- Restricciones de licencia: el modelo se distribuye bajo AGPL-3.0, lo que impone obligaciones de copyleft en caso de uso en red o distribucion; el dataset Brackish es CC BY-SA 4.0 (atribucion y share-alike). Es necesario revisar ambas licencias antes de un uso comercial.
- Metricas no verificadas: los resultados de benchmarks son declarados por el autor (`verified: false`) y no han sido auditados por terceros.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, tool calling ni capacidades multilingues; su unica funcion es la deteccion de objetos en imagenes.
- Etiquetas de clase en ingles: las clases detectadas (`crab`, `fish`, `jellyfish`, `shrimp`, `small_fish`, `starfish`) estan en ingles y requeririan mapeo si se integran en interfaces en castellano.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolo26n
- Dataset Brackish Underwater: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo de YOLO26: https://arxiv.org/abs/2606.03748
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Publicacion original del dataset Brackish (Pedersen et al., CVPR Workshops 2019): no disponible como enlace directo en la informacion proporcionada.

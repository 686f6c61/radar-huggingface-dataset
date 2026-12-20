# dronefreak/seadronessee-rfdetr-small

## Resumen

SeaDronesSee RF-DETR Small es un modelo de deteccion de objetos ajustado por el usuario dronefreak a partir del checkpoint Roboflow/rf-detr-small, especializado en escenas maritimas captadas desde drones (UAV). Resuelve la deteccion de nadadores, embarcaciones, motos de agua, boyas y equipos de salvamento en mar abierto, un escenario con objetos pequenos, poco contraste y fuerte desbalance de clases.

El modelo parte de la arquitectura RF-DETR (Real-Time Detection Transformer), un detector basado en transformer con backbone DINOv2, y se ha entrenado sobre el dataset SeaDronesSee con la receta y evaluacion de DetectionBench. Cuenta con 32,1 millones de parametros y un tamano de repositorio de 0,3 GB, lo que lo situa en la gama ligera de detectores en tiempo real.

Es relevante ahora porque ofrece una alternativa open source (Apache 2.0) y ligera para busqueda y rescate maritimo con drones, con resultados declarados de 80,97 mAP@50 y 45,31 mAP@50-95 en el split de validacion a 512 px, compitiendo en su rango de parametros con detectores YOLO de ultima generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer) con backbone DINOv2 |
| Parametros totales | 32,1 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`checkpoint_best_total.pth`); el repositorio incluye safetensors segun los tags |

## Arquitectura y entrenamiento

El modelo es un detector de objetos basado en transformer (RF-DETR) que emplea un backbone DINOv2 para extraer caracteristicas visuales, seguido de un decoder de deteccion tipo DETR. Se trata de un ajuste fino del checkpoint Roboflow/rf-detr-small sobre el dataset SeaDronesSee, realizado con el framework DetectionBench. El entrenamiento se ejecuto durante 500 epocas planificadas, con parada temprana en la epoca 148 (paciencia 100), batch de 6, imagenes de 512 px, optimizador AdamW con learning rate 0,0001 y semilla 42.

El dataset SeaDronesSee presenta un desbalance de clases severo: `swimmer` (64,22%) y `boat` (22,55%) concentran aproximadamente el 87% de las cajas anotadas, mientras que `life_saving_appliances` apenas representa el 1,60%. Ademas, es un dataset dominado por objetos pequenos: alrededor del 79% de las cajas cubren menos del 0,1% del area de la imagen, con nadadores y boyas como objetivos de bajo contraste sobre el agua. No se indica en la informacion disponible si se aplicaron tecnicas de aumento de datos, reequilibrado de clases o decodificacion especulativa.

## Capacidades

- Deteccion de objetos en imagenes aereas y maritimas: nadadores, embarcaciones, motos de agua, boyas y equipos de salvamento.
- Deteccion de objetos pequenos y de bajo contraste sobre superficies de agua.
- Inferencia en tiempo real gracias a la arquitectura RF-DETR y al tamano reducido (32,1 M de parametros).
- API de prediccion sencilla mediante la libreria `rfdetr` (`model.predict` con umbral de confianza configurable).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues, al ser un modelo exclusivamente de vision.
- No se dispone de informacion sobre modos especiales (thinking, vision multimodal, audio) mas alla de la deteccion de objetos.

## Casos de uso

- Busqueda y rescate maritimo con drones: el modelo detecta nadadores y embarcaciones en imagenes captadas desde UAV, lo que permite localizar personas en el agua en operaciones de salvamento gracias a su entrenamiento especifico en SeaDronesSee.
- Vigilancia costera automatizada: integrado en un pipeline de video aereo, puede monitorizar playas y zonas de baño para detectar nadadores fuera de zona o embarcaciones no autorizadas.
- Gestion de trafico maritimo en puertos y litoral: la clase `boat` alcanza 95,32 mAP@50, lo que lo hace adecuado para conteo y seguimiento de embarcaciones en aguas abiertas.
- Monitorizacion de motos de agua y embarcaciones recreativas: la clase `jetski` obtiene 91,65 mAP@50, util para control de zonas de recreo y seguridad nautica.
- Deteccion de boyas y balizamiento: con 78,44 mAP@50 en `buoy`, puede emplearse para inventariar y verificar senalizacion maritima desde el aire.
- Sistemas de alerta en plataformas de salvamento: la deteccion de `life_saving_appliances` (66,46 mAP@50) permite comprobar la presencia y estado de equipos de salvamento en embarcaciones o instalaciones.
- Prototipado rapido en investigacion de vision por computador: al ser un modelo ligero y con licencia Apache 2.0, sirve como linea base para experimentos de deteccion aerea y comparativas con detectores YOLO.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de SeaDronesSee a 512 px (metrica Supervision mAP; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5). No verificados.

| Metrica | Valor |
|---|---:|
| mAP@50 | 80,97 |
| mAP@50-95 | 45,31 |
| Precision | 85,68 |
| Recall | 80,16 |

Resultados por clase (split de validacion):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| swimmer | 72,98 | 28,46 |
| boat | 95,32 | 68,10 |
| jetski | 91,65 | 58,78 |
| life_saving_appliances | 66,46 | 24,96 |
| buoy | 78,44 | 46,23 |

Comparativa del zoo SeaDronesSee publicado por el autor (misma receta DetectionBench, split de validacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Medium | 83,47 | 47,49 | 87,01 | 83,33 |
| YOLO26m | 82,38 | 49,57 | 90,01 | 81,18 |
| RF-DETR Small (este modelo) | 80,97 | 45,31 | 85,68 | 80,16 |
| YOLO26s | 80,14 | 47,35 | 88,50 | 77,51 |
| YOLO11x | 74,82 | 45,56 | 87,37 | 72,46 |
| YOLOv8s | 72,94 | 43,05 | 84,52 | 71,25 |
| RF-DETR Nano | 72,38 | 39,83 | 81,37 | 74,08 |
| YOLO11n | 69,93 | 40,41 | 82,87 | 69,04 |
| YOLOv8n | 69,22 | 40,35 | 82,46 | 68,36 |
| YOLOv8m | 62,08 | 34,41 | 77,30 | 61,01 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 32,1 M de parametros y 0,3 GB de repositorio, el modelo es ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican; por tamano, deberia ejecutarse sin problemas en RTX 3060, RTX 4090, A100 o H100, aunque no hay datos oficiales de latencia.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: libreria `rfdetr` con `huggingface_hub` para descarga de pesos; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM, no aplicables a este detector).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (SeaDronesSee val) | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| RF-DETR Small (este modelo) | 32,1 M | 80,97 | 45,31 | Apache 2.0 | Hugging Face |
| RF-DETR Medium | no disponible | 83,47 | 47,49 | no disponible | Hugging Face (zoo del autor) |
| YOLO26s | no disponible | 80,14 | 47,35 | no disponible | zoo del autor |
| YOLO11x | no disponible | 74,82 | 45,56 | no disponible | zoo del autor |
| RF-DETR Nano | no disponible | 72,38 | 39,83 | no disponible | zoo del autor |

Frente a RF-DETR Medium, este modelo sacrifica 2,5 puntos de mAP@50 a cambio de un menor coste computacional. Frente a YOLO26s, obtiene un mAP@50 ligeramente superior (80,97 frente a 80,14) pero un mAP@50-95 inferior (45,31 frente a 47,35). No se dispone de datos de parametros ni licencia de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Desbalance de clases severo: `life_saving_appliances` representa solo el 1,60% de las cajas de entrenamiento, por lo que su rendimiento se mide sobre muy pocos ejemplos y puede ser poco fiable.
- Sesgo hacia objetos pequenos: el 79% de las cajas cubren menos del 0,1% del area de la imagen; el rendimiento en objetos grandes o cercanos no esta validado.
- Sin etiquetas publicas del split de test: la evaluacion se realiza sobre `valid`, por lo que los numeros no son directamente comparables con las entregas oficiales del leaderboard de SeaDronesSee.
- Generalizacion no probada: no se ha validado en escenas aereas no maritimas, con otras condiciones de agua o iluminacion, o con altitudes fuera del rango del dataset.
- Riesgo de falsos positivos y negativos en condiciones de bajo contraste (nadadores y boyas sobre agua), donde el recall puede degradarse.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las licencias del dataset y del modelo base.
- Al ser un ajuste fino de terceros con resultados no verificados, se recomienda validar el modelo en el dominio concreto de despliegue antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/seadronessee-rfdetr-small
- Dataset SeaDronesSee: https://huggingface.co/datasets/dronefreak/SeaDronesSee
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Roboflow/rf-detr-small: https://huggingface.co/Roboflow/rf-detr-small
- Paper SeaDronesSee (arXiv 2105.01922): https://arxiv.org/abs/2105.01922
- Paper RF-DETR (arXiv 2511.09554): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv 2304.07193): https://arxiv.org/abs/2304.07193

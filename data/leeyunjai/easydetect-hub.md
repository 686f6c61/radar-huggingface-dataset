# leeyunjai/easydetect-hub

## Resumen

easydetect hub es una colección de modelos de visión por computador empaquetados para inferencia en el borde (edge), no un modelo único. La publica el usuario leeyunjai bajo el paraguas del proyecto easydetect y reúne 546 pesos preentrenados repartidos en 217 conjuntos de datos públicos, cubriendo detección de objetos, segmentación de instancias, estimación de pose y clasificación de imágenes. El objetivo es claro: llevar visión por computador a portátiles, NPUs Intel y Raspberry Pi sin necesidad de PyTorch ni GPU.

La arquitectura de base es un DETR en tiempo real denominado ed-s, con aproximadamente 10 millones de parámetros y sin supresión de no máximos (NMS) que ajustar. Cada modelo se distribuye como un único fichero `.onnx` que embebe los nombres de clase y el umbral de confianza, de modo que basta con `Detector("fichero.onnx")("foto.jpg")` para obtener resultados. La colección ofrece variantes ed-s a 320 y 640 píxeles, ed-l a 640 para GPU y clasificadores ed-s a 224 píxeles.

Su relevancia actual reside en la combinación de ligereza, formato estandarizado y cobertura de dominios muy amplia (COCO, Oxford Pets, AP-10K, RF100, agricultura, medicina, documentos, industria, juegos). Todo el repositorio ocupa 73,6 GB y acumula 248 descargas, lo que indica un proyecto joven y de nicho, orientado a prototipado rápido y despliegue en dispositivos de bajos recursos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DETR en tiempo real (familia ed-s / ed-l), sin NMS |
| Parámetros totales | ~10 M en ed-s; no disponible para ed-l |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | FP32, INT8 (OpenVINO, ONNX Runtime) |
| Idiomas soportados | no aplica (visión); etiquetas de clase en inglés |
| Licencia | base ed-s Apache-2.0; cada modelo sigue los términos de su dataset (`dataset-terms`, `other`) |
| Formato de pesos | ONNX (un fichero por modelo, con nombres de clase y umbral embebidos); checkpoints para fine-tuning |
| Tareas | detección (209), segmentación (11), pose/keypoints (3), clasificación (77) |
| Resoluciones | 320 px, 640 px (detección); 224 px (clasificación) |
| Número de modelos | 546 en 217 datasets |
| Tamaño del repo | 73,6 GB |

## Arquitectura y entrenamiento

La base es un detector DETR en tiempo real de la familia ed-s, con unos 10 millones de parámetros y un diseño que elimina la supresión de no máximos, simplificando el postprocesado y reduciendo la latencia. Sobre esa base se han entrenado variantes a distintas resoluciones (320 y 640 píxeles) y una variante mayor, ed-l a 640 px, pensada para GPU. Los clasificadores ed-s a 224 px completan la oferta para tareas de reconocimiento de imagen completa.

Cada modelo se entrena y evalúa sobre las imágenes de validación de su propio dataset, siguiendo la metodología de COCO, y se publican las métricas tanto en FP32 como en la versión INT8. El repositorio incluye, en cada carpeta, el checkpoint desde el que hacer fine-tuning, y el proyecto easydetect lab permite reentrenar en el navegador, incluso sin conexión. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta de los datasets más allá de su origen público.

## Capacidades

- Detección de objetos con cajas delimitadoras en 209 modelos, incluyendo dominios como COCO, RF100, agricultura, medicina, documentos e industria.
- Segmentación de instancias con máscaras en 11 modelos.
- Estimación de pose y keypoints en 3 modelos (por ejemplo, AP-10K y SwinePose).
- Clasificación de imágenes en 77 modelos a 224 px, incluyendo Quick, Draw! 100 para dibujo en el navegador.
- Inferencia sin PyTorch: solo ONNX Runtime y OpenVINO; un único fichero `.onnx` con metadatos embebidos.
- Ejecución en CPU Intel, NPU Intel y Raspberry Pi, con cuantización INT8.
- Fine-tuning sobre datos propios mediante easydetect lab, con checkpoints incluidos por carpeta.
- No soporta tool calling, agentes, razonamiento multi-step ni generación de texto; es exclusivamente visión.

## Casos de uso

- Detección de objetos en tiempo real en portátil: usar `ed-s-640` con ONNX Runtime para procesar vídeo a 26 ms por imagen en CPU Intel, adecuado para prototipos de vigilancia o análisis de escenas sin GPU.
- Despliegue en Raspberry Pi: emplear `ed-s-320` en INT8 para tareas de conteo o presencia en dispositivos de bajo consumo, con latencias de ~318 ms por imagen en una Pi 4B.
- Agricultura de precisión: modelos sobre Global Wheat Head 2021 o datasets de plantas para estimar densidad de cultivo o detectar plagas en imágenes de campo.
- Seguridad y extinción de incendios: el modelo D-Fire permite detectar humo y llama en imágenes, útil en sistemas de alerta temprana en el borde.
- Inspección industrial: modelos de RF100 y de industria/electrónica para detectar piezas, defectos o componentes en líneas de montaje con NPU Intel.
- Análisis médico y microscopía: modelos de la categoría medical/microscopy para segmentación o detección de estructuras en imágenes de laboratorio, siempre con validación experta.
- Clasificación rápida de imágenes: los clasificadores ed-s-224 permiten etiquetar fotos en lote en CPU, por ejemplo para triaje de imágenes en un pipeline de datos.
- Educación y demostraciones: Quick, Draw! 100 permite reconocer dibujos en el navegador mientras se trazan, útil en talleres y aulas.

## Benchmarks y rendimiento

| Modelo / configuración | Métrica | Valor |
|---|---|---|
| ed-s 640, CPU Intel | Latencia por imagen | 26 ms |
| ed-s 640, NPU Intel (OpenVINO) | Latencia por imagen | 38 ms |
| ed-s 320, Raspberry Pi 4B INT8 | Latencia por imagen | 318 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de visión. Las métricas de precisión por dataset (estilo COCO) se indican en las tablas de cada página del hub, pero no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU/NPU; en GPU, ed-l 640 requiere una GPU dedicada, aunque no se especifica VRAM exacta.
- GPU recomendadas: ed-l 640 está pensado para GPU (A100, H100, RTX 4090, etc.), sin cifras concretas disponibles.
- Consumer GPU: ed-s 320 y 640 caben en cualquier GPU consumer moderna e incluso en CPU; ed-l requiere GPU para rendimiento óptimo.
- Despliegue: ONNX Runtime y OpenVINO vía `pip install easydetect`; también es posible usar llama.cpp no aplica; vLLM/TGI no aplican (no es un LLM).
- Latencia y throughput: 26 ms/imagen en CPU Intel a 640 px; 38 ms en NPU Intel; 318 ms en Raspberry Pi 4B a 320 px INT8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/resolución | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| easydetect hub (ed-s) | ~10 M | 320/640 px | detección, segmentación, pose, clasificación | base Apache-2.0; por dataset | Hugging Face, PyPI, GitHub |
| YOLOv8n | ~3,2 M | 640 px | detección, segmentación, pose, clasificación | AGPL-3.0 | Ultralytics, Hugging Face |
| DETR (original) | ~41 M | 800 px | detección | Apache-2.0 | Hugging Face, GitHub |
| RT-DETR | ~20-32 M | 640 px | detección | Apache-2.0 | Hugging Face, GitHub |

La comparación con YOLOv8n es la más directa por tamaño y tareas, aunque la licencia AGPL de Ultralytics puede ser restrictiva para uso comercial; easydetect ofrece una base Apache-2.0 pero con términos por dataset que deben revisarse. RT-DETR y DETR original son alternativas con más parámetros y mayor coste computacional.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La licencia es heterogénea: la base ed-s es Apache-2.0, pero cada modelo sigue los términos de su dataset (`dataset-terms`, `other`); es obligatorio revisarlos antes de uso comercial.
- Los modelos se entrenan y evalúan sobre datasets públicos concretos; el rendimiento en dominios distintos puede degradarse.
- La cuantización INT8 puede reducir precisión frente a FP32, aunque se publican métricas para ambas.
- Riesgo de falsos positivos y negativos en escenarios con oclusiones, iluminación adversa o clases poco representadas.
- No se dispone de información sobre sesgos demográficos o geográficos de los datasets subyacentes.
- El proyecto es joven (248 descargas, 2 likes) y con un solo mantenedor visible; la madurez y el soporte a largo plazo no están garantizados.
- El tamaño del repo (73,6 GB) obliga a descargar solo las carpetas necesarias con `--include`.

## Enlaces

- Hugging Face: https://huggingface.co/leeyunjai/easydetect-hub
- Demo en navegador: https://themakerrobot.github.io/easydetect/
- Space: https://huggingface.co/spaces/leeyunjai/easydetect
- PyPI: https://pypi.org/project/easydetect/
- GitHub: https://github.com/themakerrobot/easydetect
- easydetect lab: https://themakerrobot.github.io/easydetect-lab/
- Licencia: https://huggingface.co/leeyunjai/easydetect-hub#licence

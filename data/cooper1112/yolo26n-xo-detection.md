# Cooper1112/yolo26n-xo-detection

## Resumen

YOLO26n X/O Detection es un modelo de deteccion de objetos obtenido mediante fine-tuning de la arquitectura Ultralytics YOLO26n sobre un dataset propio de simbolos manuscritos. Lo desarrolla el usuario Cooper1112 y su unica tarea es localizar y clasificar dos clases de marcas dibujadas a mano sobre una tableta de escritura: la clase 0 corresponde a una X y la clase 1 a una O. Es, por tanto, un modelo muy especializado y de dominio estrecho, no un detector de proposito general.

El modelo parte de los pesos preentrenados de YOLO26n y se ajusta con imagenes de simulacion y de camara real procedentes del dataset Cooper1112/xo-detection. El checkpoint publicado, `xo_newest.pt`, ocupa 5,38 MB, lo que situa al modelo en la gama nano de la familia YOLO y permite inferencia en CPU segun la propia model card. La configuracion de inferencia probada por el autor es `imgsz=640`, `rect=False`, `conf=0.25`, `iou=0.70` y `end2end=False`.

Su relevancia es acotada pero practica: sirve como componente de vision para interfaces de reconocimiento de gestos o simbolos escritos, por ejemplo en sistemas de votacion, formularios digitalizados o juegos que necesiten distinguir X de O en tiempo real. No compite con modelos de lenguaje ni con detectores generalistas; su interes esta en ser un ejemplo reproducible de fine-tuning de YOLO26n y en su integracion sencilla mediante la libreria Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26n (detector de objetos de la familia YOLO, variante nano) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuye un unico checkpoint `.pt`) |
| Idiomas soportados | en (etiqueta declarada; la tarea es de vision, no linguistica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (checkpoint PyTorch de Ultralytics); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de Ultralytics YOLO26n, un detector de objetos de una sola etapa perteneciente a la generacion YOLO26 de Ultralytics. El modelo se ha inicializado desde los pesos preentrenados de YOLO26n y se ha ajustado con el dataset Cooper1112/xo-detection, compuesto por imagenes de simulacion y de camara real de marcas X y O dibujadas sobre una tableta de escritura. La model card no detalla el numero de imagenes, la resolucion de entrenamiento, el numero de epocas ni la composicion exacta del dataset; esos datos deben consultarse en la dataset card.

No se documenta el uso de tecnicas de RLHF, DPO ni decodificacion especulativa, algo esperable en un detector de objetos. La innovacion practica es la adaptacion de un detector generico a un dominio muy concreto con solo dos clases, lo que reduce el espacio de salida y facilita su uso en aplicaciones de simbolos manuscritos. La referencia de implementacion es Ultralytics 8.4.138, version con la que el autor ha probado la inferencia.

## Capacidades

- Deteccion de objetos en imagenes con dos clases: X (clase 0) y O (clase 1).
- Localizacion con cajas delimitadoras y puntuaciones de confianza por deteccion.
- Inferencia en CPU y GPU mediante la API `YOLO` de Ultralytics.
- Ejecucion sobre imagenes individuales o lotes, con parametros ajustables de `imgsz`, `conf`, `iou` y `end2end`.
- Integracion con el ecosistema Ultralytics (prediccion, validacion y exportacion a otros formatos soportados por la libreria).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; es exclusivamente un modelo de vision.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Reconocimiento de simbolos en tabletas de escritura: el modelo detecta en tiempo real las marcas X y O dibujadas por el usuario y devuelve sus coordenadas, lo que permite construir interfaces de entrada basadas en simbolos.
- Votacion o seleccion visual: en una papeleta o formulario digitalizado, el modelo localiza las marcas X y O para determinar la opcion elegida, con umbrales de confianza ajustables para reducir falsos positivos.
- Juegos y aplicaciones interactivas: integrado en un pipeline de captura de camara, permite implementar el clasico juego de tres en raya o mecanicas de dibujo reconocido.
- Digitalizacion de formularios manuscritos: como primer paso de un pipeline OCR, el detector aisla las marcas de verificacion antes de aplicar un clasificador o lector posterior.
- Automatizacion de pruebas de interfaz: puede verificar que una tableta o pantalla tactil registra correctamente las marcas dibujadas durante pruebas de calidad.
- Prototipado rapido de vision: al ser un checkpoint pequeno (5,38 MB) y ejecutable en CPU, sirve como base para experimentos de fine-tuning con YOLO26n en dominios de simbolos similares.
- Control de calidad en entornos educativos: deteccion de marcas en ejercicios manuscritos digitalizados para su correccion automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de mAP, precision, recall ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del checkpoint (5,38 MB) y la variante nano, el consumo es bajo y cabe en GPUs de gama baja.
- GPU recomendadas: cualquier GPU compatible con PyTorch; el autor ha probado la inferencia en CPU (`device="cpu"`), por lo que no se requiere GPU.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna (por ejemplo, series RTX 30/40), aunque no se aportan cifras de VRAM medidas.
- Opciones de despliegue: libreria Ultralytics (Python), con posibilidad de exportacion a formatos soportados por Ultralytics; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n X/O Detection (este modelo) | no disponible (checkpoint de 5,38 MB) | no aplica | Deteccion de 2 clases (X, O) | AGPL-3.0 | Hugging Face |
| YOLO26n preentrenado (Ultralytics) | no disponible | no aplica | Deteccion general (COCO y otras) | AGPL-3.0 | Ultralytics / Hugging Face |
| Otros fine-tunings de YOLO para simbolos manuscritos | no disponible | no aplica | Deteccion de simbolos | variable | variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy estrecho: solo detecta las clases X y O; no reconoce otros simbolos ni objetos generales.
- Entrenado sobre imagenes de una tableta de escritura concreta; el rendimiento puede degradarse con otros dispositivos, iluminacion o estilos de trazo distintos.
- No se publican metricas de validacion, por lo que no es posible estimar su precision real en produccion.
- Riesgo de falsos positivos y negativos en trazos ambiguos o incompletos; se recomienda ajustar `conf` e `iou` segun el caso.
- La licencia AGPL-3.0 impone obligaciones copyleft: el uso comercial o la distribucion como servicio puede requerir la publicacion del codigo fuente derivado; debe revisarse con atencion antes de integrarlo en productos propietarios.
- El dataset tiene su propia licencia, distinta de la del modelo, y debe consultarse en su dataset card.
- El modelo se distribuye unicamente en formato `.pt`; no hay versiones cuantizadas ni exportadas a otros formatos en el repositorio.
- La fecha de creacion indicada (2026-12-02) y la version de Ultralytics (8.4.138) deben verificarse, ya que pueden no corresponder a una version publica estable en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cooper1112/yolo26n-xo-detection
- Dataset: https://huggingface.co/datasets/Cooper1112/xo-detection
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
- Licencia de Ultralytics: https://www.ultralytics.com/license

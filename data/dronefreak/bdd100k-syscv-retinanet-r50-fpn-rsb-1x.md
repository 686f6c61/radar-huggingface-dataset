# dronefreak/bdd100k-syscv-retinanet-r50-fpn-rsb-1x

## Resumen

RetinaNet R50-FPN RSB 1x sobre BDD100K es un detector de objetos de una etapa para escenas de conduccion, entrenado sobre el conjunto BDD100K con 10 clases de trafico (peatón, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico). El checkpoint procede del zoo de modelos de SysCV (ETH Zurich), cuyo servidor de descargas `dl.cv.ethz.ch` esta fuera de servicio; este repositorio lo recupera desde la Wayback Machine (captura del 19 de febrero de 2025) y lo redistribuye con un entorno fijado y un script de inferencia. Lo publica el usuario `dronefreak` como espejo, no como autor del entrenamiento.

Tecnicamente es un RetinaNet clasico: backbone ResNet-50 inicializado con pesos ImageNet del procedimiento ResNet Strikes Back (RSB), cuello FPN y cabezas densas de clasificacion y regresion de cajas. El entrenamiento sigue el esquema 1x de mmdetection (12 epocas) con AdamW, sobre las 70.000 imagenes de entrenamiento de BDD100K a resolucion nativa 1280x720. El modelo tiene 36,5 millones de parametros y reporta un Box AP de 29,5 en validacion y 28,7 en test.

Su relevancia es practica: es una referencia reproducible para deteccion en escenas de conduccion con condiciones dia/noche, util como linea base en investigacion de conduccion autonoma y como componente de pipelines de percepcion. No es un modelo de lenguaje ni un modelo generativo; es vision por computador pura, con licencia BDD100K restringida a uso educativo, de investigacion y sin animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet de una etapa con backbone ResNet-50 (RSB A1) y cuello FPN |
| Parametros totales | 36.569.662 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280x720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision; etiquetas de clase en ingles) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro); config de SysCV Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente a los tensores del `.pth` original; config en `config.py` / `original_config.py` |

## Arquitectura y entrenamiento

RetinaNet es un detector denso de una etapa: un backbone convolucional extrae caracteristicas multiescala, un FPN las fusiona en una piramide de niveles y dos subredes de cabezas predicen, por cada ancla, la probabilidad de clase y el desplazamiento de la caja. El backbone es un ResNet-50 inicializado con pesos ImageNet obtenidos con el procedimiento ResNet Strikes Back (RSB A1, 600 epocas), que mejora la receta de entrenamiento clasica de ResNet. No hay mecanismos de atencion, transformers ni decodificacion especulativa: es una CNN pura de deteccion.

El entrenamiento usa las 70.000 imagenes de train de BDD100K durante 12 epocas (esquema 1x), con AdamW, learning rate 0,0001, weight decay 0,05, decaimiento en las epocas 8 y 11 y batch de 32 (8 GPU x 4). La entrada es la resolucion nativa 1280x720 sin redimensionado, en RGB con media y desviacion tipica de ImageNet. En inferencia se aplica umbral de score 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen. Una particularidad documentada es que SysCV genero sus predicciones con una version de mmdetection anterior a la 2.18, que seleccionaba candidatos antes de NMS de forma distinta (top 1.000 anclas por nivel segun score de clase); el `infer.py` del repo restaura esa regla, de modo que con mmdetection 2.28 estandar difiere un pequeno porcentaje de cajas en imagenes concurridas.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion con 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Procesamiento de imagen suelta, carpetas de imagenes, ficheros de video y webcam mediante `infer.py`.
- Salida en formato BDD100K mediante la opcion `--json`, con umbral de score configurable (`--score-thr`, por defecto 0,3).
- Funciona en GPU (CUDA 11.8) y en CPU; verificado con resultados identicos en ambos entornos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Linea base en investigacion de deteccion en conduccion: sirve para comparar nuevas arquitecturas contra un RetinaNet R50-FPN reproducible sobre BDD100K, con pesos verificados por MD5 y predicciones de validacion archivadas.
- Percepcion en prototipos de conduccion autonoma: detecta coches, peatones, ciclistas y senalizacion en imagenes 1280x720 a unos 0,05 s por imagen en una RTX 4070 SUPER, adecuado para pruebas en vehiculo o simulador.
- Analisis de video de trafico: `infer.py` acepta ficheros de video y webcam, lo que permite contar objetos o estudiar escenas dia/noche en grabaciones de dashcam.
- Etiquetado asistido y preanotacion: las detecciones con umbral bajo (0,05) pueden servir como propuestas iniciales para anotadores humanos en datasets de conduccion, reduciendo el coste de etiquetado.
- Monitorizacion de infraestructura viaria: deteccion de vehiculos y senalizacion en imagenes de camaras fijas para estudios de ocupacion o inventario de senales.
- Evaluacion de robustez en condiciones adversas: el checkpoint incluye demos en clips diurnos y nocturnos, util para medir degradacion de deteccion con poca luz.
- Despliegue en entornos sin GPU: con 1,1 s por imagen en 8 hilos de CPU, cabe en servidores sin acelerador para procesos por lotes no criticos en latencia.

## Benchmarks y rendimiento

Resultados declarados por SysCV (Box AP en BDD100K, ficheros de score de SysCV; no verificados de forma independiente en esta ficha):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 29,5 | 53,9 | 27,5 | 11,5 | 35,0 | 51,9 |
| test | 28,7 | 51,9 | 27,2 | 12,1 | 35,4 | 46,6 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 31,1 |
| rider | 24,0 |
| car | 48,6 |
| truck | 42,3 |
| bus | 44,9 |
| train | 0,0 |
| motorcycle | 21,1 |
| bicycle | 23,7 |
| traffic light | 23,1 |
| traffic sign | 36,5 |

Rendimiento de inferencia declarado: 0,05 s por imagen en RTX 4070 SUPER y 1,1 s por imagen en 8 hilos de CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 36,5 M de parametros y entrada 1280x720, el modelo es ligero y cabe holgadamente en cualquier GPU consumer moderna (orden de pocos GB incluyendo activaciones).
- GPU recomendadas: RTX 4070 SUPER verificada por el autor; cualquier GPU con CUDA 11.8 compatible con el entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2).
- Cabe en GPU consumer: si, incluidas gamas medias; el cuello de botella es la resolucion de entrada, no el numero de parametros.
- Despliegue: mmdetection 2.28.2 con el `infer.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision). El repo incluye entornos `requirements-cu118.txt` y `requirements-cpu.txt`.
- Latencia y throughput: 0,05 s/imagen en RTX 4070 SUPER (unas 20 imagenes/s) y 1,1 s/imagen en 8 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AP en BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetinaNet R50-FPN RSB 1x (este) | 36,5 M | 1280x720 | 29,5 (val) | BDD100K (no comercial) | Hugging Face, espejo |
| Otros detectores del zoo SysCV (p. ej. FCOS, Faster R-CNN) | no disponible | 1280x720 | no disponible en la informacion | BDD100K | servidor original offline; no disponible |
| Detectores genericos COCO (p. ej. RetinaNet R50 COCO) | ~36 M | variable | no evaluado en BDD100K | Apache-2.0 en mmdetection | disponible en mmdetection |

No se dispone de cifras de benchmarks de alternativas concretas en la informacion proporcionada; la comparativa con otros modelos del zoo SysCV queda como no disponible.

## Limitaciones y advertencias

- Licencia BDD100K: solo permite uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere licencia aparte.
- Clase `train` con AP 0,0 en validacion: el modelo practicamente no detecta trenes, probablemente por escasez de ejemplos.
- Rendimiento modesto en objetos pequenos (APs 11,5 en val), lo que limita su uso en escenas con objetos lejanos o de baja resolucion.
- Es un espejo no oficial: los pesos provienen de la Wayback Machine y la config del GitHub de SysCV; la verificacion MD5 y la comparacion de predicciones las aporta el autor del espejo, no una evaluacion independiente.
- Diferencia conocida con mmdetection 2.28 estandar en la seleccion de candidatos antes de NMS; hay que usar el `infer.py` incluido para reproducir exactamente los resultados de SysCV.
- Entrenado solo con datos de BDD100K (escenas de conduccion en entornos principalmente estadounidenses); puede generalizar mal a otras geografias, condiciones meteorologicas extremas o dominios no vistos.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, agentes ni tool calling; cualquier uso de ese tipo queda fuera de su alcance.
- Riesgo de falsos positivos y negativos con el umbral por defecto de 0,3; conviene calibrar `--score-thr` segun la aplicacion.
- El repo ocupa 1,0 GB e incluye predicciones y ficheros originales; la descarga puede excluir `original/*` para reducir tamano.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-r50-fpn-rsb-1x
- Config de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/retinanet_r50_fpn_rsb_1x_det_bdd100k.py
- Zoo de modelos SysCV: https://github.com/SysCV/bdd100k-models/tree/main/det
- Paper del metodo (ResNet Strikes Back): https://arxiv.org/abs/2110.00476
- Dataset BDD100K: https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-r50-fpn-rsb-1x/blob/main/LICENSE.txt

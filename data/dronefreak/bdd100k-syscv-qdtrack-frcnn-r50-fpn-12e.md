# dronefreak/bdd100k-syscv-qdtrack-frcnn-r50-fpn-12e

## Resumen

QDTrack con detector Faster R-CNN R-50-FPN es un modelo de seguimiento multiobjeto (multi-object tracking, MOT) entrenado sobre el conjunto de datos BDD100K, orientado a escenas de conduccion. Lo desarrolla originalmente SysCV (grupo de investigacion en vision por computador) y esta publicado en Hugging Face por el usuario `dronefreak` como espejo del checkpoint original, ya que el host oficial de SysCV (`dl.cv.ethz.ch`) esta caido y el archivo no esta en la Wayback Machine. El checkpoint se guardo el 16 de septiembre de 2020 tras la epoca 12 de entrenamiento.

El modelo combina un detector Faster R-CNN con backbone ResNet-50 y cuello FPN, junto con una cabeza de similitud que enlaza detecciones entre fotogramas para construir trayectorias (tracks). Resuelve el problema de identificar y seguir de forma consistente peatones, ciclistas, coches, autobuses, camiones, bicicletas, motocicletas y trenes a lo largo de secuencias de video de conduccion. Es relevante para investigación en percepcion autonoma y para reproducir resultados academicos, dado que el espejo incluye un entorno fijado y un script `infer.py` para video, webcam y carpetas de fotogramas.

El modelo tiene 56,9 millones de parametros, procesa entradas de 1296 x 720 y esta empaquetado en safetensors (0,5 GB de repositorio). Su licencia es la de BDD100K, restringida a uso educativo, de investigación y sin animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QDTrack: Faster R-CNN con backbone ResNet-50 y FPN, mas cabeza de similitud cuasi-densa (bisoftmax) para asociacion de detecciones |
| Parametros totales | 56.907.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje); entrada de imagen 1296 x 720 con keep ratio |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | BDD100K (educativa, investigación y sin animo de lucro); el codigo de QDTrack es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, mismos tensores que el `.pth` original); configuracion en `config.py` y `config.json` |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno QDTrack presentado en "Quasi-Dense Similarity Learning for Multiple Object Tracking" (CVPR 2021). Un detector Faster R-CNN con ResNet-50 y FPN produce cajas y caracteristicas por objeto; una cabeza de similitud aprende representaciones cuasi-densas que permiten asociar detecciones entre fotogramas mediante un emparejamiento bi-softmax. El rastreador resultante arranca trayectorias con confianza superior a 0,7, las mantiene por encima de 0,3, empareja por encima de 0,5, olvida tras 10 fotogramas sin coincidencia y usa un momento de 0,8.

El entrenamiento combina el conjunto de entrenamiento de MOT con el de deteccion de BDD100K, durante 12 epocas (128.736 iteraciones), con SGD a tasa de aprendizaje 0,04 segun la configuracion almacenada (la configuracion publicada por SysCV indica 0,02), resolucion 1296 x 720 y aumentacion por volteo horizontal. La normalizacion usa media y desviacion tipica de ImageNet. El checkpoint almacena solo tensores y se carga de forma estricta en la configuracion de SysCV; el MD5 es `07bf7dafd58a646dd1b2899d5516bd0b`.

## Capacidades

- Deteccion de objetos en escenas de conduccion para 8 clases: peaton, jinete, coche, autobus, camion, bicicleta, motocicleta y tren.
- Seguimiento multiobjeto (MOT) con asignacion de identificadores de trayectoria consistentes a lo largo de secuencias de video.
- Procesamiento de video en fichero, webcam o carpetas de fotogramas ordenadas por nombre, tratando cada fuente como una secuencia independiente.
- Exportacion de trayectorias por fotograma en el formato de BDD100K que consume `bdd100k.eval`.
- Inferencia en GPU (CUDA 11.8) y en CPU, con diferencias minimas en cajas y puntuaciones respecto a la ejecucion en GPU.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingues ni modo de pensamiento: es un modelo puramente de vision por computador.

## Casos de uso

- Investigacion en seguimiento multiobjeto: reproduccion de los resultados de QDTrack sobre BDD100K MOT con un entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdet 2.28.2, Python 3.10) para comparar variantes o servir de linea base.
- Analisis de trafico urbano: procesar grabaciones de camara de salpicadero o de trafico para extraer trayectorias de vehiculos y peatones y calcular flujos, ocupacion o maniobras.
- Evaluacion de sistemas de percepcion autonoma: usar las trayectorias generadas como referencia o entrada para modulos de prediccion de trayectorias y planificacion.
- Prototipado rapido con `infer.py`: probar el modelo sobre un video propio o una webcam sin escribir codigo de integracion, gracias al script incluido.
- Generacion de datos anotados: producir trayectorias en formato BDD100K para preanotar secuencias nuevas y reducir el coste de etiquetado manual.
- Analisis de escenas nocturnas y diurnas: el checkpoint incluye demostraciones sobre clips de validacion de dia y de noche, lo que permite estudiar su comportamiento en condiciones de iluminacion distintas.
- Docencia y experimentacion en vision por computador: entorno reproducible en CPU o GPU para cursos y practicas sobre deteccion y seguimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre BDD100K MOT 2020 (200 videos de validacion, 400 de test), evaluados con `bdd100k.eval.run -t box_track`:

| Metrica | SysCV reportado (val) | Este checkpoint (val) | SysCV reportado (test) |
|---|---|---|---|
| mMOTA | 36,6 | 36,2 | 35,7 |
| mIDF1 | 51,6 | 51,6 | 52,3 |
| Cambios de ID | 6.193 | 6.336 | 10.822 |

Sobre todos los objetos, en validacion: 63,7 MOTA y 71,5 IDF1. La diferencia de 0,4 puntos en mMOTA respecto a lo reportado por SysCV tiene causa desconocida segun el autor. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del modelo (56,9 millones de parametros, repositorio de 0,5 GB) cabe holgadamente en GPUs de consumo actuales.
- GPU verificada: RTX 4070 SUPER, con 0,042 s por fotograma incluyendo decodificacion JPEG (TF32 desactivado).
- CPU verificada: 1,45 s por fotograma con 8 hilos.
- Opciones de despliegue: el propio `infer.py` del repositorio con el entorno fijado (`env/requirements-cu118.txt` para GPU o `env/requirements-cpu.txt` para CPU); el modelo se carga con `torch.load(weights_only=True)` y usa la libreria mmdetection. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Throughput estimado: aproximadamente 23,8 fotogramas por segundo en RTX 4070 SUPER y 0,69 fotogramas por segundo en CPU con 8 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (QDTrack Faster R-CNN R-50-FPN 12e) | 56,9 M | 1296 x 720 | Ventana de 10 fotogramas para olvido | BDD100K (no comercial) | Hugging Face (espejo) |
| QDTrack original de SysCV | no disponible | 1296 x 720 | Igual (misma arquitectura) | Codigo Apache-2.0; pesos bajo licencia BDD100K | Host original caido |
| Alternativas de MOT sobre BDD100K | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la comparativa se limita al checkpoint original de SysCV, del que este es un espejo funcional con resultados casi identicos.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigación y sin animo de lucro; el uso comercial requiere atencion a los terminos de la licencia.
- El checkpoint no se puede verificar byte a byte contra el original de SysCV: su MD5 nunca se archivo y procede de un conjunto de datos de terceros (`jaffe03195/bdd100k_sot`).
- La diferencia de 0,4 puntos de mMOTA en validacion respecto a lo reportado por SysCV tiene causa desconocida.
- El modelo esta entrenado exclusivamente para 8 clases de escenas de conduccion; no generaliza a otras categorias de objetos ni a dominios muy distintos sin reentrenamiento.
- El rastreador reinicia el estado para cada video, carpeta o webcam; no mantiene identidades entre secuencias distintas.
- Limitaciones de contexto temporal: olvida trayectorias tras 10 fotogramas sin coincidencia, lo que puede fragmentar tracks en oclusiones largas.
- Riesgo de falsos positivos y de cambios de identidad en escenas densas o con poca luz; los resultados de validacion (36,2 mMOTA) indican un rendimiento moderado, no de produccion critica.
- El pipeline de test original de SysCV requirio cuatro correcciones para ejecutarse hoy (alias de NumPy eliminados, un helper borrado, formato de resultados cambiado y lista de clases de exportacion desordenada); `infer.py` no necesita ninguna, pero conviene revisar dependencias si se integra el codigo de SysCV.
- No se documentan sesgos especificos ni evaluaciones de equidad; al estar entrenado con BDD100K, hereda los sesgos de composicion geografica y de condiciones de captura de ese conjunto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-qdtrack-frcnn-r50-fpn-12e
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-qdtrack-frcnn-r50-fpn-12e/blob/main/LICENSE.txt
- Conjunto de datos BDD100K MOT: https://huggingface.co/datasets/dronefreak/BDD100K-MOT
- Conjunto de datos de origen del checkpoint: https://huggingface.co/datasets/jaffe03195/bdd100k_sot
- Paper de QDTrack (CVPR 2021): https://arxiv.org/abs/2006.06664
- Codigo de QDTrack (SysCV, GitHub, commit c5b1047): no disponible como enlace directo en la informacion proporcionada

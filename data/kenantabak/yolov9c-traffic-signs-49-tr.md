# kenantabak/yolov9c-traffic-signs-49-tr

## Resumen

YOLOv9c-traffic-signs-49-tr es un modelo de deteccion de objetos basado en la arquitectura YOLOv9c (con Programmable Gradient Information, PGI), desarrollado por kenantabak como parte del benchmark EVREN Multi-Architecture Object Detection & ONNX CPU Benchmark. El modelo esta especializado en la deteccion de 49 clases de senales de trafico direccionales, orientado a aplicaciones de conduccion autonoma y vision por computador en entornos viales. Se distribuye en formato ONNX con un unico fichero de 80,96 MB y entrada dinamica de 640x640 pixeles.

El modelo resuelve el problema de la deteccion especifica de senalizacion vial en tiempo real sobre hardware modesto, ya que el autor reporta una latencia de 592,0 ms (1,69 FPS) en CPU Intel Xeon a 2,20 GHz con 4 hilos en FP32. Segun la model card, obtuvo el mayor mAP@50 (87,94%) entre las 6 arquitecturas comparadas en el benchmark del autor, con un entrenamiento de solo 11,4 minutos en una NVIDIA H200 y un pico de VRAM de 10,2 GB.

Es relevante ahora porque combina un modelo CNN clasico (YOLOv9c) con un pipeline de exportacion ONNX y un decodificador unificado (`multiarch_onnx`) que permite su despliegue sin dependencias de frameworks de deep learning pesados, solo con NumPy y ONNX Runtime. La licencia CC-BY-4.0 facilita su reutilizacion con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9c (CNN con Programmable Gradient Information, PGI) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (deteccion de objetos, entrada de imagen 640x640) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX en FP32) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`best.onnx`, 80,96 MB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv9c, una red neuronal convolucional (CNN) que incorpora Programmable Gradient Information (PGI), una innovacion de YOLOv9 disenada para mitigar la perdida de informacion en el flujo de gradientes durante el entrenamiento profundo. La entrada es de 640x640 pixeles con resolucion dinamica en el grafo ONNX, y la salida corresponde a 49 clases de senales de trafico direccionales. El autor indica que se preservo la orientacion de las senales desactivando el volteo horizontal durante el aumento de datos (`fliplr=0.0`), lo cual es coherente con la naturaleza direccional de las senales.

El entrenamiento se realizo en una unica NVIDIA H200 (141 GB HBM3e) con precision mixta automatica (AMP), durante 60 epocas y 11,4 minutos, con un pico de VRAM de 10,2 GB. El autor reporta que este tiempo es 1,5 veces mas rapido que YOLO26m en su configuracion. No se detalla en la informacion disponible el numero de imagenes del dataset, su composicion ni si se aplicaron tecnicas de RLHF o ajuste fino adicional (no aplicables en deteccion de objetos). Se menciona una auditoria visual con 20 imagenes externas no vistas, con una precision de caja del 96,0% (24 TP / 1 FP, F1=0,696).

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica 49 clases de senales de trafico direccionales en una sola pasada.
- Inferencia en CPU sin GPU: el modelo ONNX se ejecuta con ONNX Runtime y un decodificador en NumPy puro.
- Entrada dinamica: el grafo ONNX admite resolucion de entrada variable (entrenado a 640x640).
- Deteccion de senales lejanas: la model card reporta detecciones limpias en senales de autopista distantes con confianza entre 0,86 y 1,00.
- Preservacion de orientacion: al desactivar el volteo horizontal, el modelo distingue senales cuya semantica depende de la direccion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Asistencia a la conduccion (ADAS): el modelo puede integrarse en un pipeline de camara frontal para detectar senales direccionales y alertar al conductor, gracias a su entrada 640x640 y su ejecucion en CPU sin GPU dedicada.
- Inventario y auditoria de senalizacion vial: procesar imagenes de flotas de vehiculos o drones para catalogar senales presentes en una ruta, aprovechando las 49 clases y la precision de caja reportada del 96,0% en la auditoria externa.
- Navegacion autonoma en entornos controlados: usar las detecciones como entrada a un modulo de planificacion de trayectoria que requiera conocer restricciones direccionales (giros obligatorios, prohibiciones).
- Despliegue en dispositivos de borde: al ser un ONNX de 80,96 MB y ejecutarse con ONNX Runtime en CPU, es adecuado para equipos embebidos o servidores sin GPU en los que la latencia de 592 ms por imagen sea aceptable.
- Preprocesado para sistemas de mapas: extraer senales de imagenes de street view para enriquecer bases de datos cartograficas con la ubicacion y el tipo de senal.
- Prototipado rapido en investigacion: el repositorio incluye un decodificador unificado (`multiarch_onnx`) que permite comparar esta arquitectura con otras cinco en el mismo pipeline, util para experimentos de vision por computador.
- Filtrado y curacion de datasets: usar el modelo para preetiquetar imagenes viales y reducir el esfuerzo de anotacion manual antes de un reentrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| mAP@50 | 87,94% |
| mAP@50-95 | 73,48% |
| Precision | 84,10% |
| Recall | 83,01% |
| Precision de caja en auditoria externa (20 imagenes) | 96,0% (24 TP / 1 FP, F1=0,696) |
| Latencia CPU (Intel Xeon @ 2,20 GHz, 4 hilos, FP32) | 592,0 ms (1,69 FPS) |
| Tamano ONNX | 80,96 MB |
| Tiempo de entrenamiento (1x H200, 60 epocas) | 11,4 min |
| Pico de VRAM en entrenamiento | 10,2 GB |

El autor afirma que este modelo obtuvo el mayor mAP@50 entre las 6 arquitecturas evaluadas en su benchmark, pero no se proporcionan en la informacion disponible los resultados de las otras arquitecturas para comparar directamente.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita; al ser un ONNX de 80,96 MB en FP32, la huella de memoria es reducida y cabe en GPUs de consumo, aunque el autor no publica la VRAM de inferencia.
- GPU recomendadas: no especificadas por el autor; el benchmark se centra en inferencia en CPU (Intel Xeon @ 2,20 GHz, 4 hilos).
- Cabe en GPU de consumo: si, por el tamano del modelo (80,96 MB), aunque no se aportan mediciones en GPU de consumo.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider o proveedores CUDA/TensorRT), con el decodificador `multiarch_onnx` del repositorio del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput: 592,0 ms por imagen (1,69 FPS) en CPU Intel Xeon a 2,20 GHz con 4 hilos en FP32, segun medicion del autor.

## Comparativa con modelos similares

La informacion disponible no incluye los resultados detallados de las otras arquitecturas del benchmark EVREN, por lo que no es posible construir una comparativa numerica fiable. Se indica a continuacion lo que el autor menciona:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolov9c-traffic-signs-49-tr | no disponible | no aplica (imagen 640x640) | mAP@50 87,94% | CC-BY-4.0 | Hugging Face (ONNX) |
| YOLO26m (referencia del autor) | no disponible | no aplica | no disponible (el autor solo indica que el entrenamiento es 1,5x mas lento) | no disponible | no disponible |
| Otras 4 arquitecturas del benchmark EVREN | no disponible | no aplica | no disponible en la informacion proporcionada | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El modelo esta especializado en 49 clases de senales de trafico direccionales; no es un detector de objetos generico ni un modelo de lenguaje.
- El dominio de entrenamiento es la senalizacion vial; el rendimiento puede degradarse con condiciones de iluminacion, climatologia o paises con normativas distintas a las del dataset.
- La latencia de 592 ms por imagen en CPU limita su uso en aplicaciones de tiempo real estricto sin GPU.
- No se documentan sesgos especificos, pero al ser un dataset de senales de trafico puede tener desbalance entre clases y sesgo geografico.
- Riesgo de alucinacion: en deteccion de objetos se traduce en falsos positivos; la auditoria externa reporta 1 FP en 25 detecciones, pero en dominios distintos el ratio puede aumentar.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero las licencias del framework de entrenamiento subyacente aplican por separado.
- Las mediciones de tiempo de entrenamiento, VRAM y latencia son empiricas del entorno del autor y no garantias universales; se recomienda validar en el hardware objetivo.
- No se especifican los idiomas soportados ni datos de cuantizacion; el unico formato publicado es ONNX en FP32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/yolov9c-traffic-signs-49-tr
- Pagina del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/cok-sinifli-trafik-levhasi-tanima-yolov9c-49-sinif
- Repositorio del benchmark y decodificador ONNX (GitHub): https://github.com/kenantabak/evren-multiarch-cv-onnx-benchmark
- Dataset estructurado del benchmark (Hugging Face): https://huggingface.co/datasets/kenantabak/evren-multiarch-cv-onnx-benchmark
- Articulo tecnico en Dev.to: https://dev.to/kenantabak/cnn-vs-transformer-4-farkli-alanda-24-kontrollu-nesne-tespiti-deneyi-ve-onnx-cpu-gercegi-2jn

# Kihyun11/YOLC-MoonNet-VisDrone

## Resumen

YOLC-MoonNet-VisDrone es un checkpoint de deteccion de objetos orientado a imagenes aereas de alta resolucion, concretamente al conjunto de datos VisDrone2019-DET. Lo publica Kihyun11 (Kim, Kihyun) en el contexto de un articulo aceptado en IEEE ICIP 2026 titulado "Enhanced Detection of Tiny Objects in Aerial Images" (arXiv:2509.17078). El modelo parte del detector YOLC, que emplea un backbone HRNet-W48, y le anade el mecanismo de atencion MoonNet, que intercala bloques SE y CBAM a lo largo de las ramas de HRNet con puertas de tipo 1 + tanh.

El problema que aborda es la deteccion de objetos muy pequenos en imagenes aereas capturadas por drones, donde los objetos ocupan pocos pixeles y aparecen agrupados y con fuerte desbalance de clases. La propuesta MoonNet mejora la respuesta del backbone ante estas regiones de baja senal sin cambiar el paradigma de deteccion ni el resto del pipeline.

El modelo se distribuye como checkpoint de MMDetection (fichero `.pth`) junto con la configuracion de entrenamiento y el codigo del backbone modificado. No es un modelo de lenguaje ni multimodal generativo: es un detector de objetos de proposito especifico, con licencia Apache-2.0 y un tamano de repositorio de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLC con backbone HRNet-W48 y atencion MoonNet (SE y CBAM alternados con puertas 1 + tanh) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (checkpoint FP32 de MMDetection) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (checkpoint de MMDetection, PyTorch) |

## Arquitectura y entrenamiento

El modelo se construye sobre YOLC, un detector que combina un backbone HRNet-W48 con un cabezal de deteccion. Sobre ese backbone se introduce MoonNet: un esquema de atencion que alterna bloques SE (Squeeze-and-Excitation) y CBAM (Convolutional Block Attention Module) a lo largo de las distintas ramas de HRNet, modulados por puertas de la forma 1 + tanh. El backbone modificado se implementa en la clase `HRNetWithAltAttn` del fichero `hrnet_with_serial_attn.py`.

El entrenamiento se realizo durante 50 epocas sobre el split de entrenamiento de VisDrone2019-DET, con el mismo calendario que el baseline YOLC entrenado por los autores. La evaluacion se hace sobre el split de validacion (548 imagenes) con cajas horizontales y evaluacion estilo COCO mediante `eval_yolc.py` con `saved_crop = 2`. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset mas alla de las diez clases de VisDrone (pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor), ni si hubo aumento de datos especifico o tecnicas de reentrenamiento adicionales.

## Capacidades

- Deteccion de objetos en imagenes aereas de alta resolucion, con enfasis en objetos de muy pocos pixeles.
- Deteccion de las diez clases de VisDrone2019-DET: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor.
- Cajas horizontales (no orientadas) con evaluacion estilo COCO (AP, AP50, AP75).
- Integracion con el ecosistema MMDetection 2.x y MMCV 1.7 a traves del codigo de YOLC.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector de vision puro.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales.

## Casos de uso

- Vigilancia con drones: el modelo detecta peatones, vehiculos y motocicletas en imagenes aereas de alta resolucion, lo que permite monitorizar flujos de trafico o aglomeraciones en escenas urbanas capturadas desde el aire.
- Analisis de trafico urbano: al detectar coches, furgonetas, autobuses y camiones en imagenes de VisDrone, se puede estimar ocupacion de vias y densidad de vehiculos en carreteras y cruces.
- Seguridad en eventos multitudinarios: la deteccion de peatones y grupos de personas en imagenes aereas facilita el conteo y la estimacion de densidad en recintos abiertos.
- Monitorizacion de infraestructuras: la deteccion de vehiculos y personas en imagenes de drones permite auditar accesos, aparcamientos y zonas restringidas.
- Investigacion en deteccion de objetos pequenos: sirve como checkpoint de referencia para reproducir los resultados del articulo y comparar variantes de atencion en backbones HRNet.
- Prototipado de pipelines de vision aerea: al estar integrado en MMDetection, se puede insertar en flujos de entrenamiento y evaluacion existentes para experimentar con el backbone MoonNet en otros datasets aereos.
- Analisis de movilidad en ciudades: la deteccion de triciclos, motos y bicicletas aporta informacion sobre modos de transporte minoritarios que otros detectores genericos suelen pasar por alto.

## Benchmarks y rendimiento

Resultados sobre el split de validacion de VisDrone2019-DET (548 imagenes), cajas horizontales, evaluacion estilo COCO con `eval_yolc.py` (`saved_crop = 2`). El baseline YOLC fue entrenado por los autores con el mismo calendario de 50 epocas.

| Modelo | AP50:95 (%) | AP50 (%) | AP75 (%) |
|---|---:|---:|---:|
| YOLC (HRNet), mismo calendario | 30,3 | 51,6 | 30,7 |
| YOLC + MoonNet (este modelo) | 32,9 | 55,0 | 33,6 |

La mejora respecto al baseline es de +2,6 puntos en AP50:95, +3,4 en AP50 y +2,9 en AP75.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un detector HRNet-W48 en FP32, se recomienda al menos 8-12 GB de VRAM para imagenes de alta resolucion, aunque el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion. Por el tamano del backbone HRNet-W48, es razonable esperar buen rendimiento en GPUs de gama media-alta, pero no se aportan mediciones.
- Compatibilidad con GPU de consumo: no confirmada; el checkpoint esta pensado para ejecutarse en el codigo de YOLC con MMDetection 2.x y MMCV 1.7.
- Opciones de despliegue: el modelo se ejecuta en el framework YOLC (MMDetection 2.x, MMCV 1.7). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AP50:95 en VisDrone val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLC + MoonNet (este modelo) | no disponible | no aplica | 32,9 | Apache-2.0 | Hugging Face (Kihyun11/YOLC-MoonNet-VisDrone) |
| YOLC (HRNet), baseline | no disponible | no aplica | 30,3 | Apache-2.0 (segun YOLC) | Codigo en github.com/dawn-ech/YOLC |
| Otros detectores aereos (p. ej. variantes YOLO) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de otros detectores comparables sobre el mismo split y protocolo de evaluacion, por lo que la comparativa se limita al baseline YOLC reportado por los autores.

## Limitaciones y advertencias

- Modelo de proposito especifico: solo detecta las diez clases de VisDrone2019-DET y no es un modelo generativo ni multimodal.
- Entrenado exclusivamente con el split de entrenamiento de VisDrone2019-DET; su generalizacion a otros dominios aereos, sensores o condiciones de iluminacion no esta validada en la informacion disponible.
- Evaluacion limitada al split de validacion (548 imagenes) con cajas horizontales; no se reportan resultados en el split de test ni con cajas orientadas.
- Riesgo de falsos negativos en objetos extremadamente pequenos o muy ocluidos, que es precisamente el regimen para el que se disena el modelo, pero no se aportan analisis de error detallados.
- No se documentan sesgos demograficos ni geograficos; VisDrone esta capturado en entornos urbanos de China, lo que puede limitar su transferencia a otras regiones.
- La licencia Apache-2.0 cubre el codigo y los pesos, pero las imagenes de VisDrone no se redistribuyen y tienen sus propias condiciones de uso.
- Requiere montar el codigo de YOLC con MMDetection 2.x y MMCV 1.7, ademas de copiar el backbone modificado; no es un modelo plug-and-play en pipelines modernos.
- No se proporcionan datos de latencia, throughput ni requisitos de VRAM, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kihyun11/YOLC-MoonNet-VisDrone
- Paper en arXiv: https://arxiv.org/abs/2509.17078
- DOI IEEE ICIP 2026: https://doi.org/10.1109/ICIP61757.2026.11630358
- Codigo MoonNet: https://github.com/Kihyun11/MoonNet
- Codigo YOLC: https://github.com/dawn-ech/YOLC

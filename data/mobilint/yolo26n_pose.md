# mobilint/YOLO26n_pose

## Resumen

YOLO26n_pose es un modelo de deteccion de keypoints (estimacion de pose) publicado por Mobilint, derivado del modelo base Ultralytics/YOLO26 y cuantizado para su despliegue en el hardware Aries-RB de Mobilint. Se distribuye en formato MXQv7, un formato propietario de la herramienta de compilacion de Mobilint, y no como pesos estandar de PyTorch o ONNX, pese a que las etiquetas del repositorio incluyen "onnx" y "pose-estimation".

El modelo resuelve la tarea de estimacion de pose humana mediante deteccion de keypoints sobre imagenes, con soporte para cuatro modos de ejecucion en el core de inferencia: `single`, `multi`, `global4` y `global8`. Segun la model card, alcanza un mAP50-95 de 0,55777 sobre COCO (5000 muestras, conjunto val2017) con una retencion del 99,18 % respecto al modelo de referencia, lo que indica una cuantizacion practicamente sin perdida de precision.

Su relevancia es acotada: no es un modelo de proposito general para desarrolladores que trabajen con frameworks convencionales, sino un artefacto de despliegue especifico para el acelerador Aries-RB de Mobilint. El repositorio ocupa 0,0 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de deteccion de keypoints derivada de Ultralytics/YOLO26 (variante "n", nano); detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Cuantizacion asimetrica con granularidad minima de 16 ("asym-min16"); esquema de inferencia "all" |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el repositorio incluye la carpeta `aries-rb/` con el MXQ generado por la release check |

## Arquitectura y entrenamiento

El modelo es una variante "n" (nano) de la familia YOLO26 de Ultralytics adaptada a la tarea de estimacion de pose, es decir, prediccion de keypoints sobre personas. La model card no documenta la arquitectura interna (numero de capas, canales, cabezas de deteccion ni mecanismos de atencion), por lo que no es posible detallar su diseno mas alla de la referencia al modelo base Ultralytics/YOLO26.

El proceso de entrenamiento original corresponde a Ultralytics y no se describe en la informacion disponible: no hay datos sobre numero de tokens o imagenes, composicion del dataset, ni uso de tecnicas como RLHF o DPO (no aplicables a un modelo de vision). La aportacion de Mobilint es la cuantizacion y compilacion del modelo para su hardware Aries-RB, con una variante de cuantizacion "asym-min16" y un esquema de inferencia "all". La release check 1.5.1 (run `20261205T091459Z-941febba`, toolchain `2ce0bc8a4676`) reporta una retencion del 99,18 % en mAP50-95 frente al modelo sin cuantizar, lo que sugiere que la cuantizacion introduce una degradacion minima.

## Capacidades

- Deteccion de keypoints para estimacion de pose humana sobre imagenes (pipeline `keypoint-detection`).
- Cuatro modos de ejecucion en el core de inferencia: `single`, `multi`, `global4` y `global8`.
- Inferencia compilada para el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- Evaluacion validada sobre COCO val2017 (5000 muestras) con protocolo `coco/coco-keypoint-map@1`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, soporte de agentes ni capacidades multilingues: es un modelo puramente de vision para una tarea concreta.

## Casos de uso

- Analisis de movimiento deportivo: el modelo puede estimar la pose de un atleta en cada fotograma para calcular angulos articulares y detectar compensaciones posturales, aprovechando su bajo coste computacional al ser una variante nano.
- Control de calidad ergonomico en puestos de trabajo: integrado en una camara fija, permite monitorizar posturas durante turnos laborales y generar alertas cuando se detectan posturas de riesgo, con inferencia en el borde gracias al despliegue sobre Aries-RB.
- Seguridad industrial y deteccion de caidas: la estimacion de keypoints permite identificar personas en el suelo o posturas anomales en zonas restringidas, con los modos `multi` o `global4`/`global8` para procesar varias camaras o flujos.
- Interaccion persona-ordenador sin marcadores: el modelo sirve como base para prototipos de control gestual o seguimiento corporal en instalaciones interactivas, al no requerir sensores vestibles.
- Anonimizacion y analitica de aforo: combinado con un detector de personas, permite contar y caracterizar la postura de individuos en espacios publicos sin almacenar imagenes identificables, usando solo las coordenadas de keypoints.
- Prototipado en robotica: un robot movil puede usar la salida de keypoints para estimar la orientacion y el gesto de una persona y ajustar su comportamiento, ejecutando el modelo en el acelerador Aries-RB embarcado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| mAP50-95 | 0,55777 | COCO val2017 (5000 muestras) | `coco/coco-keypoint-map@1` |
| Retencion mAP50-95 | 99,18 % | COCO val2017 | Respecto al modelo de referencia |

Datos de la release check 1.5.1, run `20261205T091459Z-941febba`, toolchain `2ce0bc8a4676`. No se han publicado en la informacion disponible resultados comparativos con otros modelos de estimacion de pose (por ejemplo, variantes de YOLO-Pose o MediaPipe), ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQ ocupa 6.667.640 bytes (aproximadamente 6,4 MB), lo que sugiere un modelo muy ligero, pero no se especifica el consumo de memoria en ejecucion.
- GPU recomendadas: el modelo esta compilado para el acelerador Aries-RB de Mobilint; no se documenta soporte para GPU convencionales (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: no disponible; el formato MXQv7 no es directamente ejecutable en GPUs estandar sin la toolchain de Mobilint.
- Opciones de despliegue: la libreria `mobilint` y el runtime asociado al hardware Aries-RB. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO26n_pose | no disponible (variante nano de YOLO26) | no aplica | mAP50-95 0,55777 en COCO val2017 | AGPL-3.0 | Hugging Face, formato MXQv7 |
| Ultralytics/YOLO26 (base) | no disponible en la informacion | no aplica | no disponible en la informacion | AGPL-3.0 (segun el modelo base) | Ultralytics / Hugging Face |
| Otras variantes de YOLO-Pose | no disponible | no aplica | no disponible | variable | no disponible |

La unica comparacion documentada es con el modelo base Ultralytics/YOLO26, del que deriva por cuantizacion y del que retiene el 99,18 % del mAP50-95. No se dispone de datos de benchmarks de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos distribuidos o en servicios en red requiere liberar el codigo fuente bajo la misma licencia o negociar una licencia alternativa con el titular de los derechos.
- Formato propietario MXQv7: no es portable a frameworks estandar; el modelo solo es utilizable con la toolchain y el hardware de Mobilint (Aries-RB), lo que limita su evaluacion y reutilizacion por terceros.
- Documentacion muy escasa: no se detallan arquitectura interna, numero de parametros, datos de entrenamiento ni requisitos de memoria, lo que dificulta la reproducibilidad.
- Riesgo de sesgo y alucinacion: como todo modelo de vision entrenado sobre COCO, puede degradarse en poses atipicas, oclusiones severas, personas parcialmente visibles o condiciones de iluminacion adversas; no se documentan analisis de sesgo.
- Sin soporte linguistico ni de texto: no debe considerarse un modelo multimodal ni de proposito general.
- Sin metricas de latencia ni throughput publicadas: no es posible garantizar requisitos de tiempo real sin medir en el hardware objetivo.
- El repositorio no registra descargas ni "likes" y no hay evidencia de mantenimiento continuado mas alla de la release check 1.5.1.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO26n_pose
- Repositorio de artefactos de Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/pose_estimation/YOLO26n_pose
- Codigo fuente de Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
- Modelo base en Hugging Face: https://huggingface.co/Ultralytics/YOLO26

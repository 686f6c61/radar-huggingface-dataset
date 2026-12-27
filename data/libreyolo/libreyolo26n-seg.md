# LibreYOLO/LibreYOLO26n-seg

## Resumen

LibreYOLO26n-seg es el modelo "nano" de la familia LibreYOLO26 para segmentación de instancias, desarrollado por el proyecto LibreYOLO y publicado el 24 de diciembre de 2026. Detecta y segmenta las 80 clases de COCO sobre entradas de 640 x 640 píxeles, devolviendo máscaras por instancia, y está pensado para inferencia en tiempo real sobre hardware modesto.

Se trata de un modelo de visión por computador de 3,61 M de parámetros y 9,8 GFLOPs, con 36,3 de Mask mAP 50:95 en COCO val2017 y una latencia declarada de 2,34 ms en una GPU T4. Es un fine-tune en cascada: parte de un detector entrenado en Objects365 v2 y ajustado a COCO.

Su relevancia ahora radica en la licencia Apache 2.0 sobre los pesos y en que encaja en el extremo más ligero de la familia LibreYOLO26 (que llega hasta 57,46 M de parámetros en la variante xl-seg), lo que permite desplegar segmentación por instancia en dispositivos de borde, cámaras IP o portátiles sin GPU dedicada. El repositorio no contiene información sobre idiomas ni sobre cuantizaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional tipo YOLO (familia LibreYOLO26), backbone HGNetv2; arquitectura exacta de la cabeza de segmentación: no disponible |
| Parametros totales | 3,61 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: modelo de visión, entrada fija de 640 x 640 píxeles |
| Tipos de cuantizacion | No disponible (no se publican variantes cuantizadas en la información disponible) |
| Idiomas soportados | No disponible (tarea de imagen, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt); `LibreYOLO26n-seg.pt`, 14,8 MB |

## Arquitectura y entrenamiento

LibreYOLO26n-seg es una red convolucional de tipo YOLO para segmentación de instancias. El backbone es HGNetv2, inicializado a partir del checkpoint de D-FINE entrenado en Objects365 (`dfine_s_obj365.pth`), que a su vez partía de pesos de PaddleClas en ImageNet; las primeras capas del modelo son propias del proyecto y no provienen de ese fichero. La información disponible no detalla la estructura de la cabeza de máscaras ni la función de pérdida.

El entrenamiento se realizó en tres fases: primero se entrenó el detector completo sobre Objects365 v2 (generando LibreYOLO26n-obj365), después se ajustó sobre COCO train2017 para obtener LibreYOLO26n, y finalmente se ajustó ese detector para segmentación de instancias sobre COCO train2017, dando lugar a este modelo. Los pesos finales ocupan 14,8 MB. No se indica en la información disponible si hubo RLHF/DPO (no aplica a un modelo de visión) ni mejoras técnicas concretas adicionales como decodificación especulativa o mecanismos de atención.

## Capacidades

- Segmentación de instancias en imágenes: devuelve máscaras por objeto para las 80 clases de COCO.
- Detección de objetos implícita en el pipeline de segmentación (la cabeza emite cajas y máscaras).
- Inferencia en tiempo real: 2,34 ms por imagen en una T4 a 640 x 640.
- Procesamiento de imagen a 640 x 640 píxeles como resolución de entrada.
- No hay soporte de texto, tool calling, agentes, razonamiento ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Segmentación en dispositivos de borde: con 3,61 M de parámetros y 9,8 GFLOPs cabe en Jetson, Raspberry Pi con acelerador o CPUs modestas; encaja para contar y medir objetos en retícula industrial sin servidor GPU.
- Videovigilancia y análisis de aforo: el modelo produce máscaras por persona a 2,34 ms en T4, lo que permite procesar múltiples flujos en tiempo real y distinguir individuos solapados que una detección por cajas no separaría.
- Automoción y análisis de escena: segmentación de coches, peatones y señales en COCO para prototipos de percepción o para etiquetado asistido en pipelines de datos.
- Robótica de bajo coste: segmentación de objetos sobre cinta o mesa de trabajo para calcular área y centroide de cada pieza a partir de la máscara, con latencia inferior a 5 ms en GPU de gama media.
- Preetiquetado en anotación de datasets: usar las máscaras generadas como propuesta inicial que un anotador revisa, reduciendo el coste de anotación de segmentación antes de reentrenar con modelos mayores.
- Control de calidad agrícola o alimentario: conteo y segmentación de frutas u otros productos sobre imagen de cámara, gracias a la ventana de entrada de 640 x 640 y a la licencia Apache 2.0, que permite integrarlo en producto comercial.
- Analítica de comercio minorista: segmentación de productos y estanterías en vídeo para inventario automático o detección de huecos.
- Aplicaciones móviles o web en el cliente: exportación a formatos ligeros y ejecución en navegador o dispositivo, aunque los formatos exportados no se documentan en la información disponible.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) en COCO val2017, tarea image-segmentation, métrica Mask mAP 50:95:

| Modelo | Mask mAP 50:95 | Params (M) | FLOPs (G) | T4 (ms) |
|---|---|---|---|---|
| LibreYOLO26n-seg | 36,32 | 3,61 | 9,8 | 2,34 |
| LibreYOLO26s-seg | 43,5 | 9,74 | 31,6 | 4,84 |
| LibreYOLO26m-seg | 45,4 | 13,41 | 45,7 | 6,08 |
| LibreYOLO26l-seg | 48,0 | 33,13 | 106,1 | 10,52 |
| LibreYOLO26xl-seg | 49,5 | 57,46 | 189,0 | 16,13 |

No se han publicado en la información disponible otros benchmarks (MMLU, HumanEval, GSM8K no aplican a este modelo) ni comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3,61 M de parámetros en fp32 (unos 14,8 MB de pesos) el modelo es marginal en memoria, y el cuello de botella es el coste de cómputo (9,8 GFLOPs por imagen).
- GPU recomendadas: la latencia reportada es de 2,34 ms en NVIDIA T4; por volumen de parámetros debería caber y ejecutarse en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso en CPU, aunque no se publican cifras de latencia para esos dispositivos.
- Cabe en GPU consumer y en dispositivos de borde; la información disponible no detalla rendimiento en ellos.
- Opciones de despliegue: paquete `libreyolo` (versión 1.10.0 o superior); el autor no documenta en esta ficha exportaciones a ONNX, TensorRT, llama.cpp ni despliegue en vLLM/TGI (no aplicables a un modelo de visión).
- Latencia y throughput estimados: 2,34 ms por imagen en T4 a 640 x 640, según la tabla del autor; no hay datos de batch ni de throughput agregado.

## Comparativa con modelos similares

La información disponible solo contiene comparativas internas de la propia familia LibreYOLO26. No se documentan resultados frente a alternativas externas (por ejemplo, otras familias YOLO con segmentación), por lo que la comparación externa queda como no disponible.

| Modelo | Mask mAP 50:95 | Params (M) | FLOPs (G) | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LibreYOLO26n-seg | 36,32 | 3,61 | 9,8 | 640 x 640 px | Apache 2.0 | Hugging Face (descargas: 0 en el momento de la ficha) |
| LibreYOLO26s-seg | 43,5 | 9,74 | 31,6 | 640 x 640 px | Apache 2.0 | Hugging Face |
| LibreYOLO26m-seg | 45,4 | 13,41 | 45,7 | 640 x 640 px | Apache 2.0 | Hugging Face |
| LibreYOLO26l-seg | 48,0 | 33,13 | 106,1 | 640 x 640 px | Apache 2.0 | Hugging Face |
| LibreYOLO26xl-seg | 49,5 | 57,46 | 189,0 | 640 x 640 px | Apache 2.0 | Hugging Face |
| Alternativas de terceros | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados de benchmark están declarados por el autor y marcados como `verified: false`; conviene revalidarlos en el dominio propio antes de tomar decisiones de despliegue.
- Entrenado exclusivamente en las 80 clases de COCO: no reconoce clases fuera de ese conjunto sin un ajuste adicional.
- Resolución de entrada fija de 640 x 640: los objetos muy pequeños o muy grandes respecto a ese encuadre pueden segmentarse mal.
- Sesgos heredados de COCO y de Objects365 v2: la cobertura de clases y escenas está sesgada hacia la distribución de estos datasets.
- Riesgo de alucinación en sentido de falsos positivos: como todo detector, puede generar máscaras sobre regiones con baja confianza; en producción se recomienda fijar umbrales de confianza y revisar casos con objetos solapados.
- Licencia Apache 2.0 sobre los pesos, con atribuciones a trabajos previos en el fichero NOTICE; es compatible con uso comercial, pero deben mantenerse los avisos correspondientes.
- El modelo base es un detector ajustado en cascada a segmentación: la máscara puede ser menos precisa que en modelos entrenados de forma nativa para segmentación con presupuesto de parámetros superior (no hay datos cuantitativos en la información disponible).
- No hay documentación sobre cuantizaciones ni formatos exportados: no se puede asumir que funcione con runtimes distintos al paquete `libreyolo` sin validación.
- No es un modelo de lenguaje: no admite prompts de texto, ni contexto largo, ni generación, ni tool calling, ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26n-seg
- Repositorio GitHub: https://github.com/LibreYOLO/libreyolo
- Repositorio del artículo: https://github.com/LibreYOLO/libreyolo26
- Documentación: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rápido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Colección completa Laplace: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base (detector): https://huggingface.co/LibreYOLO/LibreYOLO26n
- Modelo Objects365: https://huggingface.co/LibreYOLO/LibreYOLO26n-obj365
- Checkpoint D-FINE de partida: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_s_obj365.pth
- Licencia: https://huggingface.co/LibreYOLO/LibreYOLO26n-seg/blob/main/LICENSE
- Atribuciones: https://huggingface.co/LibreYOLO/LibreYOLO26n-seg/blob/main/NOTICE

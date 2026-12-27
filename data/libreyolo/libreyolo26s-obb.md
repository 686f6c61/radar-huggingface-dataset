# LibreYOLO/LibreYOLO26s-obb

## Resumen

LibreYOLO26s-obb es un detector de objetos orientados (OBB, *oriented object detection*) de la gama pequeña ("s") de la familia LibreYOLO26, publicada por el proyecto LibreYOLO. El modelo detecta objetos aéreos con cajas delimitadoras rotadas sobre las 15 clases del conjunto DOTA-v1.0, partiendo de una entrada de 1024 x 1024 píxeles. Deriva por ajuste fino del detector LibreYOLO26s, entrenado a su vez sobre COCO train2017 y Objects365 v2.

Con 9,49 millones de parámetros y 73,8 GFLOPs, se sitúa en el punto medio de la familia: un 20 % más de mAP rotado que la variante n y apenas 2,2 GFLOPs menos que la variante m. Su relevancia práctica radica en la combinación de licencia Apache 2.0 sobre los pesos (frente a las licencias restrictivas habituales en la familia YOLO canónica), un tamaño de archivo de 38,5 MB y una latencia de 9,20 ms por imagen en una GPU T4, lo que permite despliegues de detección rotada en tiempo real sin restricciones de uso comercial.

La publicación en Hugging Face es muy reciente (24 de diciembre de 2026) y el repositorio no registra todavía descargas ni interacciones, por lo que debe considerarse un modelo en fase inicial de adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de detección en una etapa con backbone HGNetv2 y cabecera de detección con cajas orientadas (OBB); detalles internos de la cabecera no disponibles |
| Parametros totales | 9,49 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); resolución de entrada 1024 x 1024 píxeles |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch); archivo `LibreYOLO26s-obb.pt` de 38,5 MB con SHA-256 `036827766fb4c5eb066b1de7414bc7089df37c35a9123c51de39300b96e9d735` |
| Coste computacional | 73,8 GFLOPs por imagen de 1024 x 1024 |
| Latencia | 9,20 ms por inferencia en GPU T4 (dato del autor) |
| Clases | 15 clases del conjunto DOTA-v1.0 |

## Arquitectura y entrenamiento

El modelo emplea un backbone HGNetv2 inicializado a partir del checkpoint de D-FINE entrenado sobre Objects365 (`dfine_m_obj365.pth`), que a su vez parte de pesos de PaddleClas entrenados en ImageNet. Sobre esa base se entrenó el detector completo en Objects365 v2 (etapa que produce el modelo LibreYOLO26s-obj365), después se ajustó en COCO train2017 (etapa que produce LibreYOLO26s) y finalmente se realizó un ajuste fino para detección de objetos orientados sobre DOTA-v1.0, que da lugar a este modelo. La entrada de trabajo es de 1024 x 1024 píxeles y la salida son cajas delimitadoras rotadas con ángulo, además de clase y puntuación.

No se detalla en la información disponible el número total de tokens de imagen vistos, la composición exacta del dataset de ajuste ni si se aplicaron técnicas de refuerzo como RLHF o DPO. Tampoco se especifican innovaciones concretas de la cabecera OBB (mecanismo de asignación de etiquetas a cajas rotadas, función de pérdida o representación del ángulo), más allá de la dependencia declarada de la librería `libreyolo`, a partir de la versión 1.10.0.

## Capacidades

- Detección de objetos orientados con cajas rotadas (OBB) sobre las 15 clases de DOTA-v1.0, con entrada de 1024 x 1024 píxeles.
- Inferencia en tiempo real: 9,20 ms por imagen en una GPU NVIDIA T4.
- Detección de objetos aéreos y de gran tamaño con orientación arbitraria, donde las cajas alineadas a los ejes son insuficientes.
- Integración sencilla vía Python: `from libreyolo import LibreYOLO; model = LibreYOLO("LibreYOLO26s-obb.pt")`, con opción de guardar imágenes resultantes (`save=True`).
- Descarga automática de pesos en el primer uso mediante la librería `libreyolo`.
- No se declaran capacidades de *tool calling*, agentes, razonamiento multi-paso, generación de texto, visión general más allá de la detección ni procesamiento de audio. El modelo no procesa lenguaje natural.

## Casos de uso

- Análisis de imágenes aéreas y de satélite: detección de barcos, aviones, vehículos y otros objetos con orientación arbitraria, donde las cajas alineadas a ejes generan solapes y falsos positivos. La resolución de 1024 x 1024 y las cajas rotadas encajan directamente con este dominio.
- Vigilancia de puertos y vías navegables: localización y conteo de embarcaciones con orientación para estimar rumbo y dirección de desplazamiento a partir de la componente angular de la caja.
- Monitorización de tráfico aéreo y estacionamiento de aeronaves: detección y orientación de aviones en imágenes de alta resolución, útil para inventario de flota en plataformas.
- Inspección de infraestructuras y obra civil: detección orientada de vehículos de obra, maquinaria y estructuras en ortofotos; el modelo a 9,49 M de parámetros permite procesar grandes mosaicos por teselas con latencia de 9,20 ms en T4.
- Agricultura de precisión: detección orientada de parcelas, invernaderos o vehículos agrícolas en vuelos de dron; la licencia Apache 2.0 evita restricciones de uso comercial en producto propio.
- Sistemas de vigilancia en directo sobre hardware modesto: al caber holgadamente en una T4 o incluso en GPU de consumo y con 73,8 GFLOPs, se puede ejecutar en el borde (edge) o en servidores de bajo coste con varios flujos de vídeo concurrentes.
- Punto de partida para ajuste fino en dominios propios: al ser un *finetune* de un modelo con licencia permisiva, se puede adaptar a otras clases orientadas sin ataduras de licencia.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente).

| Modelo | mAP rotado 50:95 (DOTA-v1.0 val) | Parametros (M) | FLOPs (G) | Latencia T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-obb | 37,2 | 3,50 | 23,6 | 4,14 |
| LibreYOLO26s-obb | 40,1 | 9,49 | 73,8 | 9,20 |
| LibreYOLO26m-obb | 41,2 | 12,74 | 103,4 | 11,29 |
| LibreYOLO26l-obb | 42,0 | 32,13 | 251,7 | 19,86 |
| LibreYOLO26xl-obb | 43,3 | 55,99 | 454,3 | 32,73 |

El valor oficial declarado en el `model-index` es 40,14 de mAP rotado 50:95 sobre DOTA-v1.0 val, marcado como no verificado. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, COCO) para esta variante concreta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 9,49 M de parámetros en precisión FP32, los pesos ocupan unos 38 MB; la memoria dominante será la de las activaciones de una entrada de 1024 x 1024, que en la práctica sitúa el modelo en el orden de pocos GB de VRAM, aunque el dato exacto no se publica.
- GPU recomendadas: la latencia declarada de 9,20 ms corresponde a una NVIDIA T4, gama de entrada de centros de datos y compatible con inferencia económica.
- GPU de consumo: por tamaño y GFLOPs, el modelo es apto para GPU de consumo (por ejemplo, serie RTX 30/40), aunque no se publican mediciones específicas en esas tarjetas.
- Opciones de despliegue: la documentación solo detalla la librería `libreyolo` (`pip install -U libreyolo`) y el formato de pesos `.pt`. No se declaran exportaciones a GGUF, ONNX, TensorRT ni soporte confirmado en vLLM, llama.cpp, Ollama o TGI, que además están orientados a modelos de lenguaje.
- Latencia y rendimiento: 9,20 ms por imagen en T4; no se publica throughput en imágenes por segundo ni el batch utilizado en la medición.

## Comparativa con modelos similares

| Modelo | Parametros (M) | mAP rotado (DOTA-v1.0 val) | FLOPs (G) | Latencia T4 (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| LibreYOLO26n-obb | 3,50 | 37,2 | 23,6 | 4,14 | Apache 2.0 | Hugging Face, librería `libreyolo` |
| LibreYOLO26s-obb | 9,49 | 40,1 | 73,8 | 9,20 | Apache 2.0 | Hugging Face, librería `libreyolo` |
| LibreYOLO26m-obb | 12,74 | 41,2 | 103,4 | 11,29 | Apache 2.0 | Hugging Face, librería `libreyolo` |
| LibreYOLO26l-obb | 32,13 | 42,0 | 251,7 | 19,86 | Apache 2.0 | Hugging Face, librería `libreyolo` |
| LibreYOLO26xl-obb | 55,99 | 43,3 | 454,3 | 32,73 | Apache 2.0 | Hugging Face, librería `libreyolo` |

La comparativa con modelos de otras familias (YOLOv8-obb, YOLO11-obb, RT-DETR-obb u otros detectores orientados) no está disponible en la información proporcionada: solo se contrastan las variantes de la propia familia LibreYOLO26.

## Limitaciones y advertencias

- Los resultados de benchmark están marcados como no verificados y proceden del autor; no hay evaluación independiente en la información disponible.
- El modelo está ajustado a las 15 clases de DOTA-v1.0; su aplicación a otras categorías exige ajuste fino o produce resultados erróneos.
- Resolución de entrada fija a 1024 x 1024: objetos muy pequeños en ortofotos de muy alta resolución pueden requerir teselado previo.
- No aplica a texto ni a idiomas; cualquier expectativa de modelado lingüístico está fuera de su ámbito.
- Riesgo de alucinación en el sentido de detecciones espurias en escenas con texturas repetitivas (agua, cultivos, aparcamientos), habitual en detectores aéreos; no se publican curvas de precisión-recall por clase.
- Sesgos conocidos: no se declara ningún análisis de sesgos ni de rendimiento diferencial por regiones o condiciones de iluminación.
- No se detalla si el conjunto DOTA-v1.0 de ajuste impone restricciones de uso derivadas de su propia licencia; conviene revisar las condiciones de DOTA antes de comercializar un modelo derivado.
- La licencia Apache 2.0 cubre los pesos publicados; las atribuciones a componentes previos (D-FINE, PaddleClas) figuran en el archivo `NOTICE`, que conviene conservar.
- Modelo recién publicado (24 de diciembre de 2026) sin descargas ni validación comunitaria; la librería requiere `libreyolo` >= 1.10.0.
- No se declaran formatos de cuantización ni exportaciones a motores de inferencia optimizados, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26s-obb
- Modelo base (LibreYOLO26s): https://huggingface.co/LibreYOLO/LibreYOLO26s
- Colección LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Repositorio principal: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper: https://github.com/LibreYOLO/libreyolo26
- Documentación: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rápido: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Checkpoint de D-FINE Objects365: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
- Variante n: https://huggingface.co/LibreYOLO/LibreYOLO26n-obb
- Variante m: https://huggingface.co/LibreYOLO/LibreYOLO26m-obb
- Variante l: https://huggingface.co/LibreYOLO/LibreYOLO26l-obb
- Variante xl: https://huggingface.co/LibreYOLO/LibreYOLO26xl-obb

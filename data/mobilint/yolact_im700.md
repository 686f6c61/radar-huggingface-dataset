# mobilint/yolact_im700

## Resumen

`mobilint/yolact_im700` es una implementación del modelo de segmentación de instancias YOLACT (You Only Look At Coefficients), originalmente desarrollada por Daniel Bolya y publicada en el repositorio `dbolya/yolact`. El modelo se distribuye en formato ONNX y MXQv7 (formato propio de la plataforma ARIES-RB de Mobilint), compilado para ejecutarse en el acelerador de inferencia de Mobilint.

El modelo está orientado a segmentación de instancias sobre el dataset COCO, con una resolución de entrada de 700 píxeles (de ahí el sufijo `im700`). La variante publicada en Hugging Face corresponde a un artefacto de verificación de release (`release-check`) de la herramienta de compilación de Mobilint, con un tamaño de 63.144.421 bytes (aproximadamente 60 MB) y licencia MIT.

Su relevancia es limitada fuera del ecosistema Mobilint: se trata de un modelo de despliegue (deployment artifact) más que de un modelo de investigación con model card exhaustiva. No incluye información sobre parámetros, arquitectura detallada ni datos de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLACT (segmentación de instancias basada en prototipos y coeficientes, según el repositorio original `dbolya/yolact`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (formato MXQv7 compilado para ARIES-RB; modos soportados: `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX y MXQv7 (formato propietario de Mobilint para ARIES-RB) |

## Arquitectura y entrenamiento

YOLACT es una arquitectura de segmentación de instancias en tiempo real que combina una red de detección tipo RetinaNet con una rama de predicción de coeficientes de máscara y una rama de prototipos de máscara. La máscara final de cada instancia se obtiene como combinación lineal de los prototipos mediante los coeficientes predichos, evitando la necesidad de re-pooling por región (como en Mask R-CNN) y permitiendo inferencia en una sola etapa.

La información proporcionada no detalla el proceso de entrenamiento del artefacto publicado: no se indica número de tokens, composición del dataset de entrenamiento ni si hubo ajuste fino o destilación. El modelo card únicamente referencia el repositorio original `dbolya/yolact` como fuente. La resolución de entrada es de 700 píxeles (`im700`), y el artefacto está compilado para los modos de ejecución `single`, `multi`, `global4` y `global8` de la plataforma ARIES-RB.

## Capacidades

- Segmentación de instancias de objetos en imágenes (predicción de máscaras por instancia, no solo bounding boxes).
- Detección de objetos implícita en el pipeline de YOLACT (clasificación y localización de instancias).
- Inferencia sobre imágenes de resolución de entrada de 700 píxeles.
- Ejecución compilada para el acelerador ARIES-RB de Mobilint en cuatro modos de core (`single`, `multi`, `global4`, `global8`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo: es un modelo puramente de visión por computador.
- No se documentan capacidades de visión-lenguaje, audio ni modo de razonamiento extendido.

## Casos de uso

- Segmentación de objetos en pipelines de visión industrial: el modelo puede integrarse en cadenas de inspección para segmentar piezas o defectos sobre imágenes de 700 píxeles, aprovechando su formato compilado para ARIES-RB y su ejecución en modos de core configurables.
- Análisis de imágenes médicas o científicas como componente de segmentación de instancias: aunque no está validado específicamente para dominios clínicos, su arquitectura YOLACT permite separar instancias individuales en imágenes de microscopía o radiografía.
- Automatización de anotación de datasets: el modelo puede pre-segmentar imágenes para acelerar el etiquetado manual en proyectos de visión artificial, reduciendo el tiempo de anotación de máscaras.
- Robótica y manipulación: la segmentación de instancias por objeto permite a un sistema robótico identificar y separar objetos individuales en la escena para planificación de agarre, con la ventaja de la inferencia en una sola etapa de YOLACT.
- Vehículos autónomos y ADAS (prototipado): la segmentación de instancias de peatones, vehículos y señalización sobre COCO puede servir como base para experimentos de percepción, aunque el rendimiento medido (mAP 0,309) es moderado para producción.
- Procesamiento de vídeo en tiempo real en dispositivos edge: al estar compilado para ARIES-RB con modos de ejecución seleccionables, es adecuado para despliegues en hardware dedicado con requisitos de latencia estrictos.
- Segmentación de productos en comercio electrónico: separar instancias de productos en imágenes de catálogo para fondos transparentes o análisis de inventario visual.

## Benchmarks y rendimiento

El único dato de benchmark disponible en la información proporcionada es la evaluación del release check 1.5.1 sobre COCO (5000 muestras, conjunto `coco/val2017/all`):

| Metrica | Valor |
|---|---|
| mAP@[0.50:0.95] (COCO mask) | 0,30906 |
| Retención de mAP@[0.50:0.95] | 99,935 % |
| Protocolo | `coco/coco-mask-map@1` |
| Run ID | `20261205T091501Z-2bf557e2` |
| Toolchain | `2ce0bc8a4676` |
| Release | 1.5.1 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, mAP@0.50, mAP por categoría o comparativas con Mask R-CNN) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El artefacto MXQv7 ocupa 63.144.421 bytes (aproximadamente 60 MB), lo que sugiere un modelo compacto, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: el modelo está compilado específicamente para el acelerador ARIES-RB de Mobilint, por lo que la ejecución nativa requiere ese hardware. No se documenta compatibilidad con GPU convencionales (A100, H100, RTX 4090) en la información disponible.
- Compatibilidad con GPU de consumo: no disponible. El formato MXQv7 es propietario de Mobilint y no es directamente ejecutable en GPUs estándar sin conversión.
- Opciones de despliegue: la librería `mobilint` y el runtime de ARIES-RB son el mecanismo de despliegue documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentación de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución / contexto | Rendimiento COCO mask | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/yolact_im700 | Segmentación de instancias (YOLACT) | 700 px | mAP@[0.50:0.95] = 0,30906 | MIT | Hugging Face (formato MXQv7/ONNX para ARIES-RB) |
| YOLACT original (dbolya/yolact) | Segmentación de instancias (YOLACT) | 550 px (configuración estándar) | no disponible en esta ficha | MIT | GitHub |
| Mask R-CNN (referencia) | Segmentación de instancias (two-stage) | variable | no disponible en esta ficha | MIT (implementaciones) | Amplia disponibilidad |
| YOLOv8-seg (Ultralytics) | Segmentación de instancias (one-stage) | 640 px | no disponible en esta ficha | AGPL-3.0 / comercial | Amplia disponibilidad |

La comparativa se limita a características estructurales; no se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada para una comparación numérica rigurosa.

## Limitaciones y advertencias

- El modelo está compilado para el acelerador ARIES-RB de Mobilint en formato MXQv7; no es directamente ejecutable en GPUs convencionales sin herramientas de conversión específicas.
- El rendimiento medido (mAP@[0.50:0.95] = 0,30906 sobre COCO val2017) es moderado y puede ser insuficiente para aplicaciones de producción con requisitos de precisión altos.
- No se documentan sesgos conocidos, pero al estar entrenado sobre COCO hereda los sesgos de dicho dataset (predominancia de categorías occidentales, desbalance de clases, etc.).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y máscaras imprecisas en objetos ocluidos o de pequeño tamaño, típico de YOLACT.
- Limitaciones de idioma: no aplica (modelo de visión sin componente lingüístico).
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; sin embargo, el formato MXQv7 y el runtime de Mobilint pueden tener condiciones adicionales no detalladas en la información disponible.
- La model card es mínima y no documenta parámetros, datos de entrenamiento ni proceso de compilación, lo que dificulta la reproducibilidad y la evaluación independiente.
- El artefacto parece ser un release-check de la toolchain de Mobilint (run `20261205T091501Z-2bf557e2`), no necesariamente una versión optimizada para producción.
- No se especifican requisitos de memoria, latencia ni throughput, lo que impide dimensionar despliegues sin pruebas empíricas.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/yolact_im700
- Repositorio original YOLACT: https://github.com/dbolya/yolact
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/yolact_im700

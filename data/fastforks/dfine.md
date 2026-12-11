# fastforks/dfine

## Resumen

D-FINE es un modelo de deteccion de objetos en tiempo real desarrollado por Peng et al. (USTC, 2025) que sigue la estela de RT-DETR: un detector end-to-end sin supresion de no maximos (NMS) que combina un backbone HGNetV2, un encoder hibrido y un decodificador con atencion deformable sobre 300 consultas seleccionadas. Su innovacion principal es el refinamiento fino de distribuciones (fine-grained distribution refinement), por el que cada capa del decodificador refina cada borde de la caja como una distribucion sobre distancias en lugar de predecir un unico valor. El modelo se publica en cinco variantes (N, S, M, L, X) y ademas incluye variantes DEIM y RT-DETRv4.

Este repositorio concreto, `fastforks/dfine`, no contiene pesos: es unicamente una model card que actua como manifiesto para la libreria fastforks. La libreria descarga los pesos originales de los repositorios del autor en Hugging Face (ustc-community) o de Google Drive, y verifica su integridad mediante hashes SHA-256. El objetivo es ofrecer un punto de entrada estable y verificable para ejecutar D-FINE con los backends `portable` y `kernels` de fastforks.

La relevancia actual del modelo radica en su combinacion de deteccion end-to-end sin NMS con un coste computacional contenido: segun la model card, las variantes probadas en fp16 sobre una RTX 5060 Ti de 16 GB procesan imagenes de hasta 3000x4000 con un pico de memoria de tan solo 0,5-0,6 GiB. Esto lo hace atractivo para despliegues en hardware de consumo y para pipelines de vision por computador que requieren baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion end-to-end (backbone HGNetV2, encoder hibrido, decodificador con atencion deformable y refinamiento de distribuciones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de cualquier H x W >= 32, multiple de 32) |
| Tipos de cuantizacion | no disponible (probado en fp16 segun la model card) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (codigo y pesos; las variantes DEIM y RT-DETRv4 con licencia "asumida del codigo") |
| Formato de pesos | safetensors (variantes dfine-*) y .pth (variantes deim-* y rtdetrv4-*) |

## Arquitectura y entrenamiento

D-FINE es un detector end-to-end construido sobre el paradigma de RT-DETR. El backbone es HGNetV2, preentrenado en ImageNet-1k (ILSVRC 2012), seguido de un encoder hibrido y un decodificador con atencion deformable que opera sobre 300 consultas seleccionadas, eliminando la necesidad de NMS en postprocesado. La innovacion central es el refinamiento fino de distribuciones: cada capa del decodificador no predice directamente las coordenadas de la caja, sino que refina cada borde como una distribucion sobre distancias, lo que mejora la localizacion progresiva a lo largo de las capas.

El entrenamiento se realiza sobre COCO 2017 (split de train con anotaciones de instancia), con los backbones HGNetV2 partiendo de pesos de ImageNet-1k. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un detector). El repositorio incluye variantes adicionales de DEIM y RT-DETRv4, que son trabajos relacionados del mismo ecosistema. La libreria fastforks proporciona dos backends: `portable` (implementacion completa del modulo a 640x640 con logits de clase y cajas normalizadas) y `kernels` (kernels optimizados publicados en el repositorio fastforks/kernels).

## Capacidades

- Deteccion de objetos: genera cajas delimitadoras, etiquetas de clase y puntuaciones de confianza para las 80 clases de COCO.
- Segmentacion de instancias: la model card menciona `instance-segmentation` entre las capacidades y la salida incluye mascaras de instancia.
- Deteccion end-to-end sin NMS: el decodificador produce directamente las detecciones finales, simplificando el postprocesado.
- Entrada de imagen unica en RGB con resolucion arbitraria (H x W >= 32, multiple de 32), lo que permite procesar imagenes de alta resolucion sin redimensionado forzado.
- Inferencia en fp16 con bajo consumo de memoria (0,5-0,6 GiB de pico en las pruebas documentadas).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni soporte multilingue, al ser un modelo puramente de vision.

## Casos de uso

- Vigilancia y videovigilancia: el modelo puede detectar personas y objetos en flujos de video en tiempo real gracias a su diseno end-to-end sin NMS y a su bajo coste de inferencia, adecuado para despliegue en GPUs de consumo.
- Analisis de imagenes de satelite o dron: al aceptar entradas de hasta 3000x4000 con solo 0,5 GiB de pico en fp16, permite detectar objetos en imagenes de alta resolucion sin dividirlas en mosaicos.
- Automocion y ADAS: deteccion de peatones, vehiculos y senales de trafico en imagenes de camara, con latencia compatible con sistemas de asistencia a la conduccion.
- Control de calidad industrial: deteccion de defectos o piezas en lineas de produccion, donde la inferencia rapida y la salida directa de cajas y puntuaciones facilitan la integracion en sistemas de vision artificial.
- Comercio minorista y analitica de estanterias: deteccion y segmentacion de productos en imagenes de estanterias para gestion de inventario automatizada.
- Robótica y manipulacion: deteccion de objetos para tareas de agarre y navegacion, aprovechando la salida de cajas y mascaras de instancia.
- Procesamiento de documentos e imagenes medicas: deteccion de regiones de interes (campos, lesiones, organos) en imagenes de alta resolucion, donde la ventana de entrada flexible evita perdida de detalle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0,5-0,6 GiB de pico asignado en fp16 para las variantes probadas (N, S, M, L, X) con imagenes de 3000x4000 sobre una RTX 5060 Ti de 16 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; probado en RTX 5060 Ti 16 GB. Las variantes N y S son adecuadas para GPUs de gama baja; L y X requieren algo mas de memoria pero siguen siendo ligeras.
- Cabe en GPU de consumo: si, en todas las variantes probadas (RTX 5060 Ti y superiores; previsiblemente tambien en GTX/RTX de gama media con suficiente VRAM).
- Opciones de despliegue: libreria fastforks con backends `portable` y `kernels`; los pesos originales son compatibles con el codigo de Peterande/D-FINE (PyTorch).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D-FINE (este) | no disponible | H x W >= 32, multiple de 32 | no disponible | Apache-2.0 | Pesos en ustc-community (HF) y Google Drive |
| RT-DETR | no disponible | no disponible | no disponible | Apache-2.0 (codigo) | Repositorio oficial |
| DEIM | no disponible | no disponible | no disponible | Apache-2.0 (asumida) | Pesos en Google Drive (via este repo) |
| RT-DETRv4 | no disponible | no disponible | no disponible | Apache-2.0 (asumida) | Pesos en Google Drive (via este repo) |

No se dispone de datos de parametros ni de rendimiento de los modelos comparables en la informacion proporcionada; la comparativa se limita a la disponibilidad y licencia.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es solo una model card manifiesto; la libreria fastforks descarga los pesos de terceros y verifica su hash SHA-256.
- La licencia de las variantes DEIM y RT-DETRv4 se describe como "Apache-2.0 (asumida del codigo)", no verificada explicitamente; conviene revisar los ficheros LICENSE-DEIM y LICENSE-RTDETRv4 antes de uso comercial.
- El modelo esta entrenado unicamente en COCO 2017 (80 clases); no detecta clases fuera de ese conjunto sin reentrenamiento.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que no es posible validar su precision frente a alternativas.
- Al ser un detector de vision, no soporta texto, codigo, razonamiento ni capacidades multilingues.
- Riesgo de falsos positivos y negativos inherente a la deteccion de objetos; la model card no documenta sesgos especificos ni evaluaciones de robustez.
- La entrada debe ser una unica imagen RGB; no se documenta soporte para video por lotes ni para mascaras de instancia en todas las variantes.
- El modelo se distribuye como paquete de investigacion ("research-use package"); verificar las condiciones antes de cualquier otro uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/dfine
- Codigo de la libreria fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original de D-FINE: https://github.com/Peterande/D-FINE (commit 956d1709314c)
- Pesos D-FINE large: https://huggingface.co/ustc-community/dfine-large-coco
- Pesos D-FINE medium: https://huggingface.co/ustc-community/dfine-medium-coco
- Pesos D-FINE nano: https://huggingface.co/ustc-community/dfine-nano-coco
- Pesos D-FINE small: https://huggingface.co/ustc-community/dfine-small-coco
- Pesos D-FINE xlarge: https://huggingface.co/ustc-community/dfine-xlarge-coco
- Fichero de hashes card.toml: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/detection/models/dfine/card.toml
- Licencia del codigo original: https://github.com/Peterande/D-FINE/blob/956d1709314c2c6a4df6f34de232054578a7449f/LICENSE

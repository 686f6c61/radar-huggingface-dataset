# litert-community/RT-DETRv2-S-LiteRT

## Resumen
RT-DETRv2-S-LiteRT es una conversión a LiteRT (ficheros `.tflite`) del detector de objetos RT-DETRv2 en su variante S, cuyo modelo base es `PekingU/rtdetr_v2_r18vd` de Baidu. El trabajo lo publica la comunidad `litert-community` con el objetivo de ejecutar el detector íntegramente en la GPU de un dispositivo móvil mediante LiteRT CompiledModel (ML Drift), sin recurrir a fallback de CPU ni a ONNX Runtime.

El reto técnico principal es que RT-DETRv2 no es compatible con GPU de serie: el muestreo deformable se traduce en operaciones `GATHER_ND` y la selección de consultas en dos etapas genera `TOPK`/`GATHER`. La solución adoptada divide la red en dos grafos TFLite (Graph A y Graph B) con un paso intermedio en el host que ejecuta la cola por token (`enc_output` y `enc_bbox_head`) sobre las 300 consultas seleccionadas.

Es relevante porque ofrece latencias medidas en dispositivo (21-23 ms p50 en un Galaxy S26 con NPU o GPU, 52,6 ms en WebGPU sobre un M4 Max y 523 ms en Raspberry Pi 5) para un detector transformer de 80 clases COCO, lo que permite plantear detección de objetos en tiempo real en móvil, navegador y placas embebidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer detector RT-DETRv2: backbone ResNet18-vd, encoder híbrido AIFI/CCFM, decoder DETR con atención deformable |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 1x3x640x640) |
| Tipos de cuantizacion | fp16 (grafos TFLite); pesos de cola por token en fp32 en `host_params.bin` |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | LiteRT/TFLite (`rtdetr_graphA_fp16.tflite`, `rtdetr_graphB_fp16.tflite`) más `host_params.bin` (fp32) y `coco_labels.txt` |

## Arquitectura y entrenamiento
RT-DETRv2 es un detector transformer basado en el original de DETR. El backbone es una ResNet18-vd; el encoder es híbrido (AIFI y CCFM) y el decoder es un DETR estándar con atención deformable. El modelo base (`PekingU/rtdetr_v2_r18vd`) proviene de Baidu (2024) y se ha publicado bajo licencia Apache 2.0.

La conversión a LiteRT se realizó con `litert-torch` y se dividió la red en dos grafos GPU: Graph A (33,8 MB en fp16) contiene backbone, encoder híbrido y cabeza de puntuaciones, y emite `enc_class[1,8400,80]` y `memory_raw[1,8400,256]`. Entre ambos grafos, el host selecciona las 300 consultas con mayor puntuación y aplica una cola por token (lineales y LayerNorm en fp32, más un MLP de 3 capas para las cajas de referencia y los anchors). Graph B (7,7 MB en fp16) ejecuta el decoder plano y las cabezas para producir `boxes[1,300,4]` en formato cxcywh y `logits[1,300,80]`. En el host se aplica sigmoide, umbral, conversión cxcywh a xyxy y un NMS ligero.

Destaca un problema de corrección documentado: un tensor de tokens tridimensional `[1,N,256]` que se reutilizaba en varias ramas provocaba que, en GPU Mali, las cajas grandes desapareciesen mientras las pequeñas se mantenían correctas. La solución fue limitar Graph A a las dos salidas fp16 limpias y mover la cola por token al host. No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset ni si se aplicó RLHF o DPO), dado que el modelo original no publica ese desglose aquí.

## Capacidades
- Detección de objetos en 80 clases de COCO con entrada fija de 640x640 píxeles RGB en rango [0,1] y formato NCHW.
- Generación de cajas en formato cxcywh normalizado en [0,1] y logits de clase para cada una de las 300 consultas.
- Inferencia totalmente en GPU (LiteRT CompiledModel con aceleración ML Drift) en móvil.
- Ejecución en NPU (QNN/HTP en Snapdragon), GPU de móvil, CPU/XNNPACK en Raspberry Pi 5 y WebGPU en navegador vía LiteRT.js.
- Ejecución de la cola por token en el host en fp32 para preservar la precisión de las cajas de referencia.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es exclusivamente un detector de imagen.

## Casos de uso
- Detección en tiempo real en aplicaciones Android: con 21-23 ms p50 en un Galaxy S26 (NPU o GPU) y dos grafos LiteRT, el modelo permite procesar más de 40 fotogramas por segundo en cámara trasera, adecuado para escenas de realidad aumentada o etiquetado en directo.
- Automoción embebida y sistemas de asistencia en placa: su integración en NPU con QNN/HTP reduce el consumo y permite ejecutar detección de peatones y vehículos sin depender de la CPU del sistema.
- Seguridad y control de accesos en dispositivos de borde: 523 ms p50 en Raspberry Pi 5 permite clasificar objetos en fotogramas de cámara IP con una placa de bajo coste, sin GPU discreta.
- Aplicaciones web sin servidor: con WebGPU y LiteRT.js en Chromium, 52,6 ms p50 en un M4 Max habilita demos y herramientas de etiquetado en navegador con resultados equivalentes a la ejecución en CPU.
- Inspección visual en líneas de montaje: la salida de 80 clases COCO más cajas permite verificar la presencia de componentes o herramientas en una escena de fábrica usando un dispositivo embebido fijo.
- Herramientas de accesibilidad en móvil: descripción de entorno para personas con discapacidad visual, con inferencia local sin enviar fotos a la nube.
- Procesado previo de imágenes en dispositivos de campo: recorte y clasificación de objetos en galerías masivas en terminales sin conexión, aprovechando la licencia Apache 2.0 para integrarlo en aplicaciones comerciales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precisión (mAP, COCO AP) en la información disponible. Los únicos datos de rendimiento facilitados son latencias medidas en dispositivo:

| Escenario | Dispositivo | Runtime | Latencia p50 |
|---|---|---|---|
| Graph A + Graph B (rtdetr_grapha_fp16) | Galaxy S26 | LiteRT 2.2.0, GPU (ML Drift) | 23,1 ms |
| Graph A + Graph B | Galaxy S26 | LiteRT 2.2.0, NPU (QNN/HTP) | 21,1 ms |
| Graph A + Graph B | Raspberry Pi 5 | LiteRT 2.2.0.dev20260804, CPU/XNNPACK 4 hilos | 523 ms |
| Graph A + Graph B | M4 Max (Chromium 151) | LiteRT.js 2.5.3, WebGPU | 52,6 ms |
| Graph B aislado | Galaxy S26 | LiteRT 2.2.0, GPU (ML Drift) | 167 ms |
| Graph B aislado | Galaxy S26 | LiteRT 2.2.0, NPU (QNN/HTP) | 133 ms |
| Graph B aislado | Raspberry Pi 5 | LiteRT 2.2.0.dev20260804, CPU 4 hilos | 1199 ms |
| Graph B aislado | M4 Max | LiteRT.js 2.5.3, WebGPU | 27,7 ms |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; los grafos fp16 ocupan 33,8 MB y 7,7 MB respectivamente, y `host_params.bin` 0,9 MB. En memoria se debe sumar la activación de la imagen de entrada 1x3x640x640 y los tensores intermedios `enc_class[1,8400,80]` y `memory_raw[1,8400,256]`.
- GPU recomendadas: el modelo está pensado para aceleradores móviles (GPU Mali/Adreno mediante ML Drift y NPU QNN/HTP). En escritorio se ha validado con WebGPU (M4 Max). No se reportan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay datos de GPUs discretas de consumo; en Raspberry Pi 5 solo funciona en CPU con XNNPACK.
- Opciones de despliegue: LiteRT CompiledModel (Android/Kotlin), LiteRT.js (navegador con WebGPU), intérprete `ai_edge_litert` en Python para verificación en escritorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: 21-23 ms p50 en Galaxy S26 con GPU o NPU; 52,6 ms en WebGPU sobre M4 Max; 523 ms en Raspberry Pi 5 con CPU a 4 hilos.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RT-DETRv2-S-LiteRT (este) | Detector TFLite optimizado para GPU móvil | Imagen 640x640 | Apache 2.0 | Hugging Face `litert-community` |
| PekingU/rtdetr_v2_r18vd (base) | Detector RT-DETRv2 en PyTorch | Imagen, resolución configurable | Apache 2.0 | Hugging Face, PyTorch/Transformers |
| RT-DETR original (Baidu) | Detector DETR en PyTorch | Imagen | Apache 2.0 | Repositorio GitHub de RT-DETR |

No se dispone de datos de mAP para este modelo ni para comparar con alternativas YOLO o DETR en la información proporcionada. La ventaja exclusiva de esta versión es la ejecución en GPU móvil con LiteRT, no una mejora en precisión.

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto, no admite prompts ni tool calling, y sus etiquetas se limitan a las 80 clases de COCO en `coco_labels.txt` (id 0–79).
- La entrada está restringida a 640x640 píxeles RGB en NCHW y rango [0,1]; es necesario redimensionar y normalizar antes de ejecutar.
- La precisión de las cajas depende de la ejecución exacta de la cola por token en el host; implementar ese paso a mano requiere interpretar correctamente `host_params.bin` (orden de pesos, anchors y máscara de validez documentados en el código de ejemplo).
- Existe un bug conocido de GPU Mali con tensores de tokens tridimensionales que se bifurcan en varias ramas; si se modifica el grafo, hay que evitar replicsmultiplique ese patrón o el resultado puede ser incorrecto (desaparición de objetos grandes).
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución correspondiente y revisar las condiciones del modelo base `PekingU/rtdetr_v2_r18vd`.
- No se han publicado métricas de mAP ni de robustez ante dominios distintos de COCO; conviene validar antes de usarlo en producción con escenarios fuera del conjunto de entrenamiento.

## Enlaces
- [Hugging Face: litert-community/RT-DETRv2-S-LiteRT](https://huggingface.co/litert-community/RT-DETRv2-S-LiteRT)
- [Modelo base: PekingU/rtdetr_v2_r18vd](https://huggingface.co/PekingU/rtdetr_v2_r18vd)
- [Repositorio RT-DETR (Baidu / lyuwenyu)](https://github.com/lyuwenyu/RT-DETR)
- [Registro edge-compat de Graph A](https://github.com/john-rocky/edge-compat/blob/main/cards/rt-detrv2-s__rtdetr_grapha_fp16/CARD.md)
- [Registro edge-compat de Graph B](https://github.com/john-rocky/edge-compat/blob/main/cards/rt-detrv2-s__rtdetr_graphb_fp16/CARD.md)

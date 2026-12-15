# ayberj/beat-duba-goz

## Resumen

BEAT Duba Göz es un modelo de detección de objetos derivado de YOLO11s (`yolo11s.pt`, preentrenado en COCO) y ajustado finamente para detectar boyas (dubas) en cinco clases de color: `orange_buoy`, `yellow_buoy`, `red_buoy`, `green_buoy` y `black_buoy`. Lo publica el usuario ayberj como parte de la participación del equipo BEAT en el T3 Gemstone Challenge, orientado a ejecutar inferencia en el SoC Texas Instruments AM67A (plataforma T3 Gemstone O1) mediante el compilador TIDL.

El repositorio no distribuye pesos en formato PyTorch, sino un grafo ONNX con salida de cabeza cruda (niveles P3/P4/P5, opset 17, entrada 1×3×384×640 en RGB con valores 0-1) y dos compilaciones cuantizadas a 8 bits para TIDL (versiones de herramientas 11.00.08.00 y 11.00.00.00). La decodificación de cajas (DFL) y el NMS quedan fuera del grafo, de modo que el consumidor debe implementarlos.

Es relevante como ejemplo de flujo completo de despliegue edge: modelo de detección pequeño, exportación a ONNX y compilación con TIDL para aceleración NPU en hardware embebido. Su alcance es muy específico (detección de boyas en un entorno de competición), con un dataset pequeño y sintético, y no está pensado como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), detector de una etapa con cabeza P3/P4/P5 |
| Parametros totales | no disponible (el repositorio no declara el recuento; YOLO11s de Ultralytics ronda los 9,4 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 1×3×384×640) |
| Tipos de cuantizacion | FP32 en ONNX; INT8 compilado con TIDL (dos versiones de herramientas) |
| Idiomas soportados | no aplica (visión); la model card está en turco (`language: tr`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (opset 17) y artefactos TIDL compilados para AM67A |

## Arquitectura y entrenamiento

El modelo parte de `yolo11s.pt` de Ultralytics entrenado en COCO y se ajusta finamente para la tarea de detección de boyas. La entrada es una imagen RGB de 384×640 normalizada a 0-1, y la salida son las cabezas crudas en tres escalas (P3/P4/P5). La decodificación DFL y el NMS no están incluidos en el grafo ONNX, por lo que deben aplicarse en el código de postprocesado.

El conjunto de entrenamiento combina imágenes sintéticas de boyas generadas en Blender y fotogramas extraídos de un vídeo de recorrido. No se declaran el número de imágenes, el número de épocas ni si hubo aumentos de datos o técnicas de regularización. Tampoco se indica el uso de RLHF/DPO, algo que no aplica a un detector. La innovación técnica relevante es el pipeline de compilación a TIDL para ejecutar en la NPU del AM67A, con dos artefactos separados para dos versiones de herramientas (11.00.08.00 y 11.00.00.00), que no son intercambiables en tiempo de ejecución.

## Capacidades

- Detección de objetos en imagen con cinco clases de boyas: `orange_buoy`, `yellow_buoy`, `red_buoy`, `green_buoy` y `black_buoy`.
- Salida de cajas crudas en tres escalas (P3/P4/P5) lista para decodificación DFL y NMS en postprocesado.
- Inferencia en hardware edge mediante NPU TIDL sobre AM67A, con pesos cuantizados a 8 bits.
- Exportación a ONNX (opset 17) para integración en pipelines de inferencia estándar.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, código ni matemáticas.
- No tiene capacidades multilingües ni de visión-lenguaje: es un detector puro.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Detección de boyas en embarcaciones autónomas de competición: el modelo identifica y clasifica por color las boyas del recorrido a 384×640, adecuado para navegación por waypoints en el T3 Gemstone Challenge.
- Navegación asistida en pequeñas embarcaciones: integrado en un sistema de visión a bordo con AM67A, permite localizar balizas y marcar rumbos sin depender de conexión a la nube.
- Monitorización de campos de boyas o canales balizados: el detector puede procesar fotogramas de vídeo para inventariar y clasificar boyas por color en tiempo real sobre hardware embebido.
- Sistemas de seguridad marítima de bajo coste: al ejecutarse en NPU con cuantización INT8, es viable en dispositivos de pocos vatios para alertar de boyas en la trayectoria.
- Prototipado de pipelines edge con TIDL: sirve como referencia reproducible (ONNX + artefactos TIDL + scripts en el repositorio del equipo) para compilar y desplegar detectores YOLO en AM67A.
- Investigación en detección con datos sintéticos: el modelo documenta el uso de imágenes generadas en Blender combinadas con vídeo real, útil como caso de estudio de dominio sintético a real en visión embebida.
- Automatización de tareas de inspección en entornos acuáticos controlados: con postprocesado DFL y NMS propio, puede adaptarse a conteo de boyas por color en vídeo grabado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas como mAP, precisión/recall por clase ni latencia medida en AM67A; únicamente señala que el rendimiento es bajo en boyas reales tumbadas y en boyas pequeñas lejanas.

## Requisitos de hardware

- VRAM estimada: no aplica en el destino (inferencia en NPU del AM67A); en GPU, un YOLO11s a 384×640 en FP32 requiere aproximadamente 1-2 GB de VRAM, estimación orientativa no confirmada en la ficha.
- GPU recomendadas: no se especifican; el destino declarado es el SoC TI AM67A con acelerador TIDL.
- Compatibilidad con GPU de consumo: sí, un detector de este tamaño cabe en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superiores), aunque no es el objetivo del repositorio.
- Opciones de despliegue: runtime TIDL en AM67A (artefactos `tidl_11_00_08_00` y `tidl_11_00_00_00`), ONNX Runtime u otros runtimes ONNX para el grafo `model.onnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector.
- Latencia y throughput: no disponibles; no se publican mediciones en AM67A ni en GPU.
- Nota de despliegue: los dos artefactos TIDL son mutuamente excluyentes; hay que elegir el correspondiente a la versión de herramientas del entorno de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEAT Duba Göz (YOLO11s fine-tuned) | no disponible | 384×640 RGB | Detección de boyas (5 clases) | AGPL-3.0 | Hugging Face (ONNX + TIDL) |
| Ultralytics YOLO11s (COCO) | ~9,4 M (dato externo, no confirmado en la ficha) | entrada configurable | Detección genérica (80 clases COCO) | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLOv8s (Ultralytics) | ~11,2 M (dato externo, no confirmado en la ficha) | entrada configurable | Detección genérica | AGPL-3.0 | Ultralytics / Hugging Face |

La comparativa se limita a la familia YOLO de Ultralytics porque la ficha no aporta datos de modelos específicos de detección de boyas. No hay métricas publicadas para comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- Rendimiento bajo documentado en boyas reales tumbadas y en boyas pequeñas situadas a distancia.
- Entrenamiento con datos mayoritariamente sintéticos (Blender) y fotogramas de un único vídeo de recorrido; riesgo de sobreajuste al dominio y de generalización pobre a otras condiciones de luz, mar o cámaras.
- La decodificación DFL y el NMS no están en el grafo: un postprocesado incorrecto degrada las detecciones.
- Los dos artefactos TIDL no son intercambiables entre versiones de herramientas; un error de selección impide la carga.
- Licencia AGPL-3.0 heredada de Ultralytics YOLO11: uso comercial sujeto a obligaciones de copyleft; revisar compatibilidad antes de integrar en productos propietarios.
- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento declarado ni métricas de validación.
- No es un modelo de propósito general: no genera texto, no razona y no soporta otras tareas de visión.
- Sesgos por clase: el equilibrio del dataset entre los cinco colores de boya no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ayberj/beat-duba-goz
- Repositorio del equipo BEAT (código, exportación y compilación): https://github.com/klashain/challenge-01/tree/main/takimlar/beat
- Ultralytics (modelo base y licencia): https://github.com/ultralytics/ultralytics

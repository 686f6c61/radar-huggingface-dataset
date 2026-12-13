# Blaize-AI/YOLO11s_COCO

## Resumen

YOLO11s_COCO es una adaptación del detector de objetos YOLO11s de Ultralytics, optimizada por Blaize-AI para su despliegue sobre aceleradores de IA Blaize Xplorer mediante el SDK Picasso. No se trata de un modelo de lenguaje, sino de un modelo de visión por computador para detección de objetos, entrenado sobre el dataset COCO 2017 y exportado en formato propietario `.bm` compatible con el hardware GSP (Graph Streaming Processor) de Blaize.

La relevancia de este repositorio reside en que empaqueta la misma arquitectura YOLO11s en cuatro variantes de cuantización y resolución de entrada (AMP, INT8 y BF16 según la model card), lo que permite ajustar el equilibrio entre precisión y velocidad de inferencia en entornos de borde. El tamaño del repositorio es de 0,1 GB, coherente con un modelo pequeño de detección.

El modelo no incluye pesos en formatos estándar como safetensors o GGUF, sino artefactos binarios para el SDK Picasso, por lo que su uso está restringido al ecosistema hardware de Blaize. La licencia declarada es AGPL-3.0, heredada del modelo original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector de objetos, familia YOLO11) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | AMP (mezcla INT8/BF16), INT8, BF16 |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.bm` (Blaize model, propietario del SDK Picasso) |

Resoluciones de entrada disponibles en el repositorio:

| Variante | Cuantizacion | Resolucion (W×H) | Fichero |
|---|---|---|---|
| YOLO11s_COCO_amp_416_256 | AMP | 416×256 | `YOLO11s_COCO_amp_416_256.bm` |
| YOLO11s_COCO_amp_416_416 | AMP | 416×416 | `YOLO11s_COCO_amp_416_416.bm` |
| YOLO11s_COCO_amp_640_384 | AMP | 640×384 | `YOLO11s_COCO_amp_640_384.bm` |
| YOLO11s_COCO_amp_640_640 | AMP | 640×640 | `YOLO11s_COCO_amp_640_640.bm` |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO11s, la variante "small" de la familia YOLO11 de Ultralytics, un detector de objetos de una sola etapa basado en redes convolucionales con cuello de botella y cabezas de detección. La model card no detalla la composición interna de la red, el número de parámetros ni innovaciones específicas de atención; únicamente identifica el framework original (PyTorch), la versión (11.0) y la fuente (repositorio de Ultralytics).

El entrenamiento se realizó sobre COCO 2017 (licencia CC-BY-4.0), el conjunto de referencia para detección de objetos con 80 categorías. Blaize no ha modificado el código fuente del modelo, según declara, sino que ha realizado optimizaciones específicas de hardware para que el modelo sea compatible con sus aceleradores GSP. No se especifican en la información disponible el número de tokens (no aplica), épocas, técnicas de aumento de datos ni si hubo ajuste fino adicional tras la conversión.

## Capacidades

- Detección de objetos en imágenes sobre las 80 categorías de COCO 2017.
- Inferencia optimizada para aceleradores Blaize Xplorer con el SDK Picasso.
- Cuatro configuraciones de resolución de entrada (416×256, 416×416, 640×384, 640×640) para adaptar el coste computacional.
- Tres esquemas de cuantización (AMP, INT8, BF16) que permiten priorizar velocidad o precisión.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente visual.
- No dispone de capacidades multilingües ni de procesamiento de audio.

## Casos de uso

- Detección de objetos en tiempo real en dispositivos de borde: el modelo está optimizado para el acelerador Blaize Xplorer, lo que permite ejecutar inferencia de baja latencia en cámaras o gateways sin depender de la nube.
- Videovigilancia y analítica de escenas: con la variante 640×640 se obtiene la mayor resolución de entrada para detectar objetos pequeños en flujos de vídeo, mientras que 416×256 reduce el coste por fotograma en despliegues de muchos canales.
- Automoción y robótica embebida: la cuantización INT8 y las resoluciones reducidas encajan en presupuestos de potencia estrictos típicos de sistemas embebidos con acelerador GSP.
- Inspección industrial: detección de defectos o presencia de piezas en líneas de producción usando la variante BF16 cuando se requiere mayor precisión numérica.
- Análisis de imágenes en el borde para ciudades inteligentes: conteo de vehículos o peatones en cámaras urbanas con procesamiento local y sin enviar vídeo a servidores.
- Prototipado con el SDK Picasso: el comando `blaize-modeltool info` permite inspeccionar los artefactos `.bm`, útil para validar pipelines de despliegue antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de mAP, latencia ni throughput para ninguna de las variantes.

## Requisitos de hardware

- Hardware objetivo: acelerador Blaize Xplorer (arquitectura GSP). El modelo no está pensado para ejecutarse en GPU convencionales.
- VRAM estimada: no disponible; el modelo se ejecuta sobre memoria del acelerador, no sobre VRAM de GPU.
- GPU recomendadas: no aplica; no se documenta soporte para A100, H100, RTX 4090 ni otras GPU.
- Compatibilidad con GPU de consumo: no disponible; los artefactos `.bm` son propietarios y no se distribuyen pesos en safetensors ni GGUF.
- Opciones de despliegue: SDK Picasso de Blaize y la utilidad `blaize-modeltool`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| YOLO11s_COCO (Blaize-AI) | no disponible | no aplica | `.bm` | AGPL-3.0 | Blaize Xplorer (GSP) |
| YOLO11s (Ultralytics, original) | no disponible en esta ficha | no aplica | PyTorch, ONNX, etc. | AGPL-3.0 / licencia enterprise | GPU, CPU, edge |
| YOLOv8s (Ultralytics) | no disponible en esta ficha | no aplica | PyTorch, ONNX, etc. | AGPL-3.0 / licencia enterprise | GPU, CPU, edge |

La comparación se limita a la familia YOLO por categoría de tarea; no se dispone de datos de rendimiento para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- El modelo solo es utilizable con hardware Blaize Xplorer y el SDK Picasso; no hay pesos en formatos estándar para inferencia en GPU o CPU convencionales.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso en red y puede requerir licencia comercial de Ultralytics para determinados despliegues.
- Blaize declara explícitamente que no revisa, aprueba ni respalda el modelo original, y no ofrece garantías sobre el contenido de terceros.
- No se documentan sesgos del dataset COCO 2017 ni limitaciones de dominio; como todo detector entrenado en COCO, su precisión puede degradarse fuera de las 80 categorías y en condiciones de iluminación u oclusión no representadas.
- Riesgo de falsos positivos y negativos inherente a la detección de objetos; no se aportan métricas de mAP para evaluar la magnitud.
- No se especifican requisitos de versión del SDK Picasso ni del firmware del acelerador, lo que puede complicar la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Blaize-AI/YOLO11s_COCO
- Modelo original (Ultralytics): https://www.github.com/ultralytics/ultralytics
- Dataset COCO: https://cocodataset.org
- Blaize: https://www.blaize.com

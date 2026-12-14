# Blaize-AI/YOLO11x_COCO

## Resumen

YOLO11x_COCO es una compilación del detector de objetos YOLO11x de Ultralytics, entrenado sobre el conjunto de datos COCO 2017 y optimizado por Blaize-AI para ejecutarse sobre aceleradores de IA Blaize Xplorer mediante el SDK Picasso. No se trata de un modelo de lenguaje, sino de una red convolucional de detección de objetos en una sola etapa, empaquetada en formato binario propietario (`.bm`) para el procesador de flujo de grafos (GSP) de Blaize.

El modelo original YOLO11x es la variante "extra large" de la familia YOLO11, publicada por Ultralytics bajo licencia AGPL-3.0 (o licencia enterprise alternativa). Blaize ha realizado únicamente optimizaciones específicas de hardware para hacer compatible el modelo con sus aceleradores, sin modificar el código fuente original, según declara en su model card.

Su relevancia es acotada: está pensado exclusivamente para despliegues de inferencia en el borde (edge) sobre hardware Blaize. No es utilizable con frameworks estándar como PyTorch, ONNX Runtime o TensorRT, y el repositorio no incluye pesos en safetensors ni GGUF, sino artefactos binarios para el SDK Picasso. El repositorio ocupa 0,2 GB y ofrece dos variantes de resolución de entrada (416×416 y 640×640) con cuantización AMP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de detección de objetos en una etapa (YOLO11, variante extra large) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | INT8, BF16 y AMP (mezcla de INT8 y BF16) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | AGPL-3.0 (modelo original: AGPL-3.0-only o LicenseRef-Ultralytics-Enterprise-License) |
| Formato de pesos | `.bm` (binario propietario para Blaize Picasso SDK) |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO11x, un detector de objetos en una sola etapa basado en una red troncal convolucional con módulos de agregación de características y cabeceras de detección ancladas, tal como se distribuye en el repositorio de Ultralytics (versión 11.0). El modelo fue entrenado originalmente sobre COCO 2017 (licencia CC-BY-4.0), un dataset de 80 categorías de objetos comunes.

Blaize no ha reentrenado el modelo: ha aplicado optimizaciones específicas de hardware para el GSP, que emplea una arquitectura basada en grafos orientada a eficiencia energética y baja latencia en inferencia en el borde. El repositorio incluye variantes con cuantización INT8 (escalado de punto fijo, menor tamaño y mayor velocidad), BF16 (mayor precisión) y AMP (combinación de ambas para equilibrar precisión y velocidad). No se documentan detalles sobre número de tokens, composición del dataset más allá de COCO 2017, ni procesos de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Detección de objetos en imágenes para las 80 clases de COCO 2017.
- Localización mediante cajas delimitadoras (bounding boxes) con etiqueta de clase.
- Inferencia optimizada para aceleradores Blaize Xplorer con el SDK Picasso.
- Dos resoluciones de entrada: 416×416 y 640×640 píxeles.
- Tres modos de cuantización (INT8, BF16, AMP) para ajustar precisión frente a velocidad.
- Inspección de metadatos del modelo mediante la utilidad `blaize-modeltool`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Visión artificial en el borde sobre hardware Blaize: despliegue del detector en aceleradores Xplorer para tareas de conteo o localización de objetos en tiempo real, aprovechando la arquitectura GSP orientada a baja latencia y eficiencia energética.
- Videovigilancia y análisis de escenas: detección de personas, vehículos y objetos en flujos de vídeo, con la variante 640×640 cuando se requiere mayor precisión y la 416×416 cuando prima la velocidad.
- Automatización industrial: inspección visual de líneas de producción para detectar piezas o defectos dentro de las clases de COCO, sobre equipos con acelerador Blaize.
- Robótica y sistemas embebidos: percepción de objetos para navegación o manipulación en dispositivos con recursos limitados, gracias a las variantes cuantizadas en INT8.
- Logística y retail: conteo y localización de productos o vehículos en almacenes y aparcamientos mediante inferencia local sin dependencia de la nube.
- Prototipado con SDK Picasso: validación de pipelines de despliegue usando `blaize-modeltool` para inspeccionar el modelo antes de integrarlo en una aplicación mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Requiere un acelerador de IA Blaize Xplorer; no está pensado para ejecutarse en GPU convencionales.
- SDK Blaize Picasso instalado y configurado para cargar los ficheros `.bm`.
- VRAM estimada: no aplica; el modelo se ejecuta sobre el GSP del acelerador Blaize.
- GPU recomendadas: no aplica (no es compatible con CUDA, ROCm ni Metal de forma nativa).
- Compatibilidad con GPU de consumo: no disponible; el artefacto está atado al hardware Blaize.
- Opciones de despliegue: Blaize Picasso SDK y la utilidad `blaize-modeltool`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11x_COCO (Blaize) | no disponible | no aplica | Detección de objetos COCO | AGPL-3.0 | Solo hardware Blaize (.bm) |
| YOLO11x (Ultralytics original) | no disponible | no aplica | Detección de objetos COCO | AGPL-3.0 / enterprise | PyTorch, ampliamente disponible |
| YOLOv8x (Ultralytics) | no disponible | no aplica | Detección de objetos COCO | AGPL-3.0 / enterprise | PyTorch, ONNX, ampliamente disponible |
| RT-DETR (Peking University / Baidu) | no disponible | no aplica | Detección de objetos COCO | Apache-2.0 (según variante) | PyTorch, disponible |

La comparación se limita a la categoría de detectores de objetos; no hay datos de rendimiento publicados para la variante Blaize que permitan contrastar precisión o velocidad frente a las alternativas.

## Limitaciones y advertencias

- Solo se ejecuta sobre aceleradores Blaize Xplorer con el SDK Picasso; no es portable a otros entornos sin reconversión.
- Los pesos están en formato binario propietario `.bm`, no en safetensors, GGUF ni ONNX.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede exigir la publicación del código fuente derivado; existe una licencia enterprise alternativa de Ultralytics para el modelo original.
- Limitado a las 80 clases de COCO 2017; no detecta categorías fuera de ese conjunto.
- Riesgo de falsos positivos y negativos inherente a los detectores de una etapa, especialmente en objetos pequeños u ocluidos.
- La cuantización INT8 puede degradar la precisión respecto a BF16; conviene validar la variante elegida en el caso de uso concreto.
- Blaize declara no haber modificado el código fuente y no ofrece garantías sobre el modelo de terceros ni sobre posibles infracciones de propiedad intelectual.
- No dispone de información sobre sesgos específicos más allá de los heredados del dataset COCO.
- El repositorio no incluye documentación sobre latencia, throughput ni precisión medida en el hardware Blaize.

## Enlaces

- Hugging Face: https://huggingface.co/Blaize-AI/YOLO11x_COCO
- Repositorio original de Ultralytics: https://www.github.com/ultralytics/ultralytics
- Dataset COCO: https://cocodataset.org
- Sitio de Blaize: https://www.blaize.com

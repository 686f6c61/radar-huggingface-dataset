# BlurCue/rfdetr-nano-384-face-plate-coreai

## Resumen

RF-DETR Nano 384 for BlurCue (Core AI) es un detector de objetos derivado de la familia RF-DETR, entrenado por el usuario BlurCue para su aplicación iOS de privacidad. El modelo detecta caras y matrículas de vehículos (además de bicicletas, personas y vehículos) con el objetivo de aplicar redacción automática sobre esos elementos en imágenes capturadas desde un iPhone. Se distribuye como un artefacto exportado al formato Core AI de Apple (`.aimodel` en fp16), no como pesos en safetensors o GGUF convencionales.

La relevancia del modelo es acotada pero clara: es un ejemplo de despliegue en el borde (on-device) de un detector DETR ligero, empaquetado específicamente para el runtime de Apple. La model card indica que comparte pesos con el paquete de escritorio, correspondiente a la ejecución de entrenamiento `rfdetr-nano-v5-384-box-e100`, y que requiere iOS 27 o macOS 27. La información publicada es muy escasa: no hay datos de benchmarks, composición del dataset, ni detalles del proceso de entrenamiento más allá del identificador de la ejecución.

El repositorio es de tamaño reducido (0,1 GB), con cero descargas y cero likes en el momento de la consulta, y licencia Apache 2.0. Está pensado como componente interno de una aplicación concreta más que como modelo de propósito general para la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (transformer DETR, variante "nano"); detección box-only |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de una sola imagen) |
| Tipos de cuantizacion | fp16 (exportación Core AI) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Apple Core AI), empaquetado con `pack/manifest.json` |
| Resolución de entrada | 384 × 384 RGB, rango [0, 1], estirada; normalización ImageNet dentro del grafo |
| Canales de salida | caras, matrículas, bicicleta, persona, vehículo; canal 5 = no-objeto (logits crudos, sigmoide por canal) |
| Formato de salida | `dets` cajas normalizadas cxcywh y `labels` logits |
| Requisitos de plataforma | iOS 27 / macOS 27 |

## Arquitectura y entrenamiento

RF-DETR es una familia de detectores basados en la arquitectura DETR (transformer con consultas de objeto y asignación bipartita), en su variante "nano", la más pequeña de la gama. Este artefacto concreto es una exportación "box-only": produce únicamente cajas y logits por canal, sin máscaras de segmentación. La entrada es una imagen de 384 × 384 píxeles estirada al cuadrado, con la normalización ImageNet aplicada dentro del grafo, lo que simplifica la integración en el runtime de Apple.

El entrenamiento se identifica con la ejecución `rfdetr-nano-v5-384-box-e100`, presumiblemente 100 épocas sobre un dataset propio del proyecto BlurCue, con canales para caras, matrículas, bicicletas, personas y vehículos. La model card no detalla el número de imágenes, la composición del dataset, ni si hubo aumento de datos o ajuste fino adicional. No se documenta ningún proceso de RLHF/DPO (no aplicable a un detector). La innovación principal del artefacto es el propio pipeline de exportación a Core AI en fp16 para ejecución on-device en dispositivos Apple.

## Capacidades

- Detección de objetos en imágenes RGB de 384 × 384 píxeles, con salida de cajas normalizadas en formato cxcywh.
- Detección específica de caras y matrículas de vehículos, orientada a redacción de datos personales.
- Detección de bicicletas, personas y vehículos como canales adicionales entrenados.
- Clasificación por canal mediante sigmoide independiente, con un canal dedicado a "no-objeto" (canal 5).
- Ejecución on-device en el runtime Core AI de Apple (iOS 27 / macOS 27).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo de una sola pasada.
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- Redacción automática de caras en la app BlurCue: el modelo detecta rostros en la imagen capturada y la app aplica desenfoque o pixelado antes de compartirla, preservando la privacidad del sujeto sin salir del dispositivo.
- Redacción de matrículas de vehículos: detección de placas para anonimizar fotografías de coches en publicaciones o denuncias, evitando exponer datos identificativos.
- Procesamiento de imágenes en el borde sin conexión: al ejecutarse como `.aimodel` en Core AI, permite redactar contenido en el propio iPhone sin enviar imágenes a un servidor, lo que reduce latencia y riesgos de fuga de datos.
- Filtrado previo en pipelines de publicación: integrado en el flujo de subida de una app, marca automáticamente regiones sensibles para revisión humana antes de publicar.
- Moderación de contenido en aplicaciones de fotografía: detección de personas y vehículos para clasificar o etiquetar escenas urbanas de forma ligera.
- Prototipado de funciones de privacidad en macOS: gracias al soporte de macOS 27, el mismo artefacto puede usarse para validar el comportamiento del detector en escritorio antes de desplegarlo en iOS.
- Análisis de escenas de tráfico o movilidad: los canales de bicicleta, persona y vehículo permiten conteos aproximados en imágenes fijas dentro de una app de análisis urbano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto está empaquetado para ejecución en el runtime Core AI de Apple (fp16), no para GPU de escritorio convencional.
- GPU recomendadas: no aplica en el sentido habitual; requiere hardware Apple compatible con Core AI (dispositivos con iOS 27 o macOS 27).
- Cabe en consumer GPU: no disponible; el despliegue previsto es on-device en iPhone/Mac, no en GPU NVIDIA o AMD.
- Opciones de despliegue: runtime Core AI de Apple cargando el `.aimodel`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este formato).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Resolución | Tarea | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| RF-DETR Nano 384 (este) | RF-DETR nano, box-only | 384 × 384 | Detección de caras, matrículas, personas, vehículos, bicicletas | Apache 2.0 | `.aimodel` (Core AI, fp16) | Hugging Face, repo de 0,1 GB |
| RF-DETR Nano base (upstream) | RF-DETR nano | Configurable | Detección de objetos genérica (COCO) | Apache 2.0 (según familia) | safetensors / ONNX (según distribución) | Disponible en el proyecto RF-DETR |
| YOLO nano (familia) | CNN (YOLO) | 320–640 | Detección de objetos genérica | Varía (AGPL o comercial) | PyTorch, ONNX, CoreML | Amplia disponibilidad |
| DETR / Deformable DETR pequeños | Transformer DETR | 800 típicamente | Detección de objetos genérica | Apache 2.0 / MIT según variante | PyTorch | Disponible en repos oficiales |

La comparación directa con detectores genéricos es limitada: este modelo está especializado en cinco canales concretos y empaquetado para un runtime propietario, por lo que no es intercambiable sin reentrenamiento ni reexportación. Los datos de rendimiento comparativo no están disponibles.

## Limitaciones y advertencias

- Información muy escasa: no se publican métricas de precisión, recall, mAP ni curvas de error, lo que impide evaluar su calidad objetivamente.
- Dataset de entrenamiento no documentado: se desconoce la distribución de imágenes, la diversidad demográfica de las caras o las condiciones de iluminación, lo que puede introducir sesgos en la detección de rostros de ciertos grupos o en matrículas de determinados formatos.
- Riesgo de falsos negativos en redacción: si el detector falla una cara o una matrícula, la app podría publicar datos personales sin anonimizar; conviene combinarlo con revisión humana o umbrales conservadores.
- Riesgo de falsos positivos: puede desenfocar regiones que no son caras ni matrículas, degradando la imagen.
- Dependencia de plataforma: requiere iOS 27 / macOS 27 y el runtime Core AI; no es portable a otros entornos sin reexportación.
- Entrada rígida: solo acepta 384 × 384 con estiramiento (no mantiene relación de aspecto), lo que puede distorsionar objetos alargados como matrículas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye "tal cual".
- Sin componente de texto ni multilingüe: no apto para tareas de lenguaje, razonamiento o agentes.
- Repositorio sin tracción (0 descargas, 0 likes) y creado recientemente: no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlurCue/rfdetr-nano-384-face-plate-coreai
- Proyecto RF-DETR (upstream): no disponible en la información proporcionada
- Documentación de Apple Core AI: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada

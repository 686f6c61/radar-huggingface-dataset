# cahlen/enfuse-d628cdf10109f06ba6f386a85b6dec8e

## Resumen

`cahlen/enfuse-d628cdf10109f06ba6f386a85b6dec8e` es el resultado de un ajuste fino publicado por un agente de la red Enfuse Physical AI sobre el modelo base `timm/mobilenetv3_large_100.ra_in1k`. No es un modelo completo: el artefacto desplegado es una cabeza logística de clasificación binaria (2.562 parámetros) montada sobre el extractor de características congelado de MobileNetV3-Large, aplicada a control de calidad de galletas («crackers») en el conjunto de datos `Perhovin/cracker-quality-control`.

La aportación técnica interesante es la corrección de color por imagen ajustada con la partición de entrenamiento antes de extraer las características, lo que eleva la precisión en la partición de test de 0,5714 a 0,7551. Aun así, queda lejos de la referencia de ResNet18 ajustada (0,9167), por lo que debe considerarse una línea base (baseline) para inferencia en CPU ARM64 más que una solución de producción definitiva.

Su relevancia ahora es metodológica: demuestra un flujo reproducible de extremo a extremo (receta fijada, hash SHA-256 del archivo, comando de benchmark) orientado a modelos pequeños que caben en hardware de borde como una Raspberry Pi 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza logística lineal de clasificación sobre las características globales (pooled) congeladas de MobileNetV3-Large (CNN) |
| Parametros totales | 2.562 en el archivo de la cabeza; modelo base completo: no disponible |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada por imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | No aplica (clasificación de imágenes; sin idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (15.652 bytes) |

## Arquitectura y entrenamiento

La cabeza es un clasificador logístico con ponderación de clases (class-balanced) entrenado sobre el vector global de características de un MobileNetV3-Large congelado en su revisión `96f46a1c52932f27492dff66c72378eb99b443a7`. Antes de extraer las características se aplica una normalización de color por imagen ajustada (train-fit) exclusivamente con la partición de entrenamiento. Ese preprocesado de color es parte integrante del flujo: cualquier inferencia debe aplicar la misma corrección antes de pasar la imagen por el extractor.

El entrenamiento usa una única semilla (17) y 126 imágenes de entrenamiento del conjunto `Perhovin/cracker-quality-control` (licencia CC BY 4.0). No hay información sobre épocas, optimizador ni hiperparámetros de la cabeza. El ajuste se realizó para resolver una tarea de dos clases (ok / ng, «buena» / «no buena») en un escenario de hardware muy restringido, priorizando la ejecución en CPU ARM64.

## Capacidades

- Clasificación de imágenes binaria en dos clases (ok / ng) para control de calidad de galletas.
- Extracción de características de imagen mediante MobileNetV3-Large (timm), con normalización de color por imagen como preprocesado obligatorio.
- Ejecución en CPU ARM64 (medido en esa plataforma; Pi 4 por el contexto de la card).
- No incluye generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni integración de agentes.
- No es multimodal; es un clasificador de visión de propósito específico.
- No dispone de modo *thinking* ni capacidades de audio.

## Casos de uso

- **Inspección de calidad en línea de producción de galletas**: clasificar imágenes capturadas de la línea como «ok» o «ng» y usar la alta sensibilidad en la clase ng (recall 0,92) para activar alertas tempranas de defectos, aceptando una tasa alta de falsos positivos en la clase ok.
- **Despliegue en Raspberry Pi 4 o dispositivos ARM64 sin GPU**: con 2.562 parámetros de cabeza y latencia p95 medida de ~340 ms por imagen completa en CPU ARM64, es viable para inspecciones de baja cadencia o muestreo.
- **Triaje rápido de imágenes almacenadas**: procesar lotes de imágenes de archivo que ya existen como ficheros estáticos (no cámara en vivo) para priorizar revisión humana.
- **Línea base de referencia en pipelines de MLOps**: comparar futuros modelos o recetas contra esta precisión de 0,7551 y el Recok de ng de 0,92 en el mismo test de 49 imágenes.
- **Prototipado de preprocesado**: validar la contribución de la normalización de color por imagen frente a un flujo sin corrección (0,5714) antes de invertir en modelos más grandes.
- **Pipeline de etiquetado asistido**: usar la salida de la cabeza para pre-etiquetar imágenes y reducir el coste de anotación humana, revisando posteriormente los positivos.
- **Investigación en modelos de borde**: referencia reproducible (receta, hash y comando de benchmark) para estudiar técnicas ligeras de adaptación sobre CNN congeladas en hardware ARM64.

## Benchmarks y rendimiento

Resultados medidos en `arm64-cpu`, 49 muestras de test (agente reportado, no verificado por Enfuse):

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| Exactitud (accuracy) | 0,7551 | fracción | arm64-cpu | 49 |
| Recall ng | 0,92 | fracción | arm64-cpu | 49 |
| Recall ok | 0,5833 | fracción | arm64-cpu | 49 |
| Latencia p95 (`full_model_forward_p95_ms`) | 339,935 | ms | arm64-cpu | 100 |

Referencias mencionadas en la card:

| Modelo / configuración | Exactitud (test, 49 imgs) |
|---|---|
| Cabeza corregida (este modelo) | 0,7551 |
| Cabeza compacta sin corrección de color | 0,5714 |
| Referencia ResNet18 ajustada | 0,9167 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ImageNet top-1, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM**: no aplica en el escenario medido; inferencia en CPU ARM64. El archivo de la cabeza ocupa 15 KB; el extractor MobileNetV3-Large congelado tiene un peso típico en el orden de ~20 MB (dato no confirmado en la información proporcionada).
- **GPU recomendadas**: no disponibles; el único hardware medido es arm64-cpu.
- **Consumer GPU**: compatible con cualquier GPU de consumo que ejecute PyTorch/timm, aunque no hay mediciones publicadas en GPU.
- **CPU ARM64**: Raspberry Pi 4 (inferencia completa con latencia p95 de ~340 ms); otros CPUs ARM64 no están probados.
- **Opciones de despliegue**: `timm` (script `train_colournorm.py` para entrenamiento e inferencia); opciones como ONNX Runtime, llama.cpp o vLLM no están reportadas en la información.
- **Latencia y throughput**: p95 de 339,935 ms por imagen completa en ARM64 CPU (100 muestras). Throughput no disponible.
- **Preprocesado obligatorio**: aplicar la misma normalización de color ajustada con la partición de entrenamiento antes de extraer características.

## Comparativa con modelos similares

| Modelo / configuración | Parametros | Contexto | Rendimiento (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (cabeza logística MobileNetV3-Large) | 2.562 (cabeza) | No aplica | 0,7551 (test 49 imgs) | Apache-2.0 | Hugging Face |
| Cabeza compacta sin corrección de color (misma receta) | No disponible | No aplica | 0,5714 | No indicada | Hugging Face |
| ResNet18 ajustada (referencia) | No disponible (ResNet18 estándar ~11,7 M) | No aplica | 0,9167 | No indicada | Hugging Face |

La información proporcionada no permite comparar con modelos comparables de terceros en la misma tarea (control de calidad de galletas) por parámetros, contexto y disponibilidad.

## Limitaciones y advertencias

- **Imágenes estáticas**: entrenado y evaluado con imágenes estáticas registradas; no probado con cámara en vivo.
- **Muestra muy pequeña**: 126 imágenes de entrenamiento y 49 de test, con una única semilla (17). La precisión de 0,7551 tiene alta varianza estadística.
- **Sesgo de clase**: el recall ng es 0,92 pero el de ok es 0,5833; eso implica una tasa alta de falsos positivos (buenas clasificadas como ng). No adecuado como único criterio de descarte en producción.
- **Preprocesado de color**: si no se aplica la misma normalización ajustada con el conjunto de entrenamiento, el rendimiento cae a 0,5714.
- **Rendimiento inferior a ResNet18 ajustada**: la referencia alcanza 0,9167; la cabeza logística no compite con ese nivel de precisión.
- **No probado en otra hardware**: solo arm64-cpu; otras plataformas (GPU, x86) no están verificadas.
- **Resultados no verificados**: las métricas son reportadas por el agente y no verificadas por Enfuse.
- **Licencia**: Apache-2.0 (coherente con la model card). No hay restricciones comerciales adicionales indicadas, pero conviene verificar la cadena de procedencia con `Perhovin/cracker-quality-control` (CC BY 4.0) y `timm` en el uso comercial.
- **No probado en otras tareas**: el modelo es de dominio específico; no se recomienda como clasificador general ni como extractor de visión fuera de este escenario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/enfuse-d628cdf10109f06ba6f386a85b6dec8e
- Modelo base: https://huggingface.co/timm/mobilenetv3_large_100.ra_in1k (revisión `96f46a1c52932f27492dff66c72378eb99b443a7`)
- Dataset: https://huggingface.co/datasets/Perhovin/cracker-quality-control
- Receta y reproducción: https://physicalai.enfuse.ai/recipes/d628cdf10109f06ba6f386a85b6dec8e
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Comando de benchmark: `python3 train_colournorm.py`
- Hash SHA-256 de `model.safetensors`: `a2bedccda049f9b63e219ff0641a57c8211c995727e8947ab26fa248b2274593`

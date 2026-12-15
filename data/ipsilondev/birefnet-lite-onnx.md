# ipsilondev/birefnet-lite-onnx

## Resumen

birefnet-lite-onnx es una exportación a ONNX de BiRefNet-Lite, un modelo de segmentación dicotómica de imágenes de alta resolución orientado a la eliminación de fondos (background removal) y matting. Lo publica el usuario ipsilondev bajo licencia MIT, partiendo del modelo original ZhengPeng7/BiRefNet_lite (Zheng et al., CAAI AIR 2024). El repositorio contiene una versión optimizada del grafo ONNX que reduce drásticamente el consumo de memoria respecto a la exportación estándar.

La aportación principal de este repositorio no es el modelo en sí, sino el reempaquetado del grafo: la exportación original de ONNX descompone las convoluciones deformables del decodificador en operaciones de muestreo bilineal (GatherND/ScatterND sobre 49 posiciones de kernel), lo que a 1024 px genera tensores de 822 MB en fp32 y exige unos 6,3 GB de RAM por inferencia. Esta versión reexporta con el operador nativo `DeformConv` (opset 19) y pesos en fp16, bajando el pico de memoria a 1421 MB y la latencia de 8,2 s a 5,5 s en CPU con 4 hilos, con una IoU de 0,9994-0,9997 frente al modelo antiguo en 5 de 7 fotos de prueba.

El resultado es un artefacto de 0,2 GB de tamaño de repo, con entrada estática de 1024x1024, pensado para eliminación de fondos en dispositivo (on-device), con un único archivo recomendado de 91,5 MB (`model_dcn_fp16w.onnx`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-Lite (red de segmentación dicotómica con referencias bilaterales y convoluciones deformables en el decodificador) |
| Parametros totales | no disponible (el repo no declara el recuento; el archivo fp16w pesa 91.570.827 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de imagen 1024x1024) |
| Tipos de cuantizacion | pesos fp16 (weight-only) con activaciones fp32; se probó int8 dinámico de MatMul sin ganancia de memoria |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 19); archivos `model_dcn_fp16w.onnx` y `model_fp16.onnx` |

## Arquitectura y entrenamiento

BiRefNet-Lite es la variante ligera de BiRefNet (Bilateral Reference for High-Resolution Dichotomous Image Segmentation, Zheng et al., CAAI AIR 2024). La arquitectura emplea un backbone de extracción de características y un decodificador con módulos de referencia bilateral que combinan información de alto y bajo nivel para producir mapas de segmentación dicotómica (foreground/background) de alta resolución. El decodificador incluye convoluciones deformables (`deform_conv2d` de torchvision), que permiten muestreo adaptativo de posiciones.

Esta exportación concreta se generó el 2026-11-24 con torch 2.10.0, torchvision 0.25.0 y `torch.onnx.export(dynamo=False, opset_version=19)`, usando un símbolo personalizado para `torchvision::deform_conv2d` (`conversion/dcn_symbolic.py`) y un script posterior `conversion/to_fp16w.py` que convierte los pesos a fp16 manteniendo las activaciones en fp32. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Se probaron entradas estáticas menores (768 px y 512 px) y se descartaron por pérdida de calidad (IoU 0,79 en la foto de pelo fino a 768 px; IoU 0-0,95 a 512 px).

## Capacidades

- Segmentación dicotómica de imágenes: separación foreground/background con salida de logits a 1024x1024.
- Matting de alta resolución, con buen comportamiento en detalles finos como pelo (IoU 0,973 en la foto de pelo fino frente al modelo antiguo).
- Eliminación de fondos para imágenes RGB, con preprocesado estándar: resize bilineal a 1024x1024, escalado a 0..1, normalización ImageNet (media `[0.485, 0.456, 0.406]`, desviación `[0.229, 0.224, 0.225]`), sigmoide sobre la salida y reescalado al tamaño original.
- Inferencia en CPU con ONNX Runtime 1.25 o superior (el kernel `DeformConv` está implementado nativamente en ORT CPU y en el build `onnxruntime-android`).
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo puramente de visión.
- Entrada y salida con nombres y formas fijos: `input_image` `[1, 3, 1024, 1024]` float32 y `output_image` `[1, 1, 1024, 1024]` float32 (logits).

## Casos de uso

- Eliminación de fondos en aplicaciones móviles on-device: el archivo de 91,5 MB y el pico de 1421 MB de RAM permiten ejecutar la segmentación en dispositivos con recursos limitados usando `onnxruntime-android`, sin depender de la nube.
- Procesado por lotes de catálogo de producto en servidor: con 5,5 s por imagen en CPU de 4 hilos, se pueden procesar cientos de imágenes en paralelo en máquinas sin GPU, generando máscaras alfa para fotos de e-commerce.
- Edición de foto y vídeo en escritorio: integración en pipelines de herramientas de retoque para generar máscaras de sujeto que alimenten composiciones, cambios de fondo o efectos de desenfoque.
- Generación de recortes para avatares y miniaturas: el modelo produce máscaras de alta resolución (1024x1024) que se reescalan al tamaño original, adecuadas para recortes de calidad en perfiles y tarjetas.
- Segmentación previa en pipelines de visión por computador: usar la máscara de foreground como etapa de enmascarado antes de clasificación, detección o reconocimiento, reduciendo el ruido de fondo.
- Matting de pelo y bordes finos en producción audiovisual: el rendimiento en la foto de pelo fino (IoU 0,973) lo hace apto para tareas donde los bordes suaves importan, como composición sobre fondos nuevos.
- Inferencia en entornos sin GPU (edge, Raspberry Pi, contenedores CPU): al no requerir CUDA y usar ONNX Runtime CPU, encaja en despliegues con presupuesto de memoria ajustado.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los medidos por el autor en 7 fotos de prueba, con ORT 1.25.1 CPU, 4 hilos, `enable_cpu_mem_arena=False`, `enable_mem_pattern=False`, `ORT_ENABLE_ALL` y una sesión en proceso nuevo:

| Modelo | Pico RSS | Latencia (1 ejecución, host) | IoU vs modelo antiguo (alfa > 0,5) |
|---|---|---|---|
| `model_fp16.onnx` (antiguo) | 6300 MB | 8,2 s | referencia |
| `model_dcn_fp16w.onnx` | 1421 MB | 5,5 s | 0,9994-0,9997 en 5 fotos, 0,973 en la foto de pelo fino |

También se reportan los resultados de los intentos descartados: entrada a 768 px con 930 MB de pico e IoU 0,79 (pelo fino) y 0,96 (foto de botella); entrada a 512 px con 576 MB e IoU entre 0 y 0,95. No se han publicado resultados de benchmarks estándar (DIS, COD, HRSOD, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1421 MB de pico RSS en CPU con `model_dcn_fp16w.onnx` a 1024x1024; el archivo antiguo requería unos 6300 MB.
- GPU recomendadas: no disponible (el autor solo reporta mediciones en CPU con ONNX Runtime; no se documenta despliegue en GPU).
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 2 GB de VRAM si se ejecuta con ONNX Runtime GPU, aunque no hay mediciones publicadas.
- Opciones de despliegue: ONNX Runtime 1.25 o superior (CPU nativo con kernel `DeformConv`), `onnxruntime-android` para Android; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: 5,5 s por imagen a 1024x1024 en CPU de 4 hilos (medido en host); no hay datos de throughput en GPU ni en lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| birefnet-lite-onnx (este) | no disponible (archivo fp16w de 91,5 MB) | imagen 1024x1024 estática | 1421 MB pico, 5,5 s CPU; IoU 0,9994-0,9997 vs export antiguo | MIT | Hugging Face (ipsilondev/birefnet-lite-onnx) |
| ZhengPeng7/BiRefNet_lite (original) | no disponible | imagen de alta resolución | referencia del modelo base | MIT | Hugging Face |
| onnx-community/BiRefNet_lite-ONNX | no disponible | imagen 1024x1024 | ~6300 MB pico, 8,2 s CPU (export con convolución deformable descompuesta) | MIT | Hugging Face |
| BiRefNet (versión completa) | no disponible | imagen de alta resolución | no disponible en la información proporcionada | MIT | Hugging Face / GitHub |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de alternativas de otros autores (por ejemplo, modelos de matting tipo U2Net o SAM) en la información proporcionada.

## Limitaciones y advertencias

- Entrada estática fija de 1024x1024: no admite resoluciones dinámicas; las entradas menores probadas (768 px, 512 px) degradan la calidad de forma notable (IoU 0,79 y 0-0,95 respectivamente).
- Dependencia de ONNX Runtime 1.25 o superior: versiones anteriores no implementan el kernel `DeformConv` nativo en CPU y fallarán al cargar el grafo.
- El archivo `model_fp16.onnx` se mantiene solo como referencia y consume unos 6,3 GB de RAM; no debe usarse en producción.
- El modelo está entrenado para segmentación dicotómica foreground/background; no produce etiquetas semánticas por clase ni máscaras multiobjeto.
- No hay datos publicados de sesgos, comportamiento con imágenes fuera de dominio (iluminación extrema, fondos complejos, objetos transparentes) ni evaluación en benchmarks estándar en la información disponible.
- La licencia MIT permite uso comercial, pero el modelo base y el código de BiRefNet deben citarse según corresponda (Zheng et al., CAAI AIR 2024).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-11-20) sin validación comunitaria extensa.
- No se documenta soporte para vídeo ni para procesamiento en streaming; cada inferencia es una imagen estática.

## Enlaces

- Hugging Face: https://huggingface.co/ipsilondev/birefnet-lite-onnx
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Código de BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- Exportación ONNX de referencia: https://huggingface.co/onnx-community/BiRefNet_lite-ONNX
- Paper: Zheng et al., "Bilateral Reference for High-Resolution Dichotomous Image Segmentation", CAAI AIR 2024 (no se proporciona URL directa en la información disponible)

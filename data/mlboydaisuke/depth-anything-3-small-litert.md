# mlboydaisuke/Depth-Anything-3-Small-LiteRT

## Resumen

Depth Anything 3 Small LiteRT es una conversión on-device del modelo de estimación de profundidad monocular Depth Anything 3 en su variante Small, desarrollado originalmente por ByteDance-Seed y adaptado a LiteRT/TFLite por el usuario mlboydaisuke. El modelo convierte una única imagen RGB en un mapa de profundidad denso ejecutándose íntegramente en la GPU de dispositivos móviles mediante la API CompiledModel de LiteRT (delegado ML Drift), sin operaciones de fallback en CPU.

La relevancia de esta conversión radica en que reproduce con alta fidelidad (correlación de Pearson 0,99948 frente al pipeline oficial en PyTorch) el comportamiento del modelo original en un formato de 55 MB en FP16, adecuado para aplicaciones de realidad aumentada, fotografía computacional o robótica móvil. El checkpoint está optimizado para entrada en formato retrato 896×504 (relación ~9:16), que es el aspecto nativo que espera DA3.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv2 ViT-S con RoPE y cabeza de profundidad DPT/DualDPT |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 896×504) |
| Tipos de cuantizacion | FP16 |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite / LiteRT (GPU) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Depth Anything 3 Small: un backbone DINOv2 ViT-S con codificación posicional rotatoria (RoPE) y una cabeza de predicción de profundidad del tipo DPT/DualDPT. La entrada es un tensor `[1, 3, 896, 504]` en formato NCHW, normalizado con media y desviación estándar de ImageNet, y la salida es un mapa de profundidad de `[1, 1, 896, 504]`. El checkpoint está construido específicamente para relación de aspecto retrato ~9:16, ya que DA3 procesa las imágenes a su relación de aspecto nativa (redimensionando el lado mayor a 896, múltiplo de 14) en lugar de forzar un cuadrado con letterbox.

La conversión a LiteRT requirió múltiples reescrituras para eliminar operaciones no compatibles con la GPU móvil: fusión de QKV en tres proyecciones lineales separadas, plegado de LayerScale en `attn.proj` y `mlp.fc2`, horneado de la interpolación bicúbica de `pos_embed` como constante, sustitución de `ConvTranspose2d` por zero-stuff más `Conv2d`, y cambio de `align_corners=True` a `False` en la interpolación de la cabeza DPT. Este último cambio es la única reescritura no exacta y explica el residuo de ~0,05 % frente al modelo oficial. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens de imagen vistos ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de profundidad).

## Capacidades

- Estimación de profundidad monocular densa a partir de una única imagen RGB.
- Inferencia completamente en GPU móvil mediante LiteRT `CompiledModel` con `Accelerator.GPU`.
- Entrada de imagen en formato retrato 896×504 (relación ~9:16) con normalización ImageNet.
- Salida de mapa de profundidad de resolución completa (896×504).
- Sin operaciones de fallback a CPU: el grafo completo es compatible con GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo thinking ni capacidades de audio o vídeo.

## Casos de uso

- Realidad aumentada en móvil: el modelo genera mapas de profundidad en tiempo real desde la cámara del dispositivo para insertar objetos virtuales con oclusión correcta, aprovechando que toda la inferencia ocurre en la GPU sin salir del dispositivo.
- Fotografía computacional: permite aplicar efectos de desenfoque de fondo (bokeh) o reenfoque después de capturar la imagen, ya que produce un mapa de profundidad denso de resolución completa en 55 MB de pesos.
- Escaneo 3D y medición de distancias: aplicaciones de medición por cámara pueden estimar distancias relativas a objetos en la escena usando el mapa de profundidad como entrada para reconstrucción aproximada.
- Navegación asistida para invidentes: el modelo puede alimentar sistemas de detección de obstáculos en tiempo real en dispositivos móviles, con baja latencia al ejecutarse en GPU local.
- Segmentación por profundidad en edición de imagen: utilizable como paso previo para separar primer plano y fondo en aplicaciones de edición móvil sin conexión a red.
- Robótica móvil de bajo coste: integrable en robots o drones con hardware embebido compatible con LiteRT (Android/Linux) para percepción de profundidad sin depender de sensores LiDAR.
- Prototipado de pipelines de visión en dispositivos: sirve como referencia para validar conversiones LiteRT de modelos de visión y medir fidelidad frente al modelo PyTorch original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la fidelidad frente al pipeline oficial de PyTorch DA3-Small:

| Metrica | Valor |
|---|---|
| Correlacion de Pearson vs PyTorch oficial (FP32) | 0,99948 |
| Correlacion con entrada cuadrada 896×896 con letterbox | 0,977 |
| Diferencia FP32 vs FP16 | 0,0 (correlacion 1,0) |
| Tamano del modelo | 55 MB (FP16) |
| Dispositivo de referencia | Pixel 8a, LiteRT GPU |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo ocupa 55 MB en FP16 y el tamaño del repositorio es de 0,1 GB.
- GPU recomendadas: el autor valida en Pixel 8a con LiteRT GPU; no se especifican GPU de escritorio o servidor.
- Cabe en GPU de consumo: sí, por tamaño (55 MB), aunque la conversión está orientada a GPU móvil con el delegado ML Drift.
- Opciones de despliegue: LiteRT `CompiledModel` en Android con `Accelerator.GPU`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión TFLite).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Anything 3 Small LiteRT (este) | no disponible | 896×504 fijo | TFLite/LiteRT GPU | Apache-2.0 | Hugging Face |
| Depth Anything 3 Small (original) | no disponible | relación nativa, lado mayor 896 | PyTorch | Apache-2.0 | Hugging Face (depth-anything/DA3-SMALL) |
| Otros modelos de profundidad monocular | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base Depth Anything 3 Small en PyTorch: misma arquitectura, licencia y calidad predictiva (correlación 0,99948), pero el formato LiteRT añade compatibilidad con GPU móvil a costa de una entrada fija 896×504 y de la pérdida de generalidad para otras relaciones de aspecto sin reconversión.

## Limitaciones y advertencias

- La entrada está fijada a 896×504 (retrato ~9:16); para otras relaciones de aspecto es necesario reconvertir el modelo con la forma deseada.
- El cambio de `align_corners=True` a `False` en la cabeza DPT introduce un residuo irreducible de ~0,05 % frente al modelo oficial, forzado por la GPU móvil.
- Requiere preprocesamiento exacto (redimensionado a 504×896, normalización ImageNet en RGB NCHW); cualquier desviación degrada la fidelidad.
- No se han publicado evaluaciones de sesgo ni de robustez en condiciones de iluminación adversas.
- Riesgo de alucinación en el sentido de predicciones de profundidad incorrectas en escenas fuera de distribución; no se han publicado métricas de error absoluto (p. ej. RMSE o delta) en la información disponible.
- Licencia Apache-2.0 permisiva para uso comercial, heredada del proyecto original; no obstante, conviene revisar los términos del proyecto Depth Anything 3 upstream.
- No hay soporte de CPU fallback: si el dispositivo no dispone de delegado GPU compatible, la inferencia no funcionará.
- El modelo solo cubre profundidad monocular; no ofrece segmentación semántica ni detección de objetos.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Depth-Anything-3-Small-LiteRT
- Modelo base: https://huggingface.co/depth-anything/DA3-SMALL
- Repositorio upstream Depth Anything 3: https://github.com/ByteDance-Seed/depth-anything-3
- Repositorio de peticiones on-device: https://github.com/john-rocky/on-device-requests

# litert-community/U2Net-Portrait-Sketch-LiteRT

## Resumen

U2Net-Portrait-Sketch-LiteRT es una conversión a LiteRT del modelo U²-Net especializado en retrato (`u2net_portrait`), desarrollado originalmente por Xuebin Qin y empaquetado por la comunidad litert-community para su ejecución en dispositivo (on-device). El modelo transforma una fotografía de rostro en un dibujo lineal a lápiz, actuando como filtro creativo o de realidad aumentada. No es un modelo generativo de lenguaje, sino una red convolucional pura de tipo image-to-image.

La relevancia del artefacto radica en su optimización para aceleradores móviles: la conversión cubre el 100 % del grafo en el delegado GPU de LiteRT `CompiledModel` (893/893 nodos en una única partición), sin retorno a CPU, y se han medido latencias en Pixel 8a, Samsung Galaxy S26 (incluido NPU Hexagon) y Raspberry Pi 5. El paquete pesa 176 MB y emplea un único tensor de entrada RGB de 512×512 y una salida monocanal de la misma resolución.

El modelo se publica bajo licencia Apache-2.0, con pesos derivados de U²-Net, y está pensado para integración en aplicaciones Android (Kotlin) o en Python mediante `ai-edge-litert`. Su adopción actual es moderada (414 descargas, 1 like), lo que lo sitúa como un artefacto de nicho para demos de filtros creativos en móvil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U²-Net (bloques RSU / nested residual U-blocks), CNN pura |
| Parametros totales | no disponible (peso del fichero: 176 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (artefacto publicado en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen; no se documentan idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (`.tflite`), librería `litert`; repo de 0,2 GB |

Entrada: tensor `[1, 3, 512, 512]` en formato NCHW, RGB, normalizado con `/max` y después con media `[0.485, 0.456, 0.406]` y desviación `[0.229, 0.224, 0.225]` (ImageNet). Salida: tensor `[1, 1, 512, 512]` en rango `[0, 1]`; requiere normalización min-max e inversión (`1 − x`) para obtener trazos oscuros sobre fondo blanco.

## Arquitectura y entrenamiento

La arquitectura es U²-Net, una red convolucional pura basada en bloques RSU (ReSidual U-blocks) anidados que capturan contexto multiescala sin necesidad de un backbone preentrenado tipo ResNet. El modelo es determinista y no incluye componentes de atención transformer ni decodificación autoregresiva; se trata de un mapeo directo imagen → mapa de boceto.

Los pesos provienen del repositorio oficial `xuebinqin/U-2-Net` (variante `u2net_portrait`, Apache-2.0). La conversión a LiteRT se realizó con `litert-torch` mediante el script `build_portrait.py`, que carga los pesos y exporta el mapa de boceto. Se aplicó un único parche defensivo: cambiar `align_corners=True` por `False` en los upsampling bilineales para garantizar compatibilidad GPU. Con ese parche, el resultado en CPU es idéntico al de PyTorch (correlación 1.0) y la correlación en dispositivo GPU es 0.998683. No se documentan datos de entrenamiento propios del conversor ni procesos de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Generación de bocetos lineales a lápiz a partir de fotografías de retrato (image-to-image).
- Salida a resolución fija 512×512, monocanal, optimizada para trazos oscuros sobre fondo blanco tras invertir la salida.
- Ejecución completamente on-device, sin acceso a red, mediante LiteRT `CompiledModel` con aceleración GPU (OpenCL/WebGPU) y NPU (Hexagon en Snapdragon).
- Compatibilidad con Android (Kotlin, `CompiledModel.Options(Accelerator.GPU)`) y con Python (`ai_edge_litert.interpreter.Interpreter`).
- Compatibilidad con navegador mediante LiteRT.js 2.5.3 y WebGPU (medido en Chromium 151 sobre M4 Max).
- Soporte de delegados: `LITERT_CL` GPU (893/893 nodos), `TfLiteGpuDelegateV2` (255/255 nodos), CPU/XNNPACK multihilo y NPU Hexagon v81.
- No incluye tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Filtro creativo en aplicación móvil de fotografía: la app captura o selecciona un retrato, lo redimensiona a 512×512, aplica la normalización indicada y ejecuta el modelo para mostrar un boceto a lápiz en tiempo real (24 ms en NPU Hexagon, 67 ms en GPU Adreno).
- Realidad aumentada en directo: al ejecutarse íntegramente en GPU/NPU del dispositivo y sin red, permite superponer el boceto sobre la cámara sin latencia de red ni coste de servidor.
- Generación de avatares estilizados sin subida a la nube: útil en apps con requisitos de privacidad, ya que la foto nunca sale del terminal.
- Preliminar de ilustración para entornos educativos o de dibujo: el boceto lineal sirve como guía de referencia para estudiantes antes de trazar a mano.
- Personalización de merchandising y tarjetas: procesado por lotes de retratos para producir miniaturas estilo lápiz en servicios de impresión bajo demanda.
- Demostración de inferencia LiteRT multiplataforma: sirve como ejemplo reproducible de despliegue LiteRT (Android, Raspberry Pi 5, navegador WebGPU) para validar infraestructura de ejecución on-device.
- Integración en pipelines de análisis de imagen como paso de extracción de contornos faciales (por ejemplo, para segmentación gruesa o detección de pose preliminar).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí aporta mediciones de inferencia en diversos backends y dispositivos, que se reproducen a continuación:

| Dispositivo / backend | Runtime | Latencia p50 | Notas |
|---|---|---|---|
| Pixel 8a (Tensor G3, Android 16) | LiteRT `CompiledModel` GPU | no cuantificada en la ficha | 893/893 nodos en GPU |
| Pixel 8a (Tensor G3, Android 16) | TFLite GPU Delegate V2 (OpenCL) | no cuantificada en la ficha | 255/255 nodos en GPU |
| Samsung Galaxy S26 (Hexagon v81) | LiteRT `CompiledModel` NPU | 24,00 ms (mín. 22,83 ms) | carga 189 ms |
| Samsung Galaxy S26 (Adreno GPU) | LiteRT `CompiledModel` GPU | 67,19 ms (mín. 66,51 ms) | carga 1381 ms |
| Raspberry Pi 5 (8 GB, 64 bits) | LiteRT CPU/XNNPACK, 4 hilos | 2871,9 ms | rango 2791,2–2967,3 ms; pico 968 MB |
| Chromium 151 sobre M4 Max | LiteRT.js 2.5.3 WebGPU | 53,3 ms | salida coincide con CPU |

El NPU Hexagon es 2,80 veces más rápido que la GPU Adreno (24,00 ms frente a 67,19 ms) y carga 7,31 veces más rápido (189 ms frente a 1381 ms). Las mediciones en Galaxy S26 emplearon N=50 ejecuciones tras 5 calentamientos, con estado térmico `NONE` y margen de headroom 0,77–0,79 (1,0 es el umbral de throttling). En Raspberry Pi 5 no se documentó throttling (`vcgencmd get_throttled` `0x0`).

## Requisitos de hardware

- VRAM/RAM: el fichero pesa 176 MB; en Raspberry Pi 5 (CPU) el pico de memoria medido es de 968 MB durante la inferencia. No se dispone de cifras de VRAM específicas para GPU de escritorio.
- GPU de móvil: Adreno (Snapdragon) y cualquier GPU compatible con LiteRT `CompiledModel` / `TfLiteGpuDelegateV2`. En Pixel 8a (Tensor G3) el grafo completo cae en GPU.
- NPU: Hexagon v81 en Snapdragon 8 Elite Gen 5 (Galaxy S26). Requiere compilar artefactos con QAIRT 2.47.0 o compilar en dispositivo en la primera carga.
- GPU de escritorio: no se documentan pruebas en A100/H100/RTX 4090; el caso de uso es on-device.
- Consumer: cabe holgadamente en cualquier Raspberry Pi 5 con 8 GB (CPU) y en cualquier móvil moderno con GPU o NPU.
- Opciones de despliegue: LiteRT `CompiledModel` (Android, Kotlin), `ai-edge-litert` Interpreter (Python), LiteRT.js 2.5.3 con WebGPU (navegador) y `benchmark_model` de TFLite para medición.
- Latencia y throughput estimados: 24 ms por imagen en NPU Hexagon (≈ 41 img/s), 53,3 ms en WebGPU sobre M4 Max (≈ 18,7 img/s) y 2,87 s en Raspberry Pi 5 (≈ 0,35 img/s).

## Comparativa con modelos similares

No se dispone de información de benchmarks ni de modelos comparables publicados en la información disponible. Como referencia cualitativa, el propio U²-Net original (`xuebinqin/U-2-Net`) es el punto de partida técnico, si bien esta conversión LiteRT añade el empaquetado para GPU/NPU y las mediciones on-device que aquel no ofrece.

| Modelo | Formato | Tamaño | Licencia | Ejecución on-device | Notas |
|---|---|---|---|---|---|
| U2Net-Portrait-Sketch-LiteRT | TFLite (LiteRT) | 176 MB | Apache-2.0 | Sí (GPU/NPU/CPU) | Conversión de `u2net_portrait`; 893/893 nodos en GPU |
| xuebinqin/U-2-Net (original) | PyTorch | no disponible | Apache-2.0 | No documentada en la ficha | Pesos origen del modelo convertido |
| Otros modelos de boceto a lápiz | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- Diseñado específicamente para retratos; el rendimiento en escenas generales, animales u objetos no se documenta y probablemente sea degradado.
- Requiere un rostro relativamente centrado en la imagen para obtener un buen resultado, según indica la model card.
- Es un modelo determinista basado en CNN; no incorpora razonamiento ni control de estilo más allá del boceto lineal.
- Puede presentar sesgos heredados del dataset original de U²-Net (retratos de dominio público/comercial); no se documenta análisis de sesgos demográficos.
- La salida requiere postprocesado (min-max + inversión `1 − x`); olvidarlo produce una imagen invertida o con contraste incorrecto.
- Riesgo de alucinación: no aplica en sentido estricto, pero el boceto puede omitir detalles del rostro (gafas, accesorios, pecas) si el modelo no los considera contornos significativos.
- En GPU se aplicó un parche (`align_corners=False`); la correlación en dispositivo es 0.998683 frente a 1.0 en CPU, por lo que existe una pequeña diferencia numérica frente a PyTorch.
- Las mediciones NPU del Samsung Galaxy S26 requirieron artefactos compilados a medida con QAIRT 2.47.0; no se ha medido la ruta de compilación en dispositivo.
- La licencia Apache-2.0 permite uso comercial; se recomienda conservar el aviso de atribución a Xuebin Qin / U²-Net.
- El artefacto tiene muy poca tracción comunitaria (414 descargas, 1 like) y no hay mantenimiento declarado más allá de la fecha de actualización de 2026-12-24.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/U2Net-Portrait-Sketch-LiteRT
- Repositorio original U²-Net: https://github.com/xuebinqin/U-2-Net
- Card de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/u2net-portrait-sketch/CARD.md
- Receta para NPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Receta para GPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
- Documentación de medición LiteRT `benchmark_model`: https://ai.google.dev/edge/litert/models/measurement

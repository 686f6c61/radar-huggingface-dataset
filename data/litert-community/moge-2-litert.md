# litert-community/MoGe-2-LiteRT

## Resumen

MoGe-2 LiteRT es la conversión a LiteRT (`.tflite`) del modelo MoGe-2 de estimación de geometría monocular desarrollado por Microsoft Research Asia (presentado como CVPR'25 Oral), partiendo de los pesos `Ruicheng/moge-2-vits-normal` con backbone DINOv2 ViT-S de unos 35 millones de parámetros. El modelo resuelve un problema clásico de visión por computador: obtener de una única imagen RGB un mapa de puntos 3D afín, normales de superficie, máscara de confianza y un factor de escala métrica, todo en un único forward pass.

La relevancia de esta conversión reside en que traslada un modelo de geometría monocular de calidad de investigación a la inferencia en dispositivo (Android y navegador), con todos los operadores nativos en GPU LiteRT (836 operaciones, sin fallback a CPU ni operaciones Flex) y con dos variantes de pesos (FP32 de 136 MB y FP16 de 71 MB). El repositorio ocupa 0,2 GB y se distribuye bajo licencia MIT, lo que facilita su integración en aplicaciones de realidad aumentada, reconstrucción 3D móvil y medición de profundidad sin depender de la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer ViT-S (DINOv2) con decodificador ConvStack |
| Parámetros totales | ~35 M (backbone DINOv2 ViT-S) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 448×448) |
| Tipos de cuantización | FP32 y FP16 (weight-only cast en `FULLY_CONNECTED` y `CONV_2D`) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | LiteRT / TFLite (`.tflite`) |

## Arquitectura y entrenamiento

El modelo es una conversión del MoGe-2 ViT-S original: backbone DINOv2 ViT-S (≈35 M de parámetros) acoplado a un decodificador ConvStack que produce simultáneamente cuatro salidas por píxel. La entrada es un tensor `[1, 3, 448, 448]` en formato NCHW, RGB normalizado a `[0, 1]` (la normalización ImageNet se aplica dentro del grafo). Las salidas son `points` `[1, 448, 448, 3]` (mapa de puntos afín con remapeo `exp`), `normal` `[1, 448, 448, 3]` (normales de superficie normalizadas en L2), `mask` `[1, 448, 448, 1]` (confianza sigmoide, >0,5 válido) y `scale` `[1, 1, 1, 1]` (factor de escala métrica).

La conversión se realizó con `litert-torch` preservando NCHW (necesario para la precisión de la atención del ViT) y requirió nueve reescrituras del grafo para hacer totalmente compatible con GPU el conjunto DINOv2 + ConvStack: horneado de LayerScale, descomposición de qkv fusionado, horneado de position embeddings y sustitución de ConvTranspose por bilineal + 1×1, entre otras. La verificación reporta correlación de salida ≈ 1,0 frente a la referencia en PyTorch. No se dispone de información sobre el dataset de entrenamiento original, número de tokens o uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Estimación de profundidad monocular a partir de una sola imagen RGB.
- Predicción de normales de superficie por píxel (vectores normalizados en L2).
- Generación de mapa de puntos 3D afín, base para nubes de puntos rotables.
- Máscara de confianza por píxel para filtrar regiones no fiables.
- Factor de escala métrica para convertir la geometría afín en medidas aproximadas.
- Inferencia completamente en dispositivo mediante el acelerador GPU de LiteRT (`CompiledModel`, ML Drift).
- Ejecución en navegador mediante LiteRT.js (WebGPU con `moge_fp16.tflite`, WASM con `moge.tflite`).
- Soporte de aceleración NPU en Snapdragon (Hexagon v81).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de lenguaje.

## Casos de uso

- Realidad aumentada en móvil: el modelo genera en un único forward pass el mapa de puntos y las normales de la escena, lo que permite anclar objetos virtuales sobre superficies reales con orientación correcta usando la salida `normal` y la máscara de confianza para descartar píxeles inválidos.
- Reconstrucción 3D rápida desde galería: la aplicación Android de ejemplo (`litert-samples`) convierte una foto en mapa de normales y profundidad; con `points` y `scale` se puede renderizar una nube de puntos rotable sin servidor.
- Medición de distancias aproximadas en obra o interiorismo: el factor `scale` permite estimar dimensiones métricas de objetos en la escena a partir de una foto, con la máscara de confianza acotando las zonas donde la medida es fiable.
- Escaneo de documentos y superficies planas: las normales de superficie permiten detectar planos y corregir la perspectiva de capturas fotográficas en aplicaciones de digitalización.
- Segmentación por profundidad en preprocesado de visión: la salida de profundidad sirve como entrada auxiliar para modelos de segmentación o detección que se benefician de información geométrica, ejecutándose íntegramente en el dispositivo.
- Demos web sin instalación: la integración con LiteRT.js (WebGPU) permite ofrecer la conversión foto-a-3D en el navegador del usuario, útil para herramientas de previsualización o educación.
- Robótica y drones de bajo consumo: en plataformas Snapdragon con NPU Hexagon, la inferencia a ~56 ms por fotograma hace viable la percepción geométrica a bordo sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (tipo MMLU, HumanEval o GSM8K, no aplicables a un modelo de visión) en la información disponible. Sí se reportan métricas de latencia y fidelidad de la conversión:

| Métrica | Valor |
|---|---|
| Latencia LiteRT `CompiledModel` GPU (Pixel 8a, Mali-G615) | ~522 ms |
| Latencia TFLite `benchmark_model` GPU OpenCL (169/835 ops en GPU) | 3156,6 ms |
| Latencia TFLite `benchmark_model` CPU XNNPACK (4 hilos) | 4801,5 ms |
| Latencia NPU Hexagon v81 (mediana / mínima) | 56,22 ms / 55,12 ms |
| Latencia GPU Adreno (mediana / mínima) | 106,8 ms / 103,2 ms |
| Tiempo de carga NPU vs GPU | 227 ms vs 2071 ms (9,13× más rápido) |
| Latencia WebGPU (LiteRT.js, M4 Mac) | 55,6 ms/foto (FP16) vs 58,5 ms/foto (FP32) |
| Diferencia FP16 vs FP32 (7 fotos de prueba) | máx. \|Δ\| 0,0027 en `points`, 0,0026 en `normal`, acuerdo de máscara ≥ 99,997 %, escala dentro del 0,05 % |

## Requisitos de hardware

- Tamaño en disco: 136 MB (`moge.tflite`, FP32) y 71 MB (`moge_fp16.tflite`, FP16); repositorio completo de 0,2 GB.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; por el tamaño de pesos, el modelo cabe holgadamente en cualquier GPU móvil o de escritorio moderna.
- GPU recomendadas: Mali-G615 (Pixel 8a, ~522 ms con LiteRT `CompiledModel`), Adreno (106,8 ms en la medición NPU/GPU comparada), Apple M4 (55,6 ms en WebGPU con FP16). No se reportan datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí; el modelo está diseñado para ejecutarse en teléfonos Android y en navegador.
- Aceleradores: GPU LiteRT (ML Drift), NPU Hexagon v81 en Snapdragon (1,90× más rápida que GPU y carga 9,13× más rápida), WebGPU vía LiteRT.js y fallback WASM.
- Opciones de despliegue: LiteRT `CompiledModel` (Android/Kotlin), intérprete `ai_edge_litert` en Python para verificación en escritorio, LiteRT.js (WebGPU/WASM) en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Nota de rendimiento: en CPU/WASM conviene usar FP32, ya que XNNPACK rechaza el grafo FP16 y cae a kernels de referencia (~31× más lento).

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Salidas | Licencia | Despliegue |
|---|---|---|---|---|---|
| MoGe-2 LiteRT (esta ficha) | ~35 M (ViT-S) | 448×448 RGB | puntos afín, normales, máscara, escala | MIT | LiteRT/TFLite en dispositivo |
| MoGe-2 ViT-S original (`Ruicheng/moge-2-vits-normal`) | ~35 M | variable | puntos, normales, máscara, escala | no disponible en la información | PyTorch |
| MoGe-2 (Microsoft, CVPR'25 Oral) | no disponible (variantes ViT-S/B/L) | variable | geometría monocular completa | no disponible en la información | PyTorch |

No se dispone de datos de benchmarks comparativos frente a otros estimadores de profundidad monocular (por ejemplo Depth Anything o Metric3D) en la información proporcionada.

## Limitaciones y advertencias

- La entrada está fija a 448×448; imágenes de mayor resolución deben redimensionarse, lo que puede degradar el detalle en escenas con objetos pequeños.
- La salida `points` es un mapa de puntos afín con remapeo `exp`; la escala métrica depende del factor `scale` y no se garantiza precisión métrica absoluta.
- El modelo no procesa lenguaje ni texto; no tiene capacidades multilingües ni de razonamiento.
- En GPU clásica TFLite (`TfLiteGpuDelegateV2`) solo 169 de 835 operaciones se ejecutan en GPU, con el coste de ida y vuelta entre particiones; el rendimiento real depende del runtime elegido.
- En CPU/WASM, el grafo FP16 provoca una caída de rendimiento de ~31× por el fallback a kernels de referencia; usar FP32 en esos casos.
- Los datos de latencia provienen de dispositivos concretos (Pixel 8a, Snapdragon con Hexagon v81, M4 Mac) y no son extrapolables a otros hardware.
- Licencia MIT: permite uso comercial con atribución; no obstante, la información sobre la licencia del modelo base `Ruicheng/moge-2-vits-normal` no está disponible en los datos proporcionados y conviene verificarla antes de uso comercial.
- Riesgo de alucinación geométrica en superficies reflectantes, transparentes, texturas repetitivas o iluminación muy pobre; la máscara de confianza ayuda a detectarlo pero no lo elimina.
- No se han publicado sesgos conocidos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/MoGe-2-LiteRT
- Modelo base: https://huggingface.co/Ruicheng/moge-2-vits-normal
- Repositorio MoGe (Microsoft): https://github.com/microsoft/MoGe
- LiteRT: https://ai.google.dev/edge/litert
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/litert-community/moge-2-photo-to-3d
- Demo en GitHub Pages: https://google-ai-edge.github.io/litert-samples/samples/web_demos/dist/moge/
- LiteRT.js (npm): https://www.npmjs.com/package/@litertjs/core
- Ejemplos Android LiteRT: https://github.com/google-ai-edge/litert-samples
- Herramienta de conversión litert-torch: https://github.com/google-ai-edge/ai-edge-torch
- Herramienta de medición TFLite: https://ai.google.dev/edge/litert/models/measurement

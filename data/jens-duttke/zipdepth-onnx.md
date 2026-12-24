# Jens-Duttke/ZipDepth-ONNX

## Resumen

ZipDepth-ONNX es una exportación a formato ONNX del modelo ZipDepth, una red convolucional de estimación monocular de profundidad con solo 6,1 millones de parámetros, desarrollada por Tosi, Bartolomei, Poggi y Mattoccia (ECCV 2026) y empaquetada por Jens-Duttke para el registro de profundidad de Oku3D. El repositorio ofrece los pesos en FP16 (12 MB) y FP32 (24 MB) en opset 17, además de variantes adaptadas a Core ML (macOS) y a NPUs de Qualcomm Snapdragon vía el execution provider QNN de ONNX Runtime.

El modelo resuelve la estimación de profundidad relativa (inversa, donde un valor alto indica cercanía) a partir de una imagen RGB, con entradas de tamaño libre múltiplo de 32 y salida a la misma resolución. Su relevancia radica en el equilibrio entre tamaño mínimo, latencia de sub-milisegundo a milisegundo en GPU (0,72 ms a 384 píxeles en una RTX 5070 Ti con DirectML) y portabilidad: un único grafo ONNX ejecutable en proveedores DirectML, Core ML, QNN y CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional (CNN) monocular de estimación de profundidad |
| Parametros totales | 6,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de tamaño libre múltiplo de 32) |
| Tipos de cuantizacion | FP16 (pesos) y FP32; cuantización entera de 8 bits en pesos y 16 bits en activaciones para la variante NPU |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17); variantes Core ML y QNN añadidas |

## Arquitectura y entrenamiento

ZipDepth es una red convolucional ligera para estimación de profundidad monocular con capacidades zero-shot, según el título de su artículo ECCV 2026. La red reduce la resolución cinco veces (de ahí la exigencia de dimensiones múltiplos de 32) y produce un mapa de profundidad relativa inversa de salida de `[batch_size, 1, height, width]` a partir de una entrada RGB `[batch_size, 3, height, width]` en el rango [0, 1], aplicando internamente la normalización ImageNet. El modelo fue entrenado a 384 píxeles, aunque admite 512 y otros tamaños múltiplos de 32.

Según el artículo citado en la model card, el entrenamiento utilizó mapas de profundidad generados por Depth Anything V2 Large, cuyos pesos están licenciados bajo CC BY-NC 4.0. La exportación ONNX introduce dos cambios funcionales equivalentes al grafo de los autores para permitir gráficos de tamaño libre: `F.unfold(depth, 3)` en el sobremuestreo convexo se reemplaza por una convolución 3x3 con nueve kernels one-hot, y `F.adaptive_avg_pool2d` en el bloque cross-scale se sustituye por `F.avg_pool2d(x, 2)`. Ambas modificaciones se verificaron con diferencia máxima 0,0 frente a la red original en entradas aleatorias a 384 y 512. No se documenta el número de tokens o imágenes de entrenamiento ni técnicas de RLHF/DPO (no aplicables a un modelo de visión).

## Capacidades

- Estimación de profundidad monocular relativa (inversa, cerca = valor alto) desde una única imagen RGB.
- Entrada de tamaño libre con `height` y `width` múltiplos de 32; ejes fijables por nombre (`batch_size`, `height`, `width`) sin penalización en DirectML.
- Profundidad lista para warping estéreo sin necesidad de invertir el mapa.
- Ejecución con ONNX Runtime en CPU, DirectML (GPU Windows), Core ML (Neural Engine, GPU y CPU en macOS) y QNN (NPU de Snapdragon).
- Variante cuantizada a 8 bits en pesos y 16 bits en activaciones para NPUs de Snapdragon, con entrada fija de 256x256.
- Sin capacidades de texto, razonamiento, generación de código, tool calling ni agentes.

## Casos de uso

- Estimación de profundidad en pipelines de estéreo y reconstrucción 3D: el mapa de profundidad inversa alimenta directamente algoritmos de warping estéreo y síntesis de vistas sin transformación adicional.
- Aplicaciones de vídeo en tiempo real en Windows: con DirectML sobre una RTX 5070 Ti procesa una imagen de 384 píxeles en 0,72 ms, lo que permite renderizado de profundidad por fotograma a 60 fps o más.
- Despliegue en macOS con Core ML: el grafo reescrito en la carpeta `coreml/` se ejecuta íntegramente en Neural Engine, GPU y CPU, útil para apps de vídeo o retoque con efectos de bokeh por profundidad.
- Dispositivos móviles o tabletas con Snapdragon: la variante `npu/zipdepth-npu-256.onnx` (6 MB, cuantizada a 8/16 bits) ejecuta la red en la NPU QNN con calidad comparada frente a Depth Anything V2 Small en términos de ordenación de pares de puntos (5,2 % de pares mal ordenados frente a 5,1 %).
- Prototipado e integración rápida en cualquier runtime ONNX: el formato y las interfaces documentadas (`pixel_values` a `predicted_depth`) permiten incorporar el modelo a frameworks existentes con unas pocas líneas de código.
- Sistemas de visión de bajo presupuesto de memoria: 12 MB en FP16 o 6 MB en la variante NPU facilitan el despliegue en dispositivos con pocos recursos frente a modelos de profundidad de cientos de millones de parámetros.
- Investigación en estimación de profundidad zero-shot: como implementación ligera y ejecutable en múltiples backends, sirve de línea base para experimentos sobre cuantización, exportación ONNX o hardware heterogéneo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no ser un modelo de lenguaje. La model card reporta las siguientes métricas específicas:

| Metrica | Valor |
|---|---|
| Desviación máxima FP16 frente a FP32 (CPU, relativa al rango de profundidad) | 0,41 % a 384; 0,51 % a 512 |
| Inferencia mediana de 30 ejecuciones, DirectML, 384 / 512 (RTX 5070 Ti) | 0,72 ms / 1,18 ms |
| Inferencia mediana de 30 ejecuciones, DirectML, 384 / 512 (Radeon integrada, Ryzen 9 9950X) | 21,6 ms / 36,5 ms |
| Acuerdo de la variante Core ML frente al original (correlación en CPU) | ≥ 0,9999 |
| Variante NPU 256x256 frente a Depth Anything V2 Small a 518 (14 fotos, pares mal ordenados) | 5,2 % frente a 5,1 % |
| Tiempo de compilación inicial en NPU (Snapdragon 888) | ≈ 4 s |

No se reportan comparativas directas de precisión frente a otros modelos de profundidad más allá de la prueba de ordenación de pares con la variante NPU.

## Requisitos de hardware

- VRAM estimada: 12 MB en FP16 y 24 MB en FP32 para los pesos; con mapa de activaciones de una imagen a 384 o 512 píxeles, el consumo es del orden de decenas de megabytes, holgadamente dentro de cualquier GPU consumer.
- GPUs recomendadas: RTX 5070 Ti (0,72 ms a 384 con DirectML) como referencia alta; GPU integrada de Ryzen 9 9950X es suficiente para tiempo real (21,6 ms a 384, 36,5 ms a 512).
- Cabe en GPU consumer: sí, en cualquier GPU que soporte DirectML o Vulkan; en GPUs sin `shader-f16` (por ejemplo, GeForce GTX 10 series bajo Vulkan) se debe usar el archivo FP32, porque el proveedor WebGPU de ONNX Runtime rechaza grafos FP16.
- Opciones de despliegue: ONNX Runtime (proveedores CPU, DirectML, WebGPU, Core ML, QNN), además de ejecución nativa en macOS mediante Core ML y en NPU Qualcomm mediante QNN.
- Latencia y throughput: 0,72 ms por imagen a 384 y 1,18 ms a 512 en RTX 5070 Ti con DirectML (mediana de 30 ejecuciones); 21,6 ms y 36,5 ms en la Radeon integrada de Ryzen 9 9950X. No se dan datos de throughput en CPU ni en Core ML.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZipDepth-ONNX | 6,1 M | Entrada libre múltiplo de 32 (entrenado a 384) | 0,72 ms a 384 en RTX 5070 Ti (DirectML) | MIT (entrenamiento sobre mapas de Depth Anything V2 Large, CC BY-NC 4.0) | Hugging Face (ONNX, Core ML, NPU QNN) |
| Depth Anything V2 Small | no disponible | 518 píxeles (según la model card) | 5,1 % de pares mal ordenados en la prueba de 14 fotos; referencia de comparación | no disponible en la información | no disponible en la información |
| Depth Anything V2 Large | no disponible | no disponible | no disponible | CC BY-NC 4.0 (usado para generar los mapas de entrenamiento) | no disponible en la información |

La única comparativa cuantitativa disponible es la de la variante NPU de ZipDepth frente a Depth Anything V2 Small en la métrica de pares mal ordenados (5,2 % frente a 5,1 %). No hay datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- La licencia del repositorio es MIT, pero los mapas de profundidad de entrenamiento provienen de Depth Anything V2 Large, cuyos pesos están bajo CC BY-NC 4.0; conviene revisar las implicaciones para uso comercial antes de desplegar en producción.
- La salida es profundidad relativa inversa, no métrica: no proporciona distancias absolutas en metros.
- El modelo está entrenado a 384 píxeles; el uso a otras resoluciones (512, 256) funciona pero no se documenta la degradación de calidad más allá de la precisión numérica FP16/FP32.
- Los idiomas no aplican (no es un modelo de lenguaje); no hay información sobre sesgos de contenido visual.
- La variante NPU solo se probó en un dispositivo (tableta con Snapdragon 888); otros Snapdragon están sin verificar y la primera compilación tarda unos 4 s.
- En GPUs sin soporte FP16 (p. ej., GTX 10 series bajo Vulkan/WebGPU) es obligatorio usar el archivo FP32; el FP16 puede fallar en esos entornos.
- El modelo no ofrece capacidades de texto, razonamiento ni uso como agente; debe emplearse exclusivamente en estimación de profundidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es un empaquetado reciente sin validación comunitaria extendida.

## Enlaces

- Hugging Face: https://huggingface.co/Jens-Duttke/ZipDepth-ONNX
- Repositorio original ZipDepth: https://github.com/fabiotosi92/ZipDepth
- Commit base del checkpoint: https://github.com/fabiotosi92/ZipDepth/tree/91f3fd21e131641f51e8d35736d1958350180e3a
- Oku3D: https://oku3d.com
- Blog de Oku3D: no disponible

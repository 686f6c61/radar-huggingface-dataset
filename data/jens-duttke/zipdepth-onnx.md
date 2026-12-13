# Jens-Duttke/ZipDepth-ONNX

## Resumen

ZipDepth-ONNX es la exportación a formato ONNX Runtime del modelo ZipDepth, una red convolucional de estimación de profundidad monocular desarrollada por Fabio Tosi, Luca Bartolomei, Matteo Poggi y Stefano Mattoccia (Universidad de Bolonia), presentada en ECCV 2026. Este repositorio concreto, mantenido por Jens Duttke para el registro de profundidad de Oku3D, ofrece los pesos en FP16 y FP32 listos para consumir por cualquier runtime compatible con ONNX.

El modelo resuelve el problema de la estimación de profundidad monocular zero-shot con un coste computacional muy bajo: solo 6,1 millones de parámetros y un fichero de 12 MB en FP16. Frente a aproximaciones basadas en modelos fundacionales de visión de cientos de millones de parámetros, ZipDepth busca llevar la profundidad densa a dispositivos de gama baja, navegadores y GPUs integradas sin sacrificar la calidad relativa necesaria para tareas de reconstrucción estéreo o renderizado 3D.

La relevancia de esta exportación radica en su portabilidad: al estar en ONNX con ejes dinámicos (limitados a múltiplos de 32), puede ejecutarse en DirectML, WebGPU, Core ML y CPU, con latencias de 0,72 ms a 384×384 en una RTX 5070 Ti. Incluye además una variante específica para Core ML que permite que todo el grafo se ejecute en Neural Engine, GPU y CPU de un Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional (CNN) monocular de profundidad, con upsampler convexo y bloque cross-scale |
| Parametros totales | 6,1 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 y FP32 (exportaciones separadas) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17); variante adicional para Core ML en `coreml/` |

## Arquitectura y entrenamiento

ZipDepth es una red convolucional puramente monocular que predice profundidad inversa relativa (cerca = valor alto). La arquitectura incorpora un upsampler convexo y un bloque cross-scale; en esta exportación, dos operaciones del modelo original se sustituyen por equivalentes con tamaño libre: `F.unfold(depth, 3)` se reemplaza por una convolución 3×3 con nueve kernels one-hot en el mismo orden, y `F.adaptive_avg_pool2d` del bloque cross-scale se reemplaza por `F.avg_pool2d(x, 2)`, válido porque el objetivo es siempre la mitad de la entrada para frames múltiplo de 32. Ambas sustituciones se verificaron contra la red original con diferencia máxima de 0,0.

El modelo se entrenó a resolución 384 (Oku3D lo ejecuta a 384 y 512) y, según el paper, utilizó mapas de profundidad generados por Depth Anything V2 Large como supervisión. No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de profundidad). La innovación destacable es la eficiencia extrema: 6,1 M de parámetros para profundidad zero-shot, con soporte de ejes dinámicos que en DirectML rinde igual que un grafo exportado a un tamaño fijo.

## Capacidades

- Estimación de profundidad monocular densa a partir de una imagen RGB.
- Entrada RGB en rango [0, 1] sin estandarizar: la red aplica internamente la media y desviación estándar de ImageNet.
- Resolución de entrada libre siempre que altura y anchura sean múltiplos de 32 (la red reduce la resolución cinco veces).
- Salida de profundidad inversa relativa (cerca = alto), sin necesidad de inversión para warping estéreo.
- Ejes dinámicos por nombre (`batch_size`, `height`, `width`), lo que permite fijarlos en tiempo de ejecución.
- Ejecución en múltiples proveedores de ONNX Runtime: CPU, DirectML, WebGPU y Core ML.
- Variante Core ML que ejecuta el grafo completo en Neural Engine, GPU y CPU de macOS.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Reconstrucción estéreo y warping de imágenes: la salida de profundidad inversa relativa (cerca = alto) no requiere inversión, por lo que puede alimentar directamente pipelines de síntesis de vistas o generación de parallax en tiempo real.
- Renderizado 3D en navegador: con el fichero FP16 y el proveedor WebGPU de ONNX Runtime, el modelo puede ejecutarse en el cliente para generar mapas de profundidad de fotografías y aplicar efectos de desenfoque o desplazamiento de cámara sin enviar datos al servidor.
- Realidad aumentada en dispositivos móviles: los 12 MB del modelo FP16 y su bajo coste computacional permiten estimar profundidad en tiempo real en GPUs integradas o chips móviles, habilitando oclusión y colocación de objetos virtuales.
- Post-procesado fotográfico automatizado: generación de máscaras de profundidad para desenfoque de fondo (bokeh sintético), separación de primer plano y fondo, o ajustes selectivos por distancia en aplicaciones de edición.
- Automoción y robótica de bajo coste: estimación de profundidad con una única cámara monocular en sistemas embebidos donde no cabe un modelo fundacional, usando la variante FP32 en GPUs sin soporte de FP16 (por ejemplo, GeForce GTX 10 series bajo Vulkan).
- Aplicaciones de escritorio en macOS: la variante Core ML permite que todo el grafo se ejecute en Neural Engine, GPU y CPU, habilitando funciones de profundidad en apps nativas con consumo energético reducido.
- Procesamiento por lotes en servidor: con latencias de 0,72 ms a 384×384 en una RTX 5070 Ti, el modelo puede procesar grandes volúmenes de imágenes en pipelines de datos o generación de datasets de profundidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (como MMLU, HumanEval o GSM8K, no aplicables) en la información disponible. Sí se documentan métricas de fidelidad y velocidad de esta exportación:

| Metrica | Valor |
|---|---|
| Desviación FP16 vs FP32 (diferencia máxima por píxel relativa al rango de profundidad), CPU, 384 | 0,41 % |
| Desviación FP16 vs FP32, CPU, 512 | 0,51 % |
| Tiempo de inferencia, RTX 5070 Ti, DirectML, 384 (mediana de 30 ejecuciones) | 0,72 ms |
| Tiempo de inferencia, RTX 5070 Ti, DirectML, 512 | 1,18 ms |
| Tiempo de inferencia, gráficos integrados AMD Radeon (Ryzen 9 9950X), 384 | 21,6 ms |
| Tiempo de inferencia, gráficos integrados AMD Radeon (Ryzen 9 9950X), 512 | 36,5 ms |
| Correlación de la variante Core ML vs modelo original (CPU), mapas de profundidad | ≥ 0,9999 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero FP16 ocupa 12 MB y el FP32 24 MB, por lo que cualquier GPU con al menos unos cientos de MB libres puede ejecutarlo.
- GPU recomendadas: NVIDIA RTX 5070 Ti (0,72 ms a 384), cualquier GPU moderna con soporte DirectML o WebGPU; GPUs integradas AMD Radeon (21,6 ms a 384).
- Cabe en cualquier GPU de consumo, incluidas GTX 10 series (usando el fichero FP32, ya que WebGPU rechaza grafos FP16 sin `shader-f16`).
- Opciones de despliegue: ONNX Runtime con proveedores CPU, DirectML, WebGPU y Core ML; la carpeta `coreml/` contiene el grafo adaptado para ejecución completa en Neural Engine, GPU y CPU de macOS.
- Latencia y throughput: 0,72 ms por inferencia a 384 en RTX 5070 Ti (aproximadamente 1.389 imágenes por segundo en teoría, sin contar overhead de pre/post-proceso); 21,6 ms a 384 en gráficos integrados AMD.
- Resolución de entrada: altura y anchura múltiplos de 32; entrenado a 384, ejecutado a 384 y 512.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ZipDepth-ONNX | 6,1 M | CNN monocular de profundidad | MIT | ONNX (FP16/FP32), Core ML | Zero-shot, ejes dinámicos, muy bajo coste |
| Depth Anything V2 Large | no disponible en la informacion | Modelo fundacional de profundidad | CC BY-NC 4.0 (pesos) | Pesos originales | Usado como supervisor del entrenamiento de ZipDepth; no comercial |
| Otros exportadores ONNX de profundidad monocular | no disponible | CNN / transformer | no disponible | ONNX | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de información suficiente para comparar métricas de calidad de profundidad (como δ1 o AbsRel) con alternativas, ya que la model card no incluye resultados de benchmarks estándar del dataset de evaluación.

## Limitaciones y advertencias

- La licencia del repositorio es MIT, pero según el paper ZipDepth se entrenó con mapas de profundidad de Depth Anything V2 Large, cuyos pesos están bajo CC BY-NC 4.0; esto puede afectar al uso comercial y conviene revisarlo con detalle antes de producción.
- El modelo predice profundidad relativa inversa, no profundidad métrica absoluta; no es adecuado para mediciones de distancia en unidades físicas sin calibración adicional.
- La entrada debe ser RGB en [0, 1] sin estandarizar; aplicar la normalización de ImageNet antes duplica la transformación y degrada la salida.
- Altura y anchura deben ser múltiplos de 32; otras resoluciones no están soportadas por el grafo.
- El fichero FP16 no puede ejecutarse en dispositivos sin soporte de `shader-f16` bajo WebGPU (por ejemplo, GeForce GTX 10 series en Vulkan); en esos casos debe usarse el FP32.
- No se han publicado métricas de sesgo ni evaluaciones de robustez en la información disponible.
- Al ser un modelo de visión, no procesa texto ni mantiene conversaciones; no aplican riesgos de alucinación lingüística, pero sí posibles errores en regiones ambiguas, superficies reflectantes o texturas repetitivas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Jens-Duttke/ZipDepth-ONNX
- Repositorio original de ZipDepth: https://github.com/fabiotosi92/ZipDepth
- Commit del checkpoint base: https://github.com/fabiotosi92/ZipDepth/tree/91f3fd21e131641f51e8d35736d1958350180e3a
- Oku3D: https://oku3d.com
- Paper: Tosi, Bartolomei, Poggi, Mattoccia, "ZipDepth: Bringing Lightweight Zero-Shot Monocular Depth Anywhere, on Any Device", ECCV 2026 (citado en la model card; no se proporciona URL directa)

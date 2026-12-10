# AXERA-TECH/c-fast-foundationstereo

## Resumen

C-Fast-FoundationStereo es una adaptación para el acelerador NPU AX650 del modelo de correspondencia estéreo zero-shot en tiempo real de NVIDIA, Fast-FoundationStereo. El modelo original resuelve un problema clásico de visión por computador: dado un par estéreo binocular rectificado, predecir un mapa de disparidad por píxel que, combinado con la focal y la línea base de la cámara, permite obtener profundidad métrica mediante `Z = f_px * baseline / disparity`. La relevancia de esta variante es que traslada ese modelo a hardware de borde con NPU, algo poco habitual en modelos de matching denso.

El artefacto publicado no es un modelo de lenguaje sino un conjunto de builds compilados con Pulsar2 8.0 para el chip AX650, junto con una referencia ONNX en FP32 y scripts de inferencia autónomos. El modelo subyacente emplea un backbone estudiante EdgeNeXt combinado con módulos de matching CNN/transformer y un pequeño módulo de refinamiento convGRU, sumando 14,6 millones de parámetros. Todas las resoluciones espaciales son múltiplos de 32, de modo que no se requiere padding en tiempo de ejecución.

La ficha describe tanto el modelo de visión original como los artefactos compilados para AX650, incluyendo latencias medidas en placa, uso de memoria CMM y contratos de entrada/salida de los formatos ONNX y AXModel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone EdgeNeXt (estudiante) + matching CNN/transformer + refinamiento convGRU |
| Parametros totales | 14,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | U16 para AXModel; FP32 para la referencia ONNX |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, IR 8) y AXModel (compilado con Pulsar2 8.0) |
| Resoluciones soportadas | 480x640, 800x800, 960x960 (múltiplos de 32) |
| Disparidad máxima | 120, 150, 180, 256, 384, 416 según build |
| Iteraciones de refinamiento | 12 o 16 según build |
| Tamaño del repo | 1,2 GB |

## Arquitectura y entrenamiento

El modelo es un emparejador estéreo denso de tipo end-to-end. El backbone EdgeNeXt extrae características de ambas imágenes; a continuación, un módulo de matching que combina convoluciones y atención tipo transformer construye un volumen de coste, y un módulo de refinamiento basado en convGRU itera sobre el mapa de disparidad para corregir errores locales. El resultado es un mapa de disparidad por píxel a la escala de la imagen de entrada. El diseño está pensado para inferencia en tiempo real, de ahí el uso de un backbone estudiante compacto (14,6 M de parámetros) en lugar de arquitecturas más pesadas.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en este dominio). El modelo base es `nvidia/c-fast-foundationstereo`, cuyo repositorio oficial es NVlabs/Fast-FoundationStereo. La innovación técnica destacable en esta variante es la compilación a NPU AX650 con Pulsar2 8.0, que fusiona la normalización ImageNet y la conversión NHWC→NCHW en los procesadores de entrada del modelo, permitiendo alimentar directamente uint8 RGB y evitando preprocesado en el host.

## Capacidades

- Predicción de mapas de disparidad por píxel a partir de un par estéreo binocular rectificado.
- Conversión de disparidad a profundidad métrica mediante la fórmula `Z = f_px * baseline / disparity`.
- Correspondencia estéreo zero-shot, es decir, sin reentrenamiento específico por escena.
- Ejecución en NPU AX650 en modo NPU3 (3 núcleos, VNPU desactivado).
- Inferencia en host mediante ONNX Runtime con la referencia FP32.
- Scripts autónomos de inferencia que leen el contrato real de entrada desde `session.get_inputs()` y se adaptan a entradas uint8 NHWC o float32 NCHW.
- Soporte de guardado de resultados en `.npy`, `.png` y `.npz`, además de volcado de tiempos por etapa.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Robótica móvil de bajo consumo: el modelo se ejecuta en una NPU AX650 integrada en el robot y proporciona mapas de profundidad densos a partir de un par estéreo, permitiendo navegación y evitación de obstáculos sin depender de GPU.
- Visión estereoscópica en vehículos autónomos y ADAS: con builds de 800x800 y 960x960 y disparidades de hasta 416 píxeles, cubre escenas con objetos cercanos y lejanos; la latencia de 1,6 a 3,3 s en NPU es adecuada para planificación de trayectorias más que para control reactivo.
- Inspección industrial 3D: reconstrucción de profundidad de piezas en cadena de montaje mediante par estéreo calibrado, usando la referencia ONNX en un servidor con GPU para validación y el build AXModel para el despliegue en línea.
- Drones y cámaras de profundidad embebidas: el bajo consumo de la NPU AX650 y el tamaño compacto del modelo (14,6 M parámetros, repo de 1,2 GB) permiten integrar estereoscopía en plataformas con presupuesto energético limitado.
- Investigación en correspondencia estéreo: la referencia ONNX FP32 y los scripts de inferencia facilitan reproducir resultados y comparar con otros métodos de matching denso.
- Prototipado rápido de pipelines de visión: los scripts `infer/infer_axmodel.py` e `infer/infer_onnx.py` permiten validar un par estéreo en placa y en host con el mismo contrato de datos, agilizando la puesta a punto.
- Segmentación y detección con profundidad: el mapa de disparidad puede alimentar etapas posteriores de percepción que requieran información 3D por píxel.

## Benchmarks y rendimiento

La model card no publica métricas de calidad (error de disparidad, precisión, etc.) sobre datasets estándar. Sí incluye latencias y uso de memoria medidos en AX650 en modo NPU3 con `ax_run_model`, warmup 3, 100 repeticiones y paralelismo desactivado:

| Build | Resolución | max_disp | Iters | Latencia mediana NPU | Uso CMM |
|---|---|---:|---:|---:|---:|
| `c-fast_..._480x640_maxdisp120_iters16_u16_npu3_ax650.axmodel` | 480x640 | 120 | 16 | 887,065 ms | 424,3 MiB |
| `c-fast_..._800x800_maxdisp150_iters12_u16_npu3_ax650.axmodel` | 800x800 | 150 | 12 | 1662,377 ms | 719,9 MiB |
| `c-fast_..._960x960_maxdisp180_iters12_u16_npu3_ax650.axmodel` | 960x960 | 180 | 12 | 2387,193 ms | 1343,1 MiB |
| `c-fast_..._960x960_maxdisp384_iters12_u16_npu3_ax650.axmodel` | 960x960 | 384 | 12 | 3055,711 ms | 1737,0 MiB |
| `c_fast_..._960x960_maxdisp416_iters12_u16_npu3_ax650.axmodel` | 960x960 | 416 | 12 | 3319,064 ms | 1855,9 MiB |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- Inferencia en placa AX650 con runtime `axengine` y modo NPU3 (3 núcleos, VNPU desactivado).
- Uso de memoria CMM entre 424,3 MiB y 1855,9 MiB según resolución y disparidad máxima.
- Inferencia en host con ONNX Runtime sobre la referencia FP32 de 480x640, sin requisitos de GPU especificados en la model card.
- No cabe en GPU de consumo como tales builds; el despliegue objetivo es la NPU AX650. La referencia ONNX puede ejecutarse en CPU o GPU convencional, pero no se documentan requisitos de VRAM.
- Opciones de despliegue: `axengine` en placa, ONNX Runtime en host, scripts `infer/infer_axmodel.py` e `infer/infer_onnx.py`.
- Latencia mediana en placa entre 887 ms (480x640) y 3319 ms (960x960 con disparidad 416); no se documenta throughput adicional.
- Dependencias del script de placa: `axengine`, `opencv-python`, `numpy` y `tqdm`.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Licencia | Despliegue |
|---|---|---|---|---|
| C-Fast-FoundationStereo (esta ficha) | 14,6 M | Estéreo denso zero-shot, compilado para NPU AX650 | MIT | AX650, ONNX Runtime |
| nvidia/c-fast-foundationstereo | 14,6 M | Estéreo denso zero-shot, modelo original | no disponible en la información | GPU/CPU vía framework original |
| FoundationStereo (familia) | no disponible | Estéreo denso zero-shot de referencia | no disponible en la información | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Requiere un par estéreo rectificado; el modelo no realiza rectificación.
- Ambas imágenes deben tener el mismo tamaño y coincidir con la resolución fija del build (480x640, 800x800 o 960x960).
- La disparidad máxima está limitada por el build elegido; escenas con disparidades superiores a `max_disp` no se resolverán correctamente.
- Las latencias en NPU AX650 son de segundos por par, no aptas para control reactivo de alta frecuencia.
- El uso de memoria CMM crece con la resolución y la disparidad máxima, hasta 1855,9 MiB en el build de 960x960 con disparidad 416.
- La model card no documenta sesgos, tasas de alucinación ni evaluación de calidad; no hay datos para valorar robustez en condiciones adversas.
- El campo de idiomas ("en") es una etiqueta de la model card y no implica procesamiento de lenguaje.
- Licencia MIT, que permite uso comercial, pero conviene verificar la licencia del modelo base `nvidia/c-fast-foundationstereo` antes de producción.
- Atención al prefijo de los ficheros: el build de `maxdisp416` usa `c_fast_` con guion bajo, mientras que los otros cuatro usan `c-fast_` con guion.
- Los scripts de inferencia guardan los resultados con convenciones de nombre distintas entre placa y host.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/c-fast-foundationstereo
- Modelo base: https://huggingface.co/nvidia/c-fast-foundationstereo
- Repositorio oficial: https://github.com/NVlabs/Fast-FoundationStereo

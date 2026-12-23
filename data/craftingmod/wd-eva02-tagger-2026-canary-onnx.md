# craftingmod/wd-eva02-tagger-2026-canary-onnx

## Resumen

`craftingmod/wd-eva02-tagger-2026-canary-onnx` es una exportación a ONNX del modelo de etiquetado de imágenes `ashen-sensored/wd-eva02-tagger-2026-canary`, un clasificador multi-etiqueta basado en el backbone ViT `eva02_large_patch14_448`. El modelo original está orientado a la anotación automática de imágenes con un vocabulario cerrado de 16.473 etiquetas (el formato habitual de los taggers tipo WD), y esta versión lo empaqueta en tres bundles ONNX listos para inferencia en CPU y GPU.

La aportación de esta ficha no es un modelo nuevo, sino una optimización de despliegue: el exportador genera variantes FP32, FP16 y W8A32 (`MatMulNBits`) con entradas y salidas fijas en FP32, `batch=1`, y expone dos salidas: los logits de clasificación (`output`, 16.473 dimensiones) y el vector de la penúltima capa sin normalizar (`embedding`, 1.024 dimensiones), útil para búsqueda por similitud o clustering.

Es relevante porque documenta de forma cuantitativa un problema práctico: EVA-02 Large es extremadamente sensible a la cuantización de activaciones en INT8, y solo la cuantización weight-only W8A32 conserva la calidad (coseno de logits 0,999996 y de embeddings 0,999910), mientras que las variantes INT8 estáticas y dinámicas colapsan los embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Large (`eva02_large_patch14_448`), patch 14, resolución 448x448 |
| Parametros totales | no disponible (repo ONNX de 3,0 GB; el backbone ViT-Large de EVA-02 ronda los 300 M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; 1.025 tokens de imagen: 32x32 parches + token CLS) |
| Tipos de cuantizacion | FP32, FP16 (interno, E/S FP32), W8A32 (`MatMulNBits`, 8 bits, block=128) |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas son cadenas del vocabulario WD) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`wd_fp32_b1.onnx`, `wd_fp16_b1.onnx`, `wd_int8_nbits_cpu_b1.onnx`) + `manifest.json` con SHA-256 |

Especificación de E/S común a los tres bundles:

| Tensor | Tipo y forma | Notas |
|---|---|---|
| `input` | `float32[1, 3, 448, 448]` | Ejes fijos, `batch=1` |
| `output` | `float32[1, 16473]` | Logits de clasificación |
| `embedding` | `float32[1, 1024]` | Vector penúltimo crudo, sin L2-normalizar |

Preprocesado indicado en la model card: RGB (no BGR), NCHW, composición de zonas transparentes sobre blanco, corrección de orientación EXIF, padding blanco preservando aspecto hasta 448x448 con BICUBIC, división por 255.0 y normalización `(x - 0.5) / 0.5` a `[-1.0, 1.0]`.

## Arquitectura y entrenamiento

El modelo subyacente es un Vision Transformer `eva02_large_patch14_448` con atención estándar (`fused_attn=False` en la exportación). La exportación produce un grafo que devuelve simultáneamente la cabeza de clasificación multi-etiqueta y el vector de la penúltima capa, deliberadamente sin normalización L2 dentro del grafo para evitar desbordamientos en FP16; la normalización debe hacerse en el host en `float32` antes de almacenar o buscar.

No se dispone de información sobre el dataset de entrenamiento del modelo base `ashen-sensored/wd-eva02-tagger-2026-canary`, el número de tokens o imágenes vistas, ni si hubo ajuste fino supervisado, RLHF o DPO. La única evaluación publicada corresponde a la cuantización, realizada sobre 20 imágenes locales del directorio `dataset/` con `seed=123`, `batch=1` y media tras una ejecución de calentamiento, en un Intel i9-13900K con `CPUExecutionProvider`.

## Capacidades

- Clasificación multi-etiqueta de imágenes sobre un vocabulario de 16.473 etiquetas (formato WD).
- Extracción de embeddings de imagen de 1.024 dimensiones para búsqueda por similitud, deduplicación y clustering.
- Inferencia con `batch=1` y formas fijas, sin ejes dinámicos.
- Ejecución en CPU (FP32 o W8A32) y en GPU (FP16 vía CUDA, WebGPU o Vulkan).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un clasificador de visión.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Anotación automática de datasets de imágenes: el modelo asigna las 16.473 etiquetas del vocabulario WD a cada imagen, lo que permite pre-etiquetar corpus grandes antes de una revisión humana y reducir el coste de curación.
- Búsqueda semántica de imágenes: usando la salida `embedding` (normalizada en L2 en el host) se pueden indexar imágenes en una base vectorial y recuperar vecinos cercanos por similitud coseno.
- Deduplicación y clustering de colecciones: los embeddings de 1.024 dimensiones permiten agrupar imágenes casi idénticas o detectar subconjuntos temáticos sin depender de metadatos.
- Filtrado y moderación de contenido en pipelines de subida: los logits de las etiquetas permiten aplicar umbrales por etiqueta para marcar o descartar imágenes antes de almacenarlas.
- Servicio de inferencia en CPU sin GPU: la variante `wd_fp32_b1.onnx` con `CPUExecutionProvider` ofrece el mejor tiempo en CPU (unos 1438 ms por imagen en i9-13900K), adecuada para despliegues en servidores sin acelerador.
- Despliegue en navegador o cliente ligero: `wd_fp16_b1.onnx` está pensado para WebGPU/Vulkan y mantiene E/S en FP32, por lo que se puede sustituir sin cambiar el preprocesado ni el postprocesado del host.
- Reducción de huella en entornos con RAM limitada: `wd_int8_nbits_cpu_b1.onnx` (W8A32) disminuye el tamaño de descarga y el uso de memoria a costa de un tiempo de CPU ligeramente mayor (1773,2 ms frente a 1438 ms).

## Benchmarks y rendimiento

Evaluación de cuantización sobre 20 imágenes locales, `seed=123`, `batch=1`, Intel i9-13900K con `CPUExecutionProvider`, comparada contra `wd_fp32_b1.onnx`:

| Modelo | `logits cos` (min) | `logits max / mean` | `top20` Match | `emb cos` (min) | `emb max / mean` | Tiempo CPU (i9-13900K) | Estado |
|---|---|---|---|---|---|---|---|
| `wd_fp32_b1.onnx` | 1,000000 | 0 / 0 | 100,0% | 1,000000 | 0 / 0 | ~1438 ms (x1,00) | Adoptado (prioridad velocidad CPU) |
| `wd_fp16_b1.onnx` | 1,000000 (1,000000) | 0,0338 / 0,004496 | 99,8% | 0,999998 (0,999995) | 0,0416 / 0,008183 | 1772,4 ms (x0,80, ref 1414,7 ms) | Adoptado (CUDA / WebGPU) |
| `wd_int8_nbits_cpu_b1.onnx` (W8A32) | 0,999996 (0,999990) | 0,2215 / 0,028163 | 98,8% | 0,999910 (0,999795) | 0,3072 / 0,053716 | 1773,2 ms (x0,81) | Adoptado (reducción de tamaño en CPU) |
| INT8 Static QDQ (`reduce_range=True`) | ~0,95 | no disponible | 10-20% | ~0,10 | no disponible | no disponible | Excluido (colapso de cuantización de activaciones) |
| INT8 Dynamic (`reduce_range=True`) | 0,959998 (0,953502) | 19,7999 / 3,577872 | 8,0% | 0,036624 (-0,052239) | 40,7249 / 5,082521 | 1067,8 ms (x1,33, ref 1420,1 ms) | Excluido (colapso de cuantización de activaciones) |

Conclusiones publicadas por el autor:

1. EVA-02 Large es muy sensible a la cuantización INT8 de activaciones: tanto QDQ estática como dinámica hunden el coseno de embeddings a 0,03-0,10. El coseno de logits aparentemente alto (0,95-0,96) se explica porque la mayoría de las 16.473 etiquetas están dominadas por sesgo negativo.
2. En CPU Zen 3 (sin VNNI) el modelo es intensivo en cómputo (ViT-Large a 448x448, 1.025 tokens), y el desempaquetado en tiempo de ejecución hace que W8A32 sea más lento que FP32 (x0,81). Conviene FP32 para velocidad en CPU y W8A32 para menor descarga y RAM.
3. En CUDA y WebGPU/Vulkan, `wd_fp16_b1.onnx` ejecuta operaciones y pesos internos en FP16 manteniendo E/S FP32, por lo que es intercambiable sin tocar el código del host.

No se han publicado resultados de benchmarks de clasificación (mAP, precisión por etiqueta, F1) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo completo ocupa 3,0 GB; el bundle FP32 corresponde aproximadamente al tamaño del ViT-Large (del orden de 1,2 GB de pesos, estimación no confirmada), el FP16 a la mitad y el W8A32 a una cuarta parte.
- GPU recomendadas: el autor indica CUDA y WebGPU/Vulkan para `wd_fp16_b1.onnx`; no especifica modelos concretos de GPU.
- GPU de consumo: no se proporcionan datos de compatibilidad ni de rendimiento en RTX 4090 u otras tarjetas de consumo; el único hardware medido es un Intel i9-13900K en CPU.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` (FP32 y W8A32, este último requiere ORT 1.22 o superior) y backends CUDA, WebGPU o Vulkan para el bundle FP16.
- Latencia y throughput: en CPU i9-13900K, aproximadamente 1438 ms por imagen con FP32, 1772,4 ms con FP16 y 1773,2 ms con W8A32, con `batch=1` y formas fijas. No hay datos de latencia en GPU.
- Restricción operativa: `batch=1` fijo y sin ejes dinámicos, lo que impide procesar lotes en una sola ejecución sin reexportar el grafo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `craftingmod/wd-eva02-tagger-2026-canary-onnx` | no disponible (ViT-Large EVA-02) | Imagen 448x448, 1.025 tokens, `batch=1` | 16.473 etiquetas; coseno de logits 0,999996 con W8A32 frente a FP32 | apache-2.0 | ONNX en Hugging Face, 0 descargas, 0 likes |
| `ashen-sensored/wd-eva02-tagger-2026-canary` (modelo base) | no disponible | Imagen 448x448 | No disponible | no disponible en la información proporcionada | Hugging Face |
| Otros taggers WD de la familia EVA-02 | no disponible | Imagen 448x448 | No disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de clasificación ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El modelo es un clasificador de etiquetas con vocabulario cerrado de 16.473 etiquetas; no genera descripciones libres ni responde a instrucciones.
- La cuantización INT8 de activaciones (estática QDQ o dinámica) degrada gravemente los embeddings (coseno 0,03-0,10) y no debe usarse; solo W8A32 es aceptable.
- La salida `embedding` no está normalizada L2 dentro del grafo; si se almacena o compara sin normalizar en `float32` en el host, los resultados de similitud serán incorrectos.
- El grafo está fijado a `batch=1` y 448x448; cualquier cambio de tamaño o de lote requiere reexportar.
- El preprocesado es parte del contrato: usar BGR en lugar de RGB, no componer transparencias sobre blanco o no aplicar la normalización a `[-1.0, 1.0]` altera las predicciones.
- La evaluación publicada se limita a 20 imágenes locales y a métricas de fidelidad frente a FP32; no hay evaluación de precisión del etiquetado ni de sesgos.
- No hay información sobre sesgos del modelo base, riesgo de alucinación de etiquetas ni cobertura idiomática de las etiquetas.
- La licencia apache-2.0 permite uso comercial, pero se desconoce la licencia y las condiciones del modelo base `ashen-sensored/wd-eva02-tagger-2026-canary`, que conviene verificar antes de producción.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- El resultado de búsqueda web devuelto no guarda relación con el modelo y no aporta información técnica aprovechable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/craftingmod/wd-eva02-tagger-2026-canary-onnx
- Modelo base: https://huggingface.co/ashen-sensored/wd-eva02-tagger-2026-canary
- Repositorio GitHub del exportador: https://github.com/craftingmod/wd-eva02-tagger-2026-canary-onnx

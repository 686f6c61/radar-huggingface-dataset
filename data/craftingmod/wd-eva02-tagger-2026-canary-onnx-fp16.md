# craftingmod/wd-eva02-tagger-2026-canary-onnx-fp16

## Resumen
`craftingmod/wd-eva02-tagger-2026-canary-onnx-fp16` es una exportación a ONNX del modelo de etiquetado automático de imágenes `ashen-sensored/wd-eva02-tagger-2026-canary`, construido sobre la arquitectura EVA-02 Large (`eva02_large_patch14_448`, Vision Transformer de 14 parches y 448x448 de resolución). El modelo original se orienta al etiquetado multietiqueta de imágenes con un espacio de salida de 16.473 clases (tags), típico del ecosistema WD (Waifu Diffusion / Danbooru) para catalogación de ilustraciones y contenido visual.

El repositorio publica tres bundles ONNX con entradas y salidas en FP32 y `batch=1` fijo: FP32, FP16 interno y W8A32 mediante `MatMulNBits`. Además de las logits de clasificación (`output`, `float32[1, 16473]`), el modelo emite el vector penúltimo en bruto (`embedding`, `float32[1, 1024]`) sin normalización L2 dentro del grafo, útil para búsqueda por similitud y clustering.

Su relevancia práctica es la de ser un export listo para producción con un `manifest.json` que documenta especificaciones de E/S, preprocesado y checksums SHA-256, acompañado de una evaluación empírica de cuantización sobre 20 imágenes reales que demuestra qué precisión mantiene la fidelidad del modelo. AVISO: este modelo se recomienda únicamente para uso directo por su propio autor y se suministra sin soporte ni garantía de ningún tipo; la ficha no debe interpretarse como sexo-explícito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer EVA-02 Large (`eva02_large_patch14_448`), patch 14, resolución 448x448, `fused_attn=False` (atención estándar) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; 1025 tokens de parche a 448x448) |
| Tipos de cuantizacion | FP32, FP16 (FP16 interno con E/S FP32), W8A32 (`MatMulNBits`, 8-bit, block=128) |
| Idiomas soportados | no disponible (tarea de visión; sin información de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`wd_fp32_b1.onnx`, `wd_fp16_b1.onnx`, `wd_int8_nbits_cpu_b1.onnx`) + `manifest.json` |

Entrada común a los tres bundles: `input` de tipo `float32[1, 3, 448, 448]`. Salidas: `output` (`float32[1, 16473]`, logits) y `embedding` (`float32[1, 1024]`, vector penúltimo en bruto). Preprocesado: RGB (no BGR), NCHW, composición de zonas transparentes sobre blanco, corrección de orientación EXIF, padding blanco manteniendo proporción hasta 448x448 con BICUBIC, división `/255.0` y normalización `(x-0.5)/0.5` al rango `[-1.0, 1.0]`.

## Arquitectura y entrenamiento
El modelo base es un Vision Transformer EVA-02 Large con parches de 14x14 y resolución de entrada 448x448, lo que genera una secuencia de 1025 tokens (1024 parches más el token de clase). La exportación emplea operaciones de atención estándar (`fused_attn=False`) para garantizar portabilidad entre backends. La cabeza de clasificación proyecta a 16.473 etiquetas, típico de un tagger multietiqueta del dominio Danbooru/WD. El vector penúltimo de 1024 dimensiones se expone como salida adicional para tareas de recuperación.

La exportación se distribuye como tres grafos ONNX con `batch=1` fijo y sin ejes dinámicos. El bundle FP16 ejecuta todos los operadores y pesos en FP16 manteniendo E/S en FP32, lo que permite sustituirlo directamente sin cambiar el código de pre/postprocesado. La normalización L2 del `embedding` se omite deliberadamente dentro del grafo para evitar desbordamientos en FP16; debe aplicarse en `float32` en el host antes de almacenar o buscar.

No hay información en la model card sobre el dataset de entrenamiento del modelo base, número de tokens, composición de los datos ni si se aplicó RLHF o DPO. Tampoco se detallan técnicas como decodificación especulativa o atención lineal.

## Capacidades
- Etiquetado multietiqueta de imágenes con un espacio de 16.473 tags (logits por etiqueta).
- Extracción de embeddings de 1024 dimensiones (vector penúltimo en bruto) para búsqueda por similitud, clustering y deduplicación.
- Procesamiento de imágenes RGB a 448x448 con preprocesado documentado (composición sobre blanco, EXIF, padding con proporción mantenida).
- Inferencia en CPU y GPU gracias a los tres bundles diferenciados por precisión y backend.
- Exportación verificable mediante `manifest.json` con checksums SHA-256 e I/O documentado.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión generativa, audio ni modo "thinking".

## Casos de uso
- Catalogación automática de ilustraciones: clasificar una imagen en las 16.473 etiquetas y almacenar los tags con mayor probabilidad para alimentar un índice de búsqueda de una galería o repositorio.
- Búsqueda por similitud visual: extraer el `embedding` de 1024 dimensiones, normalizarlo en L2 en `float32` y usarlo en un índice vectorial (por ejemplo, FAISS) para recuperar imágenes parecidas.
- Moderación y filtrado de contenido: usar las logits del tagger para detectar categorías sensibles y enrutar o bloquear imágenes antes de su publicación en una plataforma.
- Deduplicación de datasets: agrupar imágenes por proximidad de embeddings para detectar copias o variantes y reducir el coste de anotación manual.
- Etiquetado en entorno sin GPU: desplegar el bundle FP32 con `CPUExecutionProvider`, que es el más rápido en CPUs AMD Zen 3 (aproximadamente 1438 ms por imagen en una prueba con 20 imágenes), para pipelines batch en servidores sin acelerador.
- Reducción de huella en CPU: elegir W8A32 (`MatMulNBits`) cuando el objetivo es minimizar tamaño de descarga y RAM, aceptando aproximadamente un 0,81x de velocidad frente a FP32 (1773,2 ms frente a 1438 ms) a cambio de `logits cos=0.999996` y `top20=98,8%`.
- Inferencia en GPU en navegador o escritorio: usar `wd_fp16_b1.onnx` con CUDA, WebGPU o Vulkan como reemplazo directo del FP32 sin tocar el código del host, ya que mantiene E/S en FP32.

## Benchmarks y rendimiento
La model card incluye una evaluación de cuantización sobre 20 imágenes locales del `dataset/` del autor, con `seed=123`, `batch=1`, media tras una ejecución de calentamiento, sobre un Intel i9-13900K con `CPUExecutionProvider`, comparada contra `dist/wd_fp32_b1.onnx`.

| Modelo | logits cos (min) | logits max / mean | top20 match | emb cos (min) | emb max / mean | Tiempo CPU (i9-13900K) | Estado |
|---|---|---|---|---|---|---|---|
| `wd_fp32_b1.onnx` | 1.000000 | 0 / 0 | 100,0% | 1.000000 | 0 / 0 | ~1438 ms (x1,00) | Adoptado (velocidad CPU) |
| `wd_fp16_b1.onnx` | 1.000000 | 0,0338 / 0,004496 | 99,8% | 0.999998 | 0,0416 / 0,008183 | 1772,4 ms (x0,80) | Adoptado (CUDA / WebGPU) |
| `wd_int8_nbits_cpu_b1.onnx` (W8A32) | 0.999996 | 0,2215 / 0,028163 | 98,8% | 0.999910 | 0,3072 / 0,053716 | 1773,2 ms (x0,81) | Adoptado (reducción de tamaño CPU) |
| INT8 Static QDQ (`reduce_range=True`) | ~0,95 | — | 10~20% | ~0,10 | — | — | Descartado (colapso de cuantización de activaciones) |
| INT8 Dynamic (`reduce_range=True`) | 0.959998 | 19,7999 / 3,577872 | 8,0% | 0,036624 | 40,7249 / 5,082521 | 1067,8 ms (x1,33) | Descartado (colapso de cuantización de activaciones) |

Conclusiones del autor: EVA-02 Large es muy sensible a la cuantización de activaciones en INT8; las variantes Static y Dynamic colapsan el `embedding` (coseno 0,03-0,10), mientras que W8A32 solo en pesos es prácticamente sin pérdida. En Zen 3 sin VNNI, el desempacado en tiempo de ejecución hace W8A32 ligeramente más lento que FP32; se recomienda FP32 para velocidad en CPU y W8A32 solo para reducir descarga y RAM.

No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K ni métricas publicadas del tagger como mAP o F1) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 3,0 GB en conjunto con los tres bundles. El bundle FP16 se recomienda para CUDA/WebGPU por ser el principal para GPU.
- GPU recomendadas: no se especifican en la información. La model card menciona CUDA, WebGPU/Vulkan para FP16 y `CPUExecutionProvider` para FP32 y W8A32.
- Cabe en GPU de consumo: no se confirma en la información proporcionada; no se citan modelos como RTX 4090 ni similares.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` (FP32 y W8A32, ORT 1.22+ para W8A32), y CUDA, WebGPU/Vulkan (FP16). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~1438 ms por imagen con FP32 en CPU Intel i9-13900K (`batch=1`); ~1772 ms con FP16; ~1773 ms con W8A32; ~1068 ms con INT8 Dynamic (descartado por colapso). No hay datos para GPU.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la model card proporcionada (mismo tamaño, misma tarea u otros taggers WD) ni de sus métricas, por lo que la comparativa cuantitativa no está disponible. Para contexto, el propio repositorio del autor ofrece tres variantes del mismo export (FP32, FP16 y W8A32), comparadas en la tabla de la sección de benchmarks.

## Limitaciones y advertencias
- Sesgos conocidos: el modelo se entrena sobre un espacio de 16.473 etiquetas típico de oficiales WD/Danbooru, lo que puede heredar sesgos de anotación y predominio de contenido de dominio específico. No se documentan análisis de sesgo.
- Riesgo de alucinación: al ser un tagger multietiqueta, la salida son probabilidades por etiqueta; pueden aparecer falsos positivos con confianza moderada en imágenes fuera de distribución.
- Limitaciones de contexto y entrada: entrada fija `float32[1, 3, 448, 448]`, sin ejes dinámicos y con `batch=1`; no admite batches mayores sin reexportar. El preprocesado debe respetarse (RGB, NCHW, composición sobre blanco, EXIF, padding BICUBIC, normalización `(x-0.5)/0.5`).
- Restricciones de licencia: Apache 2.0 para este export; el modelo base (`ashen-sensored/wd-eva02-tagger-2026-canary`) pertenece a terceros y su licencia debería verificarse antes de uso comercial.
- Caveat importante: los bundles INT8 Static QDQ y Dynamic colapsaron el `embedding` (coseno 0,03-0,10) y no deben usarse; solo se recomienda W8A32 (`MatMulNBits`). El `embedding` se emite en bruto; la normalización L2 debe hacerse en `float32` en el host antes de almacenar o buscar, por riesgo de desbordamiento en FP16.
- Advertencia de soporte: la model card indica que el modelo se recomienda solo para uso directo por su autor, sin garantías ni soporte; otros usos podrían no ser de sexo-explícito y requieren validación propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/craftingmod/wd-eva02-tagger-2026-canary-onnx-fp16
- Modelo base original: https://huggingface.co/ashen-sensored/wd-eva02-tagger-2026-canary
- Repositorio GitHub del export: https://github.com/craftingmod/wd-eva02-tagger-2026-canary-onnx
- Artifactos mencionados en el repositorio: `dist/manifest.json` (especificaciones de E/S, preprocesado y checksums SHA-256), `wd_fp32_b1.onnx`, `wd_fp16_b1.onnx`, `wd_int8_nbits_cpu_b1.onnx`.

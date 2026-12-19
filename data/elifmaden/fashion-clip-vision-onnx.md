# elifmaden/fashion-clip-vision-onnx

## Resumen

`elifmaden/fashion-clip-vision-onnx` es una exportación a ONNX de solo el codificador de visión del modelo Fashion-CLIP original de `patrickjohncyh/fashion-clip` (MIT), cuantizado a 8 bits únicamente en las operaciones de multiplicación de matrices. Lo publica el usuario `elifmaden` bajo licencia MIT y está pensado para ejecutarse en el navegador mediante Transformers.js, según indica la model card, en el contexto del sitio web "Kombin Asistanı".

El modelo no es un generador de texto ni un VLM completo: es un extractor de características de imagen y clasificador zero-shot de imágenes, derivado de la familia CLIP, orientado específicamente al dominio de la moda. Su relevancia práctica radica en que permite hacer búsqueda visual, etiquetado o clasificación zero-shot de prendas íntegramente en cliente (navegador), sin servidor de inferencia, gracias al formato ONNX cuantizado y a un tamaño de repositorio de 0,1 GB.

Al tratarse de una conversión derivada y no de un modelo entrenado desde cero, no hay información publicada en esta ficha sobre datos de entrenamiento propios, benchmarks ni evaluación independiente del checkpoint cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de visión tipo ViT (familia CLIP), exportado a ONNX; solo componente de imagen |
| Parametros totales | no disponible (repo de 0,1 GB en ONNX 8 bits) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; sin ventana de texto) |
| Tipos de cuantizacion | ONNX 8 bits, aplicada solo a operaciones de matmul |
| Idiomas soportados | no disponible (modelo multimodal imagen; sin generación de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (compatible con Transformers.js) |

## Arquitectura y entrenamiento

El checkpoint es una conversión del codificador de imagen de Fashion-CLIP (`patrickjohncyh/fashion-clip`), un modelo de la familia CLIP entrenado con pares imagen-texto del dominio de la moda. La exportación a ONNX conserva únicamente la torre de visión y aplica cuantización de 8 bits restringida a las multiplicaciones de matrices, lo que reduce el peso del repositorio a 0,1 GB y facilita la ejecución en navegador con Transformers.js.

No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO) ni sobre el procedimiento exacto de cuantización (calibración, precisión resultante, métricas de degradación). La model card solo indica el origen del modelo base y el propósito de la conversión.

## Capacidades

- Extracción de características de imagen (pipeline `image-feature-extraction`).
- Clasificación zero-shot de imágenes mediante similitud con etiquetas textuales, siempre que se disponga del codificador de texto correspondiente (no incluido en este repo).
- Búsqueda visual y comparación de similitud entre imágenes en el dominio de la moda.
- Ejecución en navegador vía Transformers.js, sin backend de inferencia.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades de audio.
- Capacidades multilingües: no disponible (el componente de imagen no procesa texto).

## Casos de uso

- Búsqueda visual de prendas en una tienda online: se extrae el embedding de la imagen del usuario y se compara por similitud coseno con los embeddings precalculados del catálogo, todo en el navegador gracias al formato ONNX cuantizado.
- Etiquetado automático de catálogo: clasificación zero-shot de productos en categorías (camisetas, pantalones, abrigos) usando prompts textuales y el codificador de texto de Fashion-CLIP.
- Recomendación de outfits ("Kombin Asistanı"): el sitio web del autor lo usa para calcular compatibilidad visual entre prendas a partir de sus embeddings.
- Moderación o filtrado de imágenes de moda: detección de imágenes fuera de dominio comparando su embedding con prototipos del dominio.
- Deduplicación de imágenes en catálogos: agrupación por similitud de embeddings para detectar productos repetidos o variantes.
- Aplicaciones de privacidad en cliente: análisis de imágenes del usuario sin enviarlas a un servidor, al ejecutarse el modelo en el navegador.
- Prototipado rápido de demos web: integración directa con Transformers.js sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia (repo de 0,1 GB en ONNX 8 bits); ejecutable en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU y en cualquier GPU consumer.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en dispositivos móviles con WebGPU/WASM.
- Opciones de despliegue: Transformers.js (navegador, WebGPU/WASM), ONNX Runtime (Python, C++, JS), integración en aplicaciones web.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `elifmaden/fashion-clip-vision-onnx` | no disponible (ONNX 8 bits, 0,1 GB) | no aplica | Extracción de features de imagen (solo visión) | MIT | Hugging Face, Transformers.js |
| `patrickjohncyh/fashion-clip` | no disponible | no aplica | CLIP completo (visión + texto) para moda | MIT | Hugging Face |
| CLIP ViT-B/32 (OpenAI) | ~151 M (torre de visión ~87 M) | no aplica | CLIP generalista visión-texto | MIT | Hugging Face |
| SigLIP (Google) | ~203 M (base) | no aplica | CLIP visión-texto con pérdida sigmoide | Apache 2.0 | Hugging Face |

La ventaja diferencial de este checkpoint es su formato ONNX 8 bits para navegador y su especialización en moda; su limitación frente a Fashion-CLIP original es que solo incluye la torre de visión.

## Limitaciones y advertencias

- Solo contiene el codificador de visión: no permite clasificación zero-shot completa sin el codificador de texto de Fashion-CLIP.
- La cuantización a 8 bits en matmul puede degradar ligeramente la precisión de los embeddings; no hay métricas publicadas que lo cuantifiquen.
- Sesgos heredados del dataset de moda de Fashion-CLIP (posible sesgo cultural y de estilo en las representaciones).
- Riesgo de alucinación no aplica (no genera texto), pero sí de falsos positivos en similitud visual fuera del dominio de la moda.
- Licencia MIT: permite uso comercial con atribución; verificar las condiciones del modelo base `patrickjohncyh/fashion-clip`.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento conocido.
- No hay información sobre idiomas ni sobre evaluación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/elifmaden/fashion-clip-vision-onnx
- Modelo base: https://huggingface.co/patrickjohncyh/fashion-clip
- Transformers.js: https://github.com/huggingface/transformers.js

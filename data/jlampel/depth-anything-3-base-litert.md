# jlampel/depth-anything-3-base-litert

## Resumen

Depth Anything 3 Base LiteRT es una conversión del modelo de estimación de profundidad Depth Anything 3 Base (ByteDance Seed) a formato LiteRT/TFLite, optimizada para ejecutarse en la GPU de un teléfono móvil mediante la API `CompiledModel` de LiteRT. El modelo original es un estimador de profundidad monocular de tipo transformer, y esta variante cuantiza los pesos a fp16 para reducir el tamaño del artefacto a 219 MB y permitir inferencia en dispositivo (Android) sin depender de la nube.

El paquete expone dos firmas de entrada que comparten pesos: `landscape` (entrada RGB float32 de 672x896) y `portrait` (896x672), ambas con normalización ImageNet y salida en float32 con un mapa de profundidad sin escala fija (mayor valor implica mayor distancia). Según la model card, el grafo fue reescrito para que toda la inferencia se ejecute en GPU, manteniendo una correlación de 0,999 con el modelo original en una imagen apaisada y 0,995 en una vertical.

Su relevancia práctica es que demuestra la viabilidad de llevar un modelo de profundidad de calidad académica a un editor de fotos móvil (Unprocess) con latencias de aproximadamente 1,4 s por imagen en un Pixel 9a, con licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de estimación de profundidad monocular (Depth Anything 3; detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | fp16 (pesos almacenados en 16 bits); artefacto TFLite/LiteRT |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite/LiteRT (`da3_base_gpu_fp16.tflite`) |
| Tamaño del archivo | 219.027.088 bytes (219 MB) |
| SHA-256 | `129455bb6c3830179cf4a507d937d03efbef62f486bfcd756e3647ed93b09113` |
| Entrada | RGB float32 `[1, 3, 672, 896]` (landscape) o `[1, 3, 896, 672]` (portrait), normalizada con media `[0.485, 0.456, 0.406]` y desviación `[0.229, 0.224, 0.225]` |
| Salida | float32 `[1, 1, 672, 896]` o `[1, 1, 896, 672]`, distancia sin escala fija |
| Modelo base | `depth-anything/DA3-BASE` |

## Arquitectura y entrenamiento

El modelo base es Depth Anything 3, desarrollado por el equipo ByteDance Seed (Haotong Lin, Sili Chen, Jun Hao Liew, Donny Y. Chen, Zhenyu Li, Guang Shi, Jiashi Feng y Bingyi Kang), presentado en el paper arXiv:2511.10647. Se trata de un modelo de estimación de profundidad monocular; los detalles concretos de arquitectura (backbone, tipo de atención, número de capas) y de entrenamiento (tokens, dataset, técnicas de ajuste) no están disponibles en la información proporcionada.

La conversión a LiteRT realizada por `jlampel` reescribe el grafo para que la totalidad del cómputo se ejecute en la GPU del dispositivo: atención con capas q, k y v separadas, escalas de capa plegadas en las capas lineales, embeddings de posición convertidos en constantes por forma, convoluciones transpuestas sustituidas por equivalentes exactos, y eliminación de `align_corners` en los resizes de la cabeza junto con la desactivación de un embedding de posición adicional. Los pesos se almacenan en fp16. El script de conversión es `convert_base.py` y el procedimiento sigue la conversión previa de `litert-community/Depth-Anything-3-Small` (Apache-2.0).

## Capacidades

- Estimación de profundidad monocular a partir de una única imagen RGB.
- Soporte de dos orientaciones predefinidas mediante firmas separadas que comparten pesos: `landscape` (672x896) y `portrait` (896x672).
- Salida de mapa de profundidad en float32 como distancia relativa sin escala fija (valores mayores indican mayor distancia).
- Ejecución íntegra en GPU móvil mediante la API `CompiledModel` de LiteRT.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo: es un modelo puramente de visión.
- No se menciona soporte de vídeo, audio ni modo de razonamiento explícito.

## Casos de uso

- Edición fotográfica móvil con desenfoque sintético: el modelo genera el mapa de profundidad que permite aplicar profundidad de campo simulada en un editor de fotos en el dispositivo, como hace la función Generative Depth de Unprocess, con ~1,4 s por imagen en un Pixel 9a.
- Efectos de retrato y reiluminación en aplicaciones Android: la firma `portrait` (896x672) está pensada para fotos verticales, lo que encaja con capturas de cámara de móvil y permite segmentar primer plano y fondo sin conexión.
- Realidad aumentada en dispositivo: la profundidad relativa sirve para ocluir objetos virtuales respecto a la escena real sin enviar la imagen a un servidor, reduciendo latencia y preservando la privacidad.
- Procesamiento por lotes en el propio teléfono: al ejecutarse en GPU local con LiteRT, permite clasificar o anotar galerías de fotos sin coste de inferencia en la nube.
- Prototipado de pipelines de visión en Android: es un artefacto TFLite listo para integrar en apps con la API `CompiledModel`, útil para validar productos de profundidad antes de invertir en modelos propios.
- Investigación y evaluación de cuantización: al publicarse el script de conversión y las métricas de correlación con el modelo original (0,999 en apaisado, 0,995 en vertical), sirve como referencia reproducible para estudiar el impacto de fp16 y de las reescrituras de grafo en modelos de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de la conversión y de latencia:

| Métrica | Valor |
|---|---|
| Correlación con el modelo original (imagen apaisada) | 0,999 |
| Correlación con el modelo original (imagen vertical) | 0,995 |
| Tiempo de inferencia en Pixel 9a (GPU) | ~1,4 s |
| Tiempo de carga inicial en Pixel 9a | ~3,6 s |
| Tamaño del artefacto | 219 MB |

## Requisitos de hardware

- VRAM/memoria: el artefacto ocupa 219 MB en disco; la memoria en ejecución no está indicada, pero al ser un modelo fp16 de ese tamaño cabe holgadamente en la memoria compartida de un móvil moderno.
- GPU recomendadas: GPU integrada de smartphone Android compatible con LiteRT `CompiledModel`; el único dato concreto es un Pixel 9a (~1,4 s por inferencia).
- Cabe en GPU de consumo: sí, en el sentido de que está diseñado para GPU móvil; no se proporcionan datos para GPU de escritorio (RTX 4090, etc.).
- Opciones de despliegue: LiteRT / TFLite con la API `CompiledModel` (Android, GPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: ~1,4 s por imagen en Pixel 9a tras una carga inicial de ~3,6 s; no se indica throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jlampel/depth-anything-3-base-litert | no disponible | 672x896 o 896x672 | ~1,4 s en Pixel 9a; correlación 0,999/0,995 con el original | Apache-2.0 | Hugging Face (LiteRT/TFLite) |
| depth-anything/DA3-BASE (original) | no disponible | no disponible | referencia de calidad; sin datos de latencia móvil | Apache-2.0 | Hugging Face |
| litert-community/Depth-Anything-3-Small | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (LiteRT/TFLite) |

No se dispone de datos suficientes para comparar con otros estimadores de profundidad monocular (por ejemplo, familias MiDaS o Depth Anything 2) más allá de lo indicado.

## Limitaciones y advertencias

- La salida es profundidad relativa sin escala fija: no sirve directamente para mediciones métricas sin calibración adicional.
- Resoluciones de entrada fijas (672x896 y 896x672): cualquier otra relación de aspecto requiere recorte o redimensionado previo, lo que puede degradar la precisión.
- Modelo de visión sin capacidades de texto, tool calling ni agentes; no debe usarse para tareas de lenguaje.
- No hay datos publicados sobre sesgos, dominios fuera de distribución (interiores, escenas nocturnas, imágenes sintéticas) ni comportamiento en condiciones adversas.
- Las métricas de fidelidad (0,999 y 0,995) se midieron en una sola imagen de cada orientación, por lo que no garantizan la equivalencia con el modelo original en todos los casos.
- La latencia reportada (~1,4 s) corresponde a un Pixel 9a; en dispositivos con GPU menos potente puede ser considerablemente mayor.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; conviene conservar el aviso del modelo base y del autor de la conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jlampel/depth-anything-3-base-litert
- Modelo base: https://huggingface.co/depth-anything/DA3-BASE
- Paper: https://arxiv.org/abs/2511.10647
- Código: https://github.com/ByteDance-Seed/Depth-Anything-3
- Conversión de referencia: https://huggingface.co/litert-community/Depth-Anything-3-Small

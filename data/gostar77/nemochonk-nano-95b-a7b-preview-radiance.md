# gostar77/NemoChonk-Nano-95B-A7B-Preview-radiance

## Resumen

NemoChonk-Nano-95B-A7B-Preview-radiance es una conversión nativa al formato `.rad` (RAD2) del modelo Mistral 5 Nano — NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario gostar77. Se trata de un modelo de mezcla de expertos (MoE) de 95.000 millones de parámetros totales con unos 7.000 millones activos por token, orientado a tareas de imagen-texto a texto (pipeline image-text-to-text) y conversación, que incluye una torre de visión Pixtral de 30 capas.

La conversión está pensada específicamente para el motor de inferencia Radiance (arquitectura `mistrallarge5`) y para hardware AMD con ROCm y arquitectura RDNA4. El contenedor conserva sin pérdidas la codificación original de cada peso: los expertos enrutados mantienen su formato nativo OCP-MXFP4 y el resto de componentes (tronco, atención lineal, cabezas, torre de visión) permanecen en BF16.

Su relevancia radica en que permite ejecutar un modelo MoE de 95B con contexto de 1.048.576 tokens en el ecosistema AMD, algo poco habitual, y en que el formato `.rad` evita recuantizar durante la conversión, preservando la precisión del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 28 capas MoE en el tronco + 1 capa MoE MTP, atención lineal GDP (32 capas), Sparse MQA con Lightning Indexer (8 capas), FFN densos (4 capas), torre de visión Pixtral de 30 capas, multi-token prediction (MTP, depth=3) |
| Parámetros totales | 95B (según el nombre del modelo) |
| Parámetros activos | 7B (según el nombre del modelo, A7B) |
| Longitud de contexto | 1.048.576 tokens (caché KV FP8 sparse MQA + indexador DSA FP8 de 4 cabezas, topk=2048) |
| Tipos de cuantización | Expertos enrutados en OCP-MXFP4 nativo (fp4_e2m1 * e8m0, bloque 1x32); resto de pesos en BF16; router_biases en F32; conversión sin recuantización |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight (license: other) |
| Formato de pesos | `.rad` (RAD2), contenedor nativo de Radiance; 30.744 tensores, 60.440 planos, 58,80 GiB |

## Arquitectura y entrenamiento

El modelo combina varias técnicas en una arquitectura híbrida. El tronco contiene 28 capas MoE con 512 expertos por capa, más una capa MoE adicional para multi-token prediction (MTP) con profundidad 3. Complementan la pila 32 capas de atención lineal GDP, 8 capas de Sparse MQA con Lightning Indexer (DSA, topk=2048), 4 capas de FFN densos, expertos compartidos, proyecciones latentes y una residual ancha. La torre de visión Pixtral tiene 30 capas, lo que habilita la entrada de imágenes junto con texto.

El tokenizador es Mistral Tekken v15, con 262.144 tokens de vocabulario, 1.000 tokens especiales y 532.391 merges, junto con la plantilla Jinja de chat de Mistral v15 integrada en el contenedor. La conversión a `.rad` no aplica cuantización adicional: los expertos enrutados se copian byte a byte desde los shards originales en MXFP4 y el resto de pesos se mantiene en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1.048.576 tokens.
- Comprensión de imágenes (image-text-to-text) mediante la torre de visión Pixtral de 30 capas.
- Razonamiento de múltiples pasos y decodificación especulativa mediante multi-token prediction (MTP, depth=3).
- Atención lineal GDP y Sparse MQA con Lightning Indexer para manejar contextos muy largos con coste reducido.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar contratos, informes o expedientes de cientos de miles de tokens junto con capturas y diagramas gracias a su ventana de 1.048.576 tokens y a la torre de visión Pixtral.
- Asistentes conversacionales con memoria larga: la ventana de contexto de un millón de tokens permite mantener conversaciones de muchas sesiones sin resumir, útil en atención al cliente o soporte técnico.
- Procesamiento de repositorios de código completos: la combinación de contexto largo y razonamiento multi-paso permite revisar bases de código enteras, aunque el soporte específico de tool calling no está confirmado.
- Extracción de información de imágenes y PDF escaneados: el pipeline image-text-to-text permite transcribir y estructurar datos de facturas, formularios o tablas.
- Generación especulativa de alto rendimiento: la cabecera MTP de profundidad 3 acelera la decodificación en motores que la soportan, útil en servicios de generación con latencia ajustada.
- Despliegue en infraestructura AMD: al estar empaquetado en `.rad` y soportar ROCm y RDNA4, encaja en clústeres o estaciones con GPUs AMD donde no hay soporte de CUDA.
- Evaluación e investigación de MoE en contextos largos: útil para estudiar el comportamiento de atención lineal GDP y Sparse MQA a escala de un millón de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del contenedor: 58,80 GiB en disco (repositorio de 63,2 GB), por lo que la inferencia en BF16/MXFP4 requiere aproximadamente 60 GB de VRAM o memoria unificada.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo declara soporte para ROCm y AMD RDNA4, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada; 58,80 GiB supera la VRAM de las GPUs de consumo habituales, por lo que requeriría offloading o memoria unificada.
- Opciones de despliegue: motor Radiance (arquitectura `mistrallarge5`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-radiance | 95B totales / 7B activos | 1.048.576 | mistral-5-ecosystem-open-weight | `.rad` (RAD2) | Conversión nativa para Radiance y ROCm/RDNA4 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight | no disponible | Modelo base original de Mistral |

No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- La licencia `mistral-5-ecosystem-open-weight` es de tipo "other"; es necesario revisar el enlace de licencia antes de cualquier uso comercial.
- El modelo solo es ejecutable en el motor Radiance; no se documenta compatibilidad con otros runtimes, lo que limita la portabilidad.
- El soporte está orientado a ROCm y AMD RDNA4; no se confirma funcionamiento en CUDA.
- No se han publicado benchmarks, por lo que el rendimiento real frente a otros modelos no está verificado.
- Los idiomas soportados no están documentados.
- El repositorio tiene 0 descargas y 1 like, y la conversión es de un autor individual; conviene validar la fidelidad frente al modelo base antes de producción.
- Al ser un modelo MoE con expertos en MXFP4, puede haber diferencias de precisión según el hardware y el motor de inferencia.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/gostar77/NemoChonk-Nano-95B-A7B-Preview-radiance
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md

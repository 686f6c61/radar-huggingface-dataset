# alibabagroup/SparkStreamer-H3-33B-158F-4Step-FP8

## Resumen

SparkStreamer-H3-33B-158F-4Step-FP8 es un modelo de generación de vídeo con audio desarrollado por Alibaba Group dentro del framework SparkDiffusion. Se construye sobre la base MiniMax-H3 de 33.000 millones de parámetros y añade un conjunto de técnicas de aceleración (atención dispersa RoLA, destilación few-step y cuantización MXFP8 con entrenamiento consciente de cuantización) para generar clips de audio-vídeo de 20 segundos a 768×1344 y 24 fps con tan solo cuatro pasos de denoising por fragmento.

El modelo es autorregresivo y genera el contenido por fragmentos (chunks) a partir de un prompt de texto, un primer fotograma y una trayectoria de cámara. Cada fragmento de 158 fotogramas requiere cuatro pasos de denoising más un forward de commit, lo que reduce drásticamente el coste de inferencia frente a los samplers de decenas de pasos habituales en modelos de difusión de vídeo.

Este repositorio publica únicamente el checkpoint de la etapa 7 de entrenamiento (`causal-few-rola-d2-dmd-cd-sgfplus-extrap`, paso 600), junto con un paquete de servicio fusionado para tarjeta única de 32 GiB. Es relevante ahora porque demuestra que es viable servir generación de vídeo con audio de alta resolución sobre una GPU de 32 GiB mediante cuantización FP8 y atención dispersa, aunque con restricciones geográficas de licencia muy severas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo de difusión sobre base MiniMax-H3, con atención dispersa RoLA y destilación few-step |
| Parámetros totales | 33.000 millones (base MiniMax-H3) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 158 fotogramas por fragmento; rollouts de entrenamiento de hasta 145 latentes |
| Tipos de cuantización | MXFP8 con escalas de bloque 32 y tamaño de grupo 128 (QAT); pesos empaquetados como FP8 en disco para el paquete `merged/` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 en los metadatos del repo, pero los pesos son derivados de MiniMax-H3 y se distribuyen bajo la MiniMax H3 Community License Agreement con restricciones territoriales |
| Formato de pesos | safetensors, pytorch (`adapter.pt`, `ema.pt`), `merged/` con `weight_codes` / `weight_scales` |

## Arquitectura y entrenamiento

El modelo parte del transformer de difusión MiniMax-H3 de 33.000 millones de parámetros y lo adapta mediante LoRA para el denoiser y para el escritor (writer), incorporando además atención dispersa RoLA con `topk=0.1` (aproximadamente un 90 % de dispersión) en las proyecciones de atención y FFN. La generación es autorregresiva por fragmentos: cada bloque de 158 fotogramas a 768×1344 y 24 fps se genera con cuatro pasos de denoising del sampler SGF+ y un forward de commit, con audio estéreo a 32 kHz sincronizado. La geometría del codificador es `h3.158f.av1` y la condicionalización de cámara usa `logd4`.

El entrenamiento consta de siete etapas, de las cuales solo la etapa 7 tiene pesos publicados. Esta etapa se entrenó con rollouts de longitud mixta de hasta 145 latentes y combina destilación few-step (DMD), corrección SGF+ para el escritor y cuantización MXFP8 con entrenamiento consciente de cuantización (QAT) sobre las proyecciones LoRA y RoLA. El checkpoint esperado es el paso 600. Se incluyen dos conjuntos de pesos: un adaptador QAT "live" (`adapter.pt`) y un EMA en FP32 de comparación (`ema.pt`). El estado de optimizador, scheduler y crítico necesario para reanudar el entrenamiento no se distribuye.

## Capacidades

- Generación de vídeo con audio sincronizado a partir de un prompt de texto, un primer fotograma y una trayectoria de cámara.
- Generación autorregresiva de clips largos (20 segundos) fragmento a fragmento, manteniendo coherencia temporal entre bloques.
- Salida de vídeo a 768×1344 y 24 fps con audio estéreo a 32 kHz.
- Control de cámara mediante condicionalización `logd4`.
- Inferencia acelerada con sampler de cuatro pasos (SGF+) y atención dispersa RoLA.
- Ejecución en FP8 sobre H100/H200 y en paquete fusionado para tarjeta única de 32 GiB.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo textual.

## Casos de uso

- Generación de clips publicitarios cortos: el modelo produce 20 segundos de vídeo con audio a partir de un prompt y un fotograma inicial, adecuado para prototipos rápidos de anuncios con control de cámara.
- Previsualización de storyboards animados: convertir un frame de concepto y una trayectoria de cámara en un clip con audio para validar secuencias antes de producción.
- Creación de contenido para redes sociales: clips verticales u horizontales de 768×1344 con audio integrado, generados por fragmentos para mantener coherencia temporal.
- Síntesis de vídeo con audio para videojuegos o entornos simulados: generar cinemáticas cortas con sonido sincronizado sin pipeline separado de audio.
- Investigación en generación de vídeo eficiente: servir como referencia para estudiar atención dispersa RoLA, destilación few-step y QAT MXFP8 en modelos de 33B.
- Evaluación de despliegue en FP8: el paquete `merged/` permite probar serving en una GPU de 32 GiB, útil para medir latencia y calidad frente a la variante de múltiples GPUs.
- Generación de material de entrenamiento sintético: producir pares vídeo-audio controlados por cámara para aumentar datasets de percepción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 80,8 GB, incluyendo adaptadores, EMA en FP32 y el paquete `merged/`.
- El paquete `merged/` está diseñado para serving en una tarjeta única de 32 GiB con pesos MXFP8 empaquetados como FP8.
- La inferencia con pesos "live" (QAT) está pensada para ejecutarse en H100/H200 con FP8.
- El flujo de inferencia requiere dos entornos: uno de "trainer" para la fase nativa de preparación y otro de "serving" con vLLM 0.31.0 y vLLM-Omni (commit `639abb2a9`).
- Se necesita descargar por separado la base MiniMax-H3 desde `MiniMaxAI/MiniMax-H3` y convertirla al layout Diffusers con `scripts/sparkstreamer/convert_h3_training_weights.py`.
- No se dispone de datos de latencia ni throughput publicados en la información proporcionada.
- No se documenta soporte para llama.cpp, Ollama ni TGI; el stack indicado es vLLM + vLLM-Omni sobre PyTorch.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Audio integrado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SparkStreamer-H3-33B-158F-4Step-FP8 | 33B | 158 fotogramas por fragmento, clips de 20 s | Sí (32 kHz estéreo) | MiniMax H3 Community License (restricción territorial) | Pesos etapa 7 publicados |
| MiniMax-H3 (base) | 33B | No disponible | No disponible | MiniMax H3 Community License | Pesos base en `MiniMaxAI/MiniMax-H3` |
| Otros modelos de vídeo con audio de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible no permite establecer comparaciones cuantitativas de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia efectiva de los pesos es la MiniMax H3 Community License Agreement, que restringe uso y distribución al "Applicable Territory": todo el mundo excepto la Unión Europea, el Reino Unido, la República de Corea y Estados Unidos. El uso o distribución en esos territorios está prohibido, pese a que los metadatos del repo indiquen Apache-2.0.
- El acceso al repositorio está condicionado (gated) y requiere aceptar los términos de la licencia y facilitar datos personales y de afiliación.
- Solo se publican los pesos de la etapa 7; no hay estado de optimizador, scheduler ni crítico, por lo que no es posible reanudar el entrenamiento desde este checkpoint.
- Es necesario obtener y convertir por separado los pesos base de MiniMax-H3, lo que añade complejidad y dependencia de un segundo repositorio.
- El modelo está especializado en generación de vídeo con audio; no se documentan capacidades de texto, código, razonamiento ni tool calling.
- No se dispone de información sobre sesgos, tasas de alucinación visual o fidelidad prompt-vídeo; se recomienda evaluar cualitativamente antes de producción.
- El uso de atención dispersa RoLA (`topk=0.1`, 90 % de dispersión) puede degradar la coherencia en escenas con muchos objetos o movimientos rápidos; conviene comparar contra la variante densa si existe.
- La inferencia requiere un stack muy específico (vLLM 0.31.0 + vLLM-Omni en un commit concreto) y dos entornos separados, lo que complica el despliegue reproducible.
- No se documentan idiomas soportados para los prompts; la cobertura multilingüe es desconocida.

## Enlaces

- Hugging Face: https://huggingface.co/alibabagroup/SparkStreamer-H3-33B-158F-4Step-FP8
- Página del proyecto: https://sparkdiffusion-ar.github.io/
- GitHub SparkDiffusion: https://github.com/AlibabaResearch/SparkDiffusion
- Colección SparkDiffusion: https://huggingface.co/collections/alibabagroup/sparkdiffusion
- Paper (arXiv 2612.04263): https://arxiv.org/abs/2612.04263
- Paper adicional (arXiv 2609.23153): https://arxiv.org/abs/2609.23153
- README de SparkStreamer: https://github.com/AlibabaResearch/SparkDiffusion/blob/sparkdiffusion-ar/sparkstreamer/README.md
- Guía de pesos publicados: https://github.com/AlibabaResearch/SparkDiffusion/blob/sparkdiffusion-ar/docs/inference.md#released-weights
- Pesos base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3

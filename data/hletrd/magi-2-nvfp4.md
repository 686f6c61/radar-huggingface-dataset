# hletrd/MAGI-2-NVFP4

## Resumen

MAGI-2-NVFP4 es una cuantización no oficial de MAGI-2 (sand-ai/MAGI-2), un modelo de generación conjunta de vídeo y audio estéreo. Desarrollada por el usuario de Hugging Face hletrd, esta versión reduce el tamaño del repositorio de 965 GB a 298,3 GB calibrando los expertos en NVFP4 y manteniendo el resto de matrices en BF16 original. El modelo tiene 279.322.553.320 parámetros según los metadatos del Hub y se distribuye en formato safetensors para ser ejecutado en ComfyUI mediante un wrapper específico (ComfyUI-MAGI2Wrapper).

La relevancia de esta versión es práctica: MAGI-2 en BF16 exige 965 GB, lo que lo hace inejecutable en hardware de consumo o estaciones con memoria limitada. La cuantización NVFP4 de los expertos mantiene una fidelidad alta respecto al original (5,0 % de error medio en imagen y 4,7 % en sonido, frente a 9,8 % y 15,0 % de una NVFP4 sin calibrar). Es un modelo dirigido a generación text-to-video, image-to-video, reference-to-video y text-to-audio, con licencia comunitaria restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base con expertos; capas 2 a 37 cuantizadas en NVFP4) |
| Parametros totales | 279.322.553.320 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 calibrado en pesos de expertos; BF16 en el resto de matrices; etiqueta 8-bit en el Hub |
| Idiomas soportados | No disponible |
| Licencia | MAGI Model Community License (uso no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles del entrenamiento original de MAGI-2 ni de su composición de dataset en la información proporcionada. Lo que sí describe la model card es la modificación: los pesos de los expertos de las capas 2 a 37 (archivos `model-00004` a `model-00039`) están calibrados en NVFP4, mientras que el resto de matrices conserva el BF16 original. El repositorio ocupa 298,3 GB frente a 965 GB del modelo base.

La validación publicada por el autor compara la salida de una llamada del modelo sobre 16 muestras retenidas (una por paso de muestreo). El error medio es de 5,0 % en imagen y 4,7 % en sonido, frente a 9,8 % y 15,0 % de una NVFP4 sin calibrar; otro archivo público de 291 GB obtiene 4,7 % en imagen y 4,9 % en sonido. En seis clips completos generados con el mismo prompt y semilla, esta versión se mantiene más cerca del original en imagen en cinco de ellos.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de una primera imagen (image-to-video, plantilla I2V).
- Generación de vídeo a partir de imágenes de referencia (reference-to-video, plantilla R2V).
- Generación simultánea de audio estéreo (text-to-audio).
- Coherencia escénica: la model card indica que escenas, movimiento, rostros, manos y rotulación coinciden con el original; difieren detalles pequeños (por ejemplo, dos postes junto a un embarcadero en el clip del lago).
- Ausencia de desfase en el audio según la validación del autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Generación de clips publicitarios cortos con audio: el modelo produce vídeo y sonido estéreo en una sola pasada, lo que evita sincronizar pistas por separado. Adecuado para prototipado creativo, siempre dentro del uso no comercial de la licencia.
- Animación de imágenes fijas (image-to-video): con una primera imagen como condicionante se generan planos en movimiento; útil para ilustraciones, storyboards y pruebas de concepto.
- Consistencia de personajes mediante reference-to-video: usando imágenes de referencia se mantiene la apariencia del sujeto entre planos, aprovechable en previsualización de series o cómics animados.
- Investigación en generación audiovisual conjunta: el repositorio permite reproducir experimentos de cuantización NVFP4 sobre un modelo de 279 000 millones de parámetros, comparando errores de imagen y sonido frente al original.
- Evaluación de técnicas de cuantización: los datos de BENCHMARKS.md (error medio sobre 16 muestras retenidas, comparación con NVFP4 sin calibrar y con otro archivo de 291 GB) sirven como referencia reproducible para estudios de cuantización de modelos de vídeo.
- Integración en flujos de ComfyUI: el wrapper ComfyUI-MAGI2Wrapper y las plantillas MAGI-2_NVFP4_480p_T2V facilitan pruebas en nodos sin escribir código de inferencia, con ajustes de caché de RAM y VRAM configurables.
- Despliegue en estaciones con memoria unificada (DGX Spark): con el parche `dgx-spark.patch` y `--disable-cuda-malloc`, el autor reporta un clip de 5 s a 848 × 480 con 16 pasos en 24 minutos.

## Benchmarks y rendimiento

| Metrica | Este archivo | NVFP4 sin calibrar | Otro archivo publico (291 GB) |
|---|---|---|---|
| Error medio de salida, imagen | 5,0 % | 9,8 % | 4,7 % |
| Error medio de salida, sonido | 4,7 % | 15,0 % | 4,9 % |
| Clips completos mas cercanos al original (de 6) | 5 | No disponible | No disponible |

Los errores se calculan como media de una llamada del modelo sobre 16 muestras retenidas, una por paso de muestreo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra cerrada. Cada paso lee las capas desde el SSD, por lo que la memoria necesaria depende de la caché configurada (`ram_cache_gb` y `vram_cache_gb` en el nodo Memory settings del wrapper).
- Almacenamiento: unos 320 GB en SSD local rápido; el repositorio ocupa 298,3 GB. La velocidad del SSD determina el tiempo por clip.
- GPU: NVIDIA de arquitectura Ampere o superior, requisito explícito de la model card.
- Cabe en GPU de consumo: no confirmado. El autor señala que no ha completado un clip entero en una tarjeta con memoria propia; solo probó cuatro de las 40 capas durante tres pasos en una H200 con el wrapper sin modificar.
- Memoria unificada: en una DGX Spark, un clip de 5 s a 848 × 480 con 16 pasos tarda 24 minutos aplicando el parche y desactivando la caché de RAM y VRAM.
- Despliegue: ComfyUI con el nodo ComfyUI-MAGI2Wrapper (plantillas T2V, I2V y R2V). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma general; únicamente el dato de 24 minutos por clip de 5 s en DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Rendimiento (error imagen / sonido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MAGI-2-NVFP4 (este) | 279.322.553.320 | 298,3 GB | No disponible | 5,0 % / 4,7 % | Comunitaria, solo no comercial | Hugging Face (hletrd) |
| MAGI-2 (original) | 279.322.553.320 | 965 GB | No disponible | Referencia | Comunitaria, solo no comercial | Hugging Face (sand-ai) |
| Otro archivo publico (291 GB) | No disponible | 291 GB | No disponible | 4,7 % / 4,9 % | No disponible | Publico, sin identificar en la model card |
| NVFP4 sin calibrar | 279.322.553.320 | No disponible | No disponible | 9,8 % / 15,0 % | No disponible | Referencia de comparacion del autor |

No se dispone de datos sobre otros modelos de generación conjunta de vídeo y audio en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: MAGI Model Community License, solo para uso no comercial. Prohibido usar el modelo o sus salidas para entrenar o mejorar otros modelos de IA.
- Modificación no oficial: el autor declara explícitamente que no es un lanzamiento oficial de MAGI-2.
- Tamaño muy elevado: 298,3 GB y requisito de SSD rápido; cada paso lee las capas desde disco, lo que condiciona la latencia.
- Soporte incompleto en GPUs dedicadas: el autor no ha generado un clip completo en una tarjeta con memoria propia; solo validó parcialmente en H200.
- Riesgo de alucinación y sesgos: no documentados en la información disponible. La evaluación se limita a 16 muestras retenidas y seis clips completos.
- Diferencias con el original: se pierden detalles finos (por ejemplo, postes junto a un embarcadero en el clip de prueba).
- Idiomas y longitud de contexto: no disponibles. No se documenta comportamiento multilingüe.
- Etiqueta 8-bit frente a NVFP4: el Hub incluye la etiqueta 8-bit aunque la descripción indica NVFP4 en los expertos y BF16 en el resto; conviene verificar los pesos antes de desplegar.
- Instalación compleja: requiere ComfyUI, el wrapper ComfyUI-MAGI2Wrapper, componentes adicionales, y parche específico con `--disable-cuda-malloc` en DGX Spark.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/MAGI-2-NVFP4
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Wrapper para ComfyUI: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper
- Licencia: LICENSE (incluida en el repositorio)
- Listado de cambios por archivo: CHANGES.md
- Benchmarks detallados: BENCHMARKS.md
- Aviso legal: NOTICE
- Parche para DGX Spark: dgx-spark.patch
- Ejemplos de vídeo: samples/baker.mp4, samples/cafe.mp4, samples/lakedog.mp4, samples/potter.mp4

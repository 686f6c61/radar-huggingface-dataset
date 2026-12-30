# hletrd/MAGI-2-W4A8

## Resumen

MAGI-2-W4A8 es una versión cuantizada del modelo generativo multimodal MAGI-2, desarrollado por sand-ai y adaptado por el usuario hletrd. El modelo original genera vídeo y audio estéreo de forma conjunta a partir de texto, imágenes o referencias visuales; esta variante reduce el peso de los expertos a una calibración W4A8 y las matrices de atención y MLP a INT8 calibrado, pasando de aproximadamente 965 GB a unos 283 GB de pesos (573,4 GB de repo completo). Con 280.005.005.816 parámetros totales, está pensado para ejecutarse en ComfyUI sobre GPU NVIDIA Ampere o superior con almacenamiento local rápido.

La relevancia práctica de esta versión es que hace viable un modelo de vídeo-audio de escala masiva en equipos con mucha menos memoria que la versión original, con una pérdida de fidelidad medida de un 4,6 % en imagen y un 4,2 % en sonido respecto al modelo base (frente a un 8,4 % y un 11,1 % de un W4A8 sin calibrar). No es una publicación oficial del autor original del modelo, sino una derivación comunitaria.

La ficha se centra en lo que la información disponible permite afirmar; los datos no publicados se marcan explícitamente como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo multimodal de generación de vídeo y audio basado en expertos (MoE), según la descripción del autor; arquitectura de detalle no disponible |
| Parámetros totales | 280.005.005.816 (≈ 280,0 mil millones) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | W4A8 calibrado en los expertos; INT8 calibrado en atención y MLP; existe también una variante NVFP4 del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | MAGI Model Community License (uso no comercial) |
| Formato de pesos | safetensors (repositorio Hugging Face de 573,4 GB; pesos resultantes ≈ 283 GB) |

## Arquitectura y entrenamiento

El modelo base MAGI-2 genera vídeo con audio estéreo sincronizado. La descripción disponible indica que emplea una arquitectura con expertos (MoE), sin detallar su configuración interna, el número de expertos, la estrategia de enrutamiento ni la longitud de secuencia soportada. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni sobre etapas de RLHF o DPO.

La innovación técnica de esta variante es la cuantización calibrada en dos niveles: los expertos se cuantizan a W4A8 con calibración y la atención y las capas MLP se llevan a INT8 calibrado, manteniendo el primer archivo de pesos (`model-00001`) sin cambios. El autor reporta errores medios de salida de un 4,6 % en imagen y un 4,2 % en audio sobre 16 muestras reservadas, frente a un 5,0 % y un 4,7 % de su versión NVFP4 y un 8,4 % y un 11,1 % de un W4A8 sin calibrar. En evaluación cualitativa de seis clips, cinco preservaron escena, movimiento, caras, manos y rotulación del original; en el clip de la cafetería apareció una persona no presente en el original y se perdió una bicicleta.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio estéreo simultáneo.
- Generación a partir de una primera imagen (image-to-video), mediante plantilla y flag `--i2v`.
- Generación a partir de imágenes de referencia (R2V), mediante plantilla y flag `--r2v`.
- Generación de audio estéreo ligado al vídeo generado.
- Integración con ComfyUI mediante el nodo personalizado `ComfyUI-MAGI2Wrapper` y también con `ComfyUI-MAGI2-Atomic` (mediante un parche de una línea).
- Ejecución en hardware cliente NVIDIA mediante compilación cruzada y gestión explícita de caché de RAM y VRAM (`ram_cache_gb`, `vram_cache_gb`).
- No hay evidencia en la información disponible de tool calling, agentes, razonamiento multi-paso, visión a vídeo general ni modo de pensamiento ("thinking mode").

## Casos de uso

- Generación de clips publicitarios cortos con sonido: el modelo produce vídeo y audio estéreo en la misma pasada, lo que permite crear piezas de unos pocos segundos sin pipeline de sincronización posterior; encaja con la plantilla de 5 s a 848 × 480 y 16 pasos documentada.
- Prototipado de escenas para cine o animación: partiendo de una primera imagen o de referencias visuales mediante los modos I2V y R2V, se pueden explorar variantes de una secuencia antes de invertir en render de mayor calidad.
- Enriquecimiento de material de archivo: con la modalidad de imagen de referencia se puede animar una fotografía fija y añadir una pista de sonido coherente sin grabar audio aparte.
- Creación de contenido para redes sociales: clips horizontales de 848 × 480 con audio permiten iterar prompts en ComfyUI y comparar resultados controlados por semilla.
- Investigación sobre cuantización de modelos generativos: esta variante y su archivo `BENCHMARKS.md` sirven para reproducir y comparar W4A8 calibrado frente a NVFP4 y frente al W4A8 sin calibrar sobre un modelo de 280 000 millones de parámetros.
- Evaluación de despliegue en hardware local de baja memoria: el uso documentado en DGX Spark (con parche y `--disable-cuda-malloc`) es un caso concreto de validación de inferencia en hardware fuera de un centro de datos grande.
- Docencia y formación: el coste de almacenamiento menor (283 GB de pesos frente a 965 GB) permite montar talleres de generación de vídeo en laboratorios con infraestructura limitada, siempre bajo la licencia no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos de rendimiento son:

| Métrica | MAGI-2-W4A8 | W4A8 sin calibrar | NVFP4 (hletrd) |
|---|---:|---:|---:|
| Error medio de salida, imagen | 4,6 % | 8,4 % | 5,0 % |
| Error medio de salida, audio | 4,2 % | 11,1 % | 4,7 % |

Medición del autor sobre 16 muestras reservadas (una por paso). No hay datos disponibles de MMLU, HumanEval, GSM8K ni de métricas de generación de vídeo como FVD o IS.

## Requisitos de hardware

- VRAM: no disponible de forma explícita; los pesos ocupan unos 283 GB, y el autor indica que cada paso de inferencia lee todas las capas, de modo que la SSD local define el tiempo por clip.
- Almacenamiento: unos 305 GB libres en SSD rápido; repositorio Hugging Face de 573,4 GB.
- GPU recomendadas: NVIDIA Ampere o posterior. En el ejemplo documentado se usa una NVIDIA H200, que generó el clip de la plantilla (5 s, 848 × 480, 16 pasos) en 6 min 13 s con los pesos ya en memoria de host.
- Hardware cliente: se ha ejecutado parcialmente en DGX Spark, donde solo llegó a ejecutar las primeras 4 de las 40 capas, con el parche `dgx-spark.patch` y el flag `--disable-cuda-malloc`.
- Opciones de despliegue: ComfyUI con `ComfyUI-MAGI2Wrapper` o `ComfyUI-MAGI2-Atomic`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: únicamente el tiempo de 6 min 13 s en H200 para el clip de referencia; no hay cifras adicionales.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Tamaño en disco | Audio conjunto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MAGI-2-W4A8 | 280.005.005.816 | W4A8 + INT8 calibrado | ≈ 283 GB | Sí, estéreo | MAGI Model Community License (no comercial) | Repo HF | 
| MAGI-2 (sand-ai) | No disponible en la información | No cuantizado | ≈ 965 GB | Sí | MAGI Model Community License | Repo HF |
| MAGI-2-NVFP4 (hletrd) | No disponible | NVFP4 | ≈ 298 GB (15 GB más que el W4A8) | Sí | Licencia comunitaria | Repo HF |

No hay información suficiente sobre otros modelos de texto-a-vídeo con audio conjunto que permita una comparación cuantitativa de parámetros y rendimiento.

## Limitaciones y advertencias

- Licencia MAGI Model Community License: uso exclusivamente no comercial y prohibición de usar el modelo o sus salidas para entrenar o mejorar otros modelos de IA.
- Es una conversión comunitaria, no una publicación oficial del autor del modelo base; el rendimiento puede variar respecto al original.
- Riesgo de derivas en detalles finos: en la evaluación del autor se documentan omisiones de objetos y apariciones de elementos no pedidos, además de pérdida de detalles como bordados o postes pequeños.
- La cuantización introduce un error medido del 4,6 % en imagen y 4,2 % en audio frente al original; no es fiel bit a bit.
- No se informa de los idiomas soportados, ni de sesgos conocidos, ni de la longitud de contexto.
- La ejecución requiere ComfyUI y un wrapper concreto; la integración con servidores de inferencia estándar no está documentada.
- Al leer todas las capas en cada paso, el rendimiento en disco puede convertirse en un cuello de botella importante; la ejecución en DGX Spark solo completó 4 de las 40 capas con los ajustes documentados.
- No se dispone de información sobre requisitos de RAM de host, aunque el ejemplo en H200 presupone los pesos cargados en memoria de host.

## Enlaces

- Repo de Hugging Face: https://huggingface.co/hletrd/MAGI-2-W4A8
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Versión NVFP4 del mismo autor: https://huggingface.co/hletrd/MAGI-2-NVFP4
- Repositorio del wrapper para ComfyUI: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper
- Documentación de benchmarks del autor: https://huggingface.co/hletrd/MAGI-2-W4A8/blob/main/BENCHMARKS.md
- Lista de archivos modificados: https://huggingface.co/hletrd/MAGI-2-W4A8/blob/main/CHANGES.md
- Licencia: https://huggingface.co/hletrd/MAGI-2-W4A8/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/MAGI-2-W4A8/blob/main/NOTICE
- Muestras de vídeo: https://huggingface.co/hletrd/MAGI-2-W4A8/tree/main/samples

# Harsh23470/LongCat-Video

## Resumen

LongCat-Video es un modelo fundacional de generación de vídeo desarrollado por el equipo LongCat de Meituan, con 13.600 millones de parámetros. Su propuesta diferencial es una arquitectura unificada que cubre tres tareas en un único modelo: texto a vídeo, imagen a vídeo y continuación de vídeo (video-continuation). Está diseñado específicamente para la generación de vídeos largos, con capacidad de producir secuencias de varios minutos sin deriva de color ni degradación de calidad, y apunta explícitamente a ser un primer paso hacia modelos del mundo.

El modelo emplea una estrategia de generación de grueso a fino (coarse-to-fine) a lo largo de los ejes temporal y espacial, combinada con Block Sparse Attention para mantener la eficiencia a resoluciones altas. Según el autor, genera vídeo a 720p y 30 fps en cuestión de minutos. El entrenamiento incorpora RLHF con múltiples recompensas mediante Group Relative Policy Optimization (GRPO).

Es relevante ahora porque la generación de vídeo largo y coherente sigue siendo un cuello de botella en los modelos open source, y LongCat-Video se publica bajo licencia MIT, lo que facilita su uso comercial. El repositorio ocupa 83,3 GB y se distribuye con pesos en safetensors y soporte para la librería diffusers. El modelo está disponible en inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de video con Block Sparse Attention y generacion coarse-to-fine temporal y espacial |
| Parametros totales | 13.600 millones (13,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Resolucion y tasa de frames | 720p a 30 fps |
| Duracion de video | Hasta varios minutos (generacion de video largo) |
| Tareas soportadas | Text-to-Video, Image-to-Video, Video-Continuation |
| Libreria | diffusers |
| Tamano del repositorio | 83,3 GB |

## Arquitectura y entrenamiento

LongCat-Video es un modelo de difusión para vídeo con 13,6B de parámetros que unifica en una sola red las tareas de texto a vídeo, imagen a vídeo y continuación de vídeo. La generación se organiza de forma jerárquica: primero se produce una versión de baja resolución y baja tasa temporal, y después se refina progresivamente en las dimensiones espacial y temporal (coarse-to-fine). Esta estrategia permite alcanzar 720p a 30 fps en pocos minutos. La eficiencia a alta resolución se sostiene mediante Block Sparse Attention, que reduce el coste computacional de la atención sobre secuencias de vídeo largas.

El modelo está preentrenado de forma nativa en la tarea de continuación de vídeo, lo que le permite encadenar segmentos y producir vídeos de varios minutos sin deriva de color ni pérdida de calidad. El postentrenamiento incorpora RLHF con múltiples recompensas mediante Group Relative Policy Optimization (GRPO). La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset; esa información se remite al informe técnico. La inferencia usa FlashAttention-2 por defecto, con opción de configurar FlashAttention-3 o xformers, y soporta paralelismo de contexto en múltiples GPU.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución 720p y 30 fps.
- Generación de vídeo a partir de una imagen de entrada (image-to-video).
- Continuación de vídeo: extensión de un clip existente manteniendo coherencia visual.
- Generación de vídeo largo de varios minutos sin deriva de color ni degradación de calidad.
- Generación interactiva de vídeo (script `run_demo_interactive_video.py`).
- Interfaz de demostración con Streamlit.
- Soporte de inferencia en una o varias GPU con paralelismo de contexto.
- Capacidades multilingües limitadas a inglés y chino.
- No se documentan capacidades de tool calling, agentes, audio ni visión más allá de la imagen de entrada para image-to-video.

## Casos de uso

- Publicidad y contenido para redes sociales: generación de clips cortos a 720p/30fps a partir de un guion de texto, adecuado por la calidad de salida y la licencia MIT que permite uso comercial.
- Prototipado de storyboards: convertir una imagen clave en un clip animado mediante image-to-video para validar una secuencia antes de la producción final.
- Extensión de metraje existente: usar video-continuation para alargar un plano rodado o generado, aprovechando la ausencia de deriva de color en secuencias largas.
- Creación de vídeo de formato largo: generar secuencias de varios minutos para fondos, demos de producto o contenido educativo, donde la coherencia temporal a lo largo del tiempo es crítica.
- Investigación en modelos del mundo: el modelo se presenta como base para simulación y generación de entornos dinámicos, útil en laboratorios que experimentan con dinámica visual.
- Generación interactiva en aplicaciones creativas: el script de generación interactiva permite integrar el modelo en herramientas donde el usuario ajusta la generación en tiempo de ejecución.
- Postproducción y VFX: generar planos de relleno o transiciones a partir de imágenes de referencia en pipelines de edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que el modelo alcanza un rendimiento comparable a los principales modelos open source de generación de vídeo y a soluciones comerciales recientes, según evaluaciones internas y públicas, pero no incluye cifras concretas en la información proporcionada. Los datos detallados se remiten al informe técnico (arXiv:2510.22200).

## Requisitos de hardware

- El repositorio de pesos ocupa 83,3 GB, lo que da una idea del espacio en disco necesario; la VRAM para inferencia en precisión completa no se detalla en la información disponible.
- Se documenta inferencia en una sola GPU y en múltiples GPU con `--context_parallel_size`, lo que sugiere que configuraciones de una GPU de gama alta pueden ser suficientes para resoluciones y duraciones moderadas.
- No se especifican modelos de GPU concretos (A100, H100, RTX 4090) ni cifras de VRAM en la model card.
- El stack recomendado incluye PyTorch 2.6.0 con CUDA 12.4, FlashAttention-2 2.7.4 y compilación con `--enable_compile`.
- Opciones de despliegue: scripts de inferencia del repositorio oficial (text-to-video, image-to-video, video-continuation, long-video, interactive) y demo con Streamlit; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de vídeo.
- No se publican cifras de latencia ni throughput más allá de la afirmación de generar 720p/30fps "en minutos".

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa numérica fiable. La model card menciona de forma genérica que el rendimiento es comparable a los principales modelos open source de generación de vídeo y a soluciones comerciales recientes, sin nombrarlos ni aportar cifras.

| Modelo | Parametros | Contexto/duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| LongCat-Video | 13,6B | Video de varios minutos, 720p/30fps | MIT | Hugging Face (repo de terceros) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio consultado pertenece a un usuario tercero (Harsh23470) y no al espacio oficial de Meituan; conviene verificar la integridad de los pesos frente al repositorio oficial `meituan-longcat/LongCat-Video`.
- Solo se declaran idiomas inglés y chino; el rendimiento en otros idiomas no está garantizado.
- No se documentan sesgos concretos, pero como modelo generativo de vídeo puede reproducir estereotipos presentes en los datos de entrenamiento.
- Riesgo de artefactos visuales, incoherencias temporales o contenido no fiel al prompt, habitual en modelos de difusión de vídeo; la model card no cuantifica estos fallos.
- El coste computacional es elevado: 83,3 GB de pesos y generación de minutos de vídeo requieren hardware de gama alta y tiempos de inferencia significativos.
- La licencia MIT permite uso comercial, pero el usuario es responsable del contenido generado y de los derechos sobre las imágenes de entrada.
- No hay información publicada sobre cuantizaciones, por lo que reducir la huella de memoria puede no estar soportado de forma oficial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsh23470/LongCat-Video
- Repositorio oficial del modelo: https://huggingface.co/meituan-longcat/LongCat-Video
- Informe técnico (paper): https://huggingface.co/papers/2510.22200
- Página del proyecto: https://meituan-longcat.github.io/LongCat-Video/
- Repositorio de código: https://github.com/meituan-longcat/LongCat-Video
- Licencia: https://huggingface.co/meituan-longcat/LongCat-Video/blob/main/LICENSE
- Twitter del equipo: https://x.com/Meituan_LongCat

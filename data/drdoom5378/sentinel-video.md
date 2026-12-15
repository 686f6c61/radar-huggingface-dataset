# DRDOOM5378/Sentinel-Video

## Resumen

Sentinel-Video es un adaptador LoRA de generación de vídeo texto-a-vídeo publicado por el usuario DRDOOM5378 (firmado como Vijay Kumar Reddy) y construido sobre el modelo base Wan-AI/Wan2.1-T2V-1.3B-Diffusers. Su propósito es especializar el modelo Wan 2.1 de 1.300 millones de parámetros en clips verticales cortos (formato 9:16, 480x832, 16 fps, unos 3 segundos) con estilos concretos como cartoon de programación, cinematográfico, anime, tutorial de código o personajes 3D.

El adaptador se entrenó con un conjunto pequeño y muy específico: 29 clips verticales propios del autor con la etiqueta de estilo "devreel" y 220 clips cortos procedentes del subconjunto OpenVid-1k-split de OpenVid-1M (licencia CC-BY-4.0), filtrados por puntuación estética igual o superior a 5,3 y sin personas mencionadas en el texto, recortados a 9:16. El modelo se distribuye bajo licencia Apache-2.0 y se integra en el ecosistema diffusers mediante `load_lora_weights`.

Su relevancia es limitada pero concreta: es un ejemplo de adaptación ligera (LoRA) de un modelo de difusión de vídeo abierto para un nicho de contenido vertical y estilizado, con un coste de entrenamiento bajo y una huella de inferencia asequible para GPUs de consumo. No obstante, el repositorio no publica métricas de calidad, y el conjunto de entrenamiento es reducido, por lo que debe considerarse un experimento o prototipo más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo de difusión de vídeo (Wan2.1-T2V-1.3B-Diffusers); arquitectura interna del base no detallada en la información disponible |
| Parametros totales | No disponible para el adaptador LoRA; el modelo base Wan2.1-T2V-1.3B tiene 1.300 millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-vídeo; no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea float16 para el pipeline y float32 para el VAE) |
| Idiomas soportados | No disponible (las indicaciones de estilo del prompt están en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos LoRA en subcarpeta `lora`, cargables con diffusers (`load_lora_weights`) |

## Arquitectura y entrenamiento

Sentinel-Video no es un modelo completo, sino un adaptador LoRA que se acopla al pipeline `WanPipeline` de Wan-AI/Wan2.1-T2V-1.3B-Diffusers. El modelo base es un sistema de difusión texto-a-vídeo de 1.300 millones de parámetros; el adaptador modifica un subconjunto de pesos para sesgar la generación hacia clips verticales cortos y estilos visuales concretos. En la información disponible no se detalla la arquitectura interna del base (tipo de backbone, mecanismo de atención, VAE empleado más allá de `AutoencoderKLWan`) ni la configuración exacta de entrenamiento del LoRA (rango, alpha, tasa de aprendizaje, pasos, hardware).

Los datos de entrenamiento son explícitos y pequeños: 29 clips verticales propios del autor, subtitulados con el estilo "devreel", y 220 clips cortos de `finetrainers/OpenVid-1k-split` (subconjunto de OpenVid-1M, CC-BY-4.0) con puntuación estética mayor o igual a 5,3, sin personas mencionadas y recortados al centro en 9:16. Todos los clips son de 480x832, 16 fps y unos 3 segundos. El autor declara que no se usaron Reels de Instagram de otros creadores. No se menciona el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de difusión.

## Capacidades

- Generación de vídeo texto-a-vídeo en formato vertical 9:16 (480x832, 16 fps, aproximadamente 3 segundos, 33 fotogramas en el ejemplo de uso).
- Seguimiento de instrucciones de estilo en el prompt: cartoon de programación ("devreel style"), cinematográfico, anime, tutorial de código y personajes 3D.
- Generación de personajes sintéticos o genéricos; el autor indica explícitamente que no está entrenado para clonar rostros de personas reales.
- Integración con diffusers mediante `WanPipeline` y `load_lora_weights`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; no aplican a un modelo de difusión de vídeo.
- Capacidades multilingües no documentadas; los ejemplos de prompt están en inglés.

## Casos de uso

- Creación de clips verticales para redes sociales: el adaptador genera vídeos de 480x832 y 16 fps con una duración de unos 3 segundos, adecuados para publicaciones cortas en formatos 9:16, con estilos predefinidos como anime o cinematográfico.
- Contenido de nicho para desarrolladores: el estilo "devreel" permite generar escenas cartoon de programación (por ejemplo, un desarrollador escribiendo en un portátil) para reels o tutoriales técnicos, que es el caso para el que se entrenó el adaptador.
- Prototipado rápido de ideas visuales: con un pipeline de diffusers y una GPU de consumo se pueden generar borradores de escenas antes de producir contenido con herramientas más costosas.
- Generación de fondos y transiciones cortas: clips de 3 segundos con estética cinematográfica o 3D pueden servir como material de relleno en montajes de vídeo.
- Experimentación académica con LoRA en difusión de vídeo: el repositorio sirve como referencia de un flujo de entrenamiento ligero sobre Wan2.1-T2V-1.3B con un conjunto de datos pequeño y licencias documentadas.
- Demostraciones interactivas: el cuaderno `sentinel_video_demo.ipynb` levanta una interfaz Gradio en Colab o Kaggle gratuitos para probar prompts y estilos sin infraestructura propia.
- Generación de personajes sintéticos para animáticas: al no estar entrenado con rostros reales, encaja en flujos donde se requiere evitar la clonación de personas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas cuantitativas (FVD, CLIP score, evaluación humana) ni comparaciones con otros adaptadores o modelos de vídeo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base tiene 1.300 millones de parámetros y el ejemplo de uso carga el pipeline en float16 y el VAE en float32 sobre CUDA; como referencia orientativa, un modelo de ese tamaño en float16 requiere del orden de 3-4 GB solo para pesos, más las activaciones del pipeline de difusión de vídeo, que suelen dominar el consumo.
- GPU recomendadas: no especificadas en la información disponible. El autor indica que la demo funciona en una GPU gratuita de Colab o Kaggle, lo que sugiere que cabe en GPUs de consumo con VRAM suficiente (gama RTX con 12-16 GB o superior), aunque no se confirma.
- Cabe en GPU de consumo: probablemente sí, según la afirmación de la demo en Colab/Kaggle, pero sin cifras verificadas.
- Opciones de despliegue: diffusers (`WanPipeline` + `load_lora_weights`) y una interfaz Gradio en cuaderno de Colab/Kaggle. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de vídeo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-Video | LoRA sobre Wan2.1-T2V-1.3B | Base de 1.300 M | Clips de ~3 s, 480x832, 16 fps | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Wan-AI/Wan2.1-T2V-1.3B-Diffusers | Modelo base texto-a-vídeo | 1.300 M | No detallado en la información disponible | Apache-2.0 | Hugging Face |
| Otros adaptadores LoRA para vídeo | LoRA | Variable | Variable | Variable | No disponible en la información proporcionada |

El único comparable directo documentado es el propio modelo base Wan2.1-T2V-1.3B, del que Sentinel-Video hereda arquitectura, licencia y requisitos, añadiendo especialización en formato vertical y estilos concretos. No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy reducido (29 clips propios y 220 clips de OpenVid), lo que limita la generalización y aumenta el riesgo de sobreajuste a los estilos y escenas vistas.
- Ausencia total de benchmarks o métricas de calidad publicadas; no hay evidencia cuantitativa de que el adaptador mejore al base en los estilos declarados.
- El autor advierte de que no está entrenado para clonar rostros de personas reales; aun así, los modelos de difusión pueden generar rostros sintéticos que se parezcan a personas reales por casualidad, con los riesgos legales y éticos asociados.
- Riesgo de artefactos típicos de la difusión de vídeo (parpadeo temporal, incoherencias anatómicas, texto ilegible en pantalla) no evaluado en el repositorio.
- Duración muy corta (unos 3 segundos) y resolución fija de 480x832; no se documenta soporte para otras resoluciones o duraciones.
- Idiomas no documentados; los estilos se activan con indicaciones en inglés.
- Estado del proyecto: el propio autor indica que el estado de entrenamiento y los clips de muestra se añadirán a medida que terminen las ejecuciones, por lo que el repositorio puede estar incompleto.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base y los datos de OpenVid-1M tienen sus propias condiciones (CC-BY-4.0 en el caso de OpenVid) que conviene revisar antes de un despliegue comercial.
- Sin descargas ni likes en el momento de la consulta: no hay comunidad ni validación externa que respalde el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/DRDOOM5378/Sentinel-Video
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Conjunto de datos citado: https://huggingface.co/datasets/finetrainers/OpenVid-1k-split
- Cuaderno de demostración: `sentinel_video_demo.ipynb` (referenciado en la model card, sin URL directa en la información disponible)
- Resultados de búsqueda web: ninguno relevante para el modelo (los enlaces devueltos tratan sobre regalos en Instagram Reels y no guardan relación con Sentinel-Video)

# aidansmyth95/nanoVLM-MobileCLIP-S0-flame27m-grounded-presence-counting-v4

## Resumen

nanoVLM-MobileCLIP-S0-flame27m-grounded-presence-counting-v4 es un modelo de vision-lenguaje (VLM) de investigación publicado por el usuario aidansmyth95 en Hugging Face. Se trata de un fine-tuning del proyecto nanoVLM, una implementación minimalista de un VLM escrita en PyTorch puro (alrededor de 750 líneas de código), pensada para experimentación y entrenamiento eficiente más que para producción. El modelo resultante es muy compacto: 40.189.088 parámetros según los pesos en safetensors, lo que lo sitúa en la gama de los modelos multimodales de bolsillo.

El nombre del checkpoint sugiere una configuración concreta: un encoder visual MobileCLIP-S0, un componente textual de tipo flame27m (un modelo de lenguaje causal de unos 27 millones de parámetros) y un ajuste específico orientado a "grounded presence counting", es decir, tareas de conteo y localización de presencia de objetos en imágenes con anclaje espacial. Conviene señalar que la model card incluida es la genérica de nanoVLM (describe el modelo base de 222M parámetros con SigLIP-B/16 y SmolLM2-135M), por lo que no documenta los detalles reales de este checkpoint concreto.

Su relevancia es fundamentalmente académica y experimental: permite estudiar el comportamiento de un VLM diminuto en tareas de conteo y grounding, ejecutarlo en hardware muy modesto y servir como banco de pruebas para técnicas de entrenamiento multimodal. No es un modelo orientado a uso comercial o despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM tipo nanoVLM: encoder visual (MobileCLIP-S0 segun el nombre del checkpoint) + modelo de lenguaje causal (flame27m segun el nombre del checkpoint) |
| Parametros totales | 40.189.088 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño de nanoVLM: un encoder de visión basado en Vision Transformer que proyecta las imágenes a un espacio de embeddings y un modelo de lenguaje causal que consume esos embeddings junto con los tokens de texto. En este checkpoint, el nombre indica el uso de MobileCLIP-S0 como encoder visual (una variante ligera de CLIP diseñada para eficiencia en dispositivos) y un modelo de lenguaje de aproximadamente 27 millones de parámetros ("flame27m"), lo que da lugar a un total de unos 40 millones de parámetros. La model card genérica de nanoVLM menciona SigLIP-B/16-224-85M y SmolLM2-135M para el modelo base de 222M, pero esos datos no corresponden a este checkpoint concreto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas de este fine-tuning. El sufijo "grounded-presence-counting-v4" sugiere un entrenamiento orientado a tareas de conteo con grounding (localización de objetos y verificación de su presencia), probablemente con datos sintéticos o anotaciones específicas, pero el autor no lo documenta. Tampoco se detalla si se congelaron capas del encoder o del LM durante el ajuste.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text), según el pipeline declarado.
- Descripción y respuesta a preguntas sobre imágenes, dentro de las limitaciones de un modelo de 40M de parámetros.
- Conteo y verificación de presencia de objetos con anclaje espacial (grounding), a juzgar por el nombre del checkpoint; sin documentación oficial que lo confirme.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, audio, vídeo): no disponibles.

## Casos de uso

- Investigación en VLMs minimalistas: el modelo sirve para reproducir y experimentar con arquitecturas de visión-lenguaje en un entorno de pocas líneas de código, ideal para docencia y validación de ideas.
- Pruebas de tareas de conteo y grounding: permite evaluar hasta qué punto un VLM de 40M de parámetros puede localizar y contar objetos en imágenes, como base para comparar con modelos mayores.
- Prototipado rápido en hardware limitado: al ser tan pequeño, se puede entrenar y ejecutar en una GPU de consumo o incluso en CPU, lo que facilita iteraciones rápidas.
- Filtrado preliminar de imágenes en pipelines de datos: podría usarse como clasificador ligero de presencia de objetos antes de pasar a modelos más costosos, aunque su fiabilidad no está validada.
- Educación y divulgación: ejemplo práctico de cómo se compone un VLM (encoder visual + LM) y de cómo se entrena con PyTorch puro.
- Benchmark de eficiencia: referencia para medir latencia y consumo de memoria de un VLM de 40M frente a alternativas mayores en entornos embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (40M de parámetros ocupan unos 160 MB de pesos), por lo que cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU modernas, y también en CPU.
- Opciones de despliegue: la librería declarada es nanovlm (repositorio github.com/huggingface/nanoVLM); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y al no haber pesos GGUF no es directamente compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (nanoVLM-MobileCLIP-S0-flame27m) | 40,2M | no disponible | MIT | Hugging Face |
| nanoVLM-222M (modelo base) | 222M | no disponible | MIT (segun repositorio) | Hugging Face |
| SmolVLM-256M (referencia de la familia Smol) | ~256M | no disponible en la informacion | Apache 2.0 (segun su model card) | Hugging Face |

La comparación se limita a datos de tamaño y licencia; no hay información de rendimiento publicada para este checkpoint que permita comparar calidades.

## Limitaciones y advertencias

- La model card es la genérica de nanoVLM y no describe este checkpoint: los datos de arquitectura, entrenamiento y uso que aparecen en ella corresponden al modelo base de 222M, no a este de 40M.
- Riesgo elevado de alucinación y de respuestas incorrectas en tareas de conteo o grounding, dado el reducido tamaño del modelo y la ausencia de evaluación publicada.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento correcto en castellano ni en ningún otro idioma.
- Sin datos de sesgos; un modelo entrenado con datasets no documentados puede heredar sesgos de esos datos.
- Licencia MIT, que permite uso comercial, pero la falta de documentación y de benchmarks desaconseja su uso en producción sin una evaluación propia exhaustiva.
- No hay pesos cuantizados ni soporte declarado para frameworks de despliegue estándar, lo que limita su integración en infraestructuras existentes.
- Modelo de investigación con 24 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidansmyth95/nanoVLM-MobileCLIP-S0-flame27m-grounded-presence-counting-v4
- Modelo base nanoVLM-222M: https://huggingface.co/lusxvr/nanoVLM-222M
- Repositorio nanoVLM: https://github.com/huggingface/nanoVLM

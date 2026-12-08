# mostafafaytuyt/Wan2.1-T2V-14B

## Resumen

Wan2.1-T2V-14B es un modelo de generación de vídeo a partir de texto (text-to-video) desarrollado por el equipo Wan-AI (Alibaba). Forma parte de la suite Wan2.1, un conjunto de modelos fundacionales de vídeo publicados en febrero de 2025 con licencia Apache 2.0. El modelo resuelve la tarea de sintetizar clips de vídeo coherentes temporalmente a partir de una descripción textual, y destaca por ser, según sus autores, el primer modelo de vídeo capaz de generar texto legible tanto en chino como en inglés dentro de las escenas.

Esta ficha corresponde a una republicación del checkpoint oficial en el repositorio del usuario mostafafaytuyt, que replica los pesos originales de Wan-AI/Wan2.1-T2V-14B. El modelo cuenta con 14.288.491.584 parámetros en formato safetensors (aproximadamente 14,3 mil millones) y un tamaño de repositorio de 69,1 GB, lo que refleja pesos en precisión alta (probablemente bf16/fp16 junto con el VAE y el codificador de texto).

La relevancia del modelo radica en su rendimiento declarado como estado del arte entre modelos abiertos y su soporte de resoluciones 480P y 720P, además de una variante ligera (T2V-1.3B) que cabe en GPUs de consumo. La arquitectura concreta (tipo de backbone, número de capas, etc.) no se detalla en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión para vídeo; detalles del backbone no especificados) |
| Parametros totales | 14.288.491.584 (aprox. 14,3 B) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (modelo de difusión; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en, zh (inglés y chino, incluyendo generación de texto en escena en ambos idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un generador de vídeo condicionado por texto basado en difusión, integrado en la librería diffusers. La información proporcionada no detalla el número de capas, el tipo exacto de transformer de difusión ni la composición del dataset de entrenamiento (número de tokens, proporción de vídeo/texto, etc.). Sí se menciona un componente clave: Wan-VAE, un VAE de vídeo diseñado para codificar y decodificar vídeos en 1080P de cualquier duración preservando la información temporal, lo que lo convierte en la base tanto para generación de vídeo como de imagen.

No se documentan en la información disponible detalles sobre RLHF, DPO, número de pasos de entrenamiento ni innovaciones como decodificación especulativa. La model card indica únicamente que el modelo se entrenó para generar vídeo a 480P y 720P y que soporta 10 pasos de inferencia (`num_inference_steps: 10`) según los parámetros de inferencia declarados. Tampoco se especifica el proceso de alineación ni la curación del dataset.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en resoluciones 480P y 720P.
- Generación de texto en escena en chino e inglés, capacidad poco común en modelos de vídeo.
- Alta dinámica de movimiento y calidad visual, según declara el autor.
- Soporte de inferencia multi-GPU para el modelo de 14B.
- Integración prevista con diffusers (la model card lista la integración con diffusers como tarea pendiente en el momento de la publicación original; este repositorio ya se etiqueta como `diffusers`).
- La suite Wan2.1 cubre además otras tareas (image-to-video, edición de vídeo, text-to-image, video-to-audio), aunque este checkpoint concreto es solo text-to-video.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no aplica a un modelo generativo de vídeo).

## Casos de uso

- Generación de clips publicitarios: crear vídeos cortos a 720P a partir de un brief textual para prototipado rápido de campañas, aprovechando la coherencia temporal del Wan-VAE.
- Previsualización de storyboards: convertir guiones en vídeos de referencia para equipos de cine o animación antes de la producción final.
- Creación de contenido para redes sociales: generar clips de 480P con movimiento dinámico para publicaciones, reduciendo coste frente a rodaje real.
- Generación de material didáctico: producir animaciones explicativas con texto en pantalla en inglés o chino, gracias a la capacidad de renderizar texto legible.
- Prototipado de videojuegos: generar cinemáticas o fondos animados a partir de descripciones para validar dirección artística.
- Investigación en generación de vídeo: usar el checkpoint como baseline abierto (Apache 2.0) para experimentos de difusión, fine-tuning o evaluación comparativa.
- Localización de contenido: generar variantes de un mismo vídeo con rótulos en chino o inglés sin rehacer la escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card afirma de forma cualitativa que el modelo "supera consistentemente a los modelos open source existentes y a soluciones comerciales de estado del arte en múltiples benchmarks", pero no se aportan cifras concretas (VBench, FVD, etc.) en el material proporcionado.

## Requisitos de hardware

- El checkpoint de 14B ocupa 69,1 GB en el repositorio (pesos en precisión alta más componentes auxiliares), por lo que la inferencia en fp16/bf16 requiere del orden de 28-30 GB solo para los pesos del transformer, más memoria para el VAE y el codificador de texto.
- Se recomienda GPU de datacenter: A100 (40/80 GB) o H100 para ejecución cómoda a 720P; también es viable en configuraciones multi-GPU.
- En GPUs de consumo (RTX 4090 de 24 GB) el modelo de 14B no cabe íntegramente sin técnicas de offloading o cuantización; la variante T2V-1.3B sí está pensada para GPUs de consumo (8,19 GB de VRAM según el autor).
- Opciones de despliegue: scripts oficiales del repositorio GitHub de Wan2.1 (soporte multi-GPU), diffusers, y previsiblemente llama.cpp/Ollama no aplican al ser un modelo de difusión; ComfyUI estaba listado como integración pendiente.
- Latencia: el autor indica que el modelo de 1.3B genera un vídeo de 5 segundos a 480P en unos 4 minutos en una RTX 4090 sin optimizaciones. No se proporciona latencia para el modelo de 14B.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto/duracion | Licencia | Texto en escena |
|---|---|---|---|---|---|
| Wan2.1-T2V-14B | ~14,3 B | 480P y 720P | no disponible | Apache 2.0 | Sí (en/zh) |
| Wan2.1-T2V-1.3B | ~1,3 B | 480P (720P inestable) | no disponible | Apache 2.0 | no disponible |
| Alternativas open source de text-to-video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos competidores (por ejemplo, otros T2V open source) que permitan una comparación cuantitativa rigurosa. La comparación se limita a la variante ligera de la misma familia.

## Limitaciones y advertencias

- No se documentan sesgos específicos en la información disponible; como modelo entrenado con datos web a gran escala, es previsible que herede sesgos de representación.
- Riesgo de alucinación visual: puede generar anatomías incorrectas, físicas inconsistentes o texto en escena mal formado, especialmente en resoluciones bajas o prompts ambiguos.
- El modelo solo soporta prompts en inglés y chino; el rendimiento con otros idiomas no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del repositorio original (Wan-AI) y de los componentes auxiliares (VAE, codificador de texto) antes de producción.
- Este repositorio es una republicación de terceros (mostafafaytuyt) con 0 descargas y 0 likes; para producción se recomienda usar el checkpoint oficial de Wan-AI para garantizar integridad y soporte.
- El tamaño de 69,1 GB y los 14B parámetros implican costes de hardware elevados; no es desplegable en GPUs de consumo sin optimizaciones.
- No se especifican límites de duración de vídeo ni de resolución más allá de 720P.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/mostafafaytuyt/Wan2.1-T2V-14B
- Checkpoint oficial T2V-14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B
- Organización Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- Repositorio GitHub: https://github.com/Wan-Video/Wan2.1
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Blog: https://wanxai.com
- Discord: https://discord.gg/p5XbdQV7
- Paper: anunciado como "coming soon" en la model card, sin enlace disponible.

# ling0322/libwaifu-illustrious-xl-v2.0

## Resumen

libwaifu-illustrious-xl-v2.0 es una conversión de formato del modelo de difusión texto-a-imagen Illustrious-XL-v2.0 (checkpoint STABLE) de OnomaAIResearch, publicada por el desarrollador ling0322 para que sea legible directamente por libwaifu, su motor de inferencia. No se trata de un fine-tune ni de un reentrenamiento: los pesos son los originales de Illustrious, redistribuidos en un contenedor distinto (un manifiesto YAML más ficheros safetensors troceados) para que la herramienta `waifu` pueda cargarlos sin conversión previa.

El modelo subyacente es un SDXL especializado en ilustración de estilo anime, entrenado con etiquetas de Danbooru en lugar de prompts en lenguaje natural, lo que lo hace especialmente adecuado para la generación de personajes y escenas con control fino mediante tags. La variante STABLE corresponde a la fase final del schedule de cosine annealing de la versión 2.0, descrita por el autor como más estable en generación que los pesos previos.

La relevancia de este repositorio es fundamentalmente práctica: elimina el paso de conversión para usuarios de libwaifu, ofrece un troceado de pesos que permite descargas paralelas y reanudables, y conserva la licencia CreativeML OpenRAIL-M del modelo original. El repositorio ocupa 14,2 GB e incluye tanto el codificador como el decodificador del VAE, por lo que admite también imagen-a-imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Latent diffusion (SDXL): U-Net, dos text encoders CLIP y VAE |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; tokenizer CLIP con límite estándar) |
| Tipos de cuantización | float16 para U-Net y ambos text encoders; VAE en mayor precisión (no cabe en float16) |
| Idiomas soportados | no disponible (prompting mediante tags de Danbooru, predominantemente en inglés) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (4 shards) + manifiesto YAML + tokenizer.json |

## Arquitectura y entrenamiento

La arquitectura es la de Stable Diffusion XL: un U-Net de difusión latente que opera sobre representaciones comprimidas por un VAE, condicionado por dos text encoders CLIP. El modelo es de predicción epsilon, que es el tipo que consume el sampler Euler de libwaifu. En esta conversión, U-Net y text encoders se almacenan en float16, mientras que el VAE se mantiene en una precisión mayor porque desborda float16. El repositorio incluye las dos mitades del autoencoder, habilitando tanto texto-a-imagen como imagen-a-imagen.

El entrenamiento corresponde al modelo original de OnomaAIResearch: Illustrious-XL-v2.0 con schedule de cosine annealing, del cual STABLE es el checkpoint de la última fase de annealing. Se trata de un modelo afinado sobre SDXL con datos de ilustración etiquetados al estilo Danbooru, no de un modelo entrenado desde cero. No se dispone en la información proporcionada de detalles sobre volumen de tokens, composición del dataset ni uso de RLHF o DPO. La conversión en sí no modifica los pesos: solo cambia el contenedor, y el resultado es idéntico byte a byte a la inferencia con el modelo sin trocear.

## Capacidades

- Generación de imágenes a partir de prompts compuestos por tags de Danbooru, con la sintaxis habitual `<1girl/1boy/1other>, <personaje>, <serie>, <artistas>, <tags generales>`.
- Imagen-a-imagen: al incluir ambas mitades del VAE, puede partir de una imagen de referencia además de un prompt.
- Control fino de composición, personajes y estilos mediante tags, incluyendo referencias a series y artistas concretos.
- Generación de ilustración de estilo anime con calidad de SDXL.
- Inferencia mediante el motor libwaifu con el identificador `sdxl:illust` o `sdxl:illust:v2.0`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de imagen.
- No dispone de modo thinking, visión de entrada para descripción ni capacidades de audio.

## Casos de uso

- Generación de ilustraciones para fan art y proyectos personales: el modelo responde a tags de personaje y serie, lo que permite reproducir diseños conocidos con control sobre pose, vestuario y encuadre mediante tags adicionales.
- Creación de assets para videojuegos indie y prototipos: generación rápida de retratos de personajes y sprites conceptuales con estilos consistentes definidos por una lista fija de tags de calidad y artista.
- Iteración sobre una imagen existente mediante imagen-a-imagen: útil para refinar un boceto o cambiar el estilo de una ilustración manteniendo la composición, gracias al VAE completo incluido en el repositorio.
- Producción de ilustraciones para publicaciones en redes y blogs: con 30 pasos y CFG 5 como punto de partida, se obtienen resultados utilizables con un coste computacional moderado.
- Exploración artística y estudios de estilo: la posibilidad de mezclar tags de artistas y series permite generar variaciones sistemáticas para análisis comparativo de estilos.
- Integración en pipelines automatizados de generación por lotes: el manifiesto YAML legible y editable facilita fijar parámetros por defecto y versionar la configuración junto al resto del proyecto.
- Docencia y demostraciones de difusión latente: al ser pesos estándar en safetensors legibles por torch y numpy, sirve para ilustrar el funcionamiento interno de un SDXL sin necesidad de frameworks adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el conjunto de pesos ronda los 7 GB en float16; con overhead de activaciones y VAE en mayor precisión, se recomienda un mínimo de 10-12 GB de VRAM para resolución SDXL estándar (1024x1024).
- GPU recomendadas: NVIDIA A100 o H100 para generación por lotes y alta concurrencia; RTX 4090 (24 GB) para uso intensivo en una sola GPU.
- GPU de consumo: cabe en RTX 3090, RTX 4090 y, con gestión de memoria ajustada, en tarjetas de 12 GB como la RTX 3060 de 12 GB o la RTX 4070. Por debajo de 10 GB requeriría offloading a RAM o cuantización adicional no incluida en el repositorio.
- Opciones de despliegue: el motor propietario libwaifu (`waifu draw -m sdxl:illust`), o cualquier runtime compatible con SDXL que lea safetensors y el tokenizer CLIP de Stability (diffusers, ComfyUI, A1111) tras adaptar el manifiesto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| libwaifu-illustrious-xl-v2.0 | no disponible | no aplica | sin benchmarks publicados | creativeml-openrail-m | Hugging Face, vía libwaifu |
| OnomaAIResearch/Illustrious-XL-v2.0 | no disponible | no aplica | sin benchmarks publicados en esta ficha | creativeml-openrail-m | Hugging Face (modelo fuente) |
| WAI (publicado junto a este para libwaifu) | no disponible | no aplica | sin benchmarks publicados | no disponible | Hugging Face, vía libwaifu |
| NoobAI (publicado junto a este para libwaifu) | no disponible | no aplica | sin benchmarks publicados | no disponible | Hugging Face, vía libwaifu |

WAI y NoobAI son, según la model card, fine-tunes entrenados a partir de Illustrious, por lo que comparten linaje y formato de prompting. La diferencia principal frente a este repositorio es que aquí los pesos son los oficiales sin modificar.

## Limitaciones y advertencias

- El prompting debe hacerse con tags de Danbooru; los prompts en lenguaje natural no producen los resultados esperados.
- La model card de Onoma no publica prompts ni ajustes de sampler recomendados: los valores del manifiesto (30 pasos, CFG 5) son herencia del formato, no recomendación del autor original.
- Riesgo de sesgos y contenido no deseado inherente a los datasets de ilustración etiquetados: posibles sesgos de representación y reproducción de estilos de artistas concretos.
- Riesgo de alucinación visual: anatomía incorrecta, artefactos en manos y texto, y coherencia limitada en escenas con muchos personajes.
- La licencia CreativeML OpenRAIL-M permite uso comercial pero impone restricciones de uso que se heredan en cualquier obra derivada; no es MIT como libwaifu.
- Los pesos no están cuantizados ni optimizados para VRAM reducida; no se incluyen variantes GGUF ni de 8 bits.
- El troceado en cuatro safetensors exige mantener todos los ficheros y el manifiesto en el mismo directorio; el manifiesto referencia los vecinos por nombre de fichero y no sigue rutas externas.
- No hay información sobre idiomas soportados más allá del etiquetado en inglés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ling0322/libwaifu-illustrious-xl-v2.0
- Modelo base: https://huggingface.co/OnomaAIResearch/Illustrious-XL-v2.0
- Repositorio de libwaifu: https://github.com/ling0322/libwaifu
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license

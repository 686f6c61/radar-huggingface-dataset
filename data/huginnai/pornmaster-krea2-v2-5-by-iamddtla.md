# HuginnAI/PornMaster-Krea2-V2.5-by-iamddtla

## Resumen

PornMaster Krea2 V2.5 es un fine-tune del modelo de generación de imágenes Krea-2-Turbo (arquitectura DiT, Diffusion Transformer) orientado a contenido para adultos sin censura. Lo publica el usuario HuginnAI en Hugging Face a partir de un checkpoint original alojado en CivitAI, y el repositorio distribuye únicamente los pesos del DiT (en BF16 y cuantizaciones GGUF), sin modificar los pesos respecto al original.

El modelo resuelve la generación text-to-image de contenido NSFW manteniendo, según su autor, la estética y los rasgos faciales del modelo base con mínima degradación, y priorizando la compatibilidad con LoRAs. Es relevante para desarrolladores que construyen pipelines de generación de imágenes en ComfyUI con modelos abliterated/uncensored, aunque su uso está restringido a audiencias adultas y sujeto a la licencia del modelo base.

El repositorio pesa 94,9 GB e incluye pesos de 12.820.073.036 parámetros (metadatos del Hub). El autor recomienda la versión V4 o V5 para usos nuevos, ya que V2.5 es una versión antigua dentro de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT); solo se distribuyen pesos DiT |
| Parametros totales | 12.820.073.036 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no LLM) |
| Tipos de cuantizacion | BF16 (copia byte a byte del original) y GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors, GGUF |
| Modelo base | krea/Krea-2-Turbo |
| Pipeline | text-to-image |
| Tamano del repositorio | 94,9 GB |
| Descargas / likes | 684 / 0 |

## Arquitectura y entrenamiento

El modelo es un fine-tune de un Diffusion Transformer (DiT) sobre Krea-2-Turbo. El repositorio no incluye el VAE ni el text encoder: para inferencia hay que descargar el VAE del repositorio de Comfy-Org y un text encoder Qwen3-VL-4B "heretic" (abliterated) de DreamFast, además del runtime ComfyUI-GGUF de City96.

Según la nota del autor, el entrenamiento se centró en mejorar genitales y rasgos NSFW minimizando el impacto sobre el estilo por defecto y los rostros del modelo base, manteniendo compatibilidad con LoRAs. No se documentan en la información disponible el número de tokens, la composición del dataset ni si hubo etapas de RLHF/DPO o refinamiento con preferencias. El autor indica que cada versión (v2.5, v3.1, v4, v5) se entrenó con imágenes distintas y con LoRAs fusionados distintos.

## Capacidades

- Generación text-to-image (T2I) de contenido para adultos sin censura.
- Generación image-to-image (i2i) mediante workflows publicados por el autor en CivitAI.
- Compatibilidad con LoRAs, especialmente en versiones posteriores (V5 destaca por compatibilidad con LoRAs de personaje).
- Control de estilos de Krea 2 mediante ComfyUI-NO8D-controls.
- Control de "zoom" mediante prompts (artículo del autor en CivitAI).
- Soporte de cuantización GGUF para reducir requisitos de VRAM.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio; es un modelo de difusión, no un LLM.

## Casos de uso

- Generación de imágenes para adultos en pipelines de ComfyUI: el modelo se integra como nodo DiT con VAE de Comfy-Org y text encoder Qwen3-VL-4B heretic, permitiendo T2I con cuantizaciones GGUF para ajustar VRAM.
- Flujos image-to-image: el autor publica un workflow i2i específico en CivitAI que permite partir de una imagen de referencia y aplicar el estilo del checkpoint.
- Personalización con LoRAs de personaje: la versión V2.5 mantiene compatibilidad con LoRAs, útil para proyectos que combinan checkpoints con LoRAs temáticos.
- Control de encuadre mediante prompts: el artículo "Controlling Zoom With Words Alone" permite ajustar el zoom sin LoRAs de cámara, útil en composición de escenas.
- Investigación sobre fine-tuning de DiT: el repositorio documenta el proceso de fine-tune sobre Krea-2-Turbo con pesos BF16 sin modificar, sirviendo como referencia reproducible.
- Evaluación de cuantizaciones GGUF en modelos de difusión: al ofrecer BF16 y GGUF del mismo checkpoint, permite comparar calidad y VRAM entre formatos en un entorno ComfyUI-GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; con 12.820 millones de parámetros en BF16 los pesos del DiT ocupan aproximadamente 25,6 GB, por lo que la inferencia en BF16 requiere GPU de 24-32 GB o más, sumando VAE y text encoder Qwen3-VL-4B.
- Las cuantizaciones GGUF permiten reducir la huella de VRAM; el repositorio no detalla los niveles Q disponibles ni sus tamaños.
- GPU recomendadas: no disponible en la información; por tamaño de pesos, encajan A100, H100, RTX 4090 (24 GB con cuantización) y GPUs de 32 GB o más en BF16.
- Opciones de despliegue: ComfyUI con ComfyUI-GGUF (City96); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un DiT).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PornMaster Krea2 V2.5 | 12.820 M (DiT) | no aplica | other | Fine-tune NSFW de Krea-2-Turbo, solo pesos DiT |
| Krea-2-Turbo (base) | no disponible | no aplica | no disponible | Modelo base oficial; sin fine-tune NSFW |
| PornMaster Krea2 V4 / V5 | no disponible | no aplica | other | Versiones posteriores del mismo autor; V5 con mejor compatibilidad de LoRAs |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Contenido NSFW y para adultos: el repositorio está etiquetado como "not-for-all-audiences" y "uncensored"; no debe desplegarse en entornos sin control de edad.
- Licencia "other": las condiciones exactas no están detalladas en la información disponible; hay que revisar la licencia del modelo base Krea-2-Turbo antes de uso comercial.
- Solo se distribuyen pesos DiT: sin VAE ni text encoder no es funcional por sí solo; requiere descargar módulos adicionales.
- Idioma: solo inglés en los metadatos; el comportamiento con prompts en otros idiomas no está documentado.
- Riesgo de sesgos y de contenido no deseado: el autor menciona que versiones posteriores reducen la aparición aleatoria de líquidos, lo que sugiere que en V2.5 puede ocurrir con más frecuencia.
- Versión antigua: el autor recomienda V4 o V5 para nuevos proyectos; V2.5 tiene menos compatibilidad con LoRAs que V5.
- Sin benchmarks publicados: no hay métricas objetivas de calidad o fidelidad frente al base.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomía incorrecta o artefactos; no hay evaluación cuantitativa disponible.

## Enlaces

- Hugging Face: https://huggingface.co/HuginnAI/PornMaster-Krea2-V2.5-by-iamddtla
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Fuente original en CivitAI: https://civitai.red/models/2735032/pornmaster-krea2?modelVersionId=3171380
- VAE (Comfy-Org): https://huggingface.co/Comfy-Org/Krea-2/tree/main/vae
- Text encoder Qwen3-VL-4B heretic (DreamFast): https://huggingface.co/DreamFast/Qwen3-VL-4b-Heretic-ComfyUI/tree/main
- ComfyUI-GGUF (City96): https://github.com/city96/ComfyUI-GGUF
- Workflow T2I: https://civitai.red/models/2755986/pornmaster-krea2-turbo-t2i-workflow?modelVersionId=3101062
- Workflow i2i: https://civitai.red/models/2787374/pornmaster-krea2-i2i-workflow
- ComfyUI-NO8D-controls: https://github.com/no8d/ComfyUI-NO8D-controls
- Articulo sobre zoom con prompts: https://civitai.red/articles/32410/controlling-zoom-with-words-alone
- Nueva version (V4): https://huggingface.co/HuginnAI/PornMaster-Krea2-V4-by-iamddtla

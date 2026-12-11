# AI-KSK/ksk-video-177-comfyui-workflows

## Resumen

AI-KSK/ksk-video-177-comfyui-workflows es un repositorio de Hugging Face que no contiene pesos de modelo, sino la documentación en inglés de un tutorial sobre flujos de trabajo de ComfyUI para el modelo Anima 2B, un generador de imágenes de anime de 2.000 millones de parámetros desarrollado con Comfy Org. El repositorio, publicado por el usuario AI-KSK, incluye un README con la tabla de parámetros extraída del grafo JSON de ComfyUI, pero no distribuye ni el JSON del workflow ni los archivos de pesos.

El modelo subyacente, Anima 2B, está entrenado sobre millones de imágenes de anime y 800.000 obras de arte no anime, sin datos sintéticos (ninguna imagen generada por IA). El tutorial cubre tres flujos: texto a imagen, conversión imagen a imagen con control de denoise y upscale por mosaicos (tiled upscale) para superar la resolución nativa limitada del modelo. Es una versión preview, no acelerada, y el autor estima que puede ejecutarse con 6 GB de VRAM, posiblemente 4 GB.

La relevancia de este repositorio es limitada como artefacto técnico: es material didáctico y de promoción, con enlaces de afiliado y códigos de invitación en el README. No es un modelo desplegable por sí mismo, y quien quiera usarlo debe obtener los pesos (anima-preview.safetensors), el codificador de texto Qwen3 y el VAE por canales externos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión para texto a imagen; el repositorio no detalla la arquitectura interna) |
| Parámetros totales | 2.000 millones (Anima 2B, según el README) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; usa Qwen3-0.6B como codificador de texto) |
| Tipos de cuantización | no disponible (se mencionan archivos safetensors sin especificar precisión) |
| Idiomas soportados | inglés (prompts en inglés; el codificador Qwen3 es multilingüe pero el tutorial recomienda inglés) |
| Licencia | other (licencia no estándar; el README no detalla términos) |
| Formato de pesos | safetensors (anima-preview.safetensors, qwen_3_06b_base.safetensors, qwen_image_vae.safetensors); el repositorio en sí no incluye pesos |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de Anima 2B más allá de describirlo como un modelo de difusión para generación de imágenes de anime construido con Comfy Org. El pipeline emplea tres componentes separados: el UNET principal (anima-preview.safetensors), el codificador de texto Qwen3-0.6B en modo stable_diffusion y el VAE qwen_image_vae.safetensors. El sampler es er_sde con scheduler simple, cfg 4 y entre 30 y 31 pasos según el flujo.

En cuanto a datos de entrenamiento, el README afirma que se usaron millones de imágenes de anime y 800.000 obras de arte no anime, sin datos sintéticos. No se especifican el número exacto de tokens o imágenes, la composición detallada del dataset, ni si hubo técnicas de alineación como RLHF o DPO (no aplicables habitualmente a modelos de difusión, pero no se confirma). Tampoco se detalla ninguna innovación técnica de arquitectura; la única particularidad operativa destacada es el uso de upscale por mosaicos con solapamiento aproximado de 0,35 y ruido bajo para superar la resolución nativa.

## Capacidades

- Generación de imágenes de anime a partir de texto (text-to-image) con resolución latente de 1024x1024 y batch 1.
- Conversión de imagen a imagen (image-to-image) de fotos o renders 3D a estilo anime, con control de denoise cercano a 0,7.
- Upscale por mosaicos (tiled upscale) para producir imágenes de resolución superior a la nativa del modelo.
- Etiquetado automático de imágenes mediante Qwen3-VL para generar descripciones que alimentan el flujo imagen a imagen.
- Soporte de LoRA de personajes y franquicias (el ejemplo del grafo usa un LoRA de Gundam RX-78).
- Prompts en inglés; no se documenta soporte multilingüe de prompts.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada general ni audio.

## Casos de uso

- Generación de ilustraciones de personajes anime para prototipado rápido: el flujo texto a imagen con 30 pasos y cfg 4 produce un primer borrador en 1024x1024 que luego se amplía con el flujo de mosaicos.
- Conversión de fotografías o renders 3D a estética anime: el flujo imagen a imagen con denoise 0,7 conserva la composición original mientras aplica el estilo, útil para adaptar arte conceptual a un pitch de animación.
- Producción de fondos y assets para proyectos de animación independiente: el upscale por mosaicos permite alcanzar resoluciones de producción partiendo de la resolución nativa limitada del modelo.
- Etiquetado y descripción automática de un catálogo de imágenes: el pase de caption con Qwen3-VL genera descripciones que pueden reutilizarse como prompts o metadatos en un pipeline de gestión de assets.
- Estilización por lotes en un estudio pequeño: al estimarse 6 GB de VRAM (posiblemente 4 GB), el modelo cabe en GPU de consumo y permite iterar localmente sin infraestructura dedicada.
- Integración en flujos de ComfyUI para artistas técnicos: los grafos de 10, 13 y 26 nodos sirven como plantilla para encadenar generación, conversión y ampliación con LoRA de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6 GB según el autor, posiblemente 4 GB; es una inferencia a partir del tamaño de los archivos del modelo y del codificador, no una medición real.
- GPU recomendadas: no se especifican modelos concretos; por el rango de VRAM, cabría en GPU de consumo tipo RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, según la estimación del autor (no verificada).
- Opciones de despliegue: ComfyUI es el entorno documentado; los flujos se distribuyen a través de la página de RunningHub y de la release del episodio, no como JSON en el repositorio.
- Latencia y throughput: no disponibles; el README advierte que es una versión preview no acelerada que requiere el presupuesto completo de pasos (30-31) para obtener buena calidad.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones comparables de otros modelos de generación de anime, por lo que no es posible establecer una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio no contiene pesos, JSON de workflow ni portadas: solo el README y la tabla de parámetros. Los archivos del grafo están en la release del episodio y en RunningHub.
- Es una versión preview, no acelerada: necesita el presupuesto completo de pasos para obtener resultados correctos.
- La resolución nativa es pequeña; el upscale es obligatorio para tamaños de producción.
- Los LoRA de personajes y franquicias tienen sus propias licencias; el ejemplo del grafo usa un LoRA de Gundam de terceros.
- La licencia es "other" y no se detallan sus términos, lo que impide confirmar si se permite uso comercial.
- El README contiene enlaces de afiliado (88API) y códigos de invitación en los enlaces de RunningHub; parte del contenido tiene carácter promocional.
- La estimación de 4-6 GB de VRAM es una inferencia del autor, no una medición; el consumo real puede ser mayor.
- Riesgo de sesgos y alucinación visual: no se documentan evaluaciones de sesgo ni de fidelidad de generación.
- Soporte de idioma limitado a prompts en inglés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-177-comfyui-workflows
- Tutorial en YouTube: https://www.youtube.com/watch?v=J2A8JWDCUhk
- Vídeo original en Bilibili: https://www.bilibili.com/video/BV1FscqzREni
- RunningHub - Anima tiled upscale: https://www.runninghub.ai/post/2072999248792428544?inviteCode=rh-v1111
- RunningHub - Anima image-to-image: https://www.runninghub.ai/post/2072999249761312768?inviteCode=rh-v1111
- RunningHub - Anima text-to-image: https://www.runninghub.ai/post/2072999249316716544?inviteCode=rh-v1111
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-177-comfyui-workflows
- Colección de modelos del autor (Quark): https://pan.quark.cn/s/20c6f6f8d87b
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3

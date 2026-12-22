# Hearmeman/minimax-h3-loras

## Resumen

Hearmeman/minimax-h3-loras es un repositorio de adaptadores LoRA para el modelo base MiniMaxAI/MiniMax-H3, publicado por el usuario Hearmeman (HearmemanAI). No es un modelo de lenguaje ni un generador de vídeo autónomo: es una colección de pesos LoRA (safetensors) que se cargan sobre MiniMax-H3 para especializar su comportamiento en generación de vídeo texto-a-vídeo e imagen-a-vídeo, con contenido explícitamente etiquetado como NSFW y restringido a mayores de edad.

El repositorio funciona como espejo de los LoRA publicados por el mismo autor en CivitAI, con checksums SHA-256 coincidentes, de modo que los pesos puedan descargarse mediante una URL `resolve` sin necesidad de cuenta. La colección se organiza en dos familias: adaptadores de "acción" (entrenados sobre vídeo) y adaptadores de "anatomía" (entrenados sobre imágenes fijas), diseñados para apilarse bajo LoRA de personaje o escena.

Su relevancia es de nicho: con 131.064 descargas y 203 likes, es un recurso muy descargado dentro del ecosistema ComfyUI para generación de vídeo con MiniMax-H3, pero su uso está condicionado por la licencia comunitaria del modelo base y por el carácter sensible del contenido. El tamaño total del repositorio es de 6,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre el modelo base MiniMaxAI/MiniMax-H3 |
| Parametros totales | No disponible (el repositorio contiene múltiples adaptadores de 78 MB a 626 MB en safetensors) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors, presumiblemente fp16/bf16) |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license (etiqueta `other`), heredada del modelo base |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los archivos son adaptadores LoRA (Low-Rank Adaptation) que se aplican sobre MiniMax-H3, el modelo de generación de vídeo de MiniMax. La model card no documenta la arquitectura interna del modelo base ni el rango, alpha o capas objetivo de los LoRA, ni el número de pasos de entrenamiento, el dataset o el uso de técnicas como RLHF o DPO. Tampoco se indica si el ajuste se realizó sobre el modelo completo o sobre componentes concretos (por ejemplo, el módulo de atención temporal).

Lo que sí se documenta es la metodología de entrenamiento por familias: los adaptadores de acción se entrenaron sobre vídeo para enseñar al modelo movimientos y acciones, mientras que los adaptadores de anatomía se entrenaron sobre imágenes fijas para enseñar la apariencia de partes del cuerpo. Los adaptadores son de concepto único y apilables, con lo que se combinan con LoRA de personaje o de escena ya cargados. Cada adaptador tiene su propia palabra de activación (trigger word) cuando aplica, y la model card recomienda rangos de fuerza (strength) concretos, por ejemplo 0,6–1,0 para HMNSFW V3, 0,5–0,9 para HMNSFW V2.5 con `hmmotion`, o 0,5 o menos para HMNSFW V2.

## Capacidades

- Generación de vídeo texto-a-vídeo e imagen-a-vídeo sobre MiniMax-H3, especializada en contenido NSFW.
- Adaptadores de acción entrenados en vídeo para movimientos y acciones concretas.
- Adaptadores de anatomía entrenados en imágenes fijas para representar partes del cuerpo.
- Apilamiento de LoRA: los adaptadores de concepto único se combinan con LoRA de personaje o escena.
- Palabras de activación (trigger words) por adaptador, como `hmmotion`, `cumshot`, `hmsquirt`, `Pussy`, `vagina` o `anus`, y uso sin trigger en prosa para HMNSFW V3.
- Control de intensidad mediante fuerza del LoRA, con valores recomendados por versión.
- Integración con ComfyUI mediante flujos de trabajo del autor.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente: no es un modelo de lenguaje.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Producción de vídeo para adultos en ComfyUI: cargar el LoRA de acción adecuado sobre MiniMax-H3 con una fuerza de 0,6–1,0 y un LoRA de personaje, y generar clips texto-a-vídeo o imagen-a-vídeo con la estética y el movimiento buscados.
- Creación de personajes consistentes: apilar un LoRA de anatomía (por ejemplo HMPussy V2) bajo un LoRA de personaje para mantener coherencia anatómica entre planos y escenas.
- Flujos de trabajo reproducibles en la nube: desplegar la plantilla All-in-One de Runpod del autor, seleccionar MiniMax-H3 en la aplicación web y pegar la URL `resolve` del LoRA desde este repositorio, sin necesidad de cuenta en CivitAI.
- Automatización de pipelines de generación por lotes: descargar los safetensors por URL directa con checksum SHA-256 verificable y encadenar generaciones con distintos adaptadores y fuerzas en un script de ComfyUI.
- Archivo y auditoría de versiones: usar el repositorio como espejo con checksums coincidentes con CivitAI para fijar una versión concreta de un adaptador (por ejemplo HMCumshot V4 frente a V3) en un entorno de producción.
- Investigación sobre ajuste fino de modelos de vídeo: comparar adaptadores entrenados en vídeo (acción) frente a adaptadores entrenados en imágenes fijas (anatomía) para estudiar la transferencia de conceptos entre modalidades.
- Distribución sin registro: servir los pesos desde un espejo propio o un CDN interno usando las URL `resolve`, útil en entornos con acceso restringido a CivitAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas de calidad de vídeo, FVD, CLIP score ni comparativas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del modelo base MiniMax-H3, no de los LoRA, que añaden entre 78 MB y 626 MB de pesos cada uno.
- GPU recomendadas: no disponible. El autor ofrece plantillas de despliegue en Runpod (plantilla All-in-One y plantilla específica de MiniMax H3), lo que sugiere GPUs de centro de datos.
- ¿Cabe en GPU de consumo? No disponible; no se documenta.
- Opciones de despliegue: ComfyUI (flujo de trabajo oficial del autor), plantillas de Runpod del autor (comfyui-aio-template y minimax-template). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros adaptadores LoRA ni de modelos de vídeo comparables (Wan 2.2, LTX 2.5, Krea 2 o Qwen Image se mencionan únicamente como modelos alojados en la misma plantilla de Runpod, sin datos comparativos).

## Limitaciones y advertencias

- Contenido NSFW explícito: el repositorio está etiquetado `not-for-all-audiences` y `nsfw`; no es apto para uso general ni para entornos sin control de edad.
- Licencia restrictiva: se rige por la minimax-h3-community-license del modelo base, con etiqueta `other`; deben revisarse las condiciones de uso comercial antes de cualquier despliegue en producción.
- Dependencia total del modelo base: los LoRA no funcionan por sí solos y requieren MiniMax-H3; cualquier cambio de versión del base puede romper la compatibilidad.
- Sesgos y alucinaciones: no documentados en la información disponible; al ser adaptadores de concepto único, su efecto fuera del dominio entrenado no está caracterizado.
- Idiomas: no disponibles; no se documenta soporte multilingüe de las indicaciones de texto.
- Fuerza del LoRA sensible: los valores recomendados varían por versión (0,5 o menos en HMNSFW V2 frente a 0,6–1,0 en V3); usar valores fuera de rango puede degradar la coherencia temporal del vídeo.
- Versiones obsoletas conviven con las recientes: la model card advierte de que las notas de versiones antiguas no describen las subidas recientes, lo que puede inducir a error.
- Un adaptador listado (HMMisDog v1.0) no está espejado en el repositorio; solo existe en CivitAI.
- Enlaces de afiliado y promoción comercial: la model card incluye enlaces a productos y plantillas de pago del autor (InfluencerMaxxing, Runpod), que deben tratarse como material promocional y no como documentación técnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hearmeman/minimax-h3-loras
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Perfil del autor en CivitAI: https://civitai.com/user/HearmemanAI
- LoRA HMNSFW (V4, V3, V2.5, V2): https://civitai.com/models/2834417
- LoRA HMCumshot (V4, V3, V1.0, V0.5): https://civitai.com/models/2857340
- LoRA HMMasturbation / HMSquirt: https://civitai.com/models/2893742
- LoRA HMPussy: https://civitai.com/models/2846342
- LoRA HMMisDog: https://civitai.com/models/2924146
- Plantilla All-in-One de ComfyUI en Runpod: https://github.com/Hearmeman24/comfyui-aio-template
- Plantilla de MiniMax H3 en Runpod: https://get.runpod.io/minimax-template
- Flujo de trabajo imagen-a-vídeo de MiniMax H3: https://hearmemanai.com/comfyui-workflows/minimax-h3-image-to-video/
- Sitio del autor: https://hearmemanai.com/
- Discord del autor: https://discord.gg/ZVWVhT43GW

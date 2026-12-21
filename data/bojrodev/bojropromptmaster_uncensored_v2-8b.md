# bojrodev/BojroPromptMaster_uncensored_v2-8B

## Resumen

BojroPromptMaster_uncensored_v2-8B es un fine-tune de 8.030.261.248 parámetros desarrollado por el usuario bojrodev, orientado a la ingeniería de prompts para generadores de imagen como SDXL, Flux.1 y Z-Image Turbo. Parte del modelo base Casual-Autopsy/L3-Umbral-Mind-RP-v3.0-8B, una variante de Llama 3 de 8B, y se distribuye principalmente en formato GGUF para su ejecución local en PC.

El modelo actúa como motor de prompts dentro del ecosistema Bojro Resolver: un cliente Android de Stable Diffusion que envía peticiones por API a un backend local (LM Studio, Ollama o llama.cpp). Su función es transformar una intención breve del usuario en prompts técnicamente detallados y adaptados al codificador de texto de cada generador (Danbooru tags para SDXL, prosa para T5-XXL en Flux, narrativa densa para Qwen en Z-Image Turbo).

Es relevante por su especialización vertical: en lugar de ser un modelo conversacional generalista, está ajustado para una tarea concreta de expansión de prompts, con system prompts diferenciados por motor de imagen y una configuración de inferencia obligatoria (repetition penalty 1.2) para evitar bucles de etiquetas. La etiqueta "uncensored" indica que el ajuste elimina filtros de contenido, lo que condiciona su uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3 (fine-tune de Casual-Autopsy/L3-Umbral-Mind-RP-v3.0-8B) |
| Parametros totales | 8.030.261.248 (~8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (se recomienda Q4_K_M) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3 Community License |
| Formato de pesos | GGUF (repo de 49,1 GB con multiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Llama 3 de 8B parámetros, heredada del checkpoint Casual-Autopsy/L3-Umbral-Mind-RP-v3.0-8B, que a su vez es un fine-tune de rol y conversación sobre Llama 3. Sobre esa base, bojrodev aplicó un ajuste adicional orientado a la generación de prompts para modelos de difusión, empleando Unsloth como framework de fine-tuning (según los metadatos del repositorio).

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card no documenta detalles del proceso de entrenamiento más allá del framework utilizado. La innovación principal del modelo no es arquitectónica, sino de especialización: incorpora system prompts diferenciados que activan modos de salida distintos (tags estructurados, prosa cinematográfica o narrativa sensorial) según el generador de imagen objetivo.

## Capacidades

- Generación de prompts detallados para SDXL/Pony con formato de etiquetas estilo Danbooru (score_9, score_8_up, etc.).
- Generación de prosa natural para el codificador T5-XXL de Flux.1, con descripción de cámara, iluminación y composición espacial.
- Generación de narrativa densa orientada a texturas y atmósfera para Z-Image Turbo (codificador Qwen).
- Expansión de conceptos breves del usuario en descripciones técnicas completas.
- Modo conversacional (etiqueta conversational en metadatos).
- Soporte de API compatible con OpenAI (endpoints_compatible), lo que permite integrarlo en clientes como el Bojro Resolver Android.
- Capacidad de seguir system prompts específicos para cambiar de motor de salida.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Generación de prompts para SDXL/Pony desde una app móvil: el modelo recibe una idea corta ("gato cyberpunk") y devuelve una cadena de tags Danbooru con pesos y descriptores de calidad, lista para pegar en la interfaz de Stable Diffusion.
- Dirección fotográfica para Flux.1: el modelo traduce una escena en prosa cinematográfica con ángulo de cámara, profundidad de campo e iluminación, aprovechando el codificador T5-XXL de Flux.
- Prompts narrativos para Z-Image Turbo: genera descripciones centradas en materiales, texturas y efectos atmosféricos adaptadas al codificador Qwen.
- Backend local para clientes Android: se despliega en LM Studio o llama.cpp en un PC de la red local y se expone vía API OpenAI-compatible al cliente Bojro Resolver para generar prompts sin depender de servicios en la nube.
- Prototipado rápido de pipelines de generación de imagen: permite iterar sobre prompts complejos sin escribir manualmente decenas de etiquetas o párrafos descriptivos.
- Automatización de flujos creativos por lotes: al aceptar peticiones por API, puede integrarse en scripts que generen variaciones de prompts para un mismo concepto base.
- Estudio de técnicas de prompt engineering: sirve como referencia de cómo se estructura un prompt según el codificador de texto del generador (tags frente a prosa frente a narrativa).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~5-6 GB en cuantización Q4_K_M (recomendada por el autor); ~8-9 GB en Q8_0; ~16 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput). En entornos de servidor, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores con cuantización Q4_K_M.
- Opciones de despliegue: LM Studio, Ollama, llama.cpp y cualquier servidor compatible con API OpenAI (el autor cita LM Studio como opción principal).
- Latencia y throughput: no disponibles. El autor no publica mediciones; en un modelo de 8B en Q4_K_M sobre GPU de consumo se espera una generación de decenas de tokens por segundo, pero no hay cifras oficiales.
- Configuración de inferencia obligatoria según el autor: temperature 0.75, top_p 0.9, repetition penalty 1.2 (crítica para evitar bucles de etiquetas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BojroPromptMaster_uncensored_v2-8B | 8B | No disponible | Prompts para SDXL/Flux/Z-Image | Llama 3 Community License | Hugging Face (GGUF) |
| Casual-Autopsy/L3-Umbral-Mind-RP-v3.0-8B | 8B | No disponible | Rol y conversación (modelo base) | Llama 3 Community License | Hugging Face |
| Llama 3 8B (Meta) | 8B | 8K tokens | Propósito general | Llama 3 Community License | Hugging Face, Meta |
| Modelos de prompt engineering genéricos (p. ej. fine-tunes de Llama 3 para prompts) | 7-8B | Variable | Generación de prompts | Variable | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamaño; no se dispone de datos de benchmarks que permitan comparar rendimiento cuantitativo con alternativas.

## Limitaciones y advertencias

- El modelo está etiquetado como "uncensored": el ajuste elimina filtros de contenido, por lo que puede generar prompts con contenido sensible o inapropiado. Requiere moderación en producción.
- Riesgo de alucinación y de bucles de repetición en listas de etiquetas si no se aplica el repetition penalty de 1.2 recomendado por el autor.
- Soporte exclusivo de inglés: no se documenta capacidad multilingüe, por lo que las peticiones en castellano pueden degradar la calidad de los prompts generados.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificación empírica.
- Licencia Llama 3 Community License: impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales, atribución y política de uso aceptable de Meta). Es necesario revisar los términos antes de un despliegue comercial.
- El modelo está diseñado para un ecosistema concreto (Bojro Resolver) y depende de system prompts específicos; fuera de ese contexto su comportamiento puede ser menos predecible.
- No se documentan datos de entrenamiento ni evaluaciones de sesgo, por lo que no es posible valorar sesgos conocidos más allá de los heredados de Llama 3 y del fine-tune de rol del modelo base.
- El repositorio ocupa 49,1 GB por incluir múltiples cuantizaciones; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Hugging Face: https://huggingface.co/bojrodev/BojroPromptMaster_uncensored_v2-8B
- Modelo base: https://huggingface.co/Casual-Autopsy/L3-Umbral-Mind-RP-v3.0-8B
- Cliente Android Bojro Resolver: https://github.com/bojrodev/Resolver-Stable-Diffusion-Client-for-android
- Repositorio Resolver WebUI Forge Client: https://github.com/bojrodev/Resolver-WebUI-Forge-Client
- Página de soporte del autor: https://bojrodev.github.io
- Unsloth (framework de fine-tuning): https://github.com/unslothai/unsloth

# hei618737/dreamshaper-8

## Resumen

DreamShaper 8 es un modelo de difusion de texto a imagen (text-to-image) derivado de Stable Diffusion 1.5, publicado en el Hub bajo el identificador `hei618737/dreamshaper-8` como una duplicacion del modelo original `lykon/dreamshaper-8` de Lykon. Se trata de un ajuste fino (fine-tune) de `runwayml/stable-diffusion-v1-5` orientado a un equilibrio entre estilo artistico, ilustracion y fotorrealismo, con soporte para estilos anime y tecnicas de prompting propias de Danbooru (booru tags).

La relevancia de esta version (v8) radica en que continua la linea de mejoras iniciada en la v7: mantiene el soporte de LoRA y el realismo introducidos en versiones anteriores, pero con un enfoque mas equilibrado que prioriza versatilidad sobre la especializacion extrema. El modelo no es un transformer de lenguaje, sino una U-Net de difusion de aproximadamente 859,5 millones de parametros (sin contar el codificador de texto CLIP ni el autoencoder VAE), pensada para generar imagenes a partir de prompts en ingles con librerias como Diffusers.

Al estar duplicado desde el repositorio del autor original, este espacio presenta 0 descargas y 0 likes en el momento de la consulta; para uso en produccion convendra verificar la procedencia y remitirse al repositorio original `lykon/dreamshaper-8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion (Stable Diffusion 1.5) con codificador de texto CLIP y VAE |
| Parametros totales | 859.520.964 (pesos registrados en metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el limite viene marcado por el maximo de tokens del prompt del codificador CLIP, 77 tokens por fragmento) |
| Tipos de cuantizacion | no disponible (la model card solo documenta el checkpoint en fp16; el ecosistema Diffusers admite fp16/fp32) |
| Idiomas soportados | en |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (variante Diffusers, con variante `fp16`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de Stable Diffusion 1.5: una U-Net de ruido condicionada por un codificador de texto CLIP para la representacion de los prompts, un VAE para codificar y decodificar imagenes al espacio latente, y un scheduler de muestreo configurable. Segun la model card, se obtiene mediante fine-tuning de `runwayml/stable-diffusion-v1-5`, lo que le permite reutilizar directamente el pipeline `StableDiffusionPipeline` (y `AutoPipelineForText2Image`) de Diffusers.

La card explica la evolucion de las versiones: la v4 mejoro el estilo anime sin necesidad de LoRA y el manejo de booru tags; la v5 se centro en fotorrealismo e incorporo *noise offset*; la v6 anadio mayor soporte de LoRA y estilo general, con mejor comportamiento a 1024 px de altura; la v7 mejoro el soporte de LoRA, NSFW y realismo; y la v8 se centra en "mejorar lo que empezo la v7", con calidad aceptable tanto en anime como en fotorrealismo a cambio de una especializacion menor. No se especifican en la card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO (no disponibles).

## Capacidades

- Generacion de imagenes a partir de prompts de texto en ingles (text-to-image).
- Estilos artisticos variados: ilustracion, arte digital, fotorrealismo moderado y anime.
- Soporte de booru tags (etiquetas al estilo Danbooru), heredado de las versiones 4 y posteriores.
- Soporte de LoRA, reforzado en las versiones v6 y v7 y mantenido en v8, para adaptar estilos o personajes concretos.
- Control del muestreo mediante schedulers de Diffusers (la card sugiere `DEISMultistepScheduler` y 25 pasos de inferencia en seu ejemplo).
- Generacion directa a 1024 px de altura (con cautela, segun la card; la mejora se introduce en la v6).
- Capacidades NSFW parciales (mejoras introducidas en la v7; sujeto a las restricciones de la licencia, ver limitaciones).
- Compatible con la API de inferencia de Diffusers (`AutoPipelineForText2Image`) y con `accelerate` para carga en fp16.

No se documentan en la model card capacidades de: vision-lenguaje, audio, tool calling, funcion calling, agentes, razonamiento multi-paso, thinking mode ni generacion de video.

## Casos de uso

- **Generacion de ilustraciones para portadas y arte digital**: el modelo produce imagenes artisticas a partir de prompts en ingles; el uso del `DEISMultistepScheduler` con 25 pasos, tal y como muestra la card, es un punto de partida razonable para producir ilustraciones en flujos de diseno grafico.
- **Prototipado visual rapido en aplicaciones web**: con Diffusers y un checkpoint fp16 el modelo se integra en backends Python para generar thumbnails o mockups a partir de descripciones textuales antes de encargar arte definitivo.
- **Creacion de personajes anime con booru tags**: la card indica que las versiones posteriores a la 4 manejan etiquetas estilo Danbooru y anime sin LoRA, lo que permite generar hojas de personaje usando ese tipo de vocabulario.
- **Personalizacion de estilo con LoRA**: al estar construido sobre SD 1.5 y soportar LoRA (reforzado desde la v6-v7), se puede cargar un LoRA de un estilo o personaje concreto para produccion repetible de una identidad visual coherente.
- **Generacion de fondos y texturas para entornos interactivos**: el equilibrio entre arte y realismo de la v8 permite producir fondos de escena para videojuegos o prototipos de interfaces sin depender de modelos especificamente fotorrealistas.
- **Exploracion creativa mediante lotes con semillas**: la card usa un `torch.manual_seed(33)` concreto, lo que demuestra que el modelo que admite control determinista de la generacion por semilla; util para iterar variaciones de una misma idea en automatizaciones por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 4-6 GB en fp16 para el modelo de 859,5 M de parametros de la U-Net mas CLIP y VAE, con overhead de activaciones adicional segun la resolucion (unos 512x512 requieren alrededor de 6 GB; 1024x1024 puede requerir mas, no cuantificado en la card).
- **GPU recomendadas**: cualquier GPU con al menos 6-8 GB de VRAM; las RTX 3060 (12 GB), RTX 3070/4070 y superiores funcionan sin problema con la ruta fp16 de Diffusers. Para inferencia con lotes, las A100 o H100 son el entorno de mayor rendimiento, aunque el modelo no esta dimensionado para ellas.
- **Consumer GPU**: si cabe en GPUs de consumo actuiales como RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4080 y RTX 4090; la carga en fp16 reduce el uso respecto a fp32.
- **Opciones de despliegue**: Diffusers (`StableDiffusionPipeline` / `AutoPipelineForText2Image`) con `accelerate` en fp16, tal y como documenta la card; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagen en este formato).
- **Latencia y throughput**: no disponibles en la informacion proporcionada (la card solo indica 25 pasos de inferencia con `DEISMultistepScheduler` en su ejemplo, sin cifras de tiempo).

## Comparativa con modelos similares

| Modelo | Parametros (pesos Hub) | Contexto / resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DreamShaper 8 (`hei618737/dreamshaper-8`) | 859.520.964 | no disponible / 512-1024 px (1024 citado en la card) | creativeml-openrail-m | Duplicado del Hub, 0 descargas, 0 likes | Fine-tune de SD 1.5, equilibra arte, anime y realismo |
| dreamshaper-8 original (`lykon/dreamshaper-8`) | no disponible en esta ficha | igual que el duplicado | creativeml-openrail-m | Repositorio original del autor | Fuente de la que se copia el modelo |
| Stable Diffusion 1.5 (`runwayml/stable-diffusion-v1-5`) | no disponible en esta ficha | no disponible | creativeml-openrail-m | Modelo base publico | Base sobre la que se hace el fine-tune |

Nota: no se dispone de mas datos de modelos comparables (por ejemplo, versiones posteriores de DreamShaper, AbsoluteReality o modelos anime especializados) en la informacion proporcionada; por tanto, las filas de la tabla solo incluyen lo que la ficha documenta explicitamente.

## Limitaciones y advertencias

- **Sesgos conocidos**: no hay informacion sobre sesgos en la model card; al derivar de SD 1.5 sin documentar el dataset de fine-tuning, los sesgos del modelo base pueden persistir sin cuantificar.
- **Riesgo de alucinacion**: los modelos de difusion pueden generar contenido incoherente, deformaciones anatomicas o detalles imposibles; la card no documenta metricas de fidelidad ni de artefactos.
- **Idioma**: el modelo solo soporta ingles (`en`); los prompts en castellano u otros idiomas no estan garantizados.
- **Contexto / resolucion**: el codificador CLIP impone un limite de tokens en el prompt (no detallado en la card); la generacion a 1024 px se aconseja "con cautela" segun el autor.
- **Especializacion frente a realismo**: la propia card advierte que la v8 "puede ser mas dificil para fotorrealismo" que modelos orientados a realismo y "mas dificil para anime" que modelos orientados a anime; para realismo absoluto recomienda AbsoluteReality.
- **Licencia**: CreativeML OpenRAIL-M impone restricciones de uso (uso comercial permitido pero con condiciones de atribucion y usos restringidos segun la clausula de uso aceptable de la licencia); conviene leer los terminos antes de desplegar en produccion.
- **Replicado sin historial**: el repositorio tiene 0 descargas y 0 likes; es una copia (`duplicated_from: lykon/dreamshaper-8`), por lo que para produccion conviene usar el repositorio original y verificar la integridad del checkpoint.
- **Contenido NSFW**: la card menciona mejoras NSFW en la v7; su generacion en produccion debe evaluarse frente a la licencia y las politicas del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/hei618737/dreamshaper-8
- Repositorio original del que se duplica: https://huggingface.co/lykon/dreamshaper-8
- Modelo base: https://huggingface.co/runwayml/stable-diffusion-v1-5
- Documentacion de Diffusers para text-to-image: https://huggingface.co/docs/diffusers/using-diffusers/conditional_image_generation
- Apoyo al autor (Patreon): https://www.patreon.com/Lykon275
- Apoyo al autor ("buy me a coffee"): https://snipfeed.co/lykon

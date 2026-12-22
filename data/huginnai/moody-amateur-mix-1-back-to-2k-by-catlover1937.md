# HuginnAI/Moody-Amateur-Mix-1-Back-to-2K-by-catlover1937

## Resumen

Moody-Amateur-Mix-1-Back-to-2K-by-catlover1937 es un modelo de generacion de imagenes texto-a-imagen (pipeline `text-to-image`) publicado por HuginnAI en Hugging Face, derivado mediante fine-tuning de `krea/Krea-2-Turbo`. El repositorio contiene unicamente los pesos del DiT (Diffusion Transformer) en formato safetensors, con un tamano total de 37,1 GB, y requiere descargar por separado el VAE y el codificador de texto para poder ejecutar inferencia.

El modelo esta orientado a fotografia realista de personas con estetica "amateur" y nostálgica de la decada de 2010, entrenado en gran parte con fotografias tomadas con moviles iPhone 4S y iPhone 3GS y fotos antiguas de personas reales, segun indica la model card. Es un modelo sin censura (uncensored) y etiquetado como NSFW y not-for-all-audiences, con soporte exclusivo de ingles.

Su relevancia es limitada y muy especifica: se trata de un fine-tune de nicho para generacion de retratos y fotografia de personas con estetica retro, con cero descargas y cero likes en el momento de la consulta, y con una licencia "other" cuyas condiciones concretas no estan detalladas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), fine-tune de krea/Krea-2-Turbo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors; la model card menciona quants y runtime ComfyUI-GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | other (condiciones no detalladas en la informacion disponible) |
| Formato de pesos | safetensors (solo pesos DiT; VAE y text encoder aparte) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) obtenido por fine-tuning de `krea/Krea-2-Turbo`. El repositorio aloja exclusivamente los pesos del DiT, sin cambios respecto al modelo original de CivitAI segun la model card; para la inferencia completa es necesario descargar el VAE del repositorio de Comfy-Org y un codificador de texto basado en Qwen 3 VL 4B (version "abliterated" de DreamFast), ademas del runtime ComfyUI-GGUF de City96 si se emplean cuantizaciones GGUF.

El entrenamiento se realizo con un dataset compuesto en gran parte por fotografias tomadas con iPhone 4S e iPhone 3GS y fotos antiguas de personas reales, con un proceso de captioning mayoritariamente manual. La model card indica que se usaron LoRAs privadas cedidas por un tercero para mitigar el artefacto de piel liquida o humeda. No se especifican el numero de tokens, el numero de pasos de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO, por lo que esos datos se consideran no disponibles.

## Capacidades

- Generacion de imagenes texto-a-imagen orientada a fotografia de personas con estetica amateur y retro (decada de 2010).
- Estilo "moody photography" y aspecto de camara digital antigua con flash directo, segun los prompts de ejemplo de la model card.
- Generacion de contenido sin censura (uncensored), con etiquetas NSFW y not-for-all-audiences.
- Soporte de prompts descriptivos detallados en ingles, incluyendo indicaciones de raza (Asian, Caucasian, Latina, Black), iluminacion y composicion.
- Capacidad limitada para escenarios complejos o entornos: la model card advierte que esta entrenado principalmente para fotografia de personas.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio y modo thinking: no aplica (es un modelo de difusion texto-a-imagen).
- Capacidades multilingues: no disponibles; solo se declara ingles.

## Casos de uso

- Retratos fotorrealistas con estetica amateur: generacion de retratos de personas con apariencia de fotografia casual tomada con camara compacta o movil antiguo, usando prompts que describan iluminacion frontal dura y altas luces sobreexpuestas.
- Creacion de personajes para proyectos creativos: produccion de imagenes de referencia de personajes con aspecto de fotografia real de la decada de 2010 para storyboards, novelas visuales o prototipos de juegos.
- Contenido editorial de estilo retro: ilustracion de articulos o piezas graficas que requieran una estetica de fotografia domestica antigua, aprovechando el entrenamiento con imagenes de iPhone 3GS y 4S.
- Generacion de imagenes para adultos: el modelo esta explicitamente etiquetado como NSFW y uncensored, por lo que puede emplearse en plataformas con las verificaciones de edad y politicas de contenido correspondientes.
- Experimentacion con fine-tunes de Krea-2-Turbo: desarrolladores que quieran comparar el efecto de distintos fine-tunes sobre la misma base pueden usar este modelo como referencia de estilo.
- Flujos de trabajo en ComfyUI: integracion del DiT con el VAE de Comfy-Org y el text encoder Qwen 3 VL 4B en pipelines de ComfyUI, incluyendo variantes GGUF mediante ComfyUI-GGUF para reducir requisitos de memoria.
- Estudio de tecnicas de captioning manual: el proceso de anotacion descrito en la model card puede servir como caso de estudio de entrenamiento de modelos de difusion con datasets pequenos y curados a mano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 37,1 GB en safetensors, lo que da una cota inferior aproximada del espacio necesario si se cargan los pesos completos del DiT; el VAE y el codificador de texto anaden requisitos adicionales.
- GPU recomendadas: no disponibles. El autor menciona que desarrollo el modelo con una RTX 3080 Ti, lo que sugiere que el entrenamiento y las pruebas se hicieron en una GPU consumer de gama alta.
- Cabe en GPU consumer: no confirmado; la model card menciona cuantizaciones y el runtime ComfyUI-GGUF, lo que indica que existen variantes GGUF pensadas para reducir el consumo de memoria en GPUs consumer.
- Opciones de despliegue: ComfyUI con runtime ComfyUI-GGUF (City96), VAE de Comfy-Org y text encoder Qwen 3 VL 4B. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moody-Amateur-Mix-1-Back-to-2K-by-catlover1937 | no disponible | no disponible | sin benchmarks publicados | other | Hugging Face (0 descargas, 0 likes) y CivitAI |
| krea/Krea-2-Turbo (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Realism Enhancer Krea2 (LoRA citado en la model card) | no disponible | no disponible | no disponible | no disponible | CivitAI |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Contenido NSFW y sin censura: el modelo esta etiquetado como `not-for-all-audiences` y puede generar material explicito; su uso en produccion exige controles de edad y politicas de contenido.
- Entrenado principalmente para fotografia de personas: la model card advierte que no es especialmente bueno generando escenarios complejos o entornos.
- Artefacto de piel liquida o humeda: persiste, aunque la model card indica que esta mucho mejor gracias a LoRAs privadas.
- Dataset con fotos de personas reales: el entrenamiento incluye fotografias antiguas de personas reales y del propio autor, lo que plantea riesgos de privacidad, consentimiento y posibles sesgos de representacion.
- Idioma: solo ingles; los prompts en otros idiomas no estan soportados de forma declarada.
- Licencia "other": las condiciones concretas no estan detalladas en la informacion disponible; la model card pide no redistribuir sin consentimiento, por lo que el uso comercial debe verificarse antes de desplegar.
- Dependencias externas: el repositorio solo contiene pesos DiT; sin el VAE y el text encoder adecuados el modelo no es funcional.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomias incorrectas, artefactos en manos y rostros, y detalles incoherentes con el prompt.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, sin evidencia publica de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/HuginnAI/Moody-Amateur-Mix-1-Back-to-2K-by-catlover1937
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Fuente original en CivitAI: https://civitai.red/models/2859971?modelVersionId=3230531
- VAE (Comfy-Org): https://huggingface.co/Comfy-Org/Krea-2/tree/main/vae
- Text encoder Qwen 3 VL 4B Heretic (DreamFast): https://huggingface.co/DreamFast/Qwen3-VL-4b-Heretic-ComfyUI/tree/main
- Runtime ComfyUI-GGUF (City96): https://github.com/city96/ComfyUI-GGUF
- LoRA Realism Enhancer Krea2 citado: https://civitai.red/models/2727284/realism-enhancer-krea2?modelVersionId=3065628
- Discord del autor: https://discord.gg/kF7mPKFtRt
- Telegram del autor: https://t.me/+8NsAFHBG2tRhZTZh
- Telegram backup: https://t.me/+VQViPB_YlH5jMzgx
- Ko-fi del autor: http://ko-fi.com/catlover1937
- RunningHub: https://www.runninghub.ai/user-center/1993809672580788226?inviteCode=cptpovgo

# HuginnAI/PornMaster-Krea2-V4-by-iamddtla

## Resumen
PornMaster Krea2 V4 es un fine-tune del modelo de difusion Krea-2-Turbo orientado a la generacion de imagenes fotorrealistas para adultos (NSFW), publicado por el usuario HuginnAI a partir de un checkpoint original de CivitAI atribuido a iamddtla. Se distribuye como un repositorio de pesos DiT (Diffusion Transformer) de 48,5 GB, sin incluir VAE ni codificador de texto, que deben descargarse por separado para poder ejecutar la inferencia.

El modelo parte de la base Krea-2-Turbo, un modelo text-to-image de la familia Krea-2, y aplica un ajuste fino centrado en mejorar la representacion de anatomia genital y elementos NSFW, minimizando el impacto sobre el estilo por defecto y los rasgos faciales del modelo original. La version V4 se caracteriza por ofrecer un mayor rango de poses sexuales que la V5 cuando se usa sin LoRAs, segun las notas del autor.

Es relevante para desarrolladores e investigadores interesados en pipelines de generacion de imagen con modelos abiertos y en el ecosistema ComfyUI, ya que el repositorio documenta explicitamente los modulos complementarios necesarios (VAE, text encoder abliterado y runtime GGUF) para montar un flujo de trabajo funcional. El acceso esta marcado como no apto para todos los publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), fine-tune de Krea-2-Turbo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos DiT; se menciona runtime GGUF de ComfyUI para inferencia) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | no disponible (repo de 48,5 GB; se menciona version BF16 copiada byte a byte) |

## Arquitectura y entrenamiento
El modelo es un fine-tune de un Diffusion Transformer (DiT) sobre la base Krea-2-Turbo. El repositorio contiene unicamente los pesos del DiT; el VAE y el codificador de texto (una version abliterada de Qwen 3 VL 4B, segun la model card) se distribuyen en repositorios separados y son necesarios para la inferencia.

Segun las notas del autor, el ajuste fino se ha disenado para mejorar exclusivamente genitales y caracteristicas NSFW, reduciendo al minimo el impacto sobre el estilo oficial por defecto y los rasgos faciales, y manteniendo una buena compatibilidad con LoRAs. Entre las versiones v2.5, v3.1, v4 y v5 cambian tanto las imagenes de entrenamiento como los LoRAs fusionados en cada version. No se proporcionan datos sobre numero de tokens, composicion del dataset, ni si se empleo RLHF o DPO (no aplicable en un modelo de difusion). Tampoco se detalla el numero de pasos de entrenamiento ni la resolucion de entrenamiento.

## Capacidades
- Generacion de imagenes text-to-image fotorrealistas, con enfasis en contenido para adultos (NSFW).
- Generacion de imagenes a partir de imagen (i2i), segun los flujos de trabajo referenciados por el autor.
- Compatibilidad con LoRAs, especialmente en la version V5 (la V4 prioriza variedad de poses sin LoRAs).
- Control de estilos mediante nodos de ComfyUI (ComfyUI-NO8D-controls) y control de zoom mediante prompting.
- Soporte de inferencia mediante runtime GGUF de ComfyUI (City96).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vision como modelo generativo; el codificador de texto asociado (Qwen 3 VL 4B) es un componente auxiliar, no una capacidad del DiT.

## Casos de uso
- Generacion de imagenes fotorrealistas para adultos en flujos de trabajo ComfyUI: el modelo se integra como nodo DiT junto al VAE de Comfy-Org y el text encoder Qwen 3 VL 4B abliterado, permitiendo generar imagenes a partir de prompts en ingles.
- Iteracion creativa con LoRAs de personaje: la arquitectura mantiene compatibilidad con LoRAs, lo que permite aplicar LoRAs de personajes o estilos sobre el checkpoint base sin degradar los rasgos faciales.
- Edicion imagen a imagen (i2i): el flujo i2i referenciado por el autor permite partir de una imagen existente y aplicar transformaciones controladas mediante prompting.
- Control de encuadre y zoom mediante prompting: el articulo "Controlling Zoom With Words Alone" documenta tecnicas para controlar el zoom sin LoRAs adicionales, util para composicion fotografica.
- Investigacion sobre fine-tuning de modelos de difusion: el repositorio sirve como caso de estudio de ajuste fino selectivo (solo regiones NSFW) con preservacion del estilo base.
- Prototipado de pipelines de generacion de imagen con cuantizacion GGUF: el runtime ComfyUI-GGUF permite ejecutar los pesos en hardware con VRAM limitada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 48,5 GB, lo que sugiere pesos en BF16 de gran tamano; la cuantizacion GGUF via ComfyUI-GGUF puede reducir el requisito, pero no se indican cifras concretas.
- GPU recomendadas: no disponible. Por el tamano del repositorio, se requiere hardware de gama alta (A100, H100 o similares) para BF16; no se confirma compatibilidad con GPUs de consumo.
- Cabe en consumer GPU: no disponible; depende de la cuantizacion GGUF empleada.
- Opciones de despliegue: ComfyUI con runtime ComfyUI-GGUF (City96); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PornMaster Krea2 V4 | no disponible | no disponible | sin benchmarks | other | Hugging Face / CivitAI |
| Krea-2-Turbo (base) | no disponible | no disponible | sin datos en la informacion | no disponible | Hugging Face |
| PornMaster Krea2 V5 | no disponible | no disponible | sin benchmarks | other | CivitAI |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias
- Contenido para adultos: el modelo esta marcado como not-for-all-audiences y genera contenido NSFW; su uso requiere cumplimiento de la normativa aplicable y de las politicas de la plataforma.
- Licencia "other": no se especifican los terminos exactos; es necesario revisar la licencia original en CivitAI antes de cualquier uso comercial.
- Riesgo de sesgos: al ser un fine-tune centrado en contenido sexual, puede amplificar sesgos de representacion corporal y de genero presentes en los datos de entrenamiento.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomia incorrecta o artefactos, especialmente en poses complejas.
- Idioma: solo se declara soporte para ingles; los prompts en otros idiomas pueden degradar la calidad.
- Dependencias externas: el repositorio no incluye VAE ni text encoder; es obligatorio descargar los modulos complementarios (VAE de Comfy-Org y Qwen 3 VL 4B abliterado de DreamFast) para la inferencia.
- Diferencias entre versiones: la V4 ofrece mas poses que la V5 sin LoRAs, pero la V5 tiene mejor compatibilidad con LoRAs y reduce la aparicion aleatoria de liquido; elegir la version adecuada segun el caso de uso.
- Sin benchmarks publicados: no hay datos objetivos de rendimiento que permitan comparar con la base Krea-2-Turbo.

## Enlaces
- Hugging Face: https://huggingface.co/HuginnAI/PornMaster-Krea2-V4-by-iamddtla
- CivitAI (modelo original): https://civitai.red/models/2735032/pornmaster-krea2?modelVersionId=3373630
- VAE (Comfy-Org): https://huggingface.co/Comfy-Org/Krea-2/tree/main/vae
- Text encoder (Qwen 3 VL 4B Heretic, DreamFast): https://huggingface.co/DreamFast/Qwen3-VL-4b-Heretic-ComfyUI/tree/main
- ComfyUI-GGUF (City96): https://github.com/city96/ComfyUI-GGUF
- Workflow T2I: https://civitai.red/models/2755986/pornmaster-krea2-turbo-t2i-workflow?modelVersionId=3101062
- Workflow i2i: https://civitai.red/models/2787374/pornmaster-krea2-i2i-workflow
- ComfyUI-NO8D-controls: https://github.com/no8d/ComfyUI-NO8D-controls
- Articulo "Controlling Zoom With Words Alone": https://civitai.red/articles/32410/controlling-zoom-with-words-alone

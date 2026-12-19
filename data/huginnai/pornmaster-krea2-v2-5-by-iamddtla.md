# HuginnAI/PornMaster-Krea2-V2.5-by-iamddtla

## Resumen

PornMaster Krea2 V2.5 es un fine-tune del modelo de difusion de imagenes Krea-2-Turbo (arquitectura DiT, Diffusion Transformer) orientado a la generacion fotorrealista de contenido para adultos sin censura. Lo publica el usuario HuginnAI en Hugging Face, aunque el modelo original y sus pesos provienen de CivitAI, donde el autor iamddtla distribuye las distintas versiones. El repositorio de Hugging Face es un espejo de cuantizaciones: contiene unicamente los pesos del DiT, sin VAE ni codificador de texto, que deben descargarse por separado.

La relevancia de esta ficha es limitada desde el punto de vista tecnico: se trata de un fine-tune comunitario de nicho, con cero descargas y cero likes en el momento de la consulta, sin model card tecnica detallada, sin datos de entrenamiento publicados y sin benchmarks. Su interes practico reside en que ilustra el ecosistema de fine-tunes de difusion para ComfyUI, con cuantizaciones GGUF y soporte de LoRAs, y en las implicaciones legales y de moderacion que conlleva un modelo marcado como `not-for-all-audiences`.

El modelo esta etiquetado solo para ingles (`en`), con licencia `other` (no estandar), y su uso en produccion exige revisar tanto la licencia del modelo base Krea-2-Turbo como las politicas de contenido de la plataforma de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), fine-tune de Krea-2-Turbo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | GGUF (runtime ComfyUI-GGUF); el repo incluye BF16 copiado byte a byte |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors / GGUF (solo pesos DiT) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Krea-2-Turbo, un modelo de difusion de imagenes basado en Diffusion Transformer (DiT) para generacion texto-a-imagen. El repositorio de Hugging Face no modifica los pesos respecto al original de CivitAI: la version BF16 se copio byte a byte. El pipeline declarado es `text-to-image`.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como LoRA merging o RLHF. La nota del autor indica que el diseno busca mejorar solo las caracteristicas NSFW y genitales minimizando el impacto en el estilo por defecto y en los rasgos faciales, y que se mantiene compatibilidad con LoRAs. Entre versiones (v2.5, v3.1, v4 y v5) cambian las imagenes de entrenamiento y los LoRAs fusionados; la v5 se describe como la de mejor compatibilidad con LoRAs de personaje y menor aparicion aleatoria de liquido en muestreo secundario. No hay innovaciones tecnicas documentadas mas alla del propio fine-tune.

## Capacidades

- Generacion de imagenes fotorrealistas a partir de texto (text-to-image).
- Generacion imagen-a-imagen (i2i), segun los workflows enlazados por el autor.
- Contenido NSFW sin censura, con enfasis en anatomia genital.
- Compatibilidad con LoRAs, especialmente LoRAs de personaje en la version v5.
- Control de estilos de Krea 2 mediante nodos ComfyUI-NO8D-controls.
- Control de zoom mediante prompting (articulo enlazado por el autor).
- Soporte de cuantizacion GGUF para ejecucion en ComfyUI.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (solo ingles).

## Casos de uso

- Generacion de imagenes para adultos en entornos controlados: el modelo produce imagenes fotorrealistas NSFW a partir de prompts en ingles, pensado para uso en plataformas con verificacion de edad y cumplimiento legal.
- Flujos de trabajo en ComfyUI: se integra con el runtime ComfyUI-GGUF y con los workflows t2i e i2i publicados por el autor para generar y refinar imagenes.
- Personalizacion con LoRAs de personaje: la version v5 prioriza la compatibilidad con LoRAs, lo que permite combinar rasgos de personajes concretos sin degradar el estilo base.
- Control de encuadre y zoom por prompt: el autor documenta tecnicas para controlar el zoom solo con palabras, util en composicion de escenas.
- Investigacion sobre fine-tunes de difusion: sirve como caso de estudio de como un fine-tune de nicho modifica un DiT base y como se distribuyen cuantizaciones GGUF.
- Prototipado de pipelines de generacion de imagenes con VAE y codificador de texto externos: el repo obliga a ensamblar el pipeline completo (VAE de Comfy-Org y text encoder Qwen 3 VL 4B abliterado), lo que lo hace util para probar integraciones modulares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 61,6 GB e incluye cuantizaciones GGUF; el peso BF16 del DiT es el factor dominante. Las versiones GGUF reducen el requisito, pero no se publican cifras por cuantizacion.
- GPU recomendadas: no disponible. Por el tamano del repo y el uso de GGUF, se orienta a GPUs con VRAM suficiente para el DiT en BF16 o cuantizado; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no disponible; depende de la cuantizacion GGUF elegida y del resto de modulos (VAE y text encoder Qwen 3 VL 4B).
- Opciones de despliegue: ComfyUI con ComfyUI-GGUF (City96); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PornMaster Krea2 V2.5 | no disponible | no aplica | sin benchmarks | other | Hugging Face (0 descargas) y CivitAI |
| Krea-2-Turbo (base) | no disponible | no aplica | no disponible en esta ficha | no disponible | Hugging Face (krea/Krea-2-Turbo) |
| Otras versiones PornMaster (v3.1, v4, v5) | no disponible | no aplica | sin benchmarks | other | CivitAI |

La comparativa se limita al modelo base y a las versiones hermanas del mismo autor; no se dispone de datos de benchmarks ni de especificaciones de parametros para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta marcado como `not-for-all-audiences` y genera contenido NSFW sin censura; su uso exige verificacion de edad y cumplimiento legal en la jurisdiccion correspondiente.
- Licencia `other` no estandar: no se detallan los terminos; es imprescindible revisar la licencia del modelo base Krea-2-Turbo y las condiciones de CivitAI antes de cualquier uso comercial.
- Solo ingles: los prompts deben redactarse en ingles.
- Riesgo de alucinacion y artefactos: como todo modelo de difusion, puede producir anatomia incorrecta, artefactos y resultados no deseados; el autor menciona aparicion aleatoria de liquido en versiones anteriores, mitigada en v5.
- Repositorio incompleto para inferencia: solo contiene pesos DiT; requiere VAE, text encoder (Qwen 3 VL 4B abliterado) y runtime ComfyUI-GGUF.
- Sin datos de entrenamiento ni benchmarks: no es posible evaluar sesgos, calidad objetiva ni reproducibilidad.
- Reputacion nula en Hugging Face: 0 descargas y 0 likes en el momento de la consulta; el modelo se distribuye principalmente via CivitAI.
- Fecha de creacion registrada en 2026-12-19, posterior a la fecha habitual de consulta; conviene verificar la integridad y procedencia de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/HuginnAI/PornMaster-Krea2-V2.5-by-iamddtla
- CivitAI (modelo original): https://civitai.red/models/2735032/pornmaster-krea2?modelVersionId=3171380
- VAE (Comfy-Org): https://huggingface.co/Comfy-Org/Krea-2/tree/main/vae
- Text encoder (Qwen 3 VL 4B Heretic, DreamFast): https://huggingface.co/DreamFast/Qwen3-VL-4b-Heretic-ComfyUI/tree/main
- ComfyUI-GGUF (City96): https://github.com/city96/ComfyUI-GGUF
- Workflow T2I: https://civitai.red/models/2755986/pornmaster-krea2-turbo-t2i-workflow?modelVersionId=3101062
- Workflow i2i: https://civitai.red/models/2787374/pornmaster-krea2-i2i-workflow
- ComfyUI-NO8D-controls: https://github.com/no8d/ComfyUI-NO8D-controls
- Articulo sobre control de zoom: https://civitai.red/articles/32410/controlling-zoom-with-words-alone

# HuginnAI/PornMaster-Krea2-V3.1-by-iamddtla

## Resumen

PornMaster Krea2 V3.1 es un fine-tune del modelo de difusion texto-a-imagen Krea-2-Turbo (krea/Krea-2-Turbo), distribuido en cuantizaciones GGUF por el usuario HuginnAI a partir del checkpoint original publicado en CivitAI por iamddtla. El modelo esta orientado a fotorealismo sin censura, con enfasis declarado en contenido NSFW, y su proposito es generar imagenes fotorrealistas con alta compatibilidad con LoRAs adicionales. La arquitectura subyacente es un Diffusion Transformer (DiT) con aproximadamente 12.820 millones de parametros, y el repositorio contiene unicamente los pesos del DiT, por lo que requiere modulos externos (VAE y codificador de texto) para la inferencia.

Es relevante ahora porque Krea-2-Turbo es una base reciente de generacion de imagen de alta calidad, y este fine-tune muestra el patron habitual de la comunidad: adaptaciones especializadas publicadas en GGUF para su uso en ComfyUI con GPUs de consumo. El modelo esta etiquetado como `not-for-all-audiences` y su licencia es "other", lo que condiciona fuertemente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) |
| Parametros totales | 12.820.073.036 (~12,8 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | GGUF (cuantizaciones del DiT; niveles concretos no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | other (licencia personalizada; condiciones no detalladas en la informacion disponible) |
| Formato de pesos | GGUF (repositorio de 94,9 GB; incluye version BF16 copiada byte a byte del original) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de un Diffusion Transformer (DiT) sobre la base Krea-2-Turbo. Segun la model card, no se modificaron los pesos respecto al original en la version BF16 (copiada byte a byte), y el repositorio contiene solo los pesos del DiT; para inferir hay que descargar por separado el VAE (repositorio Comfy-Org/Krea-2) y el codificador de texto (una version "abliterated" de Qwen3-VL-4B, publicada por DreamFast). El runtime recomendado es ComfyUI-GGUF de City96.

El entrenamiento consistio en un fine-tune con LoRAs fusionados sobre la base, con el objetivo declarado de mejorar rasgos NSFW y genitales minimizando el impacto en el estilo por defecto y en los rasgos faciales, manteniendo compatibilidad con LoRAs. La model card indica que las versiones v2.5, v3.1, v4 y v5 difieren en las imagenes de entrenamiento y en los LoRAs fusionados; v3.1 y v4 ofrecen mas poses sexuales sin LoRAs, mientras que v5 prioriza compatibilidad con LoRAs de personaje. No se detallan el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen (text-to-image) fotorrealistas.
- Generacion de contenido NSFW sin censura, con enfasis en anatomia y rasgos sexuales.
- Compatibilidad con LoRAs adicionales (especialmente en versiones posteriores como v5; v3.1 mantiene compatibilidad razonable).
- Flujos image-to-image (i2i) segun los workflows publicados por el autor.
- Control de estilos y encuadre mediante palabras (por ejemplo, control de "zoom" con prompts).
- Soporte de inferencia en ComfyUI mediante el runtime ComfyUI-GGUF.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vision como modelo generativo; el codificador de texto es un modelo Qwen3-VL-4B aparte.

## Casos de uso

- Generacion de imagenes fotorrealistas para proyectos creativos personales: el modelo produce imagenes de alta fidelidad a partir de prompts en ingles, adecuado para ilustracion y concept art en entornos controlados.
- Flujos de trabajo en ComfyUI con LoRAs: al estar en GGUF y disenado para ComfyUI, se integra en pipelines nodales donde se combinan LoRAs de personaje, estilos y controladores (por ejemplo, ComfyUI-NO8D-controls).
- Image-to-image y refinamiento: los workflows i2i publicados permiten partir de una imagen base y aplicar el estilo del checkpoint, util para variaciones y edicion.
- Prototipado rapido de ideas visuales: la base Turbo permite iteraciones con menos pasos de muestreo, agilizando la exploracion de prompts.
- Investigacion sobre fine-tuning de DiT: el repositorio sirve como ejemplo de adaptacion de un DiT base a un dominio especifico con LoRAs fusionados y publicacion en GGUF.
- Despliegue local en GPU de consumo: las cuantizaciones GGUF permiten ejecutar el modelo en equipos con VRAM limitada mediante ComfyUI-GGUF, sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con ~12,8 mil millones de parametros en un DiT, la inferencia en BF16 requeriria del orden de 25-30 GB de VRAM; las cuantizaciones GGUF reducen este requisito, pero los niveles concretos y sus tamanos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano, cabria esperar GPUs de gama alta (A100, H100) para BF16 y GPUs de consumo (RTX 3090/4090 con 24 GB) para cuantizaciones GGUF, aunque no hay datos confirmados.
- Cabe en GPU de consumo: probablemente con cuantizaciones GGUF, pero no confirmado en la informacion disponible.
- Opciones de despliegue: ComfyUI con el runtime ComfyUI-GGUF (City96); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PornMaster Krea2 V3.1 | ~12,8 mil millones (DiT) | no aplica | sin benchmarks publicados | other | Hugging Face (GGUF) y CivitAI |
| Krea-2-Turbo (base) | no disponible | no aplica | no disponible | no disponible | Hugging Face (krea/Krea-2-Turbo) |
| Otras versiones de PornMaster (v2.5, v4, v5) | ~12,8 mil millones (DiT) | no aplica | sin benchmarks publicados | other | CivitAI |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (otros fine-tunes NSFW de modelos de difusion) mas alla de las versiones del propio autor.

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta etiquetado como `not-for-all-audiences` y genera contenido sexual explicito; no es apto para entornos laborales ni para distribucion sin control de edad.
- Licencia "other": las condiciones exactas no se detallan en la informacion disponible; es imprescindible revisar la licencia original en CivitAI antes de cualquier uso comercial.
- Riesgo de sesgos: al ser un fine-tune especializado en contenido sexual, puede amplificar sesgos de representacion corporal y de genero; no hay evaluaciones de sesgo publicadas.
- Idioma: solo soporta prompts en ingles (`language: en`); el rendimiento con otros idiomas no esta garantizado.
- Dependencias externas: el repositorio solo contiene el DiT; requiere VAE y codificador de texto adicionales, lo que anade complejidad y riesgo de incompatibilidades de version.
- Alucinacion visual: como todo modelo generativo de imagen, puede producir artefactos anatomicos o incoherencias; la model card menciona que v5 reduce la aparicion aleatoria de liquido, lo que sugiere que versiones anteriores como v3.1 pueden presentar ese artefacto.
- Sin benchmarks: no hay datos objetivos de calidad ni comparativas publicadas.
- Uso en produccion: la combinacion de licencia incierta, contenido explicito y falta de evaluaciones lo hace inadecuado para produccion comercial sin revision legal y tecnica previa.

## Enlaces

- Hugging Face: https://huggingface.co/HuginnAI/PornMaster-Krea2-V3.1-by-iamddtla
- Modelo original en CivitAI: https://civitai.red/models/2735032/pornmaster-krea2?modelVersionId=3248918
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- VAE (Comfy-Org): https://huggingface.co/Comfy-Org/Krea-2/tree/main/vae
- Codificador de texto (Qwen3-VL-4B Heretic): https://huggingface.co/DreamFast/Qwen3-VL-4b-Heretic-ComfyUI/tree/main
- Runtime ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- Workflow T2I: https://civitai.red/models/2755986/pornmaster-krea2-turbo-t2i-workflow?modelVersionId=3101062
- Workflow i2i: https://civitai.red/models/2787374/pornmaster-krea2-i2i-workflow
- Controles de estilo Krea 2 (ComfyUI-NO8D-controls): https://github.com/no8d/ComfyUI-NO8D-controls
- Articulo sobre control de zoom: https://civitai.red/articles/32410/controlling-zoom-with-words-alone

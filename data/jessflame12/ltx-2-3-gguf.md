# jessflame12/LTX-2.3-GGUF

## Resumen

LTX-2.3 es un modelo fundacional de generacion conjunta de audio y video desarrollado por Lightricks, presentado en el paper "LTX-2: Efficient Joint Audio-Visual Foundation Model" (arXiv:2601.03233). Se trata de una actualizacion del modelo LTX-2 con mejoras en calidad audiovisual y adherencia al prompt, que genera video y audio sincronizados dentro de un unico modelo basado en Diffusion Transformer (DiT). El modelo completo tiene 22.000 millones de parametros y se distribuye con pesos abiertos bajo la licencia LTX-2 Community License Agreement.

La ficha que nos ocupa, `jessflame12/LTX-2.3-GGUF`, es una cuantizacion en formato GGUF del modelo base `Lightricks/LTX-2.3`, publicada originalmente por Unsloth (metodologia Unsloth Dynamic 2.0) y replicada por el usuario jessflame12. El repositorio pesa 1075,2 GB y contiene los archivos GGUF necesarios para ejecutar el modelo en ComfyUI mediante el nodo ComfyUI-GGUF de city96. Se publican dos conjuntos de GGUF: uno para el modelo dev (necesita al menos 20 pasos, mayor calidad) y otro para el modelo distilled (optimizado para 4-8 pasos, util como modelo de borrador o refinado).

Su relevancia actual radica en que permite ejecutar localmente un modelo de generacion audiovisual de 22B parametros en hardware de consumo gracias a la cuantizacion GGUF, algo inviable con los pesos en bf16 originales. El pipeline declarado es image-to-video, aunque el modelo soporta multiples modalidades de entrada y salida (texto, imagen, audio y video).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) para audio y video conjuntos |
| Parametros totales | 22.000 millones (segun nomenclatura de checkpoints `ltx-2.3-22b-dev`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (metodologia Unsloth Dynamic 2.0; en los ejemplos de la model card se usa Q4_K_M) |
| Idiomas soportados | en, de, es, fr, ja, ko, zh, it, pt |
| Licencia | ltx-2-community-license-agreement (license: other) |
| Formato de pesos | GGUF (modelo principal), safetensors (VAE, text encoders, LoRA y upscalers) |

## Arquitectura y entrenamiento

LTX-2.3 es un modelo de difusion basado en DiT disenado para generar video y audio sincronizados en un unico modelo. La arquitectura integra los bloques fundamentales de la generacion de video moderna (VAEs de video y audio, text encoders, conectores de embeddings y upscalers espaciales y temporales) en un pipeline multimodal que acepta texto, imagen y audio como entradas. El repositorio GGUF incluye el modelo principal cuantizado, pero depende de componentes en safetensors: `ltx-2.3-22b-dev_video_vae.safetensors`, `ltx-2.3-22b-dev_audio_vae.safetensors`, `ltx-2.3-22b-dev_embeddings_connectors.safetensors`, y usa Gemma 3 12B IT QAT GGUF como text encoder.

El modelo se distribuye en dos variantes principales: `ltx-2.3-22b-dev` (modelo completo, entrenable en bf16, requiere al menos 20 pasos de inferencia) y `ltx-2.3-22b-distilled` (version destilada, 8 pasos, CFG=1). Ademas se publica `ltx-2.3-22b-distilled-lora-384`, una LoRA del modelo destilado aplicable sobre el modelo completo, que el workflow de ejemplo usa para refinar la salida inicial. La cuantizacion GGUF emplea la metodologia Unsloth Dynamic 2.0, que sube a mayor precision las capas importantes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de video a partir de imagen (image-to-video), texto (text-to-video), video (video-to-video) y audio (audio-to-video).
- Generacion de audio y video sincronizados de forma conjunta en un solo modelo.
- Pipelines multimodal: texto-a-video, imagen-a-video, texto-a-audio, video-a-audio, audio-a-audio, texto-a-audio-video, imagen-a-audio-video, imagen-texto-a-audio-video.
- Generacion en pocos pasos mediante la variante distilled (4-8 pasos) o con mayor calidad mediante dev (20+ pasos).
- Uso de la variante distilled como modelo de borrador o refinado sobre el modelo dev.
- Upscaling espacial (x1.5 y x2) y temporal (x2) mediante modelos auxiliares para pipelines multietapa de mayor resolucion y FPS.
- Soporte multilingue de prompts en 9 idiomas: ingles, aleman, espanol, frances, japones, coreano, chino, italiano y portugues.
- Integracion con ComfyUI mediante el nodo ComfyUI-GGUF y ComfyUI-KJNodes.

## Casos de uso

- Generacion de video a partir de una imagen fija: usar el pipeline image-to-video con el GGUF Q4_K_M para animar fotografias o ilustraciones, aprovechando la ventana de pasos del modelo distilled para prototipado rapido y el modelo dev para la version final.
- Creacion de clips con audio sincronizado: el modelo genera video y audio en una sola pasada, adecuado para producir videos cortos con sonido ambiental o locucion sincronizada sin pipeline separado de TTS.
- Refinado iterativo de video: aplicar la LoRA distilled sobre el modelo dev para refinar la salida inicial del modelo distilled, reduciendo el numero de pasos totales manteniendo calidad.
- Upcaling de video generado: encadenar los upscalers espaciales (x1.5 o x2) y temporales (x2) para aumentar resolucion y FPS en un pipeline multietapa.
- Prototipado local en estaciones de trabajo con GPU de consumo: la cuantizacion GGUF Q4_K_M permite ejecutar el modelo de 22B en ComfyUI con hardware inferior al necesario para bf16.
- Generacion de video a partir de audio: usar audio-to-video para crear visuales que acompanen una pista de audio existente, util en publicidad o contenido musical.
- Automatizacion de contenido audiovisual en produccion: integrar el modelo en flujos de ComfyUI para generar variantes de video con prompts multilingues (espanol, frances, aleman, etc.) sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo GGUF pesa 1075,2 GB en total, pero incluye multiples cuantizaciones y variantes; el ejemplo de la model card usa el archivo `ltx-2.3-22b-dev-Q4_K_M.gguf` junto con VAEs, text encoder Gemma 3 12B QAT GGUF y LoRA.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, segun el flujo documentado con ComfyUI y cuantizacion Q4_K_M, aunque no se especifica el modelo de GPU minimo.
- Opciones de despliegue: ComfyUI con los nodos ComfyUI-GGUF (city96) y ComfyUI-KJNodes (kijai). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card indica que el modelo distilled esta optimizado para 4-8 pasos y el dev necesita al menos 20 pasos, pero no da tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.3 (este GGUF) | 22B | no disponible | Audio-video conjunto (DiT) | LTX-2 Community License | GGUF en HF, ComfyUI |
| LTX-2 (base) | no disponible | no disponible | Audio-video conjunto (DiT) | no disponible | HF (Lightricks/LTX-2) |
| LTX-Video (LTXV) | no disponible | no disponible | Texto/imagen a video | no disponible | HF (tag ltxv) |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a modalidad, licencia y disponibilidad.

## Limitaciones y advertencias

- La licencia es `ltx-2-community-license-agreement` (license: other), no una licencia open source estandar; es necesario revisar sus terminos antes de uso comercial.
- El modelo dev requiere al menos 20 pasos de inferencia para obtener buena calidad; el distilled sacrifica calidad por velocidad (4-8 pasos).
- El repositorio GGUF no es autonomo: requiere componentes adicionales en safetensors (VAEs de video y audio, embeddings connectors), la LoRA distilled, el upscaler espacial y el text encoder Gemma 3 12B IT QAT GGUF.
- El modelo tiene 22B parametros; aunque la cuantizacion GGUF reduce requisitos, el despliegue local sigue siendo exigente en VRAM y almacenamiento (repo de 1075,2 GB).
- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones de calidad en la informacion disponible.
- El pipeline declarado es image-to-video, pero el modelo soporta muchas otras modalidades; la documentacion de cada una es limitada en la model card.
- El autor del repo GGUF es un usuario individual (jessflame12) que replica el trabajo de Unsloth; conviene verificar la integridad de los archivos frente al repositorio original `unsloth/LTX-2.3-GGUF`.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jessflame12/LTX-2.3-GGUF
- Modelo base: https://huggingface.co/Lightricks/LTX-2.3
- Modelo LTX-2: https://huggingface.co/Lightricks/LTX-2
- Paper: https://huggingface.co/papers/2601.03233
- Codigo: https://github.com/Lightricks/LTX-2
- Licencia: https://github.com/Lightricks/LTX-2/blob/main/LICENSE
- Demo: https://app.ltx.studio/ltx-2-playground/i2v
- Unsloth Dynamic 2.0 GGUF: https://docs.unsloth.ai/basics/unsloth-dynamic-2.0-ggufs
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- ComfyUI-KJNodes: https://github.com/kijai/ComfyUI-KJNodes
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
- Unsloth: https://github.com/unslothai/unsloth/

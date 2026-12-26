# ibyteohdear/10Eros_Max_raw_v1.0_ref2va

## Resumen

10Eros_Max_raw_v1.0_ref2va es un ajuste fino (finetune) del modelo MiniMax-H3, publicado en Hugging Face por el usuario ibyteohdear. Se trata de un modelo multimodal generativo de vídeo con audio, orientado a las tareas text-to-video, image-to-video y audio-video, así como a la generación con imagen de referencia (ref2va). El modelo deriva del checkpoint multimodalart/MiniMax-H3-Pruned y se distribuye en formato diffusers con pesos safetensors.

El repositorio ocupa 40,2 GB y los metadatos del Hub registran 20.111.462.920 parámetros en los pesos completos. La model card incluye un script de inferencia basado en los bloques modulares de MiniMax-H3 en diffusers, con un codificador de texto Qwen3-VL (variantes de 4B, 8B o 32B en NF4) y un VAE de vídeo y otro de audio (AutoencoderKLMiniMaxH3 y AutoencoderKLMiniMaxH3Audio). El modelo está marcado con la etiqueta not-for-all-audiences, lo que indica contenido para adultos.

Su relevancia radica en que ilustra el ecosistema de ajustes finos comunitarios sobre modelos de generación de vídeo con audio, pero también en sus limitaciones prácticas: no declara licencia, no publica resultados de benchmarks y depende de un repositorio de código externo (ibyteohdear/diffusers) para ejecutarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion multimodal para video y audio (MiniMax-H3), con codificador de texto Qwen3-VL y VAEs dedicados de video y audio |
| Parametros totales | 20.111.462.920 (pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma oficial; el script de la model card usa cuantizacion Int8 y Float8 weight-only via torchao, y el codificador de texto se carga en NF4 (bnb) o en variantes abliterated de 4B/8B |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria diffusers) |
| Tamano del repo | 40,2 GB |
| Modelo base | multimodalart/MiniMax-H3-Pruned |
| Pipeline | image-to-video |
| Etiquetas | diffusers, safetensors, minimax-h3, text-to-video, image-to-video, audio-video, 10eros, not-for-all-audiences, custom_code |
| Descargas / likes | 1.793 descargas / 0 likes |
| Fecha de creacion | 2026-11-30 |
| Ultima actualizacion | 2026-12-26 |

## Arquitectura y entrenamiento

El modelo se apoya en la familia MiniMax-H3 de generacion de video, implementada en diffusers mediante un pipeline modular (clases como MiniMaxH3PrepareLatentsStep, MiniMaxH3DenoiseStep, MiniMaxH3DecodeStep y MiniMaxH3AutoKeyframeVaeEncoderStep). El proceso de inferencia combina un codificador de texto multimodal Qwen3-VL (en el script, Qwen3-VL-8B o 4B abliterated, o un Qwen3-VL-32B en NF4) con un VAE de video (AutoencoderKLMiniMaxH3) y un VAE de audio (AutoencoderKLMiniMaxH3Audio), lo que permite generar video con pista de audio de forma conjunta.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, el uso de RLHF/DPO ni las tecnicas de ajuste aplicadas por el autor. Lo unico documentado es que es un finetune del checkpoint multimodalart/MiniMax-H3-Pruned y que la model card proporciona un script de inferencia personalizado (ref2va) que carga un repositorio diffusers propio, utiliza cuantizacion weight-only Int8/Float8 via torchao y gestiona el muxing y la exportacion de video con audio.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video).
- Generacion condicionada por imagen de referencia con audio (ref2va, segun el nombre del modelo y el script de la model card).
- Generacion conjunta de video y audio (audio-video).
- Codificacion de prompts con un VLM (Qwen3-VL) en lugar de un codificador de texto clasico.
- Soporte de cuantizacion Int8 y Float8 weight-only durante la inferencia (via torchao).
- Modo de ajuste con keyframes automaticos (MiniMaxH3AutoKeyframeVaeEncoderStep en el pipeline).
- Contenido para adultos (etiqueta not-for-all-audiences).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de vision general mas alla del VLM codificador.

## Casos de uso

- **Creacion de clips de video con audio sincronizado**: a partir de un prompt de texto, el modelo genera un video corto con pista de audio integrada usando el VAE de audio y el de video del pipeline MiniMax-H3.
- **Animar una imagen fija**: el pipeline image-to-video permite convertir una imagen de referencia en un clip animado, util para prototipos de storyboard o previsualizacion.
- **Generacion condicionada por imagen de referencia (ref2va)**: el nombre del modelo y su script indican un flujo especifico para mantener la identidad de un personaje o escena a partir de una imagen de referencia, aplicable a contenido narrativo o de personaje consistente.
- **Prototipado de contenido para adultos**: la etiqueta not-for-all-audiences indica que el ajuste esta pensado para contenido para adultos, dentro de las restricciones legales y de plataforma aplicables.
- **Investigacion en generacion de video multimodal**: util para estudiar el comportamiento de finetunes comunitarios sobre MiniMax-H3 y comparar la influencia de distintas cuantizaciones del codificador de texto (4B, 8B, 32B NF4).
- **Integracion en pipelines de difusion personalizados**: al estar empaquetado como diffusers con bloques modulares, se puede integrar en flujos Python propios con control sobre pasos de denoising, keyframes y decodificacion.
- **Evaluacion de cuantizacion**: el script permite probar cuantizacion Int8/Float8 con torchao, adecuado para experimentar con reduccion de VRAM en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma oficial. El repositorio pesa 40,2 GB, por lo que en pesos completos en bf16 se requiere del orden de 40-45 GB de VRAM mas el codificador de texto Qwen3-VL (entre 4B y 32B segun configuracion) y los VAEs. Con cuantizacion Int8 o Float8 el requisito baja aproximadamente a la mitad para los pesos del modelo de difusion, pero siguen siendo necesarios varios tens de GB adicionales para activaciones y codificador de texto.
- **GPU recomendadas**: no especificadas por el autor. Por tamano, encaja en A100 80GB o H100 80GB; en consumer GPU (RTX 4090 de 24 GB) seria necesaria cuantizacion agresiva y offloading, sin datos fiables de viabilidad.
- **Cabe en consumer GPU**: no confirmado; muy probablemente no en configuracion completa y bf16.
- **Opciones de despliegue**: diffusers con bloques modulares MiniMax-H3 (unica libreria oficialmente referenciada), usando un repositorio diffusers externo (ibyteohdear/diffusers) para algunas clases del pipeline. No se mencionan vLLM, Ollama, llama.cpp ni TGI, que no aplican a un modelo de difusion de este tipo.
- **Latencia y throughput**: no disponibles.
- **Dependencias adicionales**: torchao (cuantizacion Int8/Float8 weight-only), transformers (Qwen3-VL), huggingface_hub (descarga de pesos), gradio y cv2 para la interfaz y el procesado de video en el script.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 10Eros_Max_raw_v1.0_ref2va | Finetune de difusion video+audio | 20,1B (pesos completos) | No disponible | No disponible | Hugging Face, 1.793 descargas |
| multimodalart/MiniMax-H3-Pruned | Modelo base podado | No disponible en la informacion | No disponible | No disponible | Hugging Face |
| MiniMax-H3 (original) | Modelo de generacion de video | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion |

Otros modelos comparables de generacion de video (como los de la familia Wan, HunyuanVideo o Sora) no aparecen en la informacion proporcionada, por lo que no se incluyen datos numericos que no se hayan podido verificar.

## Limitaciones y advertencias

- **Sin licencia declarada**: la ficha no indica licencia; cualquier uso comercial o redistribucion queda sin marco legal explicito y requiere contactar con el autor o con los responsables del modelo base MiniMax-H3.
- **Contenido para adultos**: la etiqueta not-for-all-audiences implica que el finetune esta orientado a contenido sexual o sensible, con las restricciones legales y de plataforma que ello conlleva.
- **Sin benchmarks ni evaluaciones**: no hay datos de rendimiento publicados que permitan comparar la calidad frente al modelo base u otras alternativas.
- **Codigo externo obligatorio**: el script de la model card descarga un repositorio diffusers propio (ibyteohdear/diffusers) y depende de clases y utilidades no estandar; esto implica riesgo de seguridad y de mantenimiento (el codigo se ejecuta con tus credenciales y con acceso al entorno).
- **Idiomas no especificados**: la model card no declara idiomas soportados; aunque el codificador Qwen3-VL es multilingue, no hay datos sobre el comportamento de los prompts en castellano u otros idiomas.
- **Riesgo de alucinacion visual y de audio**: como todo modelo generativo de difusion, puede producir artefactos, incoherencias temporales y audio desincronizado; no hay evaluaciones publicas al respecto.
- **Tamanos de 40 GB con requisitos altos de VRAM**: el despliegue en consumer GPU no esta documentado ni validado.
- **Cero interaccion social**: 0 likes y 1.793 descargas sugieren un uso limitado y poca validacion por parte de la comunidad; conviene auditar el checkpoint y el script antes de usarlo en produccion.
- **Dependencia del modelo base**: los terminos y restricciones de MiniMax-H3 y de multimodalart/MiniMax-H3-Pruned probablemente se heredan, aunque no son visibles en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibyteohdear/10Eros_Max_raw_v1.0_ref2va
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Repositorio diffusers del autor referenciado en el script: https://huggingface.co/ibyteohdear/diffusers
- Codificador de texto (Qwen3-VL-32B en NF4): https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Codificador de texto alternativo (Qwen3-VL-8B abliterated): https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3
- Codificador de texto alternativo (Qwen3-VL-4B abliterated): https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2
- Libreria diffusers (documentacion general): https://huggingface.co/docs/diffusers

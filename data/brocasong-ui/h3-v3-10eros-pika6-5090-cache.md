# brocasong-ui/h3-v3-10eros-pika6-5090-cache

## Resumen

`brocasong-ui/h3-v3-10eros-pika6-5090-cache` es un repositorio de Hugging Face que funciona como caché de runtime de cinco pesos públicos sin modificar, orientados a un pipeline de generación de vídeo y audio con modelos de difusión. El autor del repositorio, `brocasong-ui`, no entrena ni publica un modelo propio: agrupa en un único espacio los ficheros necesarios (text encoder, VAEs de vídeo y audio, un LoRA y un modelo de difusión pruned en int8) para ejecutar la combinación "H3 Singularity V3 × 10Eros-Max Raw · Pika Flex Ref2VA".

El paquete incluye un text encoder basado en Qwen3-VL de 32B en cuantización int8, dos VAEs de Minimax H3 (vídeo en int8 y audio en fp32), un LoRA de Pika en bf16 y el modelo de difusión principal en int8 convrot. El repositorio ocupa 52,8 GB y no dispone de model card técnica con parámetros, contexto o licencia propia; remite a los repositorios originales de cada peso para autores y términos de uso.

Su relevancia es operativa: simplifica el despliegue de un stack multimodal (texto-imagen-vídeo-audio) en entornos con GPU de gama alta, permitiendo descargar todos los componentes con hashes SHA256 verificables desde un único punto. No obstante, al tratarse de una caché de terceros sin licencia declarada, su uso en producción exige verificar las licencias de cada peso original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal de difusión (text encoder Qwen3-VL + modelo de difusión Minimax H3 + VAEs de vídeo y audio + LoRA) |
| Parametros totales | No disponible (el text encoder declarado es Qwen3-VL 32B; el resto no especifica conteo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (text encoder, VAE de vídeo, modelo de difusión), fp32 (VAE de audio), bf16 (LoRA) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el autor indica que los autores originales retienen sus derechos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no describe el entrenamiento de los modelos, ya que se limita a redistribuir pesos públicos sin modificar. Por los nombres de fichero se deduce un pipeline de generación condicionada por texto con las siguientes piezas: un text encoder `qwen3vl_32b_h3_ultra_uncensored_heretic_int8_convrot` (Qwen3-VL de 32B cuantizado a int8), un VAE de vídeo `minimax_h3_video_vae_int8_convrot`, un VAE de audio `minimax_h3_audio_vae_fp32`, un LoRA `pika_h3_flex_ref2va_comfy_bf16` y el modelo de difusión `Minimax-h3_SingularityV3_x_10ErosMaxRaw_ref2va_pruned_int8_convrot`.

La nomenclatura "ref2va" sugiere una variante reference-to-video-and-audio, es decir, generación de vídeo y audio condicionada por una referencia. La mención "pruned" indica poda del modelo de difusión, y "convrot" apunta a una cuantización int8 con rotación de canales orientada a reducir el error de cuantización. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de vídeo condicionada por texto y por referencia (variante ref2va).
- Generación de audio asociada al vídeo mediante VAE de audio dedicado.
- Codificación de prompts multimodales texto-imagen mediante Qwen3-VL de 32B.
- Aplicación de un LoRA específico (Pika Flex Ref2VA) para ajustar el comportamiento del pipeline.
- Ejecución en cuantización int8 con rotación de canales para reducir huella de memoria.
- No se documenta soporte de tool calling, agentes, modo thinking ni capacidades multilingües específicas.

## Casos de uso

- Generación de vídeo con audio sincronizado a partir de una referencia visual: el pipeline ref2va permite partir de una imagen o clip de referencia y producir vídeo con pista de audio generada por el VAE de audio.
- Prototipado de pipelines de difusión en entornos ComfyUI: el LoRA en bf16 con sufijo `comfy` indica compatibilidad con flujos de ComfyUI, útil para experimentar con la combinación Singularity V3 × 10Eros-Max.
- Despliegue reproducible en GPU de gama alta: los hashes SHA256 permiten verificar la integridad de los cinco pesos antes de cargarlos en producción.
- Investigación sobre cuantización int8 en modelos de difusión: la variante `convrot` permite comparar calidad frente a pesos originales en fp16/bf16.
- Evaluación de text encoders cuantizados de gran tamaño: el Qwen3-VL 32B int8 sirve para medir el impacto de la cuantización en la calidad de los prompts generados.
- Caché compartida en clústeres de inferencia: al agrupar todos los componentes en un solo repositorio, se simplifica la distribución en nodos con GPU de 24 GB o superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 52,8 GB en disco; en inferencia, el text encoder int8 de 32B requiere aproximadamente 32-36 GB de VRAM, el modelo de difusión int8 y los VAEs añaden varios GB adicionales. Se estima un mínimo de 48-64 GB de VRAM para cargar todo el pipeline simultáneamente.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada 48 GB para ejecución completa; GPUs de 24 GB (RTX 4090, 3090) requieren descargar componentes de forma secuencial o usar offload a CPU/RAM.
- Cabe en consumer GPU: parcialmente, solo si se descargan y ejecutan los módulos por fases; el sufijo `5090` del nombre del repositorio sugiere que el autor lo probó en una RTX 5090 (32 GB).
- Opciones de despliegue: ComfyUI (por el LoRA `comfy`), scripts personalizados con `diffusers` o `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un LLM de texto puro.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no declara el modelo base exacto ni sus métricas, por lo que no es posible compararlo con alternativas como Minimax H3 original, Wan 2.x o HunyuanVideo sin datos verificables.

## Limitaciones y advertencias

- Licencia no declarada: el autor indica que los autores originales retienen sus derechos, pero no se especifica la licencia de cada peso; el uso comercial requiere verificar los repositorios de origen.
- Repositorio de terceros: no es un modelo entrenado por `brocasong-ui`, sino una caché; no hay garantía de mantenimiento ni de actualizaciones.
- Riesgo de alucinación y sesgos: no documentados; al incluir un text encoder etiquetado como "uncensored" y "heretic", es previsible una menor alineación de seguridad en los prompts.
- Idioma: no se especifican idiomas soportados; el text encoder Qwen3-VL es multilingüe, pero el pipeline no declara cobertura.
- Tamaño elevado: 52,8 GB dificultan el despliegue en entornos con VRAM limitada o ancho de banda reducido.
- Sin benchmarks ni métricas de calidad publicadas: no es posible validar el rendimiento frente a los pesos originales.
- Compatibilidad: depende de versiones concretas de ComfyUI o `diffusers`; la cuantización int8 `convrot` puede requerir kernels específicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/brocasong-ui/h3-v3-10eros-pika6-5090-cache
- Caché relacionada del autor: https://huggingface.co/brocasong-ui/cobijada-hybrid-int8-worker-cache
- Modelo de difusión original (OliviaRossi): https://huggingface.co/OliviaRossi/Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA
- Text encoder Qwen3-VL int8: https://huggingface.co/brocasong-ui/cobijada-hybrid-int8-worker-cache/blob/d4b03ddda0baa741f7d46165539e06ab5983f69b/text_encoders/qwen3vl_32b_h3_ultra_uncensored_heretic_int8_convrot.safetensors
- VAE de vídeo Minimax H3 int8: https://huggingface.co/brocasong-ui/cobijada-hybrid-int8-worker-cache/blob/d4b03ddda0baa741f7d46165539e06ab5983f69b/vae/minimax_h3_video_vae_int8_convrot.safetensors
- VAE de audio Minimax H3 fp32: https://huggingface.co/brocasong-ui/cobijada-hybrid-int8-worker-cache/blob/d4b03ddda0baa741f7d46165539e06ab5983f69b/vae/minimax_h3_audio_vae_fp32.safetensors
- LoRA Pika Flex Ref2VA bf16: https://huggingface.co/brocasong-ui/cobijada-hybrid-int8-worker-cache/blob/d4b03ddda0baa741f7d46165539e06ab5983f69b/loras/pika_h3_flex_ref2va_comfy_bf16.safetensors

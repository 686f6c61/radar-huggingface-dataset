# ibyteohdear/Sulphur-3_VBVR_FUSED

## Resumen

Sulphur-3_VBVR_FUSED es un modelo de generación de vídeo a partir de texto e imagen, publicado por el usuario ibyteohdear en Hugging Face y construido como un ajuste fino (finetune) del modelo base multimodalart/MiniMax-H3-Pruned. Se distribuye en formato diffusers con pesos safetensors y una tubería modular propia (MiniMaxH3) que integra codificación de texto mediante un Qwen3-VL de 32B cuantizado en 4 bits, autoencoders de vídeo y audio, y etapas de denoising con cuantización torchao (int8/fp8).

El modelo está etiquetado como text-to-video, image-to-video y audio-video, con la marca not-for-all-audiences y la etiqueta 10eros, lo que indica contenido para adultos. El repositorio ocupa 80,5 GB y los metadatos del Hub declaran 20.111.462.920 parámetros en los pesos completos. No se publican datos de entrenamiento, licencia ni idiomas soportados en la información disponible.

Su relevancia radica en que ejemplifica el ecosistema de ajustes finos comunitarios sobre modelos de vídeo grandes (más de 20B de parámetros) con cuantización agresiva para hacer viable la inferencia en GPUs de consumo o en Hugging Face Spaces, aunque con documentación técnica muy escasa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión modular MiniMaxH3 (autoencoders de vídeo y audio, encoder de texto Qwen3-VL, denoiser) |
| Parámetros totales | 20.111.462.920 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Int8WeightOnlyConfig, Float8WeightOnlyConfig (torchao); el encoder de texto usa un Qwen3-VL-32B en bnb NF4 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MiniMaxH3 implementada en diffusers mediante tuberías modulares: un bloque de configuración, un encoder de texto basado en Qwen3-VL (versión de 32B cuantizada en NF4 en el repositorio ibyteohdear/qwen3_vl_32b_bnb_nf4_v2, con alternativas abliteradas de 4B y 8B), pasos de preparación de latents y layout, un paso de denoising y un decoder con autoencoders separados para vídeo (AutoencoderKLMiniMaxH3) y audio (AutoencoderKLMiniMaxH3Audio). El código de la model card incluye también un paso de keyframe VAE encoder, lo que confirma soporte de image-to-video.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo es un finetune de multimodalart/MiniMax-H3-Pruned, por lo que hereda la arquitectura del modelo base, pero no se documentan los detalles del ajuste. La innovación técnica visible es la integración de cuantización torchao (int8 y fp8 weight-only) y el uso de un encoder de texto de gran tamaño cuantizado en 4 bits para reducir el consumo de VRAM.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video), con paso de keyframe VAE encoder.
- Generación de audio asociado al vídeo (audio-video).
- Codificación de prompts mediante Qwen3-VL, lo que permite prompts multimodales (texto e imagen).
- Cuantización selectiva de pesos (int8/fp8) para reducir huella de memoria.
- Contenido para adultos (etiqueta not-for-all-audiences).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Generación de clips de vídeo para redes sociales: el modelo produce vídeo a partir de prompts de texto con audio integrado, adecuado para creadores que necesitan material breve sin rodaje.
- Animación de imágenes fijas (image-to-video): a partir de una fotografía o ilustración, el paso de keyframe VAE encoder permite animarla manteniendo la composición original.
- Prototipado de escenas para preproducción audiovisual: generar storyboards animados con audio para validar ideas antes de rodar.
- Creación de contenido para adultos: la etiqueta not-for-all-audiences indica que el ajuste está orientado a este nicho, con las advertencias legales y de moderación correspondientes.
- Investigación en modelos de difusión de vídeo: el repositorio sirve como ejemplo de tubería modular diffusers con cuantización torchao y encoder Qwen3-VL, útil para estudiar técnicas de reducción de memoria.
- Demos en Hugging Face Spaces: el código detecta SPACES_ZERO_GPU y usa /dev/shm como directorio base, lo que facilita desplegar demos con recursos limitados.
- Generación de vídeo con audio sincronizado para publicidad o contenido efímero, gracias al autoencoder de audio dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 20,1B de parámetros en safetensors, la inferencia en fp16 requeriría del orden de 40 GB solo para pesos, más activaciones y el encoder Qwen3-VL-32B en NF4 (aproximadamente 16-20 GB adicionales). El uso de cuantización int8/fp8 de torchao reduce esta cifra, pero no se documenta el total.
- GPU recomendadas: no disponible; por el tamaño, se orienta a A100/H100 de 80 GB o configuraciones multi-GPU, aunque el código contempla ejecución en Spaces con GPU zero.
- GPU de consumo: no confirmado; el uso de cuantización int8/fp8 y NF4 sugiere intentos de ejecución en GPUs de 24 GB (RTX 4090) o menores, pero no hay cifras publicadas.
- Opciones de despliegue: diffusers (tubería modular MiniMaxH3), torchao para cuantización, Hugging Face Spaces con spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de vídeo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sulphur-3_VBVR_FUSED | 20,1B | no disponible | no disponible | Hugging Face (diffusers) |
| multimodalart/MiniMax-H3-Pruned (base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos text-to-video open source (p. ej. Wan, HunyuanVideo) | no disponible en la información | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la única referencia directa es el modelo base del que deriva.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor o revisar el modelo base antes de usarlo en producción.
- Contenido para adultos: la etiqueta not-for-all-audiences y 10eros implican que el modelo puede generar material explícito; requiere moderación y cumplimiento legal según jurisdicción.
- Documentación muy escasa: no hay datos de entrenamiento, idiomas, benchmarks ni requisitos de hardware, lo que dificulta la evaluación rigurosa.
- Riesgo de alucinación visual y artefactos propios de modelos de difusión de vídeo, no cuantificado.
- Dependencia de un encoder de texto externo (Qwen3-VL-32B en NF4 alojado en otro repositorio), lo que añade complejidad y posibles fallos de descarga o compatibilidad.
- El código de la model card incluye rutas y variables de entorno específicas (/mnt/data/huggingface, HF_TOKEN) que pueden no funcionar fuera del entorno del autor.
- Posibles sesgos heredados del modelo base y del dataset de ajuste, no documentados.
- El repositorio pesa 80,5 GB, lo que exige almacenamiento y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3_VBVR_FUSED
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Repositorio diffusers del autor: https://huggingface.co/ibyteohdear/diffusers
- Encoder de texto Qwen3-VL-32B NF4: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4_v2
- Alternativa Qwen3-VL-8B abliterada: https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3
- Alternativa Qwen3-VL-4B abliterada: https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2

# ibyteohdear/Sulphur-3

## Resumen

Sulphur-3 es un modelo de generación de vídeo (texto-a-vídeo, imagen-a-vídeo y audio-vídeo) publicado por el usuario ibyteohdear en Hugging Face, distribuido en formato diffusers y construido como un fine-tune del modelo multimodalart/MiniMax-H3-Pruned. Con aproximadamente 20.100 millones de parámetros (20,11 B) y un repositorio de 40,2 GB, está orientado a la síntesis de vídeo con audio sincronizado mediante un autoencoder específico (AutoencoderKLMiniMaxH3 y AutoencoderKLMiniMaxH3Audio) y un codificador de texto basado en Qwen3-VL.

El modelo se apoya en la arquitectura MiniMax-H3, un pipeline modular de difusión para vídeo que combina un VAE de vídeo, un VAE de audio y un encoder de texto multimodal. El autor incluye en la model card un script de inferencia completo en Python que muestra el uso de `diffusers.modular_pipelines.minimax_h3`, cuantización Int8 con torchao y offloading por grupos, lo que indica que el modelo está pensado para ejecutarse en GPUs con memoria limitada mediante técnicas de ahorro de VRAM.

Es relevante ahora porque la generación de vídeo con audio integrado se ha convertido en una de las áreas más activas del ecosistema open source, y este modelo ofrece una alternativa afinada sobre MiniMax-H3 con pipeline reproducible en diffusers. No obstante, la información pública disponible es escasa: no hay benchmarks, no se declara licencia y la model card está dominada por código de inferencia más que por documentación técnica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión para vídeo (MiniMax-H3) con VAE de vídeo y VAE de audio; encoder de texto Qwen3-VL |
| Parámetros totales | 20.111.462.920 (≈20,11 B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Int8 weight-only (torchao); bfloat16 en el script de referencia |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato diffusers) |

## Arquitectura y entrenamiento

Sulphur-3 se construye sobre MiniMax-H3, un pipeline de difusión modular para generación de vídeo que en diffusers se organiza en bloques secuenciales: preparación de latents y layout, fijación de timesteps, codificación de texto, denoising y decodificación con VAE de vídeo y de audio. El modelo incluye dos autoencoders diferenciados (`AutoencoderKLMiniMaxH3` para vídeo y `AutoencoderKLMiniMaxH3Audio` para audio), lo que permite generar pistas de audio sincronizadas junto con el vídeo. El codificador de texto es un Qwen3-VL (por defecto la variante `qwen3_vl_32b_bnb_nf4` del propio autor, con alternativas de 4B y 8B abliteradas), lo que aporta comprensión multimodal de la entrada.

El script de la model card muestra un flujo de inferencia con cuantización Int8 weight-only mediante torchao, offloading por grupos (`apply_group_offloading`) y gestión explícita de memoria de heap en Linux. Es un fine-tune del modelo `multimodalart/MiniMax-H3-Pruned`, un checkpoint podado de MiniMax-H3. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de una imagen (image-to-video), que es el pipeline declarado en Hugging Face.
- Generación conjunta de vídeo y audio (audio-video), gracias al VAE de audio específico.
- Codificación de prompts mediante Qwen3-VL, lo que permite entradas multimodales (texto e imagen) en el condicionamiento.
- Control de keyframes mediante `MiniMaxH3AutoKeyframeVaeEncoderStep`, según el pipeline de diffusers empleado.
- Cuantización Int8 y offloading por grupos para reducir requisitos de VRAM.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de clips publicitarios: a partir de un prompt de texto y una imagen de producto, el modelo produce vídeo con audio sincronizado, adecuado para prototipos rápidos de anuncios sin rodaje.
- Previsualización de storyboards: un guion gráfico en imagen se convierte en una animación breve (image-to-video) para validar la narrativa antes de producir.
- Creación de contenido para redes sociales: clips cortos con audio integrado generados desde texto, útiles para cuentas que necesitan volumen de vídeo sin equipo de producción.
- Doblaje y sonorización sintética: el VAE de audio permite generar pistas de audio junto al vídeo, útil para maquetas de vídeos educativos o explicativos.
- Prototipado en investigación de difusión de vídeo: al estar en formato diffusers con pipeline modular, sirve para experimentar con bloques de denoising, keyframes y codificadores de texto alternativos (Qwen3-VL 4B/8B/32B).
- Iteración de conceptos creativos: artistas y diseñadores pueden generar variantes de una escena a partir de una imagen base y distintos prompts, usando el modo image-to-video para mantener coherencia visual.
- Demos interactivas en Gradio: la model card incluye un script con Gradio y soporte para Hugging Face Spaces (decorador `spaces.GPU`), lo que facilita desplegar una demo pública de generación de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El checkpoint completo pesa 40,2 GB en safetensors; en bfloat16 los 20,11 B de parámetros requieren aproximadamente 40 GB de VRAM solo para pesos, más memoria para activaciones y latents de vídeo/audio.
- El script de referencia aplica cuantización Int8 weight-only con torchao y offloading por grupos, lo que reduce el pico de VRAM pero no se especifica una cifra concreta en la información disponible.
- GPU recomendadas: no disponible de forma explícita; por tamaño, se necesitan GPUs de 40-80 GB (A100 80 GB, H100) para ejecución sin cuantización, y configuraciones con offloading para GPUs de menor memoria.
- No se confirma que quepa en GPUs de consumo (RTX 4090 de 24 GB) sin cuantización agresiva y offloading; la información disponible no lo garantiza.
- Opciones de despliegue: diffusers (pipeline modular `minimax_h3`), con soporte para Hugging Face Spaces vía `spaces.GPU`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sulphur-3 | ≈20,11 B | no disponible | Texto/imagen a vídeo con audio | no disponible | Hugging Face (diffusers) |
| MiniMax-H3-Pruned (base) | no disponible | no disponible | Texto/imagen a vídeo con audio | no disponible | Hugging Face |
| Otros modelos de vídeo open source (p. ej. familia Wan, HunyuanVideo) | no disponible en esta ficha | no disponible | Texto/imagen a vídeo | varía | Hugging Face |

No se dispone de datos de rendimiento comparativo entre Sulphur-3 y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card está etiquetada como `not-for-all-audiences`, lo que indica contenido potencialmente sensible; debe revisarse antes de uso en entornos públicos o comerciales.
- No se declara licencia, por lo que el uso comercial queda sin marco legal claro y requiere contactar con el autor.
- No hay información sobre sesgos, composición del dataset ni evaluación de seguridad; el riesgo de alucinación visual y de artefactos en vídeo no está cuantificado.
- El modelo es un fine-tune de un checkpoint podado, por lo que puede heredar limitaciones del modelo base en coherencia temporal, calidad de audio y fidelidad al prompt.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- El pipeline depende de un codificador de texto externo (Qwen3-VL, incluida una variante abliterada), lo que introduce dependencias adicionales y posibles sesgos heredados de ese codificador.
- El script de inferencia modifica variables de entorno y rutas del sistema (`HF_HOME`, `PYTORCH_CUDA_ALLOC_CONF`, `sys.path`), lo que exige revisión antes de integrarlo en producción.
- No se han publicado benchmarks ni métricas de calidad, latencia o throughput; la evaluación en producción debe hacerse de forma empírica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Codificador de texto por defecto: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Codificador alternativo 8B: https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3
- Codificador alternativo 4B: https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2
- Proyecciones CLIP opcionales: https://huggingface.co/NicoLab28/ClipProj-MiniMax-H3

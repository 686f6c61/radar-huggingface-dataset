# ibyteohdear/Sulphur-3-4x4

## Resumen

Sulphur-3-4x4 es un modelo de generación de vídeo (text-to-video, image-to-video y audio-video) publicado por el usuario ibyteohdear en Hugging Face, construido como un fine-tune del modelo base multimodalart/MiniMax-H3-Pruned. Se distribuye en formato diffusers y está orientado a la síntesis de clips audiovisuales a partir de prompts textuales o imágenes de referencia. El repositorio incluye el código de inferencia completo (pipeline modular de MiniMax-H3) junto con los pesos, y emplea un encoder de texto externo basado en Qwen3-VL (variantes de 4B, 8B o 32B en cuantización NF4) para la codificación de las instrucciones.

El modelo cuenta con aproximadamente 20.110 millones de parámetros en los pesos safetensors publicados y un repositorio de 80,5 GB. La model card incluye la etiqueta "not-for-all-audiences", lo que indica que el modelo puede generar contenido no apto para todo público. No se especifican licencia, idiomas soportados ni resultados de benchmarks en la información disponible.

Por su naturaleza (fine-tune de un modelo de vídeo pruned con pipeline modular de diffusers), Sulphur-3-4x4 es relevante para quienes experimentan con generación de vídeo de código abierto y quieren un punto de partida funcional con soporte para condicionamiento por imagen y audio, aunque su estado de publicación (0 descargas, 0 likes, sin documentación técnica detallada) sugiere que se trata de un experimento de autor individual más que de un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión (pipeline modular MiniMax-H3) con encoder de texto Qwen3-VL y VAE de vídeo/audio |
| Parámetros totales | 20.111.462.920 (~20,1 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Int8 weight-only y Float8 weight-only (torchao); NF4 para el encoder de texto (Qwen3-VL 32B bnb_nf4) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato diffusers) |

## Arquitectura y entrenamiento

El modelo se basa en MiniMax-H3, un sistema de generación de vídeo con arquitectura de difusión que integra un VAE de vídeo (AutoencoderKLMiniMaxH3) y un VAE de audio (AutoencoderKLMiniMaxH3Audio), lo que permite generar clips con pista sonora. El pipeline es modular (SequentialPipelineBlocks de diffusers) y se compone de pasos de preparación de latentes, layout, timesteps, codificación de texto, denoising y decodificación. La codificación del prompt se delega a un modelo Qwen3-VL externo (4B, 8B o 32B según configuración), con posibilidad de aplicar un proyector ClipProj (NicoLab28/ClipProj-MiniMax-H3) para alinear las representaciones.

Sulphur-3-4x4 es un fine-tune del modelo base multimodalart/MiniMax-H3-Pruned, que a su vez es una versión podada de MiniMax-H3. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El código de la model card sugiere soporte para cuantización en tiempo de carga (Int8/Float8) y gestión de memoria en GPU, pero no documenta innovaciones técnicas propias del fine-tune más allá de la herencia del pipeline base.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video), con pipeline declarado como image-to-video.
- Generación de vídeo con audio asociado (audio-video), gracias al VAE de audio integrado.
- Codificación de prompts mediante Qwen3-VL, lo que aporta comprensión de instrucciones textuales y potencialmente de referencias visuales.
- Soporte de cuantización en carga (Int8/Float8 weight-only) para reducir requisitos de VRAM.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no especificadas).
- Modo "thinking", visión o audio como capacidades especiales: no documentadas explícitamente; la visión se usa en el encoder Qwen3-VL, no como salida del modelo.

## Casos de uso

- Generación de clips promocionales a partir de texto: el modelo puede sintetizar vídeos cortos con audio para prototipos de anuncios, usando el pipeline text-to-video y el VAE de audio para obtener una pista sonora sincronizada.
- Animación de imágenes fijas: con el pipeline image-to-video, se puede tomar una fotografía o ilustración y generar una secuencia animada, útil para storyboards o contenido para redes sociales.
- Previsualización de escenas en preproducción audiovisual: directores y guionistas pueden generar versiones preliminares de escenas con audio para validar ritmo y composición antes de rodar.
- Creación de contenido educativo: generar vídeos explicativos breves con narración o ambiente sonoro a partir de un guion textual, aprovechando la combinación vídeo+audio.
- Prototipado de videojuegos y experiencias interactivas: generar cinemáticas o fondos animados con sonido para maquetas jugables.
- Investigación en generación multimodal: servir como base para experimentos de fine-tune en vídeo-audio, dado que el pipeline modular de diffusers facilita la sustitución de componentes (encoder de texto, VAE, proyector ClipProj).
- Generación de material audiovisual con condicionamiento visual: usar una imagen de referencia para mantener coherencia de estilo o identidad en el clip generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~20,1 mil millones de parámetros, en bf16 se requieren aproximadamente 40 GB solo para los pesos, más overhead de VAE, encoder de texto y latentes; en Int8/Float8 weight-only se reduce a ~20 GB para los pesos del modelo de difusión, pero el encoder Qwen3-VL (hasta 32B en NF4) añade varios GB adicionales.
- GPU recomendadas: A100 80 GB o H100 para ejecución en bf16 sin cuantización; A100 40 GB o RTX 6000 Ada con cuantización Int8/Float8; el encoder Qwen3-VL 4B/8B permite configuraciones más ligeras.
- ¿Cabe en GPU de consumo? Con cuantización agresiva y encoder de texto pequeño (Qwen3-VL 4B), podría intentarse en RTX 4090 (24 GB), pero el margen es muy ajustado y no está confirmado en la documentación.
- Opciones de despliegue: diffusers (pipeline modular MiniMax-H3), con soporte de torchao para cuantización; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sulphur-3-4x4 | ~20,1 B | No disponible | Difusión vídeo+audio (fine-tune) | No disponible | Hugging Face (0 descargas) |
| MiniMax-H3-Pruned (base) | No disponible | No disponible | Difusión vídeo | No disponible | Hugging Face |
| Alternativas de vídeo open source (p. ej. modelos tipo SVD, CogVideoX) | No disponible en la información proporcionada | No disponible | Difusión vídeo | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría; la información proporcionada no incluye benchmarks ni especificaciones de modelos competidores.

## Limitaciones y advertencias

- Etiqueta "not-for-all-audiences": el modelo puede generar contenido no apto para todo público; se recomienda moderación en producción.
- Sin licencia especificada: no se puede confirmar el uso comercial; es imprescindible contactar con el autor o consultar el modelo base antes de un despliegue comercial.
- Riesgo de alucinación visual y de incoherencias temporales inherente a los modelos de difusión de vídeo; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del encoder Qwen3-VL y no está validado.
- Estado de publicación incipiente (0 descargas, 0 likes, sin documentación técnica): no hay evidencia de comunidad, mantenimiento ni validación independiente.
- Dependencia de múltiples componentes externos (Qwen3-VL, ClipProj, VAEs) que deben descargarse por separado, lo que complica la reproducibilidad.
- Requisitos de hardware elevados para un modelo de ~20 B parámetros en un pipeline de vídeo.
- No se documentan sesgos conocidos; al ser un fine-tune sin información de dataset, no es posible evaluar sesgos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3-4x4
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Proyector ClipProj: https://huggingface.co/NicoLab28/ClipProj-MiniMax-H3
- Encoder de texto (32B NF4): https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Encoder de texto alternativo (8B): https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3
- Encoder de texto alternativo (4B): https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2
- Documentación de diffusers (pipeline modular): https://huggingface.co/docs/diffusers

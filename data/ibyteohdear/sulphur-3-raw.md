# ibyteohdear/Sulphur-3-raw

## Resumen

Sulphur-3-raw es un modelo de generación de vídeo (text-to-video, image-to-video y audio-video) publicado por el usuario ibyteohdear en Hugging Face, con identificador `ibyteohdear/Sulphur-3-raw`. Se trata de un ajuste fino (finetune) del modelo base `multimodalart/MiniMax-H3-Pruned`, del que hereda la arquitectura de difusión asociada a la familia MiniMax H3. El repositorio usa la librería `diffusers` e incluye código personalizado (`custom_code`), con pesos en formato safetensors.

El modelo ocupa 40,2 GB en el repositorio y los metadatos del Hub reportan 20.111.462.920 parámetros en los pesos. La model card no documenta detalles sobre arquitectura interna, datos de entrenamiento, idiomas ni licencia, por lo que gran parte de las especificaciones figuran como no disponibles. Está etiquetado como `not-for-all-audiences` y con la etiqueta `10eros`, lo que restringe su uso en contextos generales y de producción abierta.

Su relevancia actual radica en que implementa un pipeline modular de difusión para vídeo con soporte de audio y de codificación de texto mediante Qwen3-VL (distintas variantes según configuración), lo que permite combinar generación visual y sonora en un único flujo. Con 887 descargas y 0 likes en el momento de la consulta, es un modelo de nicho orientado a experimentación más que a despliegue masivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión (familia MiniMax H3), con códec VAE de vídeo y audio; pipeline modular (`ModularPipelineBlocks`) |
| Parámetros totales | 20.111.462.920 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Int8 weight-only y Float8 weight-only vía torchao (referenciados en el código de la model card) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Sulphur-3-raw se construye sobre `multimodalart/MiniMax-H3-Pruned`, un modelo de la familia MiniMax H3 orientado a generación de vídeo con difusión. El código de la model card evidencia un pipeline modular compuesto por etapas de preparación de latentes y layout, fijado de timesteps, denoising, codificación de texto con Qwen3-VL, codificación de keyframes con VAE y decodificación final. Existen dos codificadores VAE distintos: `AutoencoderKLMiniMaxH3` para vídeo y `AutoencoderKLMiniMaxH3Audio` para audio, lo que confirma que el modelo genera pistas de audio junto al vídeo.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas del ajuste. El autor tampoco describe el procedimiento de poda aplicado por el modelo base. El código de inferencia muestra que la codificación de texto puede configurarse con variantes de Qwen3-VL (4B, 8B o 32B en cuantización nf4), lo que sugiere flexibilidad en el encoder textual, aunque no se detallan las implicaciones en calidad.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de una imagen (image-to-video), con codificación de keyframes mediante VAE.
- Generación conjunta de audio y vídeo (audio-video).
- Condicionamiento textual mediante encoder Qwen3-VL en varias configuraciones (4B, 8B o 32B en nf4).
- Pipeline modular con etapas separadas de preparación, denoise y decodificación, lo que permite personalizar el flujo.
- Cuantización con torchao (Int8 y Float8 weight-only) para reducir requisitos de memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Generación de clips cortos para redes sociales: a partir de un prompt de texto, el modelo produce vídeo con audio sincronizado, útil para prototipado rápido de contenido promocional.
- Prototipado de escenas para preproducción audiovisual: usar image-to-video para animar storyboards o fotogramas clave antes de rodar.
- Generación de vídeo con narración o ambiente sonoro: el códec de audio integrado permite crear piezas con banda sonora sin pipelines externos.
- Investigación en modelos de difusión de vídeo: la estructura modular (bloques separados de preparación, denoise y decodificación) facilita experimentar con modificaciones del pipeline.
- Creación de datasets sintéticos de vídeo: generar material de entrenamiento controlado para tareas de visión por computador.
- Pruebas de cuantización en producción de vídeo generativo: el soporte de Int8 y Float8 weight-only vía torchao permite evaluar el equilibrio entre calidad y memoria.
- Experimentación con encoders textuales alternativos: la posibilidad de cambiar entre Qwen3-VL 4B, 8B y 32B permite comparar calidad frente a coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa: no disponible con exactitud, pero con 20.111 millones de parámetros en safetensors (40,2 GB de repo) se requiere hardware de gama alta, previsiblemente por encima de 40 GB en bf16 sin cuantizar.
- Cuantización Int8 o Float8 weight-only (torchao): reduce los requisitos, aunque no se especifican cifras concretas.
- GPU recomendadas: no disponibles. Por tamaño, encajaría en A100 80 GB o H100; no es viable en GPUs de consumo estándar (RTX 4090 con 24 GB) sin cuantización agresiva adicional no documentada.
- Opciones de despliegue: pipeline basado en `diffusers` con código propio (`custom_code`), ejecutable en Hugging Face Spaces (con `spaces` y `SPACES_ZERO_GPU`) o en máquina local con CUDA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base `multimodalart/MiniMax-H3-Pruned` sería el referente más directo, pero no se han facilitado datos de rendimiento, licencia ni especificaciones de dicho base model que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Contenido para adultos: la etiqueta `not-for-all-audiences` y la etiqueta `10eros` indican que el modelo está orientado o permite contenido sexual explícito, lo que desaconseja su uso en contextos generalistas o comerciales sin filtrado.
- Licencia no disponible: no se especifica bajo qué términos se distribuye, lo que impide confirmar si el uso comercial está permitido.
- Idiomas no disponibles: no hay información sobre soporte multilingüe.
- Contexto no disponible: no se documenta la longitud de contexto del encoder textual.
- Riesgo de alucinación y artefactos: inherente a los modelos de difusión de vídeo, agravado por la falta de benchmarks publicados.
- Dependencia de código personalizado: el repo usa `custom_code` y requiere un módulo `diffusers` específico (`ibyteohdear/diffusers`), lo que complica la reproducibilidad y el mantenimiento.
- Ausencia de benchmarks: no existen métricas públicas que avalen la calidad frente a otros modelos de la misma categoría.
- Modelo base podado: el `MiniMax-H3-Pruned` del que deriva puede presentar degradaciones de calidad no documentadas.
- 0 likes y 887 descargas: modelo de baja adopción, sin comunidad que reporte incidencias o buenas prácticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3-raw
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Repositorio diffusers personalizado: https://huggingface.co/ibyteohdear/diffusers
- Encoder textual por defecto (Qwen3-VL 32B nf4): https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Encoder textual alternativo (Qwen3-VL 4B): https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2
- Encoder textual alternativo (Qwen3-VL 8B): https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3

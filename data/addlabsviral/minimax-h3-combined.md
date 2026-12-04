# addlabsviral/minimax-h3-combined

## Resumen

`addlabsviral/minimax-h3-combined` es una compilación de despliegue del modelo generativo `MiniMaxAI/MiniMax-H3`, un sistema multimodal de difusión que produce vídeo y banda sonora sincronizada en una única pasada de denoising. El autor del repositorio, addlabsviral, no es el desarrollador original del modelo base (MiniMax), sino que publica una versión optimizada para ejecutarse en espacios de Hugging Face con ZeroGPU. El checkpoint empaqueta el transformer de 50 bloques en bfloat16 con el LoRA Turbo ya fusionado en los pesos, el codificador de texto Qwen3-VL cuantizado a 8 bits y los autoencoders de vídeo y audio en float32 sin cuantizar.

La relevancia de esta build es práctica: reduce el coste de inferencia de aproximadamente 5,5 minutos (30 pasos, configuración base) a unos 40 segundos para un clip de 5 segundos a 960x544 y 124 fotogramas, gracias a la inferencia en 4 pasos que permite el LoRA Turbo y a un paquete de bloques del transformer compilado con AOT-Inductor. El repositorio ocupa 427,2 GB en total, aunque el checkpoint servido ronda los 112 GB, por debajo de la cuota de 150 GB por Space de Hugging Face.

Se trata de un modelo de generación audiovisual conjunta, no de un LLM: no procesa texto de forma autoregresiva ni responde a instrucciones conversacionales. Su pipeline es `image-text-to-video` y admite además variantes de texto a vídeo, imagen a vídeo, vídeo a vídeo y combinaciones con audio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión de 50 bloques (MiniMax-H3), con autoencoders separados de vídeo y audio; codificador de texto Qwen3-VL |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el condicionamiento lo aporta Qwen3-VL; la longitud de prompt no se especifica) |
| Tipos de cuantización | Transformer en bfloat16 con LoRA fusionado; codificador de texto en 8 bits (bitsandbytes LLM.int8); VAE de vídeo y audio en float32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MiniMax-H3 Community License Agreement (license: other) |
| Formato de pesos | safetensors (transformer en 14 shards + índice; text_encoder en un único safetensors de 34,9 GB); paquete AoTI en `.pt2` |
| Resolución de vídeo | 960x544 (ejemplo documentado; altura y anchura parametrizables) |
| Fotogramas | `num_frames` de la forma `17 * n + 5` (2–15 s) |
| FPS | 24 |
| Pasos de inferencia | 4 (punto de diseño), 6 (ajuste cómodo), 28 (sin Turbo) |
| Tamaño del repo | 427,2 GB |
| Librería | minimax-h3 (layout modular de diffusers) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un sistema de difusión que genera vídeo y audio sincronizado en un único proceso de denoising conjunto. Esta build concreta conserva la arquitectura del transformer de 50 bloques del modelo original, pero incorpora dos modificaciones principales. La primera es la fusión del LoRA Turbo `minimax_h3_turbo_4step_ema_ckpt850` (ronda EMA final, afilado a 4 pasos) directamente en los pesos bf16: la operación `scale * (lora_B @ lora_A)` se suma en cada proyección objetivo (tercios de QKV fusionados, intercambio gate/value del SwiGLU y filas de AdaLN), de modo que no hace falta cargar un adaptador en tiempo de ejecución. La segunda es la inclusión de un paquete AOT-Inductor de un bloque `MiniMaxH3TransformerBlock`, exportado con dimensión de secuencia dinámica y compartido byte a byte por los 50 bloques, que elimina aproximadamente 0,5 s por paso de overhead de lanzamiento de kernels.

El modelo es *guidance-distilled*: no usa CFG ni prompt negativo, y cada paso es una única pasada forward. El codificador de texto es un Qwen3-VL de 62 GiB en bf16 que se sirve cuantizado a 8 bits con bitsandbytes LLM.int8 (umbral 6.0, sin módulos omitidos), lo que reduce su huella a aproximadamente un tercio. Los autoencoders de vídeo y audio permanecen en float32 sin cuantizar para preservar la calidad de reconstrucción. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de vídeo a partir de texto, imagen o ambas modalidades combinadas.
- Generación conjunta de banda sonora sincronizada con el vídeo en la misma pasada de denoising.
- Conversión de vídeo a vídeo y de audio a vídeo (audio-to-audio-video, video-to-audio-video).
- Generación audiovisual a partir de referencias (reference-to-audio-video).
- Control de resolución, número de fotogramas y semilla mediante parámetros del pipeline.
- Inferencia en 4 pasos gracias al LoRA Turbo fusionado, con opción de 6 pasos o 28 pasos sin Turbo.
- Ejecución en espacios ZeroGPU mediante patrón dividido (Space de condicionamiento + Space de denoising/reconstrucción).
- Soporte de paquete AoTI compilado para tarjetas sm120 con torch 2.11, con fallback seguro a modo eager.
- No dispone de tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje conversacional.

## Casos de uso

- Generación rápida de clips publicitarios: con 4 pasos y unos 40 segundos por clip de 5 segundos a 960x544, un equipo de marketing puede iterar sobre variaciones de un anuncio con audio sincronizado sin esperar minutos por cada prueba.
- Prototipado de vídeo con audio para previsualización de guiones: el pipeline acepta texto e imagen de referencia, lo que permite convertir storyboards en clips animados con banda sonora antes de la producción final.
- Doblaje y resincronización audiovisual: la variante audio-to-audio-video permite tomar una pista de audio existente y generar vídeo coherente con ella, útil para localización de contenido.
- Creación de contenido para redes sociales en espacios ZeroGPU: al caber el checkpoint en la cuota de 150 GB por Space y dividirse en dos mitades que caben en la tarjeta de 95 GiB, se puede desplegar una demo pública sin infraestructura propia.
- Generación de vídeo a partir de imagen fija para catálogos de producto: la modalidad image-to-video permite animar fotografías de producto con audio ambiental sincronizado.
- Investigación en generación audiovisual conjunta: el paquete AoTI y la fusión del LoRA Turbo sirven como referencia reproducible para estudiar el impacto de la compilación y el destilado de guidance en modelos de difusión de vídeo.
- Pruebas de concepto de vídeo a vídeo: la variante video-to-video permite aplicar transformaciones estilísticas sobre material existente manteniendo la estructura temporal.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son mediciones de latencia en ZeroGPU (RTX PRO 6000, bf16, todos los componentes residentes):

| Métrica | 30 pasos (base) | 4 pasos (esta build) |
|---|---|---|
| Denoising, 960x544 x 124 fotogramas | ~5,5 min | ~40 s |
| Condicionamiento (Qwen3-VL 8 bits) | ~45 s | ~45 s |
| Arranque en frío (descarga de 112 GB) | — | unos minutos con Xet en caliente |

No se han publicado resultados de benchmarks de calidad (FVD, CLIP score, métricas de sincronización audio-vídeo, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint servido ronda los 112 GB; cada mitad del patrón dividido cabe en la tarjeta de 95 GiB de ZeroGPU. El transformer bf16 con LoRA fusionado y el codificador de texto de 34,9 GB en 8 bits son los componentes dominantes.
- GPU recomendadas: RTX PRO 6000 (sm120) para el paquete AoTI compilado; el resto de componentes cae a modo eager en otras GPU.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, RTX 3090 de 24 GB) sin un esquema de partición y offload agresivo, que no está documentado en la información disponible.
- Opciones de despliegue: pipeline modular de diffusers (`MiniMaxH3ModularPipeline`), patrón dividido en dos Spaces de ZeroGPU, y fallback eager. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia: ~40 s de denoising para 5 s de vídeo a 960x544 y 124 fotogramas en 4 pasos; ~45 s adicionales de condicionamiento con Qwen3-VL en 8 bits.
- El paquete AoTI requiere torch 2.11 y está compilado específicamente para sm120; en otras arquitecturas se usa el camino eager.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / resolución | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| addlabsviral/minimax-h3-combined | Difusión vídeo+audio, build optimizada | 960x544, 124 fotogramas, 24 fps | 4 (Turbo fusionado) | MiniMax-H3 Community License | Hugging Face, 1157 descargas |
| MiniMaxAI/MiniMax-H3 | Difusión vídeo+audio, base | no disponible | 28–30 | MiniMax-H3 Community License | Hugging Face |
| larryvrh/MiniMax-H3-Turbo-Lora | Adaptador LoRA Turbo | no aplica | 4 | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la información disponible no incluye datos de otros sistemas de generación audiovisual comparables (por ejemplo, modelos de vídeo con audio de otros laboratorios) con los que establecer una comparación de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo de difusión entrenado con datos audiovisuales, es probable que herede sesgos de representación del dataset original, pero no hay datos concretos.
- Riesgo de alucinación visual y sonora: como todo modelo generativo, puede producir contenido incoherente, artefactos temporales o audio desincronizado, especialmente fuera del punto de diseño de 4 pasos.
- La licencia MiniMax-H3 Community License Agreement impone restricciones que deben revisarse antes de cualquier uso comercial; el repositorio la etiqueta como `license: other`, no como licencia permisiva.
- El paquete AoTI está compilado para una arquitectura concreta (sm120, torch 2.11); en otras GPU se pierde la aceleración y se usa el camino eager.
- El arranque en frío requiere descargar 112 GB, lo que puede tardar varios minutos incluso con Xet en caliente.
- El codificador de texto en 8 bits requiere `bitsandbytes` y `transformers==5.8.0`; versiones distintas pueden romper la carga.
- No es un modelo conversacional: no soporta tool calling, agentes ni razonamiento multi-paso, por lo que no debe evaluarse con métricas de LLM.
- El repositorio completo ocupa 427,2 GB, aunque el checkpoint servido sea de 112 GB; conviene verificar el espacio disponible antes de clonar.
- No se documentan los idiomas soportados para los prompts; el comportamiento multilingüe del condicionador Qwen3-VL no está verificado en esta build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/addlabsviral/minimax-h3-combined
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- LoRA Turbo: https://huggingface.co/larryvrh/MiniMax-H3-Turbo-Lora
- Backup privado con particiones bf16 sin modificar: https://huggingface.co/addlabsviral/minimax-h3-combined-bkup
- Licencia: https://huggingface.co/addlabsviral/minimax-h3-combined/blob/main/LICENSE

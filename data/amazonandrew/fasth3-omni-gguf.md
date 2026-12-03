# AmazonAndrew/FastH3-Omni-GGUF

## Resumen

FastH3-Omni-GGUF es un conjunto de cuantizaciones GGUF del modelo FastH3-Omni-Comfy, una variante destilada por consistencia a 8 pasos del modelo fundacional MiniMax-H3. Lo publica el usuario AmazonAndrew (no vinculado al equipo original de FastVideo) y esta pensado para su uso directo en ComfyUI mediante el nodo ComfyUI-GGUF de city96. El modelo genera video a 24 fps con audio estereo sincronizado (dialogo, voz, efectos de sonido y musica) en una sola pasada y en solo 8 pasos de muestreo, frente a los 49 o mas del modelo base.

Tecnicamente se trata de un transformer de difusion (DiT) de 50 bloques con atencion dispersa de video (Video Sparse Attention, VSA) y cabezas de decodificacion separadas para video y audio. El checkpoint cuantizado ronda los 22.060 millones de parametros y el repositorio completo ocupa 84,6 GB. Su gran diferenciador es la "proteccion de precision hibrida": las tablas de modulacion AdaLN, las cabezas de salida de audio y video y las proyecciones de acondicionamiento se mantienen en FP32 sin perdida, mientras que el backbone se comprime en K-quants de 3 a 6 bits.

Es relevante porque permite ejecutar generacion de video con audio sincronizado y control de identidad por multiples imagenes de referencia en GPUs de consumo (desde 12 GB de VRAM en la cuantizacion Q3_K_M), algo historicamente reservado a hardware profesional. La licencia es la MiniMax-H3 community license, que hay que revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de 50 bloques con Video Sparse Attention (VSA), destilacion por consistencia a 8 pasos, cabezas PDD de 32 cabezas para video y audio |
| Parametros totales | 22.059.533.080 (~22,06 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (GGUF); checkpoint maestro BF16 de 44,24 GB |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (license: other) |
| Formato de pesos | GGUF (compatible con ComfyUI-GGUF); maestro en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un diffusion transformer con 50 bloques DiT y un mecanismo de atencion dispersa de video (VSA) que reduce el coste computacional del backbone. FastH3-Omni-Comfy anade una destilacion por consistencia que reduce el muestreo de 49+ pasos a 8, con cabezas de decodificacion PDD (Progressive Distillation) de 32 cabezas que producen simultaneamente latentes de video y formas de onda de audio estereo. El acondicionamiento se realiza mediante proyecciones de parche de video y audio y una proyeccion de condicionamiento cruzada, lo que permite el modo Omni-Reference (Ref2VA) con hasta 3 imagenes de referencia en modo rapido o 9 en modo referencia completa, y hasta 3 clips de audio de referencia de 2 a 15 segundos para clonar timbre de voz o estilo musical.

La innovacion principal de esta publicacion concreta no esta en el entrenamiento sino en la cuantizacion: las tablas `adaln_t_table` y `adaln_basis` (que gobiernan la interpolacion temporal entre los 8 pasos), las cabezas `final_layer.video_out` y `final_layer.audio_out`, las proyecciones `audio_patch_proj`, `video_patch_proj` y `condition_proj`, y todas las RMSNorm, LayerNorm y sesgos de una dimension se mantienen en FP32 sin perdida mediante aplanado 1D y metadatos `comfy.gguf.orig_shape`. Solo el backbone DiT y las compuertas VSA (`attn.to_gate_compress`) se comprimen en K-quants, plegados en bloques de 256 elementos sobre tensores de forma [7168, 5376], lo que reduce la sobrecarga de las compuertas VSA en torno a un 70 %. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de video a 24 fps con audio estereo sincronizado (dialogo, voz, efectos y musica) en una sola pasada y en 8 pasos de muestreo.
- Modo Omni-Reference (Ref2VA): fijacion de identidad de personaje, vestuario, atrezzo y entorno mediante hasta 3 imagenes de referencia en modo rapido o hasta 9 en modo referencia completa.
- Clonacion de voz y referencia de audio: hasta 3 clips de 2 a 15 segundos para guiar timbre de voz, paisaje sonoro o estilo musical.
- Keyframing de primer y ultimo fotograma para control exacto de inicio y fin de clip.
- Continuacion de clip en modo latente y en modo fotograma.
- Generacion texto a video e imagen a video (pipeline text-to-video declarado).
- Integracion nativa con ComfyUI mediante los nodos MiniMaxH3ReferenceToVideo y H3.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso: es un modelo generativo de medios, no un LLM conversacional.

## Casos de uso

- Prototipado de anuncios con personaje recurrente: usar Ref2VA con 3 imagenes del personaje para mantener identidad y vestuario entre planos, generando clips de 8 pasos en una RTX 4090 con la cuantizacion Q5_K_M.
- Doblaje y locucion sintetica: pasar un clip de audio de referencia de 2 a 15 segundos para clonar el timbre de voz y generar dialogo sincronizado con el movimiento labial en el mismo pase.
- Previsualizacion de storyboards animados: keyframing de primer y ultimo fotograma para convertir guiones graficos en animaticos con audio ambiente antes de produccion final.
- Creacion de contenido para redes en equipos pequenos: la cuantizacion Q3_K_M (9,82 GB) cabe en GPUs de 12 GB, lo que permite iterar localmente sin infraestructura cloud.
- Continuacion de tomas existentes: el modo de continuacion latente o por fotograma permite alargar un clip ya generado manteniendo coherencia de escena y audio.
- Diseno de paisajes sonoros y musica de fondo: usar referencias de audio para fijar el estilo musical o ambiental de una secuencia de video generada.
- Iteracion rapida en pipelines de ComfyUI: al integrarse con ComfyUI-GGUF, se puede encadenar con el text encoder Qwen3-VL 32B y los VAE de Comfy-Org para flujos de trabajo automatizados de generacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada por cuantizacion: Q3_K_M 9,82 GB (12-16 GB de VRAM), Q4_K_S 12,7 GB (16 GB), Q4_K_M 12,7 GB (16-24 GB), Q5_K_S 15,5 GB (24 GB), Q5_K_M 15,5 GB (24 GB), Q6_K 18,4 GB (24-32 GB+).
- GPUs recomendadas: RTX 3090 y RTX 4090 para las cuantizaciones Q5; tarjetas de 12-16 GB para Q3 y Q4; Q6_K para 24 GB o mas.
- Cabe en GPU de consumo: si, desde 12 GB con Q3_K_M; Q4_K_M es el punto de equilibrio recomendado por el autor.
- RAM del sistema: 32-64 GB recomendados cuando se ejecuta junto al text encoder Qwen3-VL 32B en ComfyUI, o bien usar la variante cuantizada del text encoder (`int8_convrot` o `nvfp4_awq`) con `--lowvram`.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-GGUF de city96 (requiere ComfyUI actualizado con soporte nativo de MiniMaxH3); no se documentan otros runners como vLLM, llama.cpp u Ollama para este modelo.
- Latencia y throughput: no disponibles; el autor solo indica que el modo de 8 pasos opera a "velocidad en tiempo real" con 3 imagenes de referencia, sin cifras concretas.
- Archivos complementarios necesarios: text encoder (bf16, int8_convrot o nvfp4_awq) y VAE de video y audio desde Comfy-Org/MiniMax-H3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Audio sincronizado | Cuantizacion GGUF | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FastH3-Omni-GGUF (esta ficha) | ~22,06 mil millones | no disponible | Si, estereo en un pase | Si, Q3 a Q6 | minimax-h3-community-license | Hugging Face, 849 descargas |
| FastVideo/FastH3-Omni-Comfy (base) | no disponible (checkpoint BF16 de 44,24 GB) | no disponible | Si | No (safetensors BF16) | no disponible | Hugging Face |
| MiniMaxAI/MiniMax-H3 (fundacional) | no disponible | no disponible | Si | No documentado | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos base en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- La licencia minimax-h3-community-license es de tipo "other": es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial; no se detallan aqui sus restricciones.
- La cuantizacion, aunque protege capas criticas en FP32, introduce perdida en el backbone DiT; el autor advierte que las cabezas y tablas de modulacion son sensibles a ruido de cuantizacion, lo que sugiere posibles artefactos en cuantizaciones agresivas.
- Riesgo de artefactos visuales (banding de color) y ruido en audio si se usan variantes de baja precision distintas a las publicadas o se mezclan componentes incompatibles.
- Requiere ComfyUI actualizado con soporte nativo de MiniMaxH3 y el nodo ComfyUI-GGUF; no funciona en otros runners sin conversion adicional.
- El consumo de RAM del sistema puede ser elevado (32-64 GB) al cargar el text encoder Qwen3-VL 32B junto al modelo.
- No se documentan idiomas soportados ni sesgos conocidos; la informacion sobre datos de entrenamiento es inexistente.
- Es un modelo de generacion de medios, no un LLM: no soporta tool calling, agentes ni razonamiento textual.
- El autor del repositorio (AmazonAndrew) no es el desarrollador original (FastVideo); conviene verificar la integridad de los pesos frente al checkpoint BF16 oficial.
- No hay likes ni validacion de la comunidad (0 likes, 849 descargas), lo que reduce la evidencia de calidad frente a publicaciones oficiales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AmazonAndrew/FastH3-Omni-GGUF
- Modelo base cuantizado: https://huggingface.co/FastVideo/FastH3-Omni-Comfy
- Modelo fundacional: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Nodo ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- Text encoders y VAE complementarios: https://huggingface.co/Comfy-Org/MiniMax-H3
- Organizacion FastVideo (Hao AI Lab): https://huggingface.co/FastVideo

# aidealab/AnimeGen-I2V

## Resumen

AnimeGen I2V es un modelo de generación de vídeo a partir de una imagen (image-to-video) especializado en animación de estilo anime japonés, desarrollado por AIdeaLab, Inc. con el apoyo del programa GENIAC del Ministerio de Economía, Comercio e Industria de Japón (METI) y NEDO. Se construye como un ajuste fino de Wan 2.2 I2V A14B, con entrenamiento adicional orientado a mejorar el movimiento de personajes, el renderizado de caras, la composición de color y la consistencia visual en flujos de trabajo de animación.

El modelo utiliza una arquitectura de diffusion transformer con flow matching, con dos transformadores (alto y bajo ruido) y un total de 14.288.901.184 parámetros en el repositorio. Se distribuye en formato safetensors bajo licencia Apache-2.0, lo que permite uso comercial, y se integra en la librería diffusers mediante la pipeline `WanImageToVideoPipeline`. Su relevancia actual radica en que cubre un nicho poco atendido —la producción de animación 2D japonesa— con pesos abiertos y una licencia permisiva, y con inferencia acelerada a 4 pasos mediante LoRA de destilado (Wan2.2-Lightning).

El repositorio acumula 125.064 descargas y 62 likes en el Hub, con un tamaño de 114,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer 3D con flow matching (basada en Wan 2.2 I2V A14B, con dos transformadores: alto y bajo ruido) |
| Parametros totales | 14.288.901.184 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de generación de vídeo; ventana temporal configurable en número de fotogramas) |
| Tipos de cuantizacion | bfloat16, float8_e4m3fn (mediante `enable_layerwise_casting`), VAE en float32 |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (subcarpetas `transformer` y `transformer_2`) |

## Arquitectura y entrenamiento

AnimeGen I2V parte de Wan-AI/Wan2.2-I2V-A14B, un modelo de generación de vídeo imagen-a-vídeo basado en diffusion transformer con flow matching. La inferencia utiliza dos transformadores independientes, `transformer` (alto ruido) y `transformer_2` (bajo ruido), junto con un `AutoencoderKLWan` para la codificación y decodificación latente y un `FlowMatchEulerDiscreteScheduler` con `shift=3.0`. En el ejemplo de la model card se aplica casting por capas a float8_e4m3fn para almacenar y bfloat16 para computar, lo que reduce la huella de memoria.

El ajuste realizado por AIdeaLab se centra en movimiento de estilo anime, renderizado de personajes, composición de color y consistencia visual. La model card no detalla el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO. El flujo recomendado incorpora los LoRA de Wan2.2-Lightning (rank 64, Seko V1), uno para el transformador de alto ruido y otro para el de bajo ruido, que permiten generar vídeo en 4 pasos de inferencia con `guidance_scale=1.0`. El modelo también admite interpolación de fotogramas entre dos imágenes de entrada.

## Capacidades

- Generación de vídeo a partir de una imagen (image-to-video) con estética de anime japonés.
- Interpolación de fotogramas entre dos imágenes (`sample_1.png` y `sample_2.png` en la model card).
- Control temporal mediante número de fotogramas (`num_frames = int(16 * secs + 1)`) a 16 fps.
- Prompts positivos y negativos, con prefijo recomendado "Japanese anime style," y negativo "3d, cg, photo, stop, wait".
- Resoluciones configurables: 832x480 y 1280x720 en los ejemplos, con ajuste automático a múltiplos de `vae_scale_factor_spatial * patch_size`.
- Inferencia acelerada a 4 pasos mediante LoRA de destilado Wan2.2-Lightning.
- Compatibilidad con `enable_model_cpu_offload()` y casting por capas a FP8 para reducir consumo de VRAM.
- Soporte de prompts en inglés (idioma declarado: en).
- No se documentan capacidades de tool calling, agentes, visión general ni audio.

## Casos de uso

- Previsualización de animación (animatics): a partir de un keyframe ilustrado, el modelo genera 2 o 5 segundos de movimiento de personaje con `prompt` descriptivo, útil para validar ritmo y encuadre antes de pasar a animación completa.
- Interpolación de inbetweens: dados dos dibujos clave, el modelo interpola los fotogramas intermedios, reduciendo el trabajo manual en escenas con movimiento sencillo de personaje.
- Producción de contenido para redes sociales: generación de clips cortos de anime a 832x480 y 16 fps con 4 pasos de inferencia, adecuado para publicaciones verticales u horizontales de corta duración.
- Prototipado de storyboards: convertir ilustraciones fijas en secuencias animadas para presentar propuestas a clientes o equipos de dirección.
- Creación de fondos animados para VTubers o streaming: animar ilustraciones de personaje con parpadeo, respiración o giros de cabeza usando prompts como el del ejemplo ("blink her eyes.").
- Efectos de transición entre escenas: usar la interpolación de fotogramas para construir transiciones fluidas entre dos ilustraciones en un montaje.
- Generación de material para videojuegos o visual novels: clips cortos de personajes o escenas ambientales renderizados en estilo anime para cinemáticas o pantallas de carga.
- Automatización de pipelines de previsualización: integrar la pipeline de diffusers en scripts de CI/CD o herramientas internas para generar previews de forma reproducible (semilla fija, 4 pasos, LoRA de destilado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se indica cifra exacta en la model card. Con 14,29 mil millones de parámetros totales en dos transformadores y VAE en float32, la inferencia completa en bfloat16 requiere memoria elevada; el uso de `enable_layerwise_casting` a float8_e4m3fn y `enable_model_cpu_offload()` reduce el pico.
- GPU recomendadas: NVIDIA RTX 4090 o superior para inferencia local, según la model card. GPUs con más VRAM ofrecen mayor estabilidad en vídeos largos o resoluciones altas.
- GPU de consumo: cabe en consumer GPU de gama alta (RTX 4090) con las optimizaciones indicadas (FP8 por capas y offload a CPU). No se garantiza en GPUs con menos VRAM.
- Opciones de despliegue: diffusers (`WanImageToVideoPipeline`, `WanTransformer3DModel`, `AutoencoderKLWan`, `FlowMatchEulerDiscreteScheduler`), con `accelerate`, `peft`, `imageio`, `imageio-ffmpeg` y `safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. El flujo recomendado usa 4 pasos de inferencia con LoRA de destilado y 16 fps, lo que reduce el coste frente a muestreo completo, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|
| AnimeGen I2V (aidealab) | 14.288.901.184 | Apache-2.0 | Image-to-video especializado en anime | Hugging Face (diffusers) |
| Wan-AI/Wan2.2-I2V-A14B | no disponible en la informacion | no disponible en la informacion | Image-to-video generalista (modelo base) | Hugging Face |
| Wan-AI/Wan2.2-I2V-A14B-Diffusers | no disponible en la informacion | no disponible en la informacion | Versión diffusers del modelo base, de la que se toma el VAE | Hugging Face |
| lightx2v/Wan2.2-Lightning | no disponible en la informacion (LoRA) | no disponible en la informacion | LoRA de destilado para inferencia en 4 pasos | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar especializado en anime japonés, el estilo y la representación de personajes quedan sesgados hacia esa estética.
- Riesgo de alucinación visual: como modelo generativo de vídeo, puede producir artefactos, deformaciones de manos o caras y movimientos inconsistentes; se recomienda usar prompts negativos como "3d, cg, photo, stop, wait".
- Limitaciones de idioma: solo se declara inglés para los prompts; no se garantiza el rendimiento con prompts en castellano u otros idiomas.
- Limitaciones de contexto temporal: los ejemplos usan 2 y 5 segundos a 16 fps; no se documenta el límite máximo de fotogramas ni la calidad en vídeos más largos.
- Resolución: los ejemplos recomiendan 832x480 (con 1280x720 como alternativa); resoluciones mayores pueden degradar la consistencia.
- Licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución; el modelo base Wan 2.2 y los LoRA de Wan2.2-Lightning tienen sus propias condiciones que deben verificarse.
- Dependencias: la inferencia requiere cargar el VAE desde `Wan-AI/Wan2.2-I2V-A14B-Diffusers`, por lo que el despliegue depende de ese repositorio externo.
- Producción: no se han publicado benchmarks ni métricas de latencia; conviene validar calidad y tiempos en el hardware objetivo antes de integrarlo en flujos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/aidealab/AnimeGen-I2V
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Versión diffusers del modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- LoRA de destilado: https://huggingface.co/lightx2v/Wan2.2-Lightning
- Vídeo de ejemplo: https://huggingface.co/aidealab/AnimeGen-I2V/resolve/main/FutureLoveSong.mp4
- Model card en japonés (referenciada): ./README_ja.md dentro del repositorio

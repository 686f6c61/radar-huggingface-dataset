# HankYang428/UniMundi-H3

## Resumen
UniMundi-H3 es un LoRA de tipo world model y generación de vídeo publicado por el usuario HankYang428 sobre el modelo base MiniMax-H3 en su variante Ref2VA (referencia a vídeo). Su tarea es la de un renderizador "clay-to-video": recibe un vídeo de geometría sin texturas ("clay video") y un primer fotograma RGB, y sintetiza el vídeo texturizado correspondiente siguiendo la trayectoria de cámara del clay video.

El adaptador está destilado por DMD para ejecutar 4 pasos de denoising por chunk, lo que reduce sensiblemente el coste de muestreo frente a un modelo de difusión completo. Se ha entrenado sobre UniMundi-Data, un dataset del mismo autor con cuatro dominios (CARLA, Counter-Strike 2, Minecraft y escenas sintéticas), y se apoya en el DiT de MiniMax-H3 Ref2VA, su VAE de vídeo y el codificador de texto Qwen3-VL-32B.

Es relevante ahora mismo como ejemplo de aplicación de técnicas de destilación (diffusion forcing más DMD self-forcing) y de adaptación LoRA sobre un modelo generativo de vídeo de gran escala para tareas de renderizado condicionado por geometría, un nicho emergente en entornos de simulación y videojuegos. El repositorio tiene 1,2 GB de tamaño, 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT de vídeo MiniMax-H3 Ref2VA (con video VAE y codificador de texto Qwen3-VL-32B) |
| Parámetros totales | No disponible para el LoRA; el backbone MiniMax-H3 no se cuantifica en la información proporcionada |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (chunks de 17 fotogramas, con KV-cache reutilizado entre chunks) |
| Tipos de cuantización | No disponible explícitamente; el LoRA se distribuye en safetensors y el pipeline de referencia usa pesos bf16 del backbone |
| Idiomas soportados | No disponibles |
| Licencia | MiniMax H3 Community License Agreement, con su Acceptable Use Policy |
| Formato de pesos | safetensors (`unimundi_h3_dmd4step_lora.safetensors`, 1,2 GB) |

## Arquitectura y entrenamiento
UniMundi-H3 es un adaptador LoRA de bajo rango sobre el DiT (Diffusion Transformer) del modelo MiniMax-H3 Ref2VA, que convierte una referencia visual (clay video y primer fotograma) en vídeo RGB. El pipeline completo incorpora el video VAE de MiniMax-H3 y el codificador de texto Qwen3-VL-32B, que se emplean para codificar la entrada y la caption condicionante.

El entrenamiento se realizó en tres etapas sobre el split de train de UniMundi-Data, abarcando sus cuatro dominios (CARLA, Counter-Strike 2, Minecraft y escenas sintéticas): una primera etapa de LoRA bidireccional de 2.000 pasos inicializada desde el LoRA Streaming Code World Model (Luffuly/streaming-code-world-model); una segunda etapa de diffusion forcing con atención chunk-causal y niveles de ruido por chunk, 8.203 pasos (2 épocas) con lr 2e-5 en 16 GPUs; y una tercera etapa de destilación por DMD (distribution matching distillation) self-forcing que reduce el coste a 4 pasos de denoising por chunk con reutilización de KV-cache, rollouts de 8 a 15 chunks y 100 iteraciones del generador. El muestreo resultante usa 17 fotogramas por chunk, regla x0 con shift 5, KV-cache entre chunks e historial limpio.

## Capacidades
- Generación de vídeo condicionada por una referencia visual: convierte un clay video (geometría sin textura) y un primer fotograma en un vídeo RGB texturizado.
- Consistencia temporal dentro y entre chunks gracias a la atención chunk-causal y al KV-cache reutilizado.
- Muestreo rápido con solo 4 pasos de denoising por chunk fruto de la destilación DMD.
- Condicionamiento multiplataforma: se ha entrenado sobre cuatro dominios distintos de UniMundi-Data (CARLA, Counter-Strike 2, Minecraft y escenas sintéticas).
- Rollouts largos: la etapa 3 prevé rollouts de 8 a 15 chunks, lo que permite generar vídeos de varios segundos.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni etiquetas think.

## Casos de uso
- Renderizado rápido de escenas en motores de videojuego: a partir de la geometría ya renderizada (clay) y un primer frame, produce vídeos texturizados en 4 pasos por chunk, útil para previsualizar escenas antes de hornear materiales.
- Simulación en CARLA: el dominio de conducción autónoma de UniMundi-Data permite generar vídeos realistas de tráfico a partir de vistas de clay render, lo que reduce el coste de datos etiquetados para percepción.
- Previsualización de niveles en Minecraft u otros sandboxes: convertir geometría de bloques a una imagen coherente con texturas, útil en pipelines de previsualización o generación de assets.
- Generación de vídeo condicionada en ComfyUI: el autor referencia el empaquetado Comfy-Org/MiniMax-H3 y el pipeline de inferencia, de modo que el LoRA se puede integrar como nodo adicional de generación de vídeo con conditioning geométrico.
- Producción de datasets sintéticos: generar nuevas vistas de escenas (frame-vs-ground-truth) para entrenar modelos de visión o de policy, dado que el pipeline de inferencia exporta comparativas generado frente a ground truth.
- Investigación sobre destilación de difusión en vídeo: el LoRA sirve como referencia reproducible para experimentar con diffusion forcing + DMD self-forcing y reducir pasos de denoising en DiTs de vídeo.
- Evaluación académica reproducible: los scripts `inference/prepare_inputs.py`, `r008_preencode.py` y `train_h3s.py` permiten evaluar sobre views de test de UniMundi-Data con métricas y comparativas visuales generadas por el propio pipeline.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Inicialización de la inferencia probada en una única GPU H200 (Hopper) con FlashAttention-3, según la model card.
- El LoRA ocupa 1,2 GB; el peso total en memoria depende del backbone MiniMax-H3 Ref2VA en bf16, del VAE de vídeo y del codificador Qwen3-VL-32B, cuyos tamaños no están disponibles en la información proporcionada.
- No se ha documentado que quepa en GPUs de consumo (RTX 4090 u otras) ni en cuantizaciones GGUF o 4 bits.
- Opciones de despliegue documentadas: scripts propios de `inference/` en este repo más el entorno de Streaming Code World Model (commit `11aadd7`), `cwm_h3_inference` (Code World Model commit `17fa82b`) y el musubi-tuner parcheado; también ComfyUI mediante el empaquetado Comfy-Org/MiniMax-H3.
- Latencia y throughput: no disponibles. La etapa de muestreo se describe con 4 pasos por chunk y 17 fotogramas por chunk, y el pipeline reporta tiempos por chunk en la salida.

## Comparativa con modelos similares
No hay datos suficientes para comparar con modelos de generación de vídeo condicionada por geometría; a continuación se ofrece una referencia cualitativa frente al modelo base y otros modelos de la familia referenciados en la documentación.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniMundi-H3 | LoRA 1,2 GB sobre MiniMax-H3 | No disponible | 4 pasos por chunk (DMD) | MiniMax H3 Community License | Hugging Face (0 descargas, 0 likes) |
| MiniMax-H3 (Ref2VA) | No disponible | No disponible | Backbone base al que adapta el LoRA | MiniMax H3 Community License | Hugging Face / Comfy-Org |
| Luffuly/streaming-code-world-model | No disponible | No disponible | LoRA del que se inicializa la etapa 1 | No disponible | Hugging Face |
| Streaming Code World Model (runtime) | No disponible | No disponible | Entorno de inferencia y librería `cwm_h3_inference` | No disponible | GitHub (commit `11aadd7`) |

## Limitaciones y advertencias
- Es un adaptador LoRA: no es utilizable por sí solo, requiere el backbone MiniMax-H3 Ref2VA, el VAE de vídeo y Qwen3-VL-32B descargados aparte.
- Licencia MiniMax H3 Community License con Acceptable Use Policy; revisar el archivo `LICENSE` y `NOTICE` para uso comercial, derivados y redistribución.
- Obligación expresa de divulgar que las salidas son generadas por máquina al compartirlas.
- El modelo está entrenado en dominios concretos (CARLA, Counter-Strike 2, Minecraft y sintéticos); no hay evidencia de generalización fuera de UniMundi-Data.
- No hay idiomas soportados documentados ni información de sesgos.
- La información no indica cuantizaciones ni soporte para GPUs de consumo: la inferencia probada requiere una GPU Hopper con FlashAttention-3.
- No se han publicado métricas de benchmarks ni evaluación cuantitativa; el autor remite a la publicación del paper UniMundi para resultados formales.
- El muestreo está fijado a 4 pasos por chunk (x0, shift 5), lo que limita la exploración de otro presupuesto de pasos sin reentrenamiento.

## Enlaces
- [UniMundi-H3 en Hugging Face](https://huggingface.co/HankYang428/UniMundi-H3)
- [MiniMax-H3 (modelo base)](https://huggingface.co/MiniMaxAI/MiniMax-H3)
- [Comfy-Org/MiniMax-H3 (empaquetado ComfyUI)](https://huggingface.co/Comfy-Org/MiniMax-H3)
- [Luffuly/streaming-code-world-model (LoRA inicial)](https://huggingface.co/Luffuly/streaming-code-world-model)
- [Streaming Code World Model (GitHub)](https://github.com/TingtingLiao/streaming-code-world-model)
- [Demo de UniMundi-H3 (mp4)](https://huggingface.co/HankYang428/UniMundi-H3/resolve/main/assets/demo.mp4)

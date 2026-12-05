# hmb/wan22-ti2v-5b-cinemagraph-lora

## Resumen

`hmb/wan22-ti2v-5b-cinemagraph-lora` es un adaptador LoRA de rango 16 entrenado sobre el modelo base `Wan-AI/Wan2.2-TI2V-5B-Diffusers`, un modelo de difusión de vídeo texto-imagen-a-vídeo de 5.000 millones de parámetros desarrollado por Alibaba Wan. El LoRA convierte una imagen estática en un GIF corto con bucle perfecto (seamless loop) de estilo cinemagraph: movimiento sutil, cámara estática y último fotograma coincidente con el primero. Lo publica el usuario `hmb` bajo licencia Apache 2.0.

El adaptador resuelve un problema muy concreto de los modelos de vídeo generativo: la discontinuidad entre el primer y el último fotograma cuando se concatenan en bucle. Para ello se entrena sobre `hmb/openvid-loop-gifs`, un dataset de 150 clips filtrados precisamente por tener primer y último fotograma casi idénticos, derivado de OpenVid-1M. El resultado es un LoRA de solo 40,3 millones de parámetros entrenables (0,8 % del total) que se carga y descarga dinámicamente sobre el pipeline de diffusers.

Es relevante para desarrolladores que necesiten generar contenido visual en bucle para web, redes sociales, señalización digital o interfaces, donde un vídeo corto repetido sin costuras sustituye a un GIF pesado o a un vídeo largo. El entrenamiento completo costó 568 segundos en una L40S con un pico de 15,9 GB de VRAM, lo que lo hace reproducible en hardware de gama media-alta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre transformer de difusión 3D Wan2.2-TI2V-5B |
| Parámetros totales | 40,3 M entrenables (0,8 % del base de 5.000 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 700 tokens latentes (25 fotogramas a 320×320) |
| Tipos de cuantización | no disponible (pesos LoRA en fp32, base en bf16) |
| Idiomas soportados | inglés (prompts de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusers / PEFT LoRA) |

## Arquitectura y entrenamiento

El LoRA se aplica sobre los módulos de atención (`to_q`, `to_k`, `to_v`, `to_out.0`) y las capas feed-forward (`ffn.net.0.proj`, `ffn.net.2`) del transformer 3D de Wan 2.2. El entrenamiento usa flow matching con `shift = 5.0` y objetivo `noise − clean`, 1.000 pasos con batch size 1, learning rate 1e-4 con decaimiento coseno, 50 pasos de warmup, weight decay 0.01 y gradient clipping 1.0. La resolución de entrenamiento es 320×320 con 25 fotogramas, que se comprimen a 7 fotogramas latentes (700 tokens).

Una innovación destacable del proceso es el entrenamiento en dos etapas con latentes y embeddings de prompt precalculados (`precomputed_latents.pt`). Esto permite entrenar y renderizar sin el codificador de texto UMT5-XXL residente en memoria, reduciendo el pico de VRAM de unos 27 GB a 15,9 GB. El mecanismo `expand_timesteps` fija el fotograma 0 del latente a la imagen de entrada codificada con timestep 0, y la pérdida se calcula solo sobre los tokens no fijados. El adaptador se entrenó con bf16 en el base y fp32 en los parámetros LoRA, con gradient checkpointing.

## Capacidades

- Generación de vídeo imagen-a-vídeo (I2V) con movimiento sutil de estilo cinemagraph.
- Generación de bucles sin costuras: el último fotograma coincide con el primero, medido con SSIM y MAE.
- Control mediante prompt de texto en inglés (p. ej. "seamless loop gif, subtle motion").
- Cámara estática por diseño: el entrenamiento favorece movimiento local sin desplazamiento de cámara.
- Salida de 25 fotogramas a 320×320, equivalente a un bucle de 2 segundos a 12,5 fps.
- Carga y descarga dinámica sobre el pipeline base mediante `load_lora_weights` / `unload_lora_weights`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo generativo de vídeo, no un LLM.
- Capacidad multilingüe limitada al inglés en los prompts.

## Casos de uso

- **GIFs para web y redes sociales:** generar bucles ligeros de 2 segundos a partir de una foto o ilustración, con movimiento sutil que evita la sensación de vídeo cortado. Adecuado por su cierre de bucle medido (SSIM 0,87–0,94 en los mejores casos).
- **Cinemagraphs para marketing:** animar un producto o un retrato con movimiento mínimo (humo, agua, pelo, luz) manteniendo el resto estático, ideal para banners y landing pages.
- **Señalización digital y pantallas en bucle:** producir clips que se repiten sin salto visible en pantallas de tienda o eventos, sin necesidad de vídeos largos.
- **Avatares y fondos animados en interfaces:** generar fondos animados discretos para apps o presentaciones a partir de una imagen de marca.
- **Prototipado rápido de contenido visual:** iterar sobre variantes de un bucle con distintos prompts y semillas en pocos segundos por render, gracias al bajo coste de inferencia del adaptador.
- **Previsualización de assets en pipelines creativos:** integrar el LoRA en un flujo de diffusers para que diseñadores generen bucles preliminares antes de producir el asset final.
- **Investigación en generación de vídeo con bucle:** servir como referencia reproducible (dataset, hiperparámetros y métricas publicados) para estudiar el cierre de bucle en modelos de difusión de vídeo.

## Benchmarks y rendimiento

El autor publica métricas de cierre de bucle medidas sobre las imágenes de test reservadas (3 imágenes held-out por checkpoint), comparando primer y último fotograma de cada render de 25 fotogramas:

| Checkpoint | Loop SSIM ↑ | Loop MAE ↓ | Motion MAE |
|---|---|---|---|
| 250 | 0,7915 | 0,0394 | 0,0052 |
| **500** | **0,8753** | **0,0244** | 0,0029 |
| 750 | 0,8754 | 0,0243 | 0,0029 |
| 1000 | 0,8738 | 0,0245 | 0,0030 |

El mejor resultado individual es `checkpoint-500/renders/test1.mp4`, con loop SSIM 0,9455, MAE 0,0204, `changed_frac` 0,0455 y motion MAE 0,0021. El peor es `checkpoint-250/renders/test0.mp4`, con SSIM 0,616 y `changed_frac` 0,2313 (aún no es un bucle). El cierre de bucle se estabiliza a los 500 pasos: de 500 a 1000 pasos la SSIM media solo varía −0,0015, por lo que los últimos 500 pasos fueron cómputo desperdiciado. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, VBench) en la información disponible.

## Requisitos de hardware

- **VRAM de entrenamiento:** pico de 15,9 GB en una L40S de 48 GB, gracias a los latentes y embeddings precalculados y a la ausencia del codificador de texto durante el entrenamiento.
- **VRAM de inferencia:** no disponible de forma explícita; el pipeline carga el transformer base de 5.000 M en bf16, el VAE en fp32 y el codificador UMT5 en bf16, por lo que se estima un consumo considerable (el base completo requiere más que el entrenamiento con latentes cacheados).
- **GPU recomendadas:** L40S (usada por el autor), A100, H100 para entrenamiento e inferencia cómoda; GPUs consumer de gama alta (RTX 4090, 24 GB) probablemente suficientes para inferencia con el base en bf16, aunque no está confirmado en la información disponible.
- **Opciones de despliegue:** diffusers (`WanImageToVideoPipeline` + `load_lora_weights`), con `UniPCMultistepScheduler`; exportación a vídeo con `export_to_video`. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a difusión de vídeo).
- **Latencia y throughput:** entrenamiento a 0,47–0,50 s/paso; el render de inferencia usa 25 pasos de inferencia con guidance 5.0. No se publica latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / salida | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **wan22-ti2v-5b-cinemagraph-lora** (este) | 40,3 M LoRA sobre 5.000 M | 25 fotogramas, 320×320, bucle 2 s | I2V con bucle sin costuras | Apache 2.0 | Hugging Face |
| Wan2.2-TI2V-5B (base) | 5.000 M | vídeo I2V/T2V general | difusión de vídeo | Apache 2.0 | Hugging Face |
| LoRAs de cinemagraph sobre otros modelos de vídeo | no disponible | no disponible | bucle / movimiento sutil | variable | no disponible |

La comparación con alternativas específicas de bucle sin costuras no está disponible en la información proporcionada; el base Wan2.2-TI2V-5B es el referente directo y este LoRA añade la capacidad de bucle sobre él.

## Limitaciones y advertencias

- **Resolución y duración fijas:** entrenado a 320×320 y 25 fotogramas; usarlo a otras resoluciones o longitudes puede degradar el cierre de bucle.
- **FPS correcto:** los 25 fotogramas equivalen a 2 s a 12,5 fps; exportar a 24 fps reproduce el bucle en ~1 s y rompe la coherencia con el entrenamiento.
- **Cámara estática:** no está pensado para movimientos de cámara; el entrenamiento favorece movimiento local sutil.
- **Idioma:** prompts solo en inglés.
- **Riesgo de alucinación visual:** como todo modelo generativo, puede producir artefactos o movimientos incoherentes, especialmente fuera de la distribución de entrenamiento.
- **Dataset pequeño:** 150 clips de entrenamiento; la generalización a estilos visuales muy distintos puede ser limitada.
- **Checkpoint recomendado:** usar el de 500 pasos; los de 250 no cierran el bucle y los de 750–1000 no aportan mejora.
- **Licencia:** Apache 2.0 permite uso comercial, pero conviene verificar también la licencia del modelo base y del dataset OpenVid-1M para usos derivados.
- **Sesgos:** no se documentan sesgos específicos; al derivar de OpenVid-1M, puede heredar los sesgos de ese dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hmb/wan22-ti2v-5b-cinemagraph-lora
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Dataset de entrenamiento: https://huggingface.co/datasets/hmb/openvid-loop-gifs
- Paper Wan 2.2: https://arxiv.org/abs/2503.20314
- Paper OpenVid-1M: https://arxiv.org/abs/2407.02371
- Documentación de diffusers: https://huggingface.co/docs/diffusers

# bobrandomnumber/LiveVAE

## Resumen

LiveVAE H3 int8_convrot es un conjunto de pesos cuantizados del VAE de vídeo LiveVAE, una variante optimizada del VAE nativo de MiniMax-H3 para codificar y decodificar latentes de vídeo. Lo publica el usuario bobrandomnumber a partir de los pesos BF16 oficiales de MeiGen-AI/LiveVAE, y está empaquetado en el formato de cuantización `int8_tensorwise` que consume ComfyUI. El modelo no es un generador de texto: es un componente de infraestructura para pipelines de generación de vídeo.

Su relevancia práctica está en el rendimiento: decodifica 124 fotogramas a 1344x768 en 2,0 s frente a los ~17 s del VAE nativo de MiniMax-H3 con cuantización int8, con un pico de ~3,3 GiB de VRAM y una PSNR de 52,4 dB respecto a los pesos BF16. Eso lo hace adecuado para flujos de trabajo interactivos en ComfyUI sobre GPU de consumo, como una RTX 5070 Ti.

El repositorio ocupa 2,1 GB y contiene dos ficheros safetensors (encoder de 777 MB y decoder de 1211 MB), la licencia completa y un aviso de redistribución. No se dispone de pipeline, idiomas ni datos de entrenamiento en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VAE de vídeo con causal-window-attention (LiveVAE), derivado de MiniMax-H3 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de codificación/decodificación de vídeo, no de texto) |
| Tipos de cuantización | int8 per-channel con escalas fp32, formato convrot de grupo 256 (`int8_tensorwise` de ComfyUI); también existen pesos BF16 en el repositorio de origen |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (no es Apache-2.0); el código del nodo de ComfyUI sí es Apache-2.0 |
| Formato de pesos | safetensors (`vae/livevae_h3_encoder_int8_convrot.safetensors`, `vae/livevae_h3_decoder_int8_convrot.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un VAE de vídeo causal con ventana de atención causal (causal-window-attention), según las etiquetas del repositorio. El modelo se organiza como un par encoder/decoder y se deriva del VAE de vídeo de MiniMax-H3, del que hereda la estructura; sobre esa base, el proyecto LiveVAE de MeiGen-AI aporta la variante optimizada. No se dispone de detalles sobre el número de capas, dimensiones de los latentes, factor de compresión temporal o espacial, ni de datos de entrenamiento (tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada.

Los pesos publicados aquí no corresponden a un entrenamiento nuevo, sino a una cuantización post-entrenamiento de los pesos BF16 de LiveVAE en la carpeta `h3/`. La cuantización emplea pesos int8 por canal con escalas en fp32 y agrupación convrot de 256, produciendo `int8_tensorwise` de ComfyUI; según el autor mide 52,4 dB de PSNR frente a BF16, con 38 dB de PSNR cruzada frente al VAE nativo de MiniMax-H3. En la primera ejecución tras la instalación se compila un kernel de Triton (~6 s) cuyo resultado queda en caché en disco.

## Capacidades

- Codificación y decodificación de latentes de vídeo: convierte fotogramas a latentes y viceversa, integrado mediante los nodos estándar `VAEDecode` y `VAEEncode` de ComfyUI.
- Compatibilidad con los nodos de condicionamiento de H3 en ComfyUI y con el nodo Load LiveVAE (H3) del paquete ComfyUI_LiveVAE.
- Decodificación rápida de vídeo de alta resolución: 124 fotogramas a 1344x768 en 2,0 s en una RTX 5070 Ti (decodificación en caliente).
- Bajo consumo de VRAM: pico de ~3,3 GiB en un proceso limpio.
- Cuantización int8 que reduce el espacio en disco frente a BF16 (777 MB + 1211 MB).
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un componente de VAE, no un modelo de lenguaje.
- No se han descrito capacidades opcionales adicionales (modo de pensamiento, visión, audio) en la información disponible.

## Casos de uso

- Decodificación de vídeo en flujos de trabajo de ComfyUI: sustituir el VAE nativo de MiniMax-H3 en grafos existentes colocando los dos safetensors en `ComfyUI/models/vae/` y usando el nodo Load LiveVAE (H3); reduce el tiempo de decodificación de ~17 s a 2,0 s en una RTX 5070 Ti.
- Iteración interactiva de generación de vídeo: la decodificación de 2,0 s permite revisar resultados en bruto sin esperas largas durante el ajuste de prompts o semillas en pipelines de gen de vídeo.
- Encoders de vídeo en pipelines de img2vid y vid2vid de H3: el encoder int8 permite codificar vídeo de referencia para los nodos de condicionamiento de H3 manteniendo el latente compatible con el VAE nativo (38 dB de PSNR cruzada).
- Prototipado y edición en equipos con GPU de consumo: el pico de ~3,3 GiB de VRAM permite usar el VAE junto a otros nodos en tarjetas de 16 GB como la RTX 5070 Ti, donde el VAE nativo deja menos margen.
- Integración en servicios de inferencia con presupuestos ajustados: la decodificación int8 de 2,0 s reduce la latencia de la etapa de salida, que en generación de vídeo suele ser la más costosa después del muestreo.
- Evaluación comparativa de VAEs: la cuantización se publica con métricas de PSNR explícitas (52,4 dB vs BF16, 38 dB vs VAE nativo), útil como referencia para quien cuantice sus propios pesos con el formato `int8_tensorwise`.
- Distribución de flujos de trabajo en ComfyUI: los pesos en un único formato int8 empaquetado simplifican compartir grafos con un requisito de disco inferior al de los BF16 (777 MB + 1211 MB frente a los ficheros BF16 de LiveVAE).

## Benchmarks y rendimiento

Datos publicados por el autor para decodificación de 124 fotogramas a 1344x768 en una RTX 5070 Ti (decodificación en caliente):

| Decoder | Tiempo | PSNR vs BF16 |
|---|---|---|
| VAE nativo de H3 (int8), `minimax_h3_video_vae_int8_convrot.safetensors` | ~17 s | — |
| LiveVAE BF16 (fusionado), `encoder.safetensors` + `decoder.safetensors` | 4,6 s | 61,1 dB |
| LiveVAE int8_convrot (fusionado) | 2,0 s | 52,4 dB |

Métricas adicionales: pico de VRAM de ~3,3 GiB para la decodificación int8 fusionada; compilación JIT de Triton de ~6 s en la primera ejecución; PSNR cruzada de LiveVAE frente al VAE nativo de H3 de ~38 dB. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros): no aplican a un VAE de vídeo y no están disponibles.

## Requisitos de hardware

- VRAM estimada: pico de ~3,3 GiB de VRAM para la decodificación int8 fusionada en un proceso limpio; en codificación no se ha publicado la cifra, pero el encoder ocupa 777 MB en disco, por debajo del decoder.
- GPU medidas: los tiempos indicados por el autor corresponden a una RTX 5070 Ti; no se han publicado mediciones en otras GPU.
- GPU recomendadas: no disponible. Cabe esperar que funcione en cualquier GPU consumer con al menos 4-8 GB de VRAM libres, pero el autor solo documenta la RTX 5070 Ti.
- Opciones de despliegue: ComfyUI mediante el nodo Custom `ComfyUI_LiveVAE` (carpeta `custom_nodes/`), con los nodos estándar `VAEDecode` y `VAEEncode` y los nodos de condicionamiento de H3. Se ejecuta con kernels Triton, lo que implica GPU NVIDIA (no se documentan otros backends).
- Latencia: 2,0 s para decodificar 124 fotogramas a 1344x768 en RTX 5070 Ti; ~6 s de JIT de Triton en la primera ejecución, cacheado en disco después.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | PSNR vs BF16 | Tiempo de decode (124f, 1344x768, RTX 5070 Ti) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LiveVAE H3 int8_convrot (este repo) | no disponible | int8 safetensors | 52,4 dB | 2,0 s | MiniMax H3 Community License | Hugging Face, 276 descargas |
| LiveVAE H3 BF16 (MeiGen-AI) | no disponible | BF16 safetensors | referencia (61,1 dB vs BF16 como medida del propio BF16) | 4,6 s | MiniMax H3 Community License | Hugging Face |
| VAE nativo de MiniMax-H3 (Comfy-Org) | no disponible | int8 safetensors | — | ~17 s | MiniMax H3 Community License | Hugging Face |

El VAE nativo de H3 se distribuye en el repositorio Comfy-Org/MiniMax-H3 bajo la misma licencia. No se han identificado otros VAEs comparables con métricas publicadas en la información disponible.

## Limitaciones y advertencias

- Restricción territorial de la licencia: la Applicable Territory de la MiniMax H3 Community License Agreement excluye la Unión Europea, el Reino Unido, la República de Corea y los Estados Unidos de América. El uso por parte de usuarios de esos territorios está fuera de los términos de la licencia; esto afecta directamente a cualquier despliegue en España.
- Restricciones de uso de la licencia: la Exhibit A (Acceptable Use Policy) prohíbe, entre otros, entrenar otros modelos de IA con los pesos o sus resultados. No es Apache-2.0; el código del nodo de ComfyUI sí es Apache-2.0, pero las licencias son independientes.
- Sesgos: no se han publicado análisis de sesgos en la información disponible.
- Riesgo de artefactos de cuantización: la cuantización int8 reduce la fidelidad frente a BF16 (52,4 dB vs 61,1 dB de PSNR), con posibles artefactos sutiles en vídeo de alta resolución o con mucho movimiento; para máxima fidelidad, el autor recomienda los BF16.
- Limitaciones de contexto: al ser un VAE, no aplica una ventana de contexto de texto; se desconoce el límite de fotogramas o resolución soportado, más allá de la medición de 124 fotogramas a 1344x768.
- Requisito de GPU: los kernels Triton implican GPU NVIDIA; no se documenta soporte en CPU ni en otros backends.
- Carga inicial: la primera decodificación incurre en ~6 s de compilación JIT de Triton (después queda en caché), lo que puede afectar a tiempos de arranque en servidores.
- Mantenimiento y tracción: el repositorio tiene 1 like y 276 descargas a 30 de diciembre de 2026; es un artefacto reciente (creado el 28 de diciembre de 2026) y no hay garantía de mantenimiento continuado.
- Compatibilidad de versiones: depende de la versión del nodo ComfyUI_LiveVAE y de ComfyUI; cambios en el formato de cuantización o en los nodos de H3 podrían romper la integración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bobrandomnumber/LiveVAE
- LiveVAE (MeiGen-AI) en Hugging Face: https://huggingface.co/MeiGen-AI/LiveVAE
- LiveVAE en GitHub: https://github.com/MeiGen-AI/LiveVAE
- Nodo ComfyUI_LiveVAE: https://github.com/BobRandomNumber/ComfyUI_LiveVAE
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia oficial de MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Pesos int8 del VAE nativo de H3 (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3/tree/main/vae
- Licencia y aviso del repositorio: https://huggingface.co/bobrandomnumber/LiveVAE/blob/main/vae/LICENSE y https://huggingface.co/bobrandomnumber/LiveVAE/blob/main/vae/NOTICE

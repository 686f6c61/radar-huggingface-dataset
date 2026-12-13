# locraftapp/h3-realtime

## Resumen

H3 Realtime es un paquete de pesos cuantizados, publicado por locraftapp, que reúne los checkpoints de SenseNova-Realita V1.0 y de MiniMax-H3 (con el destilado Pi-H3 1.5 de 2 pasos) en una estructura de directorios unificada para ComfyUI y para el runtime nativo en C++20/CUDA de LocAvatar. No es un modelo entrenado desde cero, sino una distribución de inferencia optimizada: el autor parte de los modelos base de SenseNova y MiniMax y los cuantiza a NVFP4 (con variantes SVDQuant y ConvRot-256) para ejecutarlos en GPUs Blackwell (RTX 5090, `sm_120`) y Ada (RTX 4090, `sm_89`).

El objetivo es la generación de avatares parlantes en tiempo real: a partir de un retrato, audio de conducción (RefA2V) o una voz de referencia (RefA2VA) y prompts, el sistema produce vídeo a 24 fps con decodificación causal de KV-cache de 17 fotogramas y superresolución opcional NanoVSR 2×/4×. La relevancia actual está en llevar un pipeline de image-to-video con avatar a hardware de consumo, algo que los checkpoints originales en BF16/FP16 no permiten por tamaño.

El repositorio ocupa 92,4 GB e incluye el DiT cuantizado, un codificador de texto multimodal Qwen3-VL-32B también cuantizado, tres VAE de vídeo (Fast8, Sol-H3 de 24 capas y el completo de 36 capas), un VAE de audio y el tokenizer. La licencia es la MiniMax H3 Community License Agreement, no una licencia open source estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) para image-to-video con avatar, más codificador de texto multimodal Qwen3-VL-32B y VAE de vídeo/audio; decodificación causal con KV-cache |
| Parámetros totales | no disponible (el repo publica tamaños de checkpoint, no recuento de parámetros) |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (ventana causal de 17 fotogramas en decodificación) |
| Tipos de cuantización | NVFP4 (W4A4 en Blackwell, W4A8 en Ada), SVDQuant rank-32 BF16, ConvRot-256, INT8 (encoder legacy), FP8 y BF16 en VAE |
| Idiomas soportados | en, zh |
| Licencia | minimax-h3-community-license-agreement (etiquetada como `other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente principal es un DiT de difusión para generación de vídeo condicionada por imagen y audio. Sobre el checkpoint original de SenseNova-Realita V1.0 se aplica una cuantización agresiva: SmoothQuant calibrado, rotación Hadamard-16 y SVDQuant de rango 32 en BF16 para la variante NVFP4 que corre en tensor cores FP4 de Blackwell; para RTX 4090 se ofrece una variante ConvRot-256 NVFP4 que opera en tensor cores INT8 (W4A8) sin la sobrecarga del rango 32. El checkpoint de MiniMax-H3 con Pi-H3 1.5 incorpora un destilado DWD de 2 pasos ("2-step DWD") plegado offline en ConvRot-256, lo que permite generar un clip completo Ref2VA/RefA2V en solo dos pasos de difusión mediante Pi-Flow.

El pipeline se completa con un codificador de texto Qwen3-VL-32B cuantizado a NVFP4 ConvRot-256 (15,33 GiB, unos 10 GiB menos que la variante INT8 y aproximadamente un 44 % más rápido en codificación de condicionamiento), un VAE de audio en FP32 y tres decodificadores de vídeo: Fast8 de 8 capas destiladas (el más rápido), Sol-H3 de 24 capas no causal en BF16 (recomendado, 2,0–2,4× más rápido que el de 36 capas y un 22 % más nítido que Fast8, con 64,19 dB de PSNR frente a la referencia en PyTorch) y el VAE completo de 36 capas de MiniMax-H3. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si los modelos base usaron RLHF o DPO; esos datos corresponden a los modelos upstream y no se incluyen en esta model card.

## Capacidades

- Generación de vídeo image-to-video condicionada por audio: avatares parlantes a partir de un retrato y una pista de voz.
- Dos modos de conducción: RefA2V (audio de conducción directo) y RefA2VA (voz de referencia).
- Streaming en tiempo real a 24 fps con decodificación causal de KV-cache de 17 fotogramas.
- Generación de clip completo en 2 pasos de difusión con el checkpoint Pi-H3 1.5 DWD (modo `h3_generate`).
- Superresolución opcional NanoVSR a 2× y 4× (por ejemplo, de 480×640 a 960×1280).
- Codificación de condicionamiento multimodal mediante Qwen3-VL-32B (texto e imagen).
- Tres perfiles de decodificador de vídeo intercambiables (fast8, sol24, full) para equilibrar velocidad y calidad.
- Soporte bilingüe inglés y chino en prompts y audio.
- Integración con ComfyUI y con el runtime C++20/CUDA de LocAvatar; no se documentan tool calling, function calling ni razonamiento multi-paso, que quedan fuera del alcance de un modelo de generación de vídeo.

## Casos de uso

- Avatares para atención al cliente en tiempo real: el modelo genera un presentador sintético que responde con audio en directo a 24 fps, adecuado para interfaces conversacionales donde la latencia importa más que la resolución máxima.
- Locución de vídeo corporativo y formación: a partir de un retrato del ponente y un guion grabado, se produce vídeo con sincronía labial sin necesidad de rodaje, usando el VAE Sol-24L para maximizar nitidez.
- Doblaje y localización de contenido: con soporte de inglés y chino, se puede reanimar un retrato existente con la pista de audio traducida, manteniendo la identidad visual del hablante.
- Prototipado rápido de personajes virtuales: el checkpoint Pi-H3 de 2 pasos permite generar clips completos con muy pocos pasos de difusión, útil para iterar guiones y estilos antes de una producción final.
- Streaming interactivo en hardware de consumo: las variantes NVFP4 caben en una RTX 4090 o 5090, lo que habilita demos en vivo y aplicaciones de escritorio sin clúster de GPUs.
- Postproducción con reescalado: el pipeline con NanoVSR 2×/4× sirve para entregar material de 960×1280 a partir de una generación base de 480×640, reduciendo el coste de cómputo en la etapa de difusión.
- Investigación en generación condicionada por audio: los checkpoints cuantizados y las distintas VAE permiten experimentar con compromisos velocidad/calidad en un mismo entorno ComfyUI.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni métricas de vídeo comparables (FVD, sincronía labial, etc.). Solo se ofrecen métricas internas de los componentes:

| Métrica | Valor declarado |
|---|---|
| PSNR del VAE Sol-24L frente a referencia PyTorch | 64,19 dB |
| Velocidad del VAE Sol-24L frente al de 36 capas | 2,0–2,4× más rápido |
| Nitidez del VAE Sol-24L frente a Fast8 | +22 % |
| Ahorro del encoder NVFP4 frente a INT8 | ~10 GiB y ~44 % más rápido en codificación |
| Frecuencia de generación | 24 fps en streaming |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- GPU objetivo declaradas: RTX 5090 (`sm_120`, tensor cores FP4) y RTX 4090 (`sm_89`, W4A8 INT8).
- VRAM del DiT: 11,67–12,27 GiB según checkpoint; el de Realita con SVDQuant ocupa 11,95 GiB en disco.
- VRAM del encoder de texto: 15,33 GiB en NVFP4 (frente a 25,28 GiB en INT8).
- VRAM de VAE: 3,02 GiB en disco para Sol-24L (1,62 GiB en runtime FP8), 1,02 GiB para Fast8 y 4,85 GiB para el VAE de referencia de 36 capas.
- En conjunto, el pipeline completo no cabe en GPUs de consumo de 8–16 GB; está pensado para 24 GB (RTX 4090) o 32 GB (RTX 5090), con posibilidad de excluir el encoder INT8 legacy para reducir descarga y huella.
- Despliegue: runtime nativo C++20/CUDA de LocAvatar y disposición de directorios para ComfyUI; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: solo se declara la tasa de 24 fps en streaming; no se publican tiempos por fotograma ni métricas de throughput adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de pesos | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H3 Realtime (este repo) | DiT image-to-video con avatar, cuantizado NVFP4 | 11,67–12,27 GiB (DiT) + 15,33 GiB (encoder) | KV-cache causal de 17 fotogramas | MiniMax H3 Community License | Hugging Face, runtime LocAvatar y ComfyUI |
| SenseNova-Realita V1.0 | Modelo base upstream de avatar | no disponible en esta ficha | no disponible | según upstream | Hugging Face (sensenova) |
| MiniMax-H3 | Modelo base upstream de vídeo | no disponible en esta ficha | no disponible | MiniMax H3 Community License | Hugging Face (MiniMaxAI) |
| Pi-H3 1.5 | Destilado de 2 pasos sobre H3 | no disponible en esta ficha | no disponible | según upstream | Hugging Face (Lakonik/pi-H3) |

La comparación cuantitativa con alternativas de la misma categoría (por ejemplo, otros modelos de avatar audio-driven) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La licencia MiniMax H3 Community License Agreement no es una licencia open source estándar; conviene revisar sus restricciones antes de cualquier uso comercial.
- El modelo solo declara soporte de inglés y chino; el rendimiento en otros idiomas no está documentado.
- Al ser un modelo generativo de vídeo, puede producir artefactos, inconsistencias de identidad entre fotogramas y fallos de sincronía labial, especialmente con audio ruidoso o voces fuera de distribución.
- Los pesos están cuantizados a NVFP4/INT8; la cuantización puede degradar la fidelidad respecto a los checkpoints originales en BF16/FP16, y no se publican métricas de esa pérdida salvo el PSNR del VAE.
- El pipeline está acoplado al runtime LocAvatar y a GPUs concretas (sm_89/sm_120); no se garantiza funcionamiento en otras arquitecturas sin recompilación.
- El repositorio es grande (92,4 GB) e incluye checkpoints legacy (encoder INT8, VAE completo) que pueden omitirse, pero cuya exclusión debe gestionarse manualmente.
- No se documentan sesgos demográficos ni evaluaciones de robustez del modelo base; la información disponible no permite cuantificarlos.
- La fecha de creación del repositorio (2026) y el hecho de que no se publiquen benchmarks estándar aconsejan validar el modelo en el caso de uso concreto antes de llevarlo a producción.

## Enlaces

- Hugging Face: https://huggingface.co/locraftapp/h3-realtime
- Página de producto: https://locraft.app/locavatar
- Repositorio GitHub de LocAvatar: https://github.com/locraftapp/locavatar
- SenseNova-Realita V1.0: https://huggingface.co/sensenova/SenseNova-Realita-V1.0
- Código de OpenSenseNova (Apache-2.0): https://github.com/OpenSenseNova/SenseNova-Realita
- MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Pi-H3 1.5: https://huggingface.co/Lakonik/pi-H3
- Sol-H3-VAE (24 capas): https://huggingface.co/Efficient-Large-Model/Sol-H3-VAE
- Qwen3-VL-32B: https://huggingface.co/Qwen

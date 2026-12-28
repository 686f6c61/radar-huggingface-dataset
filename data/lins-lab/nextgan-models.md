# LINs-lab/NextGAN-Models

## Resumen

NextGAN y NextGAN2.0 son dos métodos de generación generativa desarrollados por LINs-lab que reformulan el entrenamiento adversarial mediante regresión de velocidad, una técnica tomada de Flow Matching. Ambos métodos descartan el crítico en inferencia, de modo que la generación se realiza con un único paso (o muy pocos) del generador, lo que reduce drásticamente el coste computacional frente a los modelos de difusión tradicionales.

El repositorio agrupa pesos para tres familias de modelos: generación de imágenes condicional por clase sobre ImageNet (DiT-XL/1 con VA-VAE, 256 × 256, un solo paso), generación de vídeo a partir de texto sobre Wan2.1 (variantes de 1.3B y 14B, 832 × 480, 81 fotogramas) y generación conjunta de vídeo y audio con MiniMax-H3 (FL2VA, 1344 × 768, 24 fps, 4 pasos). La relevancia actual radica en que consigue calidad competitiva (FID de 1.27 en ImageNet con un solo paso, VBench total de 83.28 % en Wan2.1 14B con 2 NFE) con un número de evaluaciones de red mínimo.

La arquitectura subyacente es de tipo transformer de difusión (DiT) en el caso de ImageNet y los modelos Wan2.1, y el modelo base MiniMax-H3 para la variante audio-vídeo. El tamaño total del repositorio es de 24.0 GB y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT-XL/1 con VA-VAE en ImageNet; Wan2.1 en video; MiniMax-H3 en audio-video) |
| Parametros totales | 1.3B y 14B (Wan2.1); no disponible para ImageNet y MiniMax-H3 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (generacion de imagen/video; 81 fotogramas en Wan2.1) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | minimax-h3-community-license (etiqueta `other`) |
| Formato de pesos | safetensors (repositorio de 24.0 GB); integracion con ComfyUI |

## Arquitectura y entrenamiento

NextGAN representa la velocidad como el gradiente de un potencial escalar: el generador incrementa ese potencial en los puntos generados. NextGAN2.0 predice la velocidad directamente y actualiza el generador mediante el payoff completo. Ambos métodos toman de Flow Matching la regresión de velocidad para entrenar al crítico y lo eliminan en inferencia, lo que permite generar con una sola llamada al generador (1 NFE) o unas pocas (2-4 NFE).

Para ImageNet se emplea DiT-XL/1 con VA-VAE a 256 × 256, entrenado de forma condicional por clase. Para vídeo texto-a-vídeo se parte de Wan2.1 (1.3B y 14B, 832 × 480, 81 fotogramas) y para vídeo con audio sincronizado se parte de MiniMax-H3 en las variantes FL2VA y ref2va. El repositorio incluye además LoRA y técnicas de destilación, y ofrece integración con ComfyUI. No se detalla en la información disponible el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de imágenes condicional por clase en un solo paso (ImageNet, 256 × 256).
- Generación de vídeo a partir de texto (Wan2.1, 832 × 480, 81 fotogramas, 16 fps).
- Generación conjunta de vídeo y audio estéreo sincronizado (MiniMax-H3 FL2VA, 1344 × 768, 24 fps, 4 pasos).
- Variante ref2va para generación a partir de una imagen de referencia.
- Destilación y adaptadores LoRA para ajuste de los modelos base.
- Integración con ComfyUI para flujos de generación visual.
- Idiomas de entrada textual: inglés y chino.
- No se declara soporte de tool calling, agentes ni razonamiento multi-paso (el modelo es generativo visual, no un LLM).

## Casos de uso

- Generación de vídeo publicitario de bajo coste: el modelo produce clips de 81 fotogramas a 832 × 480 con 1-2 NFE, adecuado para prototipado rápido de anuncios donde el coste por inferencia debe ser mínimo.
- Creación de contenido con audio sincronizado: la variante FL2VA de MiniMax-H3 genera vídeo y audio estéreo a 24 fps en 4 pasos, útil para clips cortos con narración o efectos sonoros.
- Aumento de datos sintéticos para visión por computador: las imágenes ImageNet condicionales por clase a 256 × 256 con un solo paso permiten generar lotes masivos para entrenar clasificadores.
- Control de referencia visual: la variante ref2va permite condicionar la generación a partir de una imagen de referencia, aplicable a consistencia de personaje o de estilo.
- Integración en pipelines de ComfyUI: el soporte explícito de ComfyUI facilita el encadenado de etapas de generación, upscaling o edición en flujos de trabajo de estudio.
- Investigación en modelos generativos one-step: los pesos de DiT-XL/1 y Wan2.1 sirven como punto de partida reproducible para estudiar destilación y regresión de velocidad.
- Edición y reestilización de vídeo mediante LoRA: los adaptadores LoRA incluidos permiten ajustar los modelos base a dominios o estilos concretos sin reentrenar toda la red.

## Benchmarks y rendimiento

| Modelo | Metrica | 1 NFE | 2 NFE | 4 NFE |
|---|---|---|---|---|
| NextGAN (ImageNet, DiT-XL/1) | FID (mejor / final) | 1.27 / 1.30 | no aplica | no aplica |
| NextGAN2.0 (ImageNet, DiT-XL/1) | FID (mejor / final) | 2.56 / 3.11 | no aplica | no aplica |
| NextGAN 14B (Wan2.1) | VBench total (%) | 79.77 | 82.73 | 82.02 |
| NextGAN2.0 14B (Wan2.1) | VBench total (%) | 82.51 | 83.28 | 83.22 |
| NextGAN2.0 1.3B (Wan2.1) | VBench total (%) | 81.58 | 82.77 | 82.36 |

Los FID de ImageNet se calculan con ADM FID sobre 50.000 imágenes sin classifier-free guidance. Los VBench se calculan sobre 944 prompts con cinco vídeos por prompt a 16 fps. Los tres modelos de Wan2.1 obtienen su mejor puntuación con dos llamadas al generador. No se han publicado resultados de benchmarks para MiniMax-H3 en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; como referencia de tamaño, los pesos de Wan2.1-14B rondan los 28 GB en precisión FP16/BF16, y los de 1.3B unos 2,6 GB; el repositorio completo ocupa 24.0 GB.
- GPU recomendadas para Wan2.1 14B: A100 80GB, H100 80GB o RTX 4090 24GB con cuantización o descarga por capas.
- GPU recomendadas para Wan2.1 1.3B: RTX 3080/3090/4070/4090 y superiores; cabe en consumer GPU.
- Modelos ImageNet (DiT-XL/1) y destilados de un paso: aptos para consumer GPU, aunque no se especifica VRAM exacta.
- MiniMax-H3 FL2VA: requiere hardware de gama alta; no se detalla el requisito exacto.
- Opciones de despliegue: ComfyUI (soporte declarado), librería `minimax-h3` para la parte de MiniMax-H3, y en principio `vLLM` no aplica (no es un LLM). No se confirma soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por diseño, el modelo reduce el coste a 1-2 NFE (ImageNet) y 2-4 NFE (vídeo), frente a las decenas de pasos de un modelo de difusión estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NextGAN / NextGAN2.0 (ImageNet) | DiT-XL/1 | 256 × 256, 1 paso | FID 1.27 / 2.56 | minimax-h3-community-license | Hugging Face (LINs-lab) |
| NextGAN / NextGAN2.0 (Wan2.1) | 1.3B y 14B | 832 × 480, 81 frames | VBench 82.73-83.28 % | minimax-h3-community-license | Hugging Face (LINs-lab) |
| Wan2.1 T2V (base) | 1.3B y 14B | 832 × 480, 81 frames | no disponible aqui | licencia Wan2.1 (no detallada) | Hugging Face (Wan-AI) |
| MiniMax-H3 (base) | no disponible | 1344 × 768, 24 fps | no disponible | licencia MiniMax-H3 | Hugging Face (MiniMaxAI) |

No se dispone de datos de benchmarks de los modelos base Wan2.1 y MiniMax-H3 en la información proporcionada para hacer una comparación numérica directa.

## Limitaciones y advertencias

- La licencia `minimax-h3-community-license` es una licencia comunitaria "other"; deben revisarse sus restricciones de uso comercial antes de desplegar en producción.
- Los modelos incluyen MiniMax-H3 como base para la variante audio-vídeo, por lo que sus limitaciones se heredan; no se detallan sesgos concretos en la información disponible.
- El idioma de entrada está limitado a inglés y chino; no se garantiza el comportamiento con otros idiomas.
- Los modelos son generativos (imagen/vídeo/audio) y no incorporan razonamiento simbólico ni tool calling; no deben usarse como LLM.
- Los datos de FID y VBench se reportan sin classifier-free guidance y bajo condiciones específicas (50.000 imágenes, 944 prompts, 5 vídeos por prompt a 16 fps); los resultados pueden variar con otras configuraciones.
- No hay información sobre cuantizaciones oficiales, latencia ni throughput en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un lanzamiento reciente (creado el 28 de diciembre de 2026) y sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/LINs-lab/NextGAN-Models
- Model license: https://huggingface.co/LINs-lab/NextGAN-Models/blob/main/MODEL_LICENSE
- Paper: https://arxiv.org/abs/2611.06270
- Project page: https://lins-lab.github.io/NextGAN/
- GitHub: https://github.com/LINs-lab/NextGAN
- Sample gallery: https://lins-lab.github.io/NextGAN/#gallery
- Evaluation guide ImageNet: https://huggingface.co/LINs-lab/NextGAN-Models/blob/main/imagenet/README.md
- Codigo ImageNet: https://github.com/LINs-lab/NextGAN/tree/main/imagenet
- Curvas FID: https://huggingface.co/LINs-lab/NextGAN-Models/resolve/main/imagenet/fid_curve.png
- Training and evaluation Wan2.1: https://github.com/LINs-lab/NextGAN/tree/main/wan
- Scores por dimension NextGAN2.0: https://huggingface.co/LINs-lab/NextGAN-Models/blob/main/wan/nextgan2/README.md
- Modelo base Wan2.1: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B-Diffusers
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3

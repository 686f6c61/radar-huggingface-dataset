# Goghor/MiniMax-H3-FITQ

## Resumen

MiniMax-H3-FITQ es un conjunto de checkpoints cuantizados de un solo archivo para ComfyUI derivados de MiniMax-H3 (modelo de difusión de audio y vídeo de MiniMaxAI) y de los adaptadores destilados de pocos pasos pi-H3 de Lakonik. La cuantización se realiza con la herramienta ComfyUI-FITQ aplicando Asymmetric Block LDLQ (GPTAQ) de forma secuencial bloque a bloque, con el objetivo de reducir drásticamente el peso en disco y en VRAM sin degradar en exceso la fidelidad del pipeline.

El repositorio incluye los modelos de difusión de audio y vídeo de 19B parámetros en sus variantes FL2VA y Ref2VA, las variantes pi-H3 ya fusionadas para 2 y 4 pasos, y el codificador de texto Qwen3-VL de 32B con 50 capas. En total, el pipeline completo supera los 51B parámetros y, según el autor, puede ejecutarse íntegramente en local en una GPU de portátil con 4 GB de VRAM (pico máximo de 2,25 GiB) y aproximadamente 2 veces más rápido que GGUF en GPU Ampere, Ada y Blackwell.

Su relevancia actual radica en que permite desplegar un pipeline de generación de vídeo con audio de gran tamaño en hardware de consumo, mediante formatos INT8-ConvRot y FITQ con decodificación de teselas Trellis 16×16 a INT8 y GEMM con Tensor Cores CUTLASS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) para audio y vídeo, más codificador de texto Qwen3-VL de 32B (50 capas) |
| Parametros totales | 19B (DiT) + 32B (codificador de texto); pipeline completo superior a 51B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8-ConvRot (8 bits por fila, convrot=256), FITQ compact (Attn t4 / MLP t3p5), FITQ ultra (Attn t3p5 / MLP t2p5); bloques de borde en BF16 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors (un solo archivo por checkpoint) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión (DiT) de 19B parámetros para generación conjunta de audio y vídeo, con variantes FL2VA (frame/latent to video+audio) y Ref2VA (referencia a vídeo+audio). El pipeline se completa con un codificador de texto Qwen3-VL de 32B parámetros y 50 capas. Los checkpoints parten de las versiones BF16 "pruned" de Comfy-Org, que conservan islas en FP32 (video_patch_proj, audio_patch_proj, final_layer.*, adaln_t_table, rope.inv_freq) y metadatos de cabecera PDD (config / pdd_steps).

La innovación técnica principal es el esquema de cuantización Asymmetric Block LDLQ (GPTAQ): propaga trayectorias de activación emparejadas en BF16 (X) y cuantizadas (X_hat) de forma secuencial por los 50 bloques del transformer, desplazando los pesos objetivo mediante W* = W + α W C (Ĥ + λI)^-1 antes de la codificación LDLQ en base rotada o Trellis Viterbi, para cancelar el error acumulado aguas arriba. Los bloques primero y último (blocks.0 / layers.0 y blocks.49 / layers.49) se mantienen en BF16 exacto, junto con embed_tokens y visual.* en el codificador de texto. Los adaptadores pi-H3 v1.5 de 2 y 4 pasos se fusionan en BF16 antes de cuantizar, de modo que no requieren un cargador LoRA separado en inferencia. Los parámetros de cuantización del DiT base son alpha=0.5, damp=0.01, gptaq_damp=0.05, max_rel_shift=0.35, beam=32 y protect_edges=True (192 capas cuantizadas); para pi-H3, alpha=1.0. La cuantización se realizó en una NVIDIA GeForce RTX 5090. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Generación de vídeo con audio sincronizado a partir de texto (pipeline text-to-video).
- Variantes FL2VA y Ref2VA para condicionamiento por primer fotograma o por referencia.
- Generación en pocos pasos mediante los adaptadores pi-H3 v1.5 fusionados (2 y 4 pasos), sin cargador LoRA adicional.
- Codificación de texto y prompts mediante Qwen3-VL 32B, con capacidad visual heredada del codificador.
- Inferencia acelerada con Tensor Cores INT8 en GPU Ampere, Ada y Blackwell, mediante decodificación de teselas Trellis 16×16 a INT8 y GEMM CUTLASS de comfy-kitchen.
- Ejecución nativa en Linux y Windows con CUDA, sin necesidad de Visual Studio, cl.exe, g++ ni ptxas.
- No se documentan capacidades de tool calling, uso de agentes ni modo de razonamiento.

## Casos de uso

- Generación de vídeo corto con audio en equipos de consumo: los checkpoints FITQ compact (10,98 GiB) y ultra (9,26 GiB) permiten ejecutar el pipeline completo en una GPU de portátil con 4 GB de VRAM según el autor, lo que hace viable la creación de clips con audio en estaciones de trabajo modestas.
- Prototipado rápido de text-to-video en ComfyUI: al ser archivos safetensors de un solo archivo con metadatos PDD incluidos, se cargan directamente en ComfyUI/models/diffusion_models sin pasos de conversión adicionales.
- Producción de vídeo con condicionamiento por referencia: la variante Ref2VA permite generar clips coherentes con una imagen o vídeo de referencia, útil en publicidad y redes sociales.
- Iteración en pocos pasos para previsualización: los checkpoints pi-H3 de 2 pasos reducen el coste de muestreo, adecuados para explorar prompts y ajustar estilos antes de renderizar con 4 pasos o con el modelo base.
- Despliegue en servidores con GPU Ampere o Ada: el formato INT8-ConvRot (20,25 GiB, SQNR medio de 37,9 dB) ofrece la mayor fidelidad de la familia y aprovecha los Tensor Cores INT8 con un rendimiento aproximadamente 2 veces superior a GGUF según el autor.
- Integración en pipelines de automatización de contenido: al ejecutarse en ComfyUI con backend CUDA nativo en Linux y Windows, puede orquestarse desde scripts para generar lotes de clips con audio sin dependencias de compilación.
- Evaluación e investigación sobre cuantización de modelos de difusión: los distintos presets (INT8-ConvRot, FITQ compact, FITQ ultra) con métricas de SQNR y deriva final permiten estudiar el compromiso entre tamaño y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta métricas internas de cuantización:

| Checkpoint | Formato | Tamano | Reduccion vs BF16 (37,46 GiB) | SQNR medio | Deriva final |
|---|---|---:|---:|---:|---:|
| fl2va pruned INT8-ConvRot GPTAQ | INT8-ConvRot | 20,25 GiB | -46,0% | 37,90 dB | 0,0186 |
| fl2va pruned FITQ compact GPTAQ | FITQ compact | 10,98 GiB | -70,7% | 17,89 dB | 0,0644 |
| ref2va pruned INT8-ConvRot GPTAQ | INT8-ConvRot | 20,25 GiB | -46,0% | 37,92 dB | 0,0183 |
| ref2va pruned FITQ compact GPTAQ | FITQ compact | 10,98 GiB | -70,7% | 17,90 dB | 0,0813 |
| pi-H3 1.5 2-step FITQ compact | FITQ compact | 10,98 GiB | -70,7% | 17,89 dB | 0,0734 |
| pi-H3 1.5 2-step FITQ ultra | FITQ ultra | 9,26 GiB | -75,3% | 13,68 dB | 0,1175 |
| pi-H3 1.5 4-step FITQ compact | FITQ compact | 10,98 GiB | -70,7% | 17,86 dB | 0,0755 |
| pi-H3 1.5 4-step FITQ ultra | FITQ ultra | 9,26 GiB | -75,3% | 13,65 dB | 0,1105 |

## Requisitos de hardware

- VRAM estimada: el autor indica un pico máximo de 2,25 GiB de VRAM para el pipeline completo en formato FITQ, ejecutable en una GPU de portátil con 4 GB.
- Tamano en disco de los checkpoints: entre 9,26 GiB (FITQ ultra) y 20,25 GiB (INT8-ConvRot); el repositorio completo ocupa 142,9 GB.
- GPU recomendadas: el autor cita Ampere, Ada y Blackwell para la inferencia rápida con Tensor Cores INT8; la cuantización se realizó en una RTX 5090.
- Compatibilidad con GPU de consumo: sí, según el autor, incluso en GPU de portátil con 4 GB de VRAM.
- Opciones de despliegue: ComfyUI con la extensión ComfyUI-FITQ, con backend CUDA nativo en Linux y Windows (ctypes CUDA Driver + NVRTC), sin Visual Studio, cl.exe, g++ ni ptxas.
- Latencia y throughput: no disponibles; el autor afirma una velocidad aproximadamente 2 veces superior a GGUF en Ampere, Ada y Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-FITQ (este) | 19B DiT + 32B TE | no disponible | SQNR 13,65-37,92 dB segun preset; ~2x vs GGUF segun autor | minimax-h3-community-license-agreement | Hugging Face (Goghor/MiniMax-H3-FITQ) |
| MiniMax-H3 (BF16 original) | 19B DiT + 32B TE | no disponible | Referencia de calidad; 37,46 GiB por checkpoint DiT | minimax-h3-community-license-agreement | Hugging Face (MiniMaxAI/MiniMax-H3) |
| MiniMax-H3 Comfy-Org (pruned BF16) | 19B DiT + 32B TE | no disponible | Base de la cuantización; sin reducción de tamano | minimax-h3-community-license-agreement | Hugging Face (Comfy-Org/MiniMax-H3) |
| pi-H3 (adaptadores LoRA) | 19B DiT + 32B TE | no disponible | Destilado de pocos pasos (2/4 pasos) | no disponible | Hugging Face (Lakonik/pi-H3) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de generación de vídeo con audio.

## Limitaciones y advertencias

- La licencia minimax-h3-community-license-agreement impone condiciones específicas de uso; es necesario revisar el texto completo antes de cualquier uso comercial.
- Los checkpoints FITQ compact y ultra presentan una caída notable de SQNR (17,89 dB y 13,68 dB frente a 37,90 dB en INT8-ConvRot) y mayor deriva final; la calidad visual y de audio puede resentirse respecto al BF16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 17 de diciembre de 2026; no hay evidencia comunitaria de validación.
- No se documentan idiomas soportados ni longitud de contexto del codificador de texto.
- No hay resultados de benchmarks de calidad de vídeo o audio publicados; las únicas métricas son internas de cuantización.
- El repositorio ocupa 142,9 GB, lo que exige espacio en disco considerable aunque solo se descargue un checkpoint.
- La inferencia rápida depende de la extensión ComfyUI-FITQ y de GPU Ampere o superiores con Tensor Cores INT8; en hardware anterior el rendimiento puede degradarse.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Goghor/MiniMax-H3-FITQ
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Checkpoints Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- Adaptadores pi-H3: https://huggingface.co/Lakonik/pi-H3
- Herramienta ComfyUI-FITQ: https://github.com/IHaBiS02/ComfyUI-FITQ

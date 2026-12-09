# di7-556-ai/hyperflow-h3-flash

## Resumen

HyperFlow H3 Flash es una versión comprimida y de pocos pasos de MiniMax-H3, desarrollada por Video Rebirth. Genera vídeo y audio estéreo sincronizado de forma conjunta a partir de texto, imágenes o referencias multimodales. El modelo reduce el transformer original de unos 31B parámetros a entre 13,7B y 13,9B según la variante, manteniendo la capacidad de generar clips de 5,2 a 15 segundos a 24 fps con pista de audio a 32 kHz.

La propuesta central es la eficiencia: funciona con 4, 6 u 8 pasos de muestreo sin classifier-free guidance, lo que reduce drásticamente el coste de inferencia. Un clip de 5,2 segundos a 6 pasos tarda 8,7 segundos en 4× B200, 36 segundos en una H200 y 92 segundos en una RTX 5090. Con cuantización Q4_K_M ocupa 9,1 GB, lo que permite ejecutarlo en GPUs de consumo de 24 y 32 GB.

Es relevante ahora porque combina generación audiovisual conjunta con un footprint que cabe en hardware de escritorio, algo poco habitual en modelos de vídeo de esta categoría. Se distribuye en formatos GGUF, INT8 y BF16, con soporte para ComfyUI, stable-diffusion.cpp y diffusers, lo que facilita su integración en flujos de trabajo existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (derivado de MiniMax-H3), variantes fl2va y ref2va |
| Parametros totales | 13.946.322.616 (~13,9B; 13,7B en fl2va, 13,9B en ref2va) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q3_K_M a Q8_0 (6 niveles), INT8 W8A8 convrot, BF16 sin cuantizar |
| Idiomas soportados | en, zh |
| Licencia | minimax-h3-community-license-agreement (other) |
| Formato de pesos | safetensors (INT8, BF16), GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión comprimido, derivado del transformer de aproximadamente 31B parámetros de MiniMax-H3. Se ofrecen dos variantes: `fl2va` (texto a vídeo-audio y primer/último fotograma a vídeo-audio) y `ref2va` (referencia a vídeo-audio con hasta 12 referencias). La compresión reduce el tamaño a menos de la mitad del original, manteniendo la generación conjunta de vídeo y audio estéreo.

El muestreo emplea pocos pasos (4, 6 u 8) sin classifier-free guidance, con 6 pasos como valor por defecto. Esta es la innovación técnica principal: elimina la duplicación de cómputo que supone el CFG y permite latencias muy reducidas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El repositorio almacena únicamente los transformers comprimidos; el codificador de texto, los VAE de vídeo y audio, el tokenizador y el procesador se cargan desde los repositorios upstream de MiniMax-H3 o de Qwen3-VL-32B-Instruct-FP8.

## Capacidades

- Generación conjunta de vídeo y audio estéreo sincronizado a 32 kHz.
- Texto a vídeo-audio (`t2va`).
- Imagen a vídeo-audio a partir de un primer fotograma, o de primer y último fotograma (`fl2va`).
- Referencia a vídeo-audio con hasta 12 referencias (`ref2va`); en Python admite imágenes, vídeos y audio; en GGUF y ComfyUI INT8 solo imágenes.
- Salida de vídeo de 5,2 a 15 segundos a 24 fps, resolución por defecto 1344×768.
- Muestreo de pocos pasos (4, 6 u 8) sin CFG.
- Soporte de ComfyUI (plantillas `hyperflow_t2v`, `hyperflow_i2v`, `hyperflow_flf2v`, `hyperflow_ref2v`, con variantes `*_int8`).
- Compatibilidad con stable-diffusion.cpp, Unsloth Studio y diffusers.
- Capacidades multilingües limitadas a inglés y chino.
- No se menciona soporte de tool calling ni de agentes; es un modelo generativo audiovisual, no un LLM conversacional.

## Casos de uso

- Generación de clips publicitarios cortos: el modelo produce vídeo de 5,2 a 15 segundos con audio sincronizado a partir de un prompt, adecuado para anuncios y contenido para redes sociales sin pipeline de audio separado.
- Prototipado rápido de storyboards animados: con 6 pasos y 92 segundos por clip en una RTX 5090, un equipo puede iterar sobre guiones visuales con audio en sesiones de trabajo locales.
- Animación de imágenes fijas: la variante `fl2va` convierte un primer fotograma (y opcionalmente un último) en un clip animado con sonido, útil para ilustraciones, fotografía o material de archivo.
- Generación condicionada por referencias de personaje: la variante `ref2va` admite hasta 12 referencias para mantener consistencia de personajes o estilo en vídeos con audio, aplicable a series cortas y contenido de marca.
- Integración en ComfyUI para artistas técnicos: las plantillas y los safetensors INT8 permiten montar grafos de generación audiovisual en GPUs RTX de 24 GB o más con 16 GB de RAM de sistema.
- Despliegue en centros de datos para generación por lotes: con INT8 convrot en H100, H200, B200 o B300 (1 a 8 GPUs) se pueden procesar lotes de clips con latencias de decenas de segundos.
- Generación en tiempo real con SOL-H3: el motor de NVIDIA ejecuta el modelo en tiempo real sobre 4 GPUs de la serie B, habilitando aplicaciones interactivas de vídeo-audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son de velocidad de inferencia:

| Escenario | Clip | Pasos | Hardware | Tiempo |
|---|---|---|---|---|
| Inferencia rápida | 5,2 s | 6 | 4× B200 | 8,7 s |
| Inferencia en数据中心 | 5,2 s | 6 | 1× H200 | 36 s |
| Inferencia en consumo | 5,2 s | 6 | RTX 5090 | 92 s |
| Tiempo real | no disponible | no disponible | 4× B-series (SOL-H3) | tiempo real |

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 9,1 GB; Q8_0 ocupa 14,9 GB; INT8 convrot ocupa aproximadamente 16 GB; BF16 sin cuantizar ocupa 27,4 GB (fl2va) o 27,9 GB (ref2va).
- GPUs recomendadas: H100, H200, B200 y B300 (1 a 8 GPUs) para INT8 convrot en Python; RTX de 24 GB o más para ComfyUI con INT8.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB y 32 GB con al menos 16 GB de RAM de sistema. Las GPUs de 16 GB no se han medido.
- Opciones de despliegue: ComfyUI, stable-diffusion.cpp, Unsloth Studio, CLI `hyperflow-h3-flash` y diffusers.
- RAM de sistema: 16 GB o más en ComfyUI; en el paquete Python, aproximadamente 16 GiB sin offload y 69 GiB o más (con codificador de texto fp8) o 91 GiB o más (bf16) con offload.
- Latencia y throughput: 8,7 s por clip de 5,2 s en 4× B200; 36 s en 1× H200; 92 s en RTX 5090. No se dispone de más datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperFlow H3 Flash | ~13,9B | no disponible | Vídeo 5,2-15 s + audio 32 kHz | minimax-h3-community-license-agreement | Hugging Face, ComfyUI, GGUF, INT8 |
| MiniMax-H3 (base) | ~31B | no disponible | Vídeo + audio | minimax-h3-community-license-agreement | Hugging Face |
| LoRA HyperFlow (8 pasos) | sobre MiniMax-H3 completo | no disponible | Vídeo + audio | no disponible | Hugging Face, GitHub |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La licencia MiniMax H3 Community License Agreement restringe el territorio: no está licenciada en la UE, Reino Unido, Corea del Sur ni EE. UU. sin autorización previa de MiniMax. Esto es crítico para uso comercial en España.
- Incluye una política de uso aceptable que condiciona los usos permitidos.
- Este repositorio no es un producto oficial de MiniMax.
- Idiomas limitados a inglés y chino; no se menciona soporte de castellano.
- En GGUF y ComfyUI INT8, la variante `ref2va` solo acepta imágenes como referencia; vídeos y audio requieren el paquete Python.
- Las GPUs de 16 GB no se han medido; el comportamiento en ese hardware es desconocido.
- Riesgo de alucinación visual y de artefactos en vídeo y audio inherente a los modelos de difusión; no se han publicado evaluaciones de calidad.
- No se dispone de información sobre sesgos conocidos.
- El paquete Python con offload requiere 69 GiB o más de RAM de sistema, lo que limita su despliegue en estaciones de trabajo convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/di7-556-ai/hyperflow-h3-flash
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio de código y workflows: https://github.com/Video-Rebirth/hyperflow-h3-flash
- LoRA HyperFlow para MiniMax-H3 completo: https://huggingface.co/VideoRebirthAI/hyperflow
- GitHub del LoRA: https://github.com/Video-Rebirth/hyperflow
- Showcase de ejemplos: https://www.videorebirth.com/lp/hyperflow-flash
- Web de Video Rebirth: https://www.videorebirth.com/
- NVIDIA SOL-H3: https://github.com/NVlabs/Sana/tree/sol-engine/models/minimax_h3/HyperFlow-Flash
- Codificador de texto alternativo: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct-FP8

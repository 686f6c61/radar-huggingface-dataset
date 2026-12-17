# Efficient-Large-Model/SANA-Video_2.5

## Resumen

SANA-Video 2.5 es un modelo generativo de vídeo y audio desarrollado por Efficient-Large-Model (NVIDIA Labs, proyecto SANA) que produce clips de 5 a 15 segundos a resolución 768p (1344 × 768) con audio estéreo sincronizado, incluyendo voz, efectos de sonido y música, en una sola pasada. El modelo escala el backbone de atención lineal híbrida de SANA-Video 2.0 hasta 16B parámetros totales, combinando un flujo de vídeo de 14B con un flujo de audio de 2B entrenados conjuntamente.

Su relevancia radica en la eficiencia: con el modelo destilado few-step (8 o 4 pasos, sin CFG) genera más rápido que en tiempo real en una sola GPU GB200 (2,6 s para un clip de 5 s y 9,0 s para uno de 15 s a 1344 × 768 con audio). Además, soporta diálogo hablado en inglés y chino, clips multi-plano con consistencia de personajes y descripciones de estructura de planos en el prompt. Se distribuye con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `SanaVideo25`: backbone híbrido de atención lineal (proporción 3:1 lineal frente a softmax) para vídeo + flujo de audio con cross-attention alineada en tiempo físico |
| Parámetros totales | 16B (16.917.427.648): 14B flujo de vídeo + 2B flujo de audio |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; el codificador de texto Qwen3-VL-4B admite hasta 1024 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés y chino (voz y texto) |
| Licencia | Apache 2.0 (pesos de SANA-Video 2.5; componentes de terceros mantienen sus propias licencias) |
| Formato de pesos | safetensors |

Detalles adicionales de la arquitectura:

| Componente | Valor |
|---|---|
| Backbone de vídeo | Atención híbrida, 3:1 lineal/softmax (disposición de SANA-Video 2.0) |
| Flujo de audio | 40 capas, intercambio de información con cada capa de vídeo mediante cross-attention alineada en tiempo físico |
| Codificador de texto | Qwen3-VL-4B (seis características de capas ocultas, hasta 1024 tokens) |
| VAE de vídeo | LTX-2.5 VAE (compresión 8 × 32 × 32, 128 canales) |
| VAE de audio | MiniMax-H3 waveform VAE (estéreo 32 kHz, 40 latentes por segundo) |
| Salida | 1344 × 768, 24 FPS, 5 / 10 / 15 s, audio estéreo 32 kHz |
| Muestreo few-step | Modelo destilado: 8 o 4 pasos, sin CFG |
| Muestreo base | 30 pasos, sampler estocástico (η = 0,6), flow shift 12 (vídeo) / 3 (audio), CFG de vídeo 3 → 6, CFG de audio 7 |
| Tamaño del repositorio | 76,6 GB |

## Arquitectura y entrenamiento

SANA-Video 2.5 emplea un backbone de atención lineal híbrida en el que tres de cada cuatro capas usan atención lineal y una usa atención softmax estándar, siguiendo la disposición introducida en SANA-Video 2.0. El componente de vídeo (14B) y el de audio (2B) se entrenan de forma conjunta: el flujo de audio de 40 capas intercambia información con cada capa de vídeo mediante cross-attention alineada en tiempo físico, lo que permite que voz, efectos y música queden sincronizados con los fotogramas en una única pasada generativa.

El repositorio incluye el modelo base (muestreo en 30 pasos) y un modelo few-step destilado a partir de él que genera en 8 o 4 pasos sin CFG. El texto se codifica con Qwen3-VL-4B extrayendo características de seis capas ocultas (hasta 1024 tokens); el vídeo se comprime con el VAE de LTX-2.5 (8 × 32 × 32, 128 canales) y el audio con el waveform VAE de MiniMax-H3 (estéreo 32 kHz, 40 latentes por segundo). No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación conjunta de vídeo y audio en una sola pasada: voz, efectos de sonido, ambiente y música sincronizados con los fotogramas.
- Text-to-video, text-to-audio y text-to-audio-video (etiquetas del repositorio).
- Diálogo hablado en inglés y chino, con personajes que pronuncian las líneas escritas en el prompt, en acción real, anime 2D y animación 3D.
- Clips multi-plano de hasta 15 segundos: un único prompt puede describir varios planos, con cortes entre ellos y consistencia de personajes y escena.
- Entrada de prompt estructurada: estructura de planos (marcas de plano y marcas de tiempo como 00:05.000), líneas de diálogo con etiquetas de hablante, descripción de paisaje sonoro y música no diegética.
- Resolución de salida 1344 × 768 a 24 FPS con audio estéreo de 32 kHz.
- Modo few-step (8 o 4 pasos, sin CFG) para generación más rápida que en tiempo real.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o razonamiento multi-paso.

## Casos de uso

- Publicidad y contenido de marca: generar clips de 5 a 15 s con locución, música y efectos sincronizados a partir de un prompt estructurado, reduciendo el coste frente a producción audiovisual tradicional.
- Doblaje y localización rápida: el soporte de diálogo en inglés y chino permite producir escenas habladas en ambos idiomas con las líneas exactas del guion.
- Prototipado de animación y previsualización: generar planos multi-shot con consistencia de personajes para validar guiones y storyboards antes de la producción final.
- Creación de contenido para redes sociales: clips verticales u horizontales de 5 s generados en 2,6 s en una GB200, adecuados para flujos de publicación automatizada.
- Efectos de sonido y ambientes bajo demanda: el prompt permite describir paisajes sonoros (sartenes, tráfico, lluvia) que se generan junto al vídeo, útil para bibliotecas de audio.
- Investigación en generación multimodal: el modelo sirve como base para estudiar atención lineal híbrida y alineación temporal audio-vídeo, con pesos y paper públicos.
- Generación de escenas para videojuegos o experiencias interactivas: clips cortos con audio integrado que pueden precargarse como cinemáticas o fondos animados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la velocidad de generación: en una GB200 a 1344 × 768 con audio, un clip de 5 s tarda 2,6 s y uno de 15 s tarda 9,0 s (8 pasos, con Sol-Engine).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 76,6 GB en safetensors, por lo que la inferencia en precisión completa requiere GPUs de centro de datos.
- GPU recomendadas: GB200 (dato de rendimiento oficial); no se documentan otras GPU en la información disponible.
- ¿Cabe en GPU de consumo? No disponible; con 16B parámetros y un repositorio de 76,6 GB, no es esperable que quepa en GPU de consumo sin cuantización, y no se documentan tipos de cuantización.
- Opciones de despliegue: librería `sana` (library_name del repositorio); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,6 s para 5 s de vídeo y 9,0 s para 15 s de vídeo a 1344 × 768 con audio en una GB200 (8 pasos, Sol-Engine), es decir, más rápido que tiempo real.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo se presenta como una escala de SANA-Video 2.0 (misma disposición de atención lineal híbrida 3:1), pero no se detallan parámetros, contexto ni rendimiento de esa versión anterior.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SANA-Video 2.5 | 16B (14B vídeo + 2B audio) | no disponible (1024 tokens de texto) | 2,6 s / 5 s de vídeo en GB200 | Apache 2.0 | Hugging Face |
| SANA-Video 2.0 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo generativo entrenado con datos web, es esperable que reproduzca sesgos de esos datos, aunque no se cuantifican.
- Riesgo de alucinación: no se documenta; en generación de vídeo el equivalente es la deriva de identidad de personajes o incoherencias entre planos, mitigada según el autor por el diseño multi-shot, pero sin métricas publicadas.
- Limitaciones de idioma: el diálogo hablado solo está soportado en inglés y chino; otros idiomas no están cubiertos.
- Restricciones de licencia: los pesos son Apache 2.0, pero los componentes de terceros (Qwen3-VL-4B, LTX-2.5 VAE, MiniMax-H3 VAE) mantienen sus propias licencias, que deben revisarse antes de uso comercial.
- Requisitos de hardware elevados: 16B parámetros y 76,6 GB de repositorio implican GPUs de centro de datos; no se documentan cuantizaciones para reducir huella.
- El modelo base requiere 30 pasos con sampler estocástico y CFG; solo el modelo destilado few-step ofrece la velocidad más rápida que tiempo real.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su uso en pipelines de ese tipo.
- La información de entrenamiento (datos, tokens, alineación) no está disponible, lo que limita la evaluación de riesgos de memorización o de contenido no deseado.

## Enlaces

- Hugging Face: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5
- Página del proyecto: https://nvlabs.github.io/Sana/Video25/
- Paper: https://arxiv.org/abs/2611.37711
- GitHub: https://github.com/NVlabs/Sana
- Vídeo promocional: https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/main/Video25/media/promo/sana_video25_promo.mp4

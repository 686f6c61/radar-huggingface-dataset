# loom-fun/kandinskylab-FastKandinsky-6.0-Pro-NVPF4-QAD-loom

## Resumen

FastKandinsky 6.0 Pro es un modelo generativo multimodal que produce video y audio sincronizado a partir de texto o de una imagen de referencia. El modelo original lo desarrolla el laboratorio kandinskylab y combina un codificador de texto Qwen2.5-VL, agrupamiento CLIP, un transformer DiT conjunto de audio y video, un planificador PiFlow, el VAE de video de Hunyuan, el VAE de audio de MMAudio y el vocoder BigVGAN. La ficha que nos ocupa es un empaquetado de terceros (loom-fun) que porta ese modelo al runtime Loom sobre GPUs AMD, en concreto la Radeon AI PRO R9700 con arquitectura gfx1201.

El paquete no contiene el modelo completo: solo almacena el transformer DiT empaquetado en NVFP4 con escalas FP8 cada 16 valores, mientras que el resto de componentes (codificadores, VAEs, vocoder y tokenizadores) se leen sin modificar del checkpoint del publicador en una revisión fijada. Se sirve mediante `loom-serve` como endpoint compatible con el estilo OpenAI `/v1/videos/generations`, devolviendo un AVI con fotogramas sin comprimir y PCM mono a 44,1 kHz.

Es relevante porque demuestra inferencia de generación de video con audio en hardware AMD de consumo profesional (32 GB de VRAM) mediante cuantización NVFP4 y optimizaciones específicas de kernel, un terreno tradicionalmente dominado por CUDA. El preset por defecto rinde 768×512, 121 fotogramas a 24 fps en ocho pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT conjunto de audio y video con codificador de texto Qwen2.5-VL, agrupamiento CLIP, VAE de video Hunyuan, VAE de audio MMAudio y vocoder BigVGAN; planificador PiFlow |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | hasta 257 tokens de texto |
| Tipos de cuantizacion | NVFP4 (pesos empaquetados en fila mayor con escalas FP8 cada 16 valores) en el DiT; BF16/F32 en el checkpoint original |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.loom` (programas) y `model.json`; el DiT empaquetado en NVFP4; el resto de componentes en el formato del checkpoint original |
| Tamano del repositorio | 23,9 GB |
| Salida | AVI con video sin comprimir y PCM mono a 44.100 Hz |
| Resolucion y duracion por defecto | 768×512, 121 fotogramas, 24 fps, 8 pasos |
| Hardware de referencia | AMD Radeon AI PRO R9700 (gfx1201, 32 GB, 640 GB/s) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusion para video y audio compuesto por varias piezas: un codificador de texto Qwen2.5-VL que procesa el prompt (hasta 257 tokens), agrupamiento CLIP para la representacion global, un transformer DiT que modela conjuntamente video y audio, y un planificador PiFlow que gobierna el muestreo en ocho pasos. La decodificacion corre a cargo del VAE de video de Hunyuan, el VAE de audio de MMAudio y el vocoder BigVGAN. El paquete de loom-fun no reentrena nada: toma el checkpoint BF16/F32 del publicador y empaqueta exclusivamente el DiT en NVFP4 con escalas FP8, manteniendo el resto de componentes sin modificar en una revision fijada.

La innovacion tecnica de este empaquetado es la optimizacion de kernels para AMD: atencion, proyecciones y convoluciones del VAE fueron ajustadas, pasando de 2226,06 s por clip en el port original a 502,97 s por clip tras la optimizacion, con 101.784 lanzamientos de kernel y sin descartes en el perfil publicado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con resolucion configurable en multiplos de 16 (por defecto 768×512; admite, por ejemplo, 1024×576).
- Generacion de video condicionada por imagen (image-to-video) mediante un fotograma de referencia codificado en base64 como RGB24.
- Generacion de audio sincronizado con el video, en PCM mono a 44.100 Hz, incluyendo sonidos descritos en el prompt.
- Salida determinista: la misma semilla produce el mismo AVI byte a byte.
- Servicio mediante endpoint compatible con el estilo OpenAI `/v1/videos/generations`, con `response_format` en `b64_json`.
- Endpoints auxiliares de estado y listado: `GET /v1/status` y `GET /v1/models`.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje conversacional.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Generacion de clips promocionales para redes sociales: con el preset de 768×512, 121 fotogramas y 24 fps se obtienen unos 5 segundos de video con audio en una sola peticion, suficiente para teasers y anuncios cortos.
- Prototipado de storyboards animados: un equipo de preproduccion puede convertir descripciones textuales en clips con sonido ambiente para validar escenas antes de rodar, usando la semilla para reproducir variantes controladas.
- Animacion de imagenes fijas (image-to-video): a partir de un fotograma de referencia en RGB24 se genera movimiento y audio coherente, util para dar vida a ilustraciones o fotografias de producto.
- Generacion de sonido ambiente y efectos para video: el prompt admite indicaciones de audio (por ejemplo, "pasos suaves en la nieve"), lo que permite producir pistas sincronizadas sin herramientas de Foley adicionales.
- Pruebas de integracion en pipelines de medios: el endpoint estilo OpenAI y la respuesta en base64 facilitan conectar el modelo a orquestadores existentes y transcodificar el AVI a MP4 con ffmpeg en el mismo flujo.
- Evaluacion de hardware AMD para IA generativa: sirve como banco de pruebas reproducible (misma semilla, mismo SHA-256 de salida) para medir latencia y throughput en GPUs Radeon con ROCm.
- Generacion de material didactico o divulgativo: clips cortos con audio explicativo visual para cursos y presentaciones, generados por lotes con semillas fijas para mantener consistencia.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de latencia del propio paquete en una Radeon AI PRO R9700, no benchmarks de calidad del modelo.

| Build | Segundos por clip (768×512, 121 frames, 8 pasos) | Nota |
|---|---:|---|
| Loom (este paquete, convoluciones de decoder de 32 canales) | 502,97 | los archivos de este repositorio |
| Loom, mismos programas con convoluciones de decoder de 16 canales | 504,01 | control emparejado, 2026-11-30 |
| Loom, port original antes de optimizar | 2226,06 | 2026-11-26, antes de ajustar atencion, proyecciones y kernels del VAE |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo generativo de video. Tampoco se cronometraron otros backends (FastVideo, diffusers) en esta maquina.

## Requisitos de hardware

- VRAM: el paquete esta disenado para 32 GB de VRAM en la Radeon AI PRO R9700 (gfx1201); el banco de parametros reside en RAM del host direccionable por GPU (nodo NUMA 0) y el espacio de trabajo transitorio en VRAM.
- GPU de referencia: AMD Radeon AI PRO R9700 (gfx1201, 32 GB, 640 GB/s).
- Otras GPUs AMD compatibles con hrx-loom pueden cargar el mismo paquete con `--device=amdgpu --pool_backing=fixed`, pero no han sido probadas.
- No hay soporte documentado para GPUs NVIDIA ni para GPUs de consumo con menos VRAM; no se indica si cabe en tarjetas consumer.
- Despliegue: `loom-serve` del proyecto ROCm/hrx-system (rama `loom-video-serving`, commit `66b1f31f3b`, PR #3588 pendiente de fusionar); se instala con `pipx install "hrx-loom[hf]==0.3.0"` mas el parche de servicio de video, y se descarga el paquete con `loom-fetch`.
- Latencia: aproximadamente 503 s por clip de 5 segundos en la R9700, incluyendo la transferencia inicial de pesos en un servidor nuevo; el listener responde antes de terminar la preparacion del modelo.
- Recomendacion del autor: ejecutar un solo modelo a la vez en la maquina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastKandinsky 6.0 Pro NVPF4 (este paquete) | no disponible | 257 tokens de texto | Video 768×512, 121 frames, 24 fps + audio 44,1 kHz | MIT | Hugging Face (loom-fun), runtime Loom sobre AMD |
| kandinskylab/FastKandinsky-6.0-Pro-NVPF4-QAD (original) | no disponible | no disponible | Video + audio | MIT | Hugging Face (kandinskylab) |
| FastVideo / diffusers (backends alternativos) | no disponible | no disponible | Video | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- El paquete solo contiene el DiT empaquetado en NVFP4; el resto de componentes se descargan del repositorio del publicador en una revision fijada, por lo que la reproducibilidad depende de que esa revision siga accesible.
- El servicio de video de `loom-serve` no esta en la version 0.3.0 publicada: hasta que se fusione el PR #3588 hay que compilar desde la rama `loom-video-serving`.
- Solo se ha probado en la Radeon AI PRO R9700 (gfx1201); otras GPUs AMD compatibles con hrx-loom no han sido validadas.
- La latencia es alta (unos 503 s por clip de 5 segundos), lo que limita su uso interactivo y exige planificacion por lotes.
- La ventana de texto es de solo 257 tokens, lo que restringe la complejidad de los prompts.
- No hay informacion sobre sesgos, riesgo de alucinacion visual o limitaciones idiomaticas del modelo original.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de los componentes de terceros (Qwen2.5-VL, Hunyuan VAE, MMAudio, BigVGAN) que se leen del checkpoint del publicador.
- El determinismo byte a byte esta garantizado para la misma semilla en el mismo build, pero puede no mantenerse entre versiones del runtime o del hardware.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-fun/kandinskylab-FastKandinsky-6.0-Pro-NVPF4-QAD-loom
- Modelo base: https://huggingface.co/kandinskylab/FastKandinsky-6.0-Pro-NVPF4-QAD
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- PR de servicio de video: https://github.com/ROCm/hrx-system/pull/3588
- Generador de programas loom-fun: https://github.com/pwilkin/loom-fun

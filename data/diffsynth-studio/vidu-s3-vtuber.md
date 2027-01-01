# DiffSynth-Studio/Vidu-S3-VTuber

## Resumen

Vidu-S3-VTuber es un modelo de generacion de video en tiempo real especializado en avatares de streamers virtuales (VTubers), desarrollado por DiffSynth-Studio como un finetune del modelo base GensPI/Vidu-S3. Resuelve el problema de animar un avatar 2D de forma continua y controlable a partir de una imagen estatica, una secuencia de pose y audio, permitiendo emitir video de duracion arbitraria mediante generacion por segmentos.

El modelo esta entrenado sobre el framework DiffSynth-Studio y se distribuye como un conjunto de pesos safetensors (repo de 27,5 GB) que incluye el DiT en cuantizacion INT8, un decoder LightVAE, el VAE, el text encoder y un audio embedding estatico. Su relevancia actual radica en que habilita flujos de live-streaming con avatares generativos, sincronizacion labial por audio y prompts dinamicos durante la emision.

La arquitectura es de difusion (DiT) para generacion de video, con procesamiento segmentado (13 frames en el primer segmento y 12 frames en cada segmento posterior) que permite video de longitud arbitraria a 24 fps. La licencia es la Vidu-S3 Community Model License Agreement, con enlace de licencia alojado en ModelScope.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) para generacion de video, con LightVAE decoder y text encoder T5Gemma |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (pesos DiT distribuidos como `dit_int8.safetensors`); bfloat16 para el resto de componentes |
| Idiomas soportados | no disponible |
| Licencia | Vidu-S3 Community Model License Agreement (`license: other`) |
| Formato de pesos | safetensors (`dit_int8.safetensors`, `lightvae_decoder.safetensors`, `vae.safetensors`, `text_encoder.safetensors`, `audio_embedding.safetensors`) |

## Arquitectura y entrenamiento

El modelo emplea un pipeline de difusion basado en un DiT (diffusion transformer) cuyo backbone parte de Vidu-S3 (GensPI/Vidu-S3) y ha sido afinado por DiffSynth-Studio sobre el framework DiffSynth-Studio. La generacion se organiza en segmentos: el primer segmento produce 13 frames y cada segmento posterior 12 frames, lo que a 24 fps equivale a 0,5 segundos por segmento y permite extender el video indefinidamente. El pipeline (`ViduS3AvatarStreamingPipeline`) integra un decoder LightVAE, un VAE y un text encoder basado en T5Gemma (`google/t5gemma-9b-9b-prefixlm-it` como tokenizer), ademas de un audio embedding estatico (`audio_embedding.safetensors`) que puede sustituirse por un modulo de audio para sincronizacion labial.

En cuanto al entrenamiento, la model card no detalla numero de tokens, composicion del dataset ni si se empleo RLHF o DPO; toda esa informacion figura como no disponible. Las innovaciones tecnicas documentadas son el procesamiento segmentado para video de duracion arbitraria, el soporte de prompts dinamicos durante la emision (para disparar efectos como animaciones de regalo), la superresolucion opcional mediante el Vidu-S3 Refiner y la aceleracion con Sage Attention en su variante de 8 bits (`DIFFSYNTH_ATTENTION_IMPLEMENTATION=sage_attention_8bit`).

## Capacidades

- Generacion de video en tiempo real orientada a avatares VTuber: anima una imagen estatica de personaje a partir de una secuencia de pose.
- Control por audio: soporta movimiento conducido por audio, incluida la sincronizacion labial, cuando se carga el modulo de audio correspondiente; en caso contrario emplea un audio embedding estatico.
- Duracion arbitraria de video mediante generacion por segmentos (13/12 frames).
- Prompts dinamicos: permite modificar el prompt durante el streaming para activar efectos como animaciones de regalo.
- Superresolucion opcional con el Vidu-S3 Refiner (con coste computacional adicional).
- Aceleracion mediante Sage Attention 8-bit.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Streams en directo con VTuber generativo: el modelo recepciona imagen del avatar, video de pose y audio, y emite video continuo en segmentos de 0,5 s, lo que permite mantener una emision indefinida sin recargar el modelo.
- Sincronizacion labial en emisiones en vivo: con el modulo de audio cargado, el avatar articula la boca segun la locucion del streamer, adecuado para transmisiones en directo con audio en tiempo real a 48000 Hz.
- Animaciones reactivas a eventos de la emision: los prompts dinamicos permiten lanzar animaciones de regalo o reacciones cuando ocurre un evento durante el stream.
- Prototipado y creacion de contenido para redes: generacion de clips de avatar a partir de una sola imagen (ejemplo `image_1.webp` + `pose_video.mp4`) con estilo 2D cel-shaded, util para produccion de video corto sin captura de movimiento real.
- Mejora de calidad de emision: integracion opcional del Vidu-S3 Refiner para entregar versiones de mayor resolucion de los segmentos generados antes de la emision o publicacion.
- Linea base de investigacion en animacion generativa de avatares: el pipeline reproducible en DiffSynth-Studio sirve para experimentar con control de pose, embeddings de audio y prompts condicionales sobre un backbone de difusion de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el ejemplo de inferencia documentado indica 28 GB de VRAM con cuantizacion INT8 activada, sin movimiento conducido por audio y sin superresolucion. El repo de pesos ocupa 27,5 GB en disco.
- GPU recomendadas: no se especifican modelos concretos en la model card; 28 GB encaja en tarjetas de gama profesional como A100 40/80 GB, H100 o L40S. En GPUs de consumo de 24 GB (RTX 3090/4090) no cabria el ejemplo documentado tal cual, salvo reducciones adicionales de memoria no detalladas.
- Opciones de despliegue: DiffSynth-Studio (instalacion con `pip install -e .`) como framework de referencia, con el pipeline `ViduS3AvatarStreamingPipeline` y configuracion de offload a CPU en bfloat16 (`offload_device: cpu`, `computation_device: cuda`). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: no se publican cifras de latencia ni throughput; la configuracion recomendada es 24 fps de video y 48000 Hz de audio, con 0,5 s por segmento de 12 frames. Se contempla aceleracion con Sage Attention 8-bit.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada (solo se identifica el modelo base GensPI/Vidu-S3, del que este es un finetune).

| Modelo | Tipo | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vidu-S3-VTuber | Finetune de difusion de video para VTuber | Video de duracion arbitraria por segmentos (13/12 frames) | Vidu-S3 Community Model License Agreement | Hugging Face (DiffSynth-Studio) |
| GensPI/Vidu-S3 | Modelo base de generacion de video | no disponible | Vidu-S3 Community Model License Agreement | ModelScope |
| Otras alternativas de animacion de avatares | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; requiere evaluacion propia antes de desplegar en produccion.
- Riesgo de alucinacion: al ser un modelo de difusion de video, no genera texto inventado, pero puede producir inconsistencias visuales (artefactos, deriva de identidad del personaje) en segmentos largos; no hay evaluacion publicada al respecto.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible; el text encoder es T5Gemma, pero no se especifica cobertura linguistica.
- Restricciones de licencia: la licencia Vidu-S3 Community Model License Agreement (`license: other`) no se ha detallado en la informacion disponible; es necesario revisar su texto en ModelScope antes de cualquier uso comercial.
- Compatibilidad de hardware: el ejemplo de referencia exige 28 GB de VRAM con INT8, lo que excluye GPUs de consumo de 24 GB sin recortes adicionales.
- Dependencia de terceros: el pipeline requiere el tokenizer `google/t5gemma-9b-9b-prefixlm-it` y el codigo de DiffSynth-Studio; cambios en esas dependencias pueden afectar a la reproducibilidad.
- Repo con 0 descargas y 20 likes en el momento de la consulta: ecosistema de usuarios muy limitado, con poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/DiffSynth-Studio/Vidu-S3-VTuber
- Modelo base Vidu-S3 (ModelScope): https://www.modelscope.cn/models/GensPI/Vidu-S3
- Framework DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
- Video de ejemplo 1: https://www.bilibili.com/video/BV1KM411f7fm
- Video de ejemplo 2: https://www.bilibili.com/video/BV1wd14BfE2x

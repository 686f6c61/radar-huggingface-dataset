# ayam11112/MAGI-2

## Resumen

MAGI-2 es un modelo de generacion conjunta de audio y video desarrollado por Sand AI. Con 482.000 millones de parametros totales y aproximadamente 27.000 millones activos por token, emplea una arquitectura de transformer de difusion con capas de mezcla de expertos (MoE) que genera video e audio en una sola pasada. El repositorio alojado bajo la cuenta `ayam11112/MAGI-2` contiene unicamente los pesos del transformer de difusion, con un tamano aproximado de 965 GB en bf16.

El modelo resuelve tres modalidades de generacion: texto a video (T2V), imagen a video (I2V) y referencia a video (R2V), donde el condicionamiento incluye imagenes, videos y audio de referencia. A diferencia de enfoques que encadenan un modelo de video y otro de audio, MAGI-2 coloca tokens de video, audio y texto en una unica secuencia sobre un eje temporal comun, lo que permite generar sincronizacion audiovisual nativa en 16 pasos de denoising sin classifier-free guidance.

Su relevancia actual radica en que combina escalado masivo (482B con enrutamiento MoE disperso) con generacion audiovisual conjunta, y cuenta con soporte de despliegue en vLLM-Omni y SGLang Diffusion, incluyendo cuantizacion FP8/NVFP4. La licencia comunitaria permite uso no comercial gratuito, pero exige licencia escrita separada para cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con capas MoE (40 capas, hidden size 6144; capas 2 a 37 MoE con 256 expertos por cabeza y 8 activos por token; primeras 2 y ultimas 2 densas) |
| Parametros totales | 482.259.460.480 (~482B) |
| Parametros activos | ~27B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 nativo; soporte de FP8 y NVFP4 via vLLM-Omni con layerwise offload |
| Idiomas soportados | No disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (licencia `other`) |
| Formato de pesos | safetensors (41 shards + `model.safetensors.index.json`, ~965 GB); incluye `audio_latent_stats.safetensors` |
| Resolucion y salida | 540p o 720p, 25 o 12.5 fps, audio estereo 44.1 kHz |
| Pasos de muestreo | 16 pasos de denoising, sin classifier-free guidance |
| Pipeline | text-to-video |

## Arquitectura y entrenamiento

MAGI-2 es un transformer de difusion de 40 capas con tamano oculto de 6144. Las capas 2 a 37 son capas de mezcla de expertos con 256 expertos por cabeza y 8 activos por token, mientras que las dos primeras y las dos ultimas capas son densas. La innovacion clave es la representacion unificada: los tokens de video, audio y texto comparten una misma secuencia y se colocan sobre un eje temporal comun, lo que permite al modelo generar imagen y sonido de forma simultanea en vez de en dos etapas independientes.

El modelo genera directamente a la resolucion objetivo (540p o 720p, 25 o 12.5 fps) con audio estereo a 44.1 kHz, empleando 16 pasos de denoising y sin classifier-free guidance. Opera en precision bf16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

La pila de inferencia es modular y depende de componentes externos: el decoder de video por defecto `sand-ai/MAGI-2-TurboVAED` (0.4 GB), el codificador de texto `Qwen/Qwen3.5-27B` (56 GB), el VAE de video `Wan2.2_VAE.pth` de `Wan-AI/Wan2.2-TI2V-5B` (2.8 GB) y el VAE de audio `ear_vae_44k.pyt` de `earlab/EAR_VAE` (0.6 GB). Cada componente mantiene la licencia de su autor original.

## Capacidades

- Generacion de video a partir de texto (T2V), con audio y video generados en una sola pasada.
- Generacion de video a partir de una imagen de primer fotograma mas prompt (I2V).
- Generacion de referencia a video (R2V): condicionamiento con imagenes, videos y audio de referencia junto a un prompt.
- Generacion de audio estereo sincronizado a 44.1 kHz integrada en el mismo modelo, sin un modulo de audio separado.
- Salida directa a 540p o 720p a 25 o 12.5 fps, sin reescalado posterior.
- Condicionamiento textual mediante el encoder `Qwen/Qwen3.5-27B`.
- Despliegue en produccion mediante vLLM-Omni (servicio online multi-GPU e inferencia offline) y SGLang Diffusion.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, thinking mode ni vision de entrada mas alla del condicionamiento por imagenes y video.

## Casos de uso

- Creacion de clips audiovisuales a partir de texto (T2V): con un prompt descriptivo, el modelo genera el video con su banda sonora sincronizada, adecuado para prototipos creativos y produccion de piezas cortas sin grabar audio por separado.
- Animacion de imagen a video (I2V): partiendo de un primer fotograma, el modelo produce la continuacion en movimiento con sonido, util para convertir ilustraciones, fotogramas clave o conceptos de diseno en clips animados.
- Generacion con referencias (R2V): al aceptar imagenes, videos y audio de referencia junto al prompt, permite mantener identidad visual o coherencia estilistica en piezas derivadas de material existente.
- Investigacion en generacion audiovisual conjunta: el modelado unificado de video y audio en una secuencia sobre un eje temporal comun lo convierte en base para estudiar sincronizacion nativa y nuevos objetivos de entrenamiento no comercial.
- Demostraciones academicas y docencia no lucrativa: la licencia permite uso gratuito en investigacion academica, enseñanza sin animo de lucro y proyectos de codigo abierto no comerciales, siempre que se mantengan LICENSE y NOTICE.
- Evaluacion de infraestructura de inferencia multimodal: por su tamano y su despliegue en vLLM-Omni y SGLang, sirve para validar pipelines multi-GPU, cuantizacion FP8/NVFP4 y offload por capas en entornos de 80 GB o superiores.
- Generacion de material audiovisual para proyectos creativos personales: la licencia comunitaria cubre aprendizaje personal y trabajo creativo, lo que permite generar piezas sin fines comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta cifras de evaluacion comparativa (como FVD, CLIPScore, VBench ni metricas de fidelidad de audio). Menciona que el recetario de vLLM y el cookbook de SGLang incluyen benchmarks de inferencia, pero no se proporcionan valores concretos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferencia completa en bf16 con 8 GPU de ~240 GB de memoria cada una; cada GPU almacena unos 146 GB del transformer y el pico de memoria ronda los 195 GB.
- GPU recomendadas: GPU de 240 GB por unidad para la configuracion bf16 de 8 nodos. Las GPU de 80 GB o 141 GB no pueden alojar los pesos del transformer en bf16.
- Cabe en GPU consumer: no; el tamano de los pesos (965 GB en bf16) lo impide.
- Opciones de despliegue: repositorio de codigo `SandAI-org/MAGI-2` con Docker; vLLM-Omni (`docker pull vllm/vllm-omni:magi-2`) con cuantizacion FP8/NVFP4 y layerwise offload para GPU de 80 GB o superiores; SGLang Diffusion (`docker pull lmsysorg/sglang:dev-magi2`).
- Plataformas: las recetas de vLLM cubren NVIDIA, AMD ROCm, Ascend NPU, Intel GPU y Moore Threads.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 | 482B totales / ~27B activos | No disponible | T2V, I2V, R2V con audio nativo | MAGI Community License v1.0 | Pesos en HF (965 GB) |
| Wan2.2-TI2V-5B | ~5B | No disponible | Texto/imagen a video (VAE reutilizado por MAGI-2) | No disponible en la informacion | Usado como componente VAE de MAGI-2 |
| Qwen3.5-27B | 27B (usado como encoder) | No disponible | Texto (encoder de MAGI-2) | No disponible en la informacion | Componente externo de MAGI-2 |

En la informacion proporcionada solo aparecen los modelos que forman parte de la propia pila de MAGI-2 (Wan2.2-TI2V-5B como VAE y Qwen3.5-27B como encoder de texto); no hay datos de benchmarks ni de contexto para establecer una comparativa formal con alternativas de generacion audiovisual. Por tanto, la comparativa con modelos similares de la misma categoria se considera no disponible.

## Limitaciones y advertencias

- Licencia restrictiva para uso comercial: cualquier uso por una organizacion con animo de lucro, incluida la evaluacion interna, y la oferta de MAGI-2 como servicio alojado requiere licencia escrita separada (opensource@sand.ai).
- Prohibicion de entrenar otros modelos: MAGI-2 y sus salidas no pueden usarse para entrenar, afinar ni destilar modelos sin permiso escrito; los fine-tunes, LoRA y cuantizaciones derivadas de MAGI-2 solo se permiten con fines no comerciales.
- Redistribucion condicionada: hay que conservar LICENSE y NOTICE, marcar ficheros modificados, nombrar el derivado como basado en MAGI y obligar a los receptores a las mismas restricciones.
- Politica de uso aceptable: toda utilizacion queda sujeta al anexo 1 de la licencia.
- Dependencia de componentes de terceros: el encoder de texto, el VAE de Wan2.2 y el epsilon-audio VAE no forman parte del repositorio y se rigen por las licencias de sus autores, que deben verificarse antes de cualquier despliegue.
- Requisitos de hardware extremos: la inferencia en bf16 exige 8 GPU de ~240 GB; las GPU de 80 GB o 141 GB no sirven, y el modelo es inoperante en GPU de consumo.
- Riesgo de alucinacion y sesgos: no se han comunicado evaluaciones de sesgo, seguridad ni fidelidad audiovisual en la informacion disponible; como todo modelo generativo, puede producir contenido inconsistente con el prompt o sincronizacion imprecisa.
- Idiomas e idioma soportado: no disponible; el tag de idiomas figura como no disponible en el Hub.
- Longitud de contexto y duracion maxima de clip: no disponibles en la informacion proporcionada.
- Comunidad y trazabilidad: el repositorio cita solo 0 descargas y 0 likes en el Hub y la licencia declarada corresponde al nombre `magi-model-community-license`; conviene validar la procedencia y la correspondencia con `sand-ai/MAGI-2`.

## Enlaces

- Repositorio de pesos: https://huggingface.co/ayam11112/MAGI-2
- Repositorio de codigo de inferencia: https://github.com/SandAI-org/MAGI-2
- Decoder de video: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- Encoder de texto: https://huggingface.co/Qwen/Qwen3.5-27B
- VAE de video (Wan2.2-TI2V-5B): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- VAE de audio (epsilon-audio VAE): https://huggingface.co/earlab/EAR_VAE
- vLLM-Omni: https://github.com/vllm-project/vllm-omni
- Receta de vLLM para MAGI-2: https://recipes.vllm.ai/sand-ai/MAGI-2
- SGLang: https://github.com/sgl-project/sglang
- Cookbook de SGLang para MAGI-2: https://docs.sglang.io/cookbook/diffusion/SandAI/MAGI-2
- Fuente de referencia apuntada en la model card: https://huggingface.co/sand-ai/MAGI-2 (mencionado en los comandos de descarga)
- Contacto de licenciamiento comercial: opensource@sand.ai

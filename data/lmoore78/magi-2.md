# Lmoore78/MAGI-2

## Resumen

MAGI-2 es un modelo de generacion conjunta de video y audio desarrollado por SandAI (el repositorio de referencia es `SandAI-org/MAGI-2`, aunque la copia analizada aqui esta publicada por el usuario `Lmoore78` en Hugging Face). Genera video con su pista de sonido en una sola pasada a partir de un prompt de texto (texto a video), de un prompt mas una imagen de primer fotograma (imagen a video) o de un prompt acompanado de imagenes, videos y audio de referencia (referencias a video).

El modelo combina un transformer de difusion con arquitectura de mezcla de expertos (MoE) de 482.000 millones de parametros totales, de los que unos 27.000 millones estan activos por token. Los tokens de video, audio y texto comparten una unica secuencia situada sobre un eje temporal comun, lo que permite sincronizar imagen y sonido sin un modulo de alineacion posterior. La salida se produce de forma directa a 540p o 720p, a 25 o 12,5 fps, con audio estereo a 44,1 kHz.

Es relevante ahora porque la generacion nativa de audio y video en un mismo modelo plantea un salto frente a los pipelines que sintetizan video y audio por separado, y porque su despliegue exige hardware de centro de datos (el peso en bf16 ocupa unos 965 GB), lo que lo situa en la categoria de modelos de frontera fuera del alcance de GPU de consumo. El repositorio pesa 965,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con mezcla de expertos (MoE) |
| Parametros totales | 482.259.460.480 (482B) |
| Parametros activos | Aproximadamente 27B por token |
| Longitud de contexto | No disponible (secuencia audiovisual sobre eje temporal comun; duracion maxima no especificada) |
| Tipos de cuantizacion | bf16 en los pesos publicados; FP8 y NVFP4 soportados via vLLM-Omni con offload por capas |
| Idiomas soportados | No disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (`license: other`) |
| Formato de pesos | safetensors (41 shards, indice `model.safetensors.index.json`) |
| Capas | 40 capas, hidden size 6144 |
| Configuracion MoE | Capas 2 a 37 MoE con 256 expertos por cabeza y 8 activos por token; primeras 2 y ultimas 2 capas densas |
| Resolucion de salida | 540p o 720p |
| Frecuencia de fotogramas | 25 fps o 12,5 fps |
| Audio de salida | Estereo a 44,1 kHz |
| Muestreo | 16 pasos de denoising sin classifier-free guidance |
| Precision | bf16 |

## Arquitectura y entrenamiento

MAGI-2 es un transformer de difusion de 40 capas con tamano oculto de 6144. Las capas 2 a 37 son capas de mezcla de expertos con 256 expertos por cabeza y 8 activos por token; las dos primeras y las dos ultimas capas son densas. La innovacion estructural principal es que los tokens de video, audio y texto no se procesan en ramas separadas, sino que comparten una unica secuencia colocada sobre un eje temporal comun: el modelo denoisa simultaneamente las distintas modalidades, lo que produce imagen y sonido sincronizados en una sola pasada.

El muestreo se realiza en 16 pasos de denoising sin guia libre de clasificador (classifier-free guidance), un regimen de inferencia mas barato que los pipelines con guiado doble. El modelo no funciona aislado: requiere un codificador de texto (Qwen3.5-27B), un VAE de video (Wan2.2-TI2V-5B) para codificar el primer fotograma y las referencias, un VAE de audio (EAR_VAE, `ear_vae_44k.pyt`) y un decodificador de video propio (MAGI-2-TurboVAED). Los pesos publicados en este repositorio son unicamente los del transformer de difusion mas las estadisticas de normalizacion de latentes de audio (`audio_latent_stats.safetensors`). No se dispone de informacion sobre el numero de tokens o fotogramas de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (T2V) con audio sincronizado en la misma pasada.
- Generacion de video a partir de una imagen de primer fotograma y un prompt (I2V).
- Generacion condicionada a referencias de imagen, video y audio (R2V).
- Sintesis de audio estereo a 44,1 kHz acoplada temporalmente al video.
- Salida directa a 540p o 720p a 25 o 12,5 fps, sin reescalado posterior obligatorio.
- Control de la generacion mediante prompts de texto procesados por un codificador externo (Qwen3.5-27B).
- Servido multi-GPU en linea y en modo offline mediante vLLM-Omni y SGLang Diffusion, con cuantizacion FP8/NVFP4 y offload por capas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision generica ni modo de razonamiento extendido; el modelo es un generador audiovisual, no un modelo de lenguaje conversacional.

## Casos de uso

- Produccion publicitaria de video con sonido sincronizado: a partir de un prompt descriptivo y, opcionalmente, una imagen de producto como primer fotograma, el modelo genera una pieza de 540p o 720p con audio estereo a 44,1 kHz, eliminando la necesidad de un pipeline separado de doblaje o efectos.
- Prototipado rapido de escenas para cine o animacion: el modo I2V permite partir de un storyboard dibujado y obtener un plano animado con ambiente sonoro, util para validar ritmo y encuadre antes de la produccion.
- Generacion condicionada a referencias (R2V) para mantener consistencia de personaje o estilo: usando imagenes y videos de referencia junto con el prompt, se pueden producir variantes de una misma escena respetando la apariencia original.
- Creacion de clips para redes sociales con audio nativo: la resolucion 720p a 25 fps y el audio a 44,1 kHz cubren formatos habituales de video corto sin postproceso de sonido.
- Investigacion academica en generacion audiovisual conjunta: el modelo y sus pesos estan disponibles para uso no comercial en investigacion, lo que permite reproducir y extender el enfoque de secuencia multimodal unica sobre eje temporal.
- Generacion de material didactico o de accesibilidad: a partir de una imagen fija y un texto se pueden sintetizar explicaciones animadas con narracion o ambiente sonoro para cursos y demostraciones.
- Evaluacion de infraestructura de difusion a gran escala: por su tamano (965 GB en bf16) y su soporte en vLLM-Omni y SGLang Diffusion con offload por capas, sirve como banco de pruebas para despliegues multi-GPU con cuantizacion FP8/NVFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (VBench, FVD, MOS, etc.) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: unos 146 GB del transformer por GPU repartidos entre 8 GPU, con un pico de unos 195 GB; el texto indica que se necesitan 8 GPU con aproximadamente 240 GB de memoria cada una.
- GPU de 80 GB o 141 GB no pueden alojar los pesos del transformer en bf16.
- Con vLLM-Omni es posible usar cuantizacion FP8/NVFP4 y offload por capas para GPU de 80 GB o mas, segun la model card.
- Componentes adicionales: decodificador de video MAGI-2-TurboVAED (0,4 GB), codificador de texto Qwen3.5-27B (56 GB), VAE de video Wan2.2 (2,8 GB) y VAE de audio EAR_VAE (0,6 GB).
- No cabe en GPU de consumo (RTX 4090, 24 GB) en su configuracion publicada.
- Opciones de despliegue: `torchrun` con 8 procesos sobre la entrada `inference/pipeline/entry.py` del repositorio de codigo; vLLM-Omni (imagen Docker `vllm/vllm-omni:magi-2`, soporte para NVIDIA, AMD ROCm, Ascend NPU, Intel GPU y Moore Threads); SGLang Diffusion (imagen Docker `lmsysorg/sglang:dev-magi2`, con soporte ROCm).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; las recetas de vLLM y el cuaderno de SGLang enlazados incluyen benchmarks, pero sus cifras no se detallan aqui.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Audio nativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 | 482B totales, ~27B activos | 540p/720p, 25 o 12,5 fps, audio 44,1 kHz | Si, en la misma pasada | MAGI Model Community License v1.0 (comercial con licencia aparte) | Pesos en Hugging Face; codigo en SandAI-org/MAGI-2 |
| Wan2.2-TI2V-5B | 5B | Usado aqui como VAE de video; detalles propios no disponibles en esta informacion | No documentado en esta informacion | No disponible en esta informacion | Hugging Face (Wan-AI) |
| Qwen3.5-27B | 27B | Usado aqui como codificador de texto; detalles propios no disponibles en esta informacion | No aplica | No disponible en esta informacion | Hugging Face (Qwen) |

No se dispone de datos de rendimiento ni de especificaciones completas de alternativas comparables en la informacion proporcionada, por lo que la comparativa se limita a los componentes referenciados por la propia model card.

## Limitaciones y advertencias

- La licencia MAGI Model Community License v1.0 prohibe el uso comercial sin un acuerdo escrito separado, incluida la evaluacion interna en organizaciones con animo de lucro y la oferta del modelo como servicio alojado; hay que escribir a opensource@sand.ai.
- No se permite entrenar, ajustar ni destilar otros modelos con MAGI-2 ni con sus salidas sin permiso escrito; los fine-tunes, LoRA y cuantizaciones de MAGI-2 si se permiten con fines no comerciales.
- La redistribucion exige conservar LICENSE y NOTICE, marcar los archivos modificados y nombrar los derivados como basados en MAGI; los receptores quedan sujetos a las mismas restricciones.
- Todo uso esta sujeto a la Politica de Uso Aceptable del Anexo 1 de la licencia.
- Los pesos del codificador de texto, del VAE Wan2.2 y de EAR_VAE no forman parte de este repositorio y se rigen por las licencias de sus respectivos autores.
- El despliegue exige 8 GPU de unos 240 GB o configuraciones con cuantizacion y offload; no es viable en hardware de consumo.
- No se documentan sesgos conocidos, riesgos de alucinacion visual o sonora, ni limitaciones de idioma; la informacion disponible no incluye evaluaciones de sesgo ni de fidelidad audiovisual.
- El autor de la copia analizada (`Lmoore78`) no coincide con la organizacion `sand-ai` referenciada en la model card, por lo que conviene verificar la procedencia de los pesos antes de usarlos.
- La duracion maxima de los clips generados no se especifica en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lmoore78/MAGI-2
- Repositorio de la organizacion sand-ai referenciado: https://huggingface.co/sand-ai/MAGI-2
- Codigo de inferencia: https://github.com/SandAI-org/MAGI-2
- Decodificador de video MAGI-2-TurboVAED: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- Codificador de texto Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- VAE de video Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- VAE de audio EAR_VAE: https://huggingface.co/earlab/EAR_VAE
- vLLM-Omni: https://github.com/vllm-project/vllm-omni
- Receta de MAGI-2 en vLLM: https://recipes.vllm.ai/sand-ai/MAGI-2
- SGLang Diffusion: https://github.com/sgl-project/sglang
- Cuaderno de MAGI-2 en SGLang: https://docs.sglang.io/cookbook/diffusion/SandAI/MAGI-2

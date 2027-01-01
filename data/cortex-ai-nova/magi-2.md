# cortex-ai-nova/MAGI-2

## Resumen

MAGI-2 es un modelo de generacion conjunta de video y audio desarrollado por cortex-ai-nova (el codigo de inferencia se publica bajo la organizacion SandAI-org). Genera video e imagen en movimiento junto con su banda sonora en una sola pasada, a partir de un prompt de texto (T2V), de un prompt mas una imagen de primer fotograma (I2V) o de un prompt acompanado de imagenes, videos y audio de referencia (R2V). Resuelve el problema de producir piezas audiovisuales sincronizadas sin necesidad de encadenar un generador de video y otro de audio independientes.

El modelo tiene 482.259.460.480 parametros totales en una arquitectura de transformer de difusion con mezcla de expertos (MoE): 40 capas, tamano oculto de 6144 y 256 expertos por cabeza con 8 activos por token, lo que situa a unos 27B parametros activos por token. La salida se produce a 540p o 720p, a 25 o 12.5 fps, con audio estereo a 44.1 kHz y en 16 pasos de denoising sin classifier-free guidance. Es relevante porque unifica modalidades de video y audio en una unica secuencia temporal y porque su despliegue exige hardware de gama muy alta, lo que condiciona por completo su evaluacion practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con mezcla de expertos (MoE); 40 capas, tamano oculto 6144, capas 2 a 37 MoE con 256 expertos por cabeza y 8 activos por token, primeras 2 y ultimas 2 capas densas |
| Parametros totales | 482.259.460.480 (unos 482B) |
| Parametros activos | Aproximadamente 27B por token |
| Longitud de contexto | No disponible (los tokens de video, audio y texto comparten una unica secuencia sobre un eje temporal comun; no se especifica la longitud maxima) |
| Tipos de cuantizacion | bf16 como formato de referencia; vLLM-Omni soporta cuantizacion FP8/NVFP4 con offload por capas para GPUs de 80 GB o mas |
| Idiomas soportados | No disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (licencia propia, uso comercial sujeto a licencia escrita adicional) |
| Formato de pesos | safetensors (41 ficheros shard, `model.safetensors.index.json`), unos 965 GB en bf16 |

## Arquitectura y entrenamiento

MAGI-2 es un transformer de difusion de 40 capas con tamano oculto de 6144. Las capas 2 a 37 son capas de mezcla de expertos con 256 expertos por cabeza y 8 expertos activos por token; las dos primeras y las dos ultimas capas son densas. Sobre los 482B parametros totales, el enrutamiento MoE deja unos 27B parametros activos por token. La innovacion estructural mas destacable es que los tokens de video, audio y texto se colocan en una unica secuencia compartida sobre un eje temporal comun, de modo que la atencion puede modelar la sincronia entre pista visual y pista sonora dentro de la misma pasada de denoising. La muestrea se realiza en 16 pasos de denoising sin classifier-free guidance, y el modelo genera video y audio directamente a la resolucion y frecuencia finales (540p o 720p, 25 o 12.5 fps, audio estereo 44.1 kHz).

MAGI-2 no funciona aislado: requiere un codificador de texto (Qwen/Qwen3.5-27B, 56 GB), un VAE de video (Wan-AI/Wan2.2-TI2V-5B, fichero `Wan2.2_VAE.pth`, 2.8 GB) para codificar el primer fotograma y las referencias, un VAE de audio (earlab/EAR_VAE, fichero `ear_vae_44k.pyt`, 0.6 GB) y un decodificador de video propio (sand-ai/MAGI-2-TurboVAED, 0.4 GB, usado por defecto). Este repositorio incluye ademas `audio_latent_stats.safetensors`, con las estadisticas de normalizacion de los latentes de audio. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (T2V): video e imagen en movimiento con audio sincronizado en una sola pasada.
- Generacion a partir de imagen (I2V): se aporta una imagen de primer fotograma y un prompt, y el modelo produce la continuacion del video con su audio.
- Generacion con referencias (R2V): se aportan imagenes, videos y audio de referencia junto con el prompt para condicionar la generacion.
- Generacion de audio integrada: audio estereo a 44.1 kHz producido conjuntamente con el video, no en una etapa posterior.
- Resoluciones y frecuencias configurables: 540p o 720p, a 25 o 12.5 fps.
- Muestreo rapido: 16 pasos de denoising sin classifier-free guidance.
- Soporte de despliegue en servidor de alto rendimiento: vLLM-Omni y SGLang Diffusion ofrecen inferencia multi-GPU, en linea y offline, con cuantizacion FP8/NVFP4 y offload por capas para GPUs de 80 GB o mas.
- Compatibilidad de plataformas de aceleracion: vLLM-Omni documenta recetas para NVIDIA, AMD ROCm, Ascend NPU, Intel GPU y Moore Threads.
- No se documentan capacidades de tool calling, function calling, razonamiento agente ni modo think en la informacion disponible.
- No se documentan idiomas soportados para el condicionamiento por texto.

## Casos de uso

- Produccion de piezas audiovisuales para publicidad: a partir de un prompt de texto o de un storyboard con imagenes de referencia (R2V) se obtiene un plano de 540p o 720p con audio estereo ya sincronizado, evitando el trabajo de montaje y mezcla de dos generadores separados.
- Creacion de contenido para redes sociales: la salida a 12.5 fps y 540p con audio integrado cubre formatos cortos donde el coste de inferencia es el principal limitante; el uso queda restringido a fines no comerciales segun la licencia.
- Prototipado audiovisual en investigacion academica: la licencia permite investigacion no comercial, por lo que el modelo sirve para estudiar generacion conjunta de video y audio y para comparar la calidad de sincronia frente a pipelines en dos etapas.
- Continuacion de planos a partir de una imagen fija (I2V): dado un fotograma inicial y un prompt, el modelo anima la escena y anade el sonido coherente, util para demos y pruebas de concepto de continuidad visual.
- Remezcla condicionada con referencias (R2V): aportando videos y audio de referencia se puede guiar el estilo visual y sonoro de la salida, aplicable a exploracion creativa de estilo.
- Evaluacion de infraestructura de inferencia multimodelo: el modelo obliga a montar un stack de 8 GPUs con unos 240 GB cada una y componentes auxiliares (Qwen3.5-27B, VAEs, decodificador TurboVAED), por lo que sirve como caso de prueba de despliegues multi-GPU con vLLM-Omni o SGLang Diffusion, incluyendo cuantizacion FP8/NVFP4 y offload por capas.
- Generacion de efectos sonoros y bandas de sonido de prueba: el VAE de audio y la generacion conjunta permiten obtener audio estereo 44.1 kHz alineado temporalmente con eventos visuales descritos en el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia de referencia: 8 GPUs con aproximadamente 240 GB de memoria cada una. Cada GPU aloja unos 146 GB del transformer en bf16 y el pico de memoria ronda los 195 GB.
- GPUs de 80 GB o 141 GB no pueden alojar los pesos completos en bf16 (962 GB de transformer).
- Alternativa documentada para GPUs de 80 GB o mas: vLLM-Omni con cuantizacion FP8/NVFP4 y offload por capas.
- Imagenes Docker preconstruidas: `vllm/vllm-omni:magi-2` para vLLM-Omni y `lmsysorg/sglang:dev-magi2` para SGLang Diffusion.
- Componentes auxiliares y su peso: transformador 965 GB, decodificador de video TurboVAED 0.4 GB, codificador de texto Qwen3.5-27B 56 GB, VAE de video Wan2.2 2.8 GB, VAE de audio EAR_VAE 0.6 GB.
- No cabe en GPUs de consumo (RTX 4090, etc.) en su configuracion documentada; el propio model card descarta GPUs de 80 GB y 141 GB para los pesos en bf16.
- Lanzamiento en referencia: `torchrun --nproc_per_node=8 inference/pipeline/entry.py` con argumentos `--image`, `--prompt-file` y `--output`.
- Latencia y throughput estimados: no disponible (los benchmarks se remiten a las recetas de vLLM-Omni y al cookbook de SGLang, sin cifras en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 | 482B totales, aprox. 27B activos por token (MoE) | No disponible | Texto, imagen (I2V), referencias (R2V) -> video 540p/720p + audio 44.1 kHz | MAGI Model Community License v1.0 (comercial sujeta a licencia escrita) | Pesos en `cortex-ai-nova/MAGI-2` (965,1 GB); inferencia via vLLM-Omni y SGLang Diffusion |
| Wan2.2-TI2V-5B | 5B (se usa su VAE en MAGI-2) | No disponible en la informacion proporcionada | No disponible | No disponible | Utilizado como VAE de video por MAGI-2 |

No hay datos de benchmarks ni de otros modelos comparables en la informacion disponible, por lo que no se puede establecer una comparacion de rendimiento.

## Limitaciones y advertencias

- Requisitos de hardware extremos: 8 GPUs de unos 240 GB cada una para inferencia en bf16, con pico de unos 195 GB por GPU. No es desplegable en GPU de 80 GB sin cuantizacion y offload, ni en GPU de consumo.
- Licencia restrictiva: uso no comercial gratuito, pero cualquier uso comercial, incluida la evaluacion interna en una organizacion con animo de lucro y la oferta del modelo como servicio alojado, requiere licencia escrita adicional (contacto opensource@sand.ai).
- Prohibicion de entrenar otros modelos: MAGI-2 y sus salidas no pueden usarse para entrenar, ajustar o destilar otros modelos sin permiso escrito. Los fine-tunes, LoRA y cuantizaciones de MAGI-2 si se permiten para fines no comerciales.
- Redistribucion condicionada: hay que conservar LICENSE y NOTICE, marcar los ficheros modificados, nombrar las derivadas como basadas en MAGI y obligar a los receptores a las mismas restricciones.
- Politica de uso aceptable: toda utilizacion queda sujeta al anexo 1 de la licencia.
- Componentes con licencia de terceros: el codificador de texto Qwen3.5-27B, el VAE de Wan2.2 y el VAE de audio EAR_VAE no forman parte de este repositorio y se rigen por las licencias de sus autores.
- Idiomas soportados no documentados, lo que impide garantizar calidad de condicionamiento por texto en castellano.
- No se han publicado datos sobre sesgos, composicion del dataset de entrenamiento ni evaluacion de alucinacion visual o sonora.
- El repositorio presenta 0 descargas y 0 altas de la comunidad en la informacion proporcionada, sin resultados de benchmarks publicados, por lo que no existe validacion externa independiente disponible.
- La generacion con 16 pasos sin classifier-free guidance reduce el coste de muestreo, pero no se documentan metricas de calidad objetiva que lo respalden.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cortex-ai-nova/MAGI-2
- Codigo de inferencia: https://github.com/SandAI-org/MAGI-2
- Decodificador de video TurboVAED: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- Codificador de texto Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- VAE de video Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- VAE de audio EAR_VAE: https://huggingface.co/earlab/EAR_VAE
- vLLM-Omni: https://github.com/vllm-project/vllm-omni
- Receta de MAGI-2 en vLLM: https://recipes.vllm.ai/sand-ai/MAGI-2
- SGLang Diffusion: https://github.com/sgl-project/sglang
- Cookbook de MAGI-2 en SGLang: https://docs.sglang.io/cookbook/diffusion/SandAI/MAGI-2

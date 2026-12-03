# Deno2026/MiniMax-H3-DenoMix

## Resumen

MiniMax-H3-DenoMix es un modelo de difusion para generacion de video a partir de referencias (reference-to-video, R2V), derivado de los pesos originales de MiniMax H3. Lo publica el usuario Deno2026 y se construye fusionando el fine-tune Singularity de WarmBloodAban con pesos adicionales en un unico archivo. No es un modelo entrenado desde cero, sino un merge orientado a producir un checkpoint practico para flujos de trabajo en ComfyUI.

El resultado es un modelo de difusion podado y cuantizado a INT8 en formato ConvRot, empaquetado en un solo archivo safetensors de unos 21 GB. Esta pensado para sustituir al modelo de difusion R2V original de MiniMax H3 dentro de un workflow ya existente, manteniendo el mismo text encoder y los mismos VAE. La motivacion principal es reducir los requisitos de VRAM sin rehacer el pipeline.

Su relevancia actual radica en que permite ejecutar generacion de video R2V en GPU de consumo: el autor documenta un flujo probado en una RTX 4060 Ti de 16 GB con 32 GB de RAM de sistema, generando clips de 15 segundos a 24 fps mediante muestreo por teselas y escalado latente. La licencia es la MiniMax H3 Community License Agreement, no una licencia de codigo abierto permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (reference-to-video) derivado de MiniMax H3; formato podado INT8 ConvRot |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (formato ConvRot, podado); un unico archivo |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (license: other) |
| Formato de pesos | safetensors (diffusion-single-file); archivo `MiniMax-H3_DenoMix_ref2va_pruned_int8_v3.safetensors` de 20.967.647.432 bytes |

## Arquitectura y entrenamiento

El modelo es un checkpoint de difusion para generacion de video condicionada por referencia e imagen/texto, construido sobre los pesos R2V de MiniMax H3. No se trata de un entrenamiento nuevo: el autor indica que se ha afinado mediante la fusion (merge) del fine-tune Singularity, publicado por WarmBloodAban bajo Apache-2.0, junto con algunos pesos adicionales, todo consolidado en un unico archivo. La relacion declarada con los modelos base es `merge`.

La innovacion tecnica principal es la poda y cuantizacion a INT8 en formato ConvRot, que reduce el peso del checkpoint a aproximadamente 21 GB y permite cargarlo en GPUs de consumo. El modelo se distribuye como archivo unico para la libreria `diffusion-single-file` y se integra en ComfyUI sustituyendo al modelo de difusion R2V original en el nodo `UNETLoader`, sin cambiar text encoder ni VAE. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que el autor no la publica.

## Capacidades

- Generacion de video a partir de referencias (reference-to-video, R2V) e imagen-texto-a-video, segun el pipeline declarado `image-text-to-video`.
- Generacion de clips de 15 segundos a 24 fps, segun el flujo de trabajo documentado por el autor.
- Generacion a 960x544 con escalado latente x2 en una pasada y refinado final por teselas a 1920x1088.
- Compatibilidad con LoRAs de aceleracion: Pika LoRA (6 pasos), Alibaba turbo LoRA (8 pasos) y DMD turbo LoRA con refiner de NVIDIA (extraccion ligera de Kijai).
- Integracion con ComfyUI mediante el nodo `UNETLoader` y workflows en formato JSON arrastrables al lienzo.
- Muestreo por teselas (DENO Tiled Sampler) para completar el ultimo paso DMD tesela a tesela.
- Escalado latente 2D mediante LBH H3 Latent Upscaler.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Prototipado de video generativo en GPU de consumo: el checkpoint INT8 permite ejecutar R2V en una RTX 4060 Ti de 16 GB, lo que facilita iterar sobre prompts y referencias sin acceso a hardware de datacenter.
- Produccion de clips cortos para redes sociales: el flujo documentado genera 15 segundos a 24 fps en 960x544 y escala a 1920x1088, adecuado para contenido vertical u horizontal de formato corto.
- Animacion de personajes a partir de una imagen de referencia: al ser un modelo R2V, la identidad visual de la referencia se mantiene a lo largo del clip, util para avatares o storyboards.
- Iteracion rapida con LoRAs de pocos pasos: el uso de Pika LoRA a 6 pasos o turbo LoRA a 8 pasos reduce el coste por generacion en fases de exploracion creativa.
- Refinado por teselas de alta resolucion: el DENO Tiled Sampler permite completar el ultimo paso DMD a 1920x1088 con VRAM limitada, util para entregables de mayor calidad sin reentrenar.
- Integracion en pipelines de ComfyUI existentes: al sustituir solo el modelo de difusion, los equipos que ya tienen un workflow MiniMax H3 R2V pueden adoptarlo sin rehacer el grafo.
- Experimentacion con merges de fine-tunes: sirve como ejemplo practico de fusion de pesos y cuantizacion para investigadores que estudian la consolidacion de adaptaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta una prueba cualitativa: un clip de 15 segundos a 24 fps generado en una RTX 4060 Ti de 16 GB con 32 GB de RAM de sistema, usando el workflow de muestreo por teselas.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa unos 21 GB en INT8, pero el flujo documentado funciona en 16 GB de VRAM gracias al muestreo por teselas y al escalado latente.
- GPU probada: RTX 4060 Ti de 16 GB con 32 GB de RAM de sistema.
- GPU recomendadas: no hay una lista oficial; por el perfil de memoria, GPUs de 16 GB o mas son el objetivo, y GPUs de 24 GB o superiores (RTX 4090, A100, H100) deberian permitir flujos sin teselado, aunque esto no esta confirmado por el autor.
- Cabe en GPU de consumo: si, al menos en RTX 4060 Ti 16 GB con el workflow teselado.
- Opciones de despliegue: ComfyUI con soporte para el formato pruned INT8 (ConvRot); requiere DENO Custom Nodes v0.7.126 o superior y LBH H3 Latent Upscaler (commit `f34cadb` o superior). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de video.
- Latencia y throughput: no disponibles de forma numerica; solo se indica que el flujo produce 15 segundos a 24 fps en el hardware citado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-DenoMix | Difusion R2V, merge INT8 | no disponible | no disponible | MiniMax H3 Community License | Hugging Face, 134.545 descargas |
| MiniMaxAI/MiniMax-H3 | Difusion R2V base | no disponible | no disponible | MiniMax H3 Community License | Hugging Face (modelo base) |
| WarmBloodAban/Minimax-h3_Singularity | Fine-tune de MiniMax H3 | no disponible | no disponible | Apache-2.0 | Hugging Face (fusionado en DenoMix) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un merge de pesos, no un modelo entrenado de forma independiente; su calidad depende de los checkpoints de origen y del proceso de fusion, que no esta documentado en detalle.
- La licencia es la MiniMax H3 Community License Agreement, no una licencia de codigo abierto permisiva; el uso comercial esta sujeto a los terminos de dicho acuerdo y debe revisarse antes de produccion.
- El workflow incluido tiene licencia GPL-3.0-only, mientras que los modelos y nodos personalizados que carga conservan sus propias licencias, lo que puede complicar la distribucion de pipelines.
- Requiere una version de ComfyUI compatible con el formato pruned INT8 (ConvRot) y versiones minimas concretas de nodos personalizados; versiones antiguas no cargaran el modelo.
- El flujo probado depende de teselado y escalado latente para caber en 16 GB, lo que puede introducir artefactos en las uniones entre teselas.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion; al ser un modelo de video, el riesgo principal es la inconsistencia temporal y la deriva de identidad respecto a la referencia.
- No se publican benchmarks objetivos, por lo que las afirmaciones de calidad son cualitativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Deno2026/MiniMax-H3-DenoMix
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Fine-tune Singularity: https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity
- Nodos personalizados DENO: https://github.com/Deno2026/comfyui-deno-custom-nodes
- LBH H3 Latent Upscaler: https://github.com/LBH-123-AI/Comfyui_Minimax_h3_latent_Upscaler

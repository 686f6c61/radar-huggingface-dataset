# FastVideo/FastVideo-FastH3-Trim-Comfy

## Resumen

FastVideo-FastH3-Trim-Comfy es un paquete de pesos en formato single-file para ComfyUI derivado de FastVideo-FastH3-Trim-8-Step, que a su vez es un ajuste fino del modelo base MiniMaxAI/MiniMax-H3. Se trata de un modelo de difusion para generacion conjunta de video y audio a partir de texto, distribuido como archivos `.safetensors` listos para cargar en el nodo `UNETLoader` de ComfyUI 0.36.0 o superior.

La variante "Trim" es un modelo experimental podado: reduce el backbone de 50 a 42 bloques transformer e incorpora un condicionamiento de timestep de rango 16, con muestreo en 8 pasos. Segun el autor, el resultado es 4,2 veces mas pequeno que el H3 base y mas rapido que FastH3 V2, manteniendo la generacion nativa de audio sincronizado con el video.

Su relevancia practica reside en que ofrece cuatro formatos de cuantizacion (NVFP4, FP8, INT8 convrot y BF16) que cubren desde GPUs Blackwell de consumo hasta servidores de referencia, y en que el repo acumula mas de 30.000 descargas, lo que indica adopcion activa en flujos de trabajo de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (backbone transformer con condicionamiento de timestep) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, FP8, INT8 convrot, BF16 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (licencia "other") |
| Formato de pesos | safetensors (diffusion-single-file) |

Datos adicionales del paquete:

| Elemento | Valor |
|---|---|
| Bloques transformer | 42 (frente a 50 del H3 base) |
| Rank de condicionamiento de timestep | 16 |
| Pasos de muestreo | 8 |
| Tamano del repo | 190,9 GB |
| Descargas | 30.423 |
| Likes | 43 |
| Modelo base | MiniMaxAI/MiniMax-H3, FastVideo/FastVideo-FastH3-Trim-8-Step |
| Fecha de creacion | 2026-10-06 |
| Ultima actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

El modelo es un modelo de difusion para generacion de video con audio nativo, construido sobre el backbone de MiniMax-H3 y ajustado en dos etapas: primero como FastH3-Trim-8-Step y despues reempaquetado en archivos unicos para ComfyUI. La innovacion principal es la poda estructural: se eliminan 8 de los 50 bloques transformer y se sustituye el condicionamiento de timestep por una proyeccion de rango 16, lo que reduce el coste computacional y el tamano del checkpoint en un factor de 4,2 respecto al H3 base.

El muestreo esta configurado para 8 pasos con el sampler `res_multistep`, schedule `simple` y el nodo `MiniMaxH3SigmaShift` con valor 10 para video y 3 para audio. El pipeline completo requiere, ademas del UNET de difusion, un text encoder basado en Qwen3-VL de 32.000 millones de parametros (disponible en BF16, INT8 convrot y NVFP4 AWQ) y dos VAE separados, uno de video (FP16 o INT8 convrot) y otro de audio (FP32).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO en la model card proporcionada.

## Capacidades

- Generacion de video a partir de texto (T2V) con audio nativo sincronizado.
- Generacion de video a partir de imagen (I2V) segun la referencia del nodo ComfyUI-Nuva, que menciona soporte T2V, I2V y Ref2V multimodal.
- Generacion multimodal con referencia (Ref2V) segun la documentacion del nodo de terceros citado en la model card.
- Condicionamiento mediante text encoder Qwen3-VL de 32B, lo que aporta comprension visual y textual en la codificacion de prompts.
- Inferencia en 8 pasos, orientada a reducir latencia frente a configuraciones de mas pasos.
- Integracion nativa con ComfyUI mediante el nodo `UNETLoader` y plantilla dedicada "FastVideo FastH3: Text to Video".
- Despliegue remoto mediante el nodo ComfyUI-Nuva y API alojada de NuvaLab (no forma parte del modelo, es un servicio de terceros).

## Casos de uso

- Generacion de clips publicitarios cortos: el modelo produce video con audio sincronizado en 8 pasos, lo que permite iterar rapidamente sobre prompts y variaciones creativas dentro de ComfyUI sin salir del grafo.
- Prototipado de storyboards animados: a partir de una descripcion textual o una imagen de referencia (I2V/Ref2V), el modelo genera planos de prueba con audio ambiente para validar una secuencia antes de producirla en alta calidad.
- Creacion de contenido para redes sociales: la variante NVFP4 de 11,9 GB cabe en GPUs Blackwell de consumo (RTX 50), lo que habilita generar clips con audio en equipos de creador sin infraestructura de servidor.
- Postproduccion y doblaje asistido: el VAE de audio separado y el condicionamiento multimodal permiten generar pistas de audio junto al video, utiles para maquetas de locucion o efectos.
- Investigacion en modelos de difusion de video: la disponibilidad de pesos en BF16 de referencia (37,5 GB) y de formatos cuantizados facilita reproducir experimentos de poda y comparar calidad entre cuantizaciones.
- Automatizacion de pipelines de video en produccion: mediante la API alojada de NuvaLab y el nodo ComfyUI-Nuva se puede invocar la generacion sin VRAM local, integrándola en flujos batch o agentes que generen clips bajo demanda.
- Evaluacion de tecnicas de cuantizacion (NVFP4, FP8, INT8 convrot) sobre un mismo modelo base, comparando fidelidad visual y de audio frente al BF16 de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el UNET de difusion segun formato: NVFP4 11,9 GB, FP8 19,7 GB, INT8 convrot 18,9 GB, BF16 37,5 GB. A esto hay que sumar el text encoder Qwen3-VL de 32B (BF16, INT8 convrot o NVFP4 AWQ) y los VAE de video y audio, por lo que el consumo total supera ampliamente el tamano del UNET.
- GPU recomendadas por formato segun el autor: NVFP4 para NVIDIA Blackwell (RTX 50, RTX PRO 6000, DGX Spark); FP8 para NVIDIA Ada y posteriores (RTX 40); INT8 convrot para cualquier GPU NVIDIA reciente; BF16 como referencia de calidad o para conversion.
- Cabe en GPU de consumo: si, en la variante NVFP4 sobre RTX 50 y en la variante FP8 sobre RTX 40, siempre que se anada la VRAM del text encoder y los VAE o se descarguen a otro dispositivo.
- Opciones de despliegue: ComfyUI 0.36.0 o superior con la plantilla "FastVideo FastH3: Text to Video"; nodo ComfyUI-Nuva para ejecucion remota; API alojada de NuvaLab. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de este tipo.
- Latencia y throughput estimados: no disponibles. El autor solo indica que es mas rapido que FastH3 V2 y que muestrea en 8 pasos.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastVideo-FastH3-Trim-Comfy | 42 bloques, repo de 190,9 GB, UNET de 11,9 a 37,5 GB | no disponible | 8 pasos, 4,2x menor que H3 base | minimax-h3-community-license-agreement | Hugging Face, ComfyUI |
| MiniMaxAI/MiniMax-H3 (base) | 50 bloques, mayor tamano | no disponible | referencia de calidad | minimax-h3-community-license-agreement | Hugging Face |
| FastVideo/FastVideo-FastH3-Trim-8-Step | misma arquitectura podada, sin reempaquetar para ComfyUI | no disponible | mas lento que Trim-Comfy segun el autor | minimax-h3-community-license-agreement | Hugging Face |
| FastH3 V2 | no disponible | no disponible | mas lento que Trim segun el autor | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar calidad objetiva entre estas variantes.

## Limitaciones y advertencias

- Modelo experimental y podado: la reduccion de 50 a 42 bloques y el condicionamiento de timestep de rango 16 pueden degradar la fidelidad respecto al H3 base; el autor no publica metricas de calidad.
- Licencia "minimax-h3-community-license-agreement": es una licencia comunitaria con condiciones especificas; debe revisarse el texto completo antes de cualquier uso comercial.
- Requiere un ecosistema completo (text encoder Qwen3-VL 32B, VAE de video y VAE de audio) ademas del UNET; el repo de 190,9 GB refleja esa dependencia y no es un modelo autonomo.
- Dependencia de ComfyUI 0.36.0 o superior y de ajustes de sampler concretos (8 pasos, `res_multistep`, `simple`, `MiniMaxH3SigmaShift` 10/3); cambiar estos parametros puede producir resultados degradados.
- Los formatos cuantizados (NVFP4, FP8, INT8 convrot) estan atados a generaciones concretas de GPU NVIDIA; no hay soporte documentado para AMD, Apple Silicon ni CPU.
- No se documentan sesgos, idiomas soportados ni riesgo de alucinacion visual; al ser un modelo de difusion, la "alucinacion" se manifiesta como artefactos o incoherencias en video y audio.
- La mencion al nodo ComfyUI-Nuva y a la API de NuvaLab es contenido promocional de terceros incluido en la model card; no forma parte del modelo ni esta avalado por el autor del checkpoint.
- No hay informacion sobre limites de duracion, resolucion o relacion de aspecto de los clips generados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FastVideo/FastVideo-FastH3-Trim-Comfy
- Modelo base de la poda: https://huggingface.co/FastVideo/FastVideo-FastH3-Trim-8-Step
- Modelo original: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Nodo ComfyUI-Nuva (terceros): https://github.com/Nuva-Lab/ComfyUI-Nuva
- Servicio NuvaLab (terceros): https://nuvalab.ai
- Panel de claves NuvaLab (terceros): https://platform.nuvalab.ai/dashboard/keys

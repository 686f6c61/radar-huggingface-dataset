# chatrlabs/ChatrXL-Uncensored

## Resumen

ChatrXL Uncensored es un modelo de difusion text-to-image de la familia SDXL/Pony desarrollado por ChatR Labs (chatrlabs), publicado en Hugging Face el 25 de noviembre de 2026. El modelo se distribuye como dos checkpoints completos en FP16 de 6,94 GB cada uno: una build de calidad orientada a 20 pasos de muestreo y una build acelerada DMD2 orientada a 8 pasos, ambas con el VAE y los dos text encoders incluidos en un unico archivo safetensors autocontenido.

El proposito del modelo es la generacion de imagenes local sin filtro de prompts ni safety checker en la salida, dirigida a creadores que necesitan control total sobre la generacion en su propio hardware. La linea base es la familia Pony/SDXL, por lo que hereda el prefijo de puntuacion `score_9, score_8_up, score_7_up` en los prompts y la compatibilidad con embeddings y LoRAs de ese ecosistema. La build DMD2 emplea destilacion DMD2 con sampler LCM para reducir el coste de inferencia, mientras que la build de calidad sigue un flujo estandar de 20 pasos con sampler euler_a.

El modelo acumula 69.428 descargas y 14 likes en el momento de redactar esta ficha, con el repositorio ocupando 13,9 GB en total (incluyendo workflows, embeddings y sumas de verificacion). No se publican datos de idiomas soportados ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (familia Stable Diffusion XL / Pony), UNet + VAE + dos text encoders |
| Parametros totales | no disponible (tamano de checkpoint 6,94 GB en FP16 por build; parametros exactos no publicados) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; longitud de prompt no especificada) |
| Tipos de cuantizacion | FP16 en los checkpoints oficiales; no se publican builds GGUF, NF4 ni FP8 |
| Idiomas soportados | no disponibles (prompts en texto, sin lista oficial de idiomas) |
| Licencia | chatrlabs-model-license-1.0 (licencia propia, `license: other`) |
| Formato de pesos | safetensors (un unico archivo autocontenido por build) |

Detalles adicionales de los artefactos:

| Archivo | Build | Pasos | CFG | Sampler | Tamano |
|---|---|---:|---:|---|---:|
| `chatrxl-uncensored-fp16.safetensors` | Calidad (linea v3.3) | 20 | 5.0 | `euler_a` | 6,94 GB |
| `chatrxl-uncensored-dmd2-fp16.safetensors` | DMD2 rapida (linea v3.2 DMD2) | 8 | 1.1 | `LCM` | 6,94 GB |

## Arquitectura y entrenamiento

La arquitectura es la de un modelo de difusion latente de la familia SDXL/Pony: un UNet que opera sobre el espacio latente del VAE, condicionado por dos text encoders (el par habitual de SDXL) y decodificado por el VAE incluido en el propio checkpoint. El repo etiqueta explicitamente el modelo como `stable-diffusion-xl`, `stable-diffusion`, `sdxl` y `pony`, lo que confirma la linea base y el esquema de prompting por puntuacion (score tags) caracteristico de Pony. Los checkpoints se publican como archivos completos que incluyen VAE y text encoders, por lo que no requieren descargar un modelo base por separado.

La build de calidad corresponde a la linea v3.3 y se usa con 20 pasos, CFG 5.0 y sampler euler_a. La build rapida se basa en la linea v3.2 DMD2: es una build acelerada por destilacion DMD2, no una destilacion de la build v3.3 de calidad, y el autor advierte de diferencias pequenas de composicion entre ambas. Emplea 8 pasos, CFG 1.1 y sampler LCM. No se publican en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste con RLHF/DPO o similares, lo cual es esperable en un modelo de difusion pero se indica como no disponible. Tampoco se documentan innovaciones tecnicas adicionales mas alla del uso de DMD2 y LCM para aceleracion.

## Capacidades

- Generacion de imagenes text-to-image en resoluciones 768x1152, 832x1216 y 1024x1024.
- Prompting con prefijo de puntuacion estilo Pony (`score_9, score_8_up, score_7_up`) para controlar la calidad percibida de la salida.
- Uso de embeddings propios incluidos en el repo: `ChatrXL_General_Positives_V1_PRO` como embedding positivo y `ChatrXL_Anatomy_Negatives_V1_PRO` como prompt negativo.
- Compatibilidad con IP-Adapter en modo opcional, con escala recomendada de 0.1; el modelo funciona sin el.
- Modo de pocos pasos (few-step) mediante la build DMD2 con sampler LCM a 8 pasos.
- Ajuste de estilo mediante CFG: valores bajos (en torno a 4) producen resultados mas suaves y fotograficos, valores altos (en torno a 6) aumentan contraste y saturacion.
- Sin filtro de prompts ni safety checker de salida por defecto.
- Carga directa en ComfyUI y en Diffusers; el repo incluye workflows en formato UI y API.
- Capacidad de actuacion como base para el ecosistema de LoRAs y embeddings de la familia SDXL/Pony.
- No se documentan capacidades de imagen a imagen, inpainting, vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Ilustracion de personajes para proyectos creativos personales: el modelo esta ajustado con el esquema de score tags de Pony y permite describir atributos de personaje y estilo de forma granular, lo que encaja con flujos de trabajo de ilustracion por lotes en local.
- Generacion de arte conceptual con control estricto de prompts: al no aplicar filtro de prompts ni safety checker, es adecuado para equipos que ya disponen de sus propias politicas de moderacion y necesitan que el modelo no bloquee consultas legitimas.
- Iteracion rapida de ideas en ComfyUI: la build DMD2 con 8 pasos y CFG 1.1 reduce el tiempo por imagen, util para explorar variaciones de composicion antes de lanzar la build de calidad a 20 pasos.
- Integracion como backend de generacion en aplicaciones de terceros: los checkpoints son archivos unicos safetensors con VAE y text encoders incluidos, lo que simplifica el despliegue en Diffusers o ComfyUI sin gestionar dependencias de un modelo base externo.
- Produccion por lotes con requisitos de rendimiento: la build DMD2 permite aumentar el throughput por GPU al reducir a 8 el numero de pasos, adecuada para pipelines que necesitan muchas imagenes por hora con un compromiso de calidad controlado.
- Generacion de imagenes a partir de prompts redactados o expandidos por un LLM local: el autor publica modelos LLM GGUF (Qwen4-35B-A3B Uncensored y Muse-Glimmer-1.5-30B Uncensored) pensados precisamente como redactores de prompts para este modelo.
- Prototipado de LoRAs y embeddings: al ser una base compatible con el ecosistema SDXL/Pony, sirve como punto de partida para entrenar adaptadores propios en flujos de trabajo de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no proporciona metricas objetivas (FID, CLIP score, HPSv2 ni comparativas cuantitativas con otros modelos) en la model card ni en los metadatos. Los unicos datos de rendimiento disponibles son operativos: 20 pasos con CFG 5.0 y euler_a para la build de calidad, y 8 pasos con CFG 1.1 y LCM para la build DMD2.

## Requisitos de hardware

- VRAM estimada: cada checkpoint pesa 6,94 GB en FP16, por lo que la inferencia requiere cargar ese tamano mas los buffers de activacion. Con pesos FP16 se situa en torno a 8-12 GB de VRAM efectiva; con cuantizaciones no oficiales (por ejemplo FP8 o 8 bits) podria reducirse a la mitad, aunque el autor no publica builds cuantificadas.
- GPU recomendadas: tarjetas de gama alta de consumo como RTX 4090 (24 GB) ejecutan el modelo con holgura; tarjetas de 12-16 GB como RTX 3060 12 GB, RTX 4070 Ti o RTX 4080 manejan la build completa en FP16 con resolucion 1024x1024.
- Caben en GPU de consumo: si, en GPUs con 12 GB o mas de VRAM. En tarjetas de 8 GB sera necesario offload de componentes o cuantizacion no oficial.
- GPU de datacenter: A100, H100 y L40S son opciones sobredimensionadas para un modelo de este tamano, pero utiles para servido de alta concurrencia o entrenamiento de LoRAs.
- Opciones de despliegue: ComfyUI (con workflows incluidos en el repo), Diffusers, y cualquier runtime compatible con SDXL (por ejemplo la parrilla de backends de ComfyUI o interfaces que acepten safetensors SDXL). No se documenta soporte especifico de vLLM, TGI ni llama.cpp, que no aplican a un modelo de difusion.
- Latencia y throughput: el autor no publica cifras de latencia ni de imagenes por segundo. Como referencia estructural, la build DMD2 de 8 pasos reduce a menos de la mitad el numero de evaluaciones del UNet frente a la build de calidad de 20 pasos, con el consiguiente ahorro proporcional de tiempo por imagen.
- IP-Adapter es opcional y anade un pequeno coste de VRAM adicional cuando se activa a escala 0.1.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ChatrXL Uncensored | SDXL/Pony few-step, text-to-image | no disponible (checkpoint 6,94 GB FP16) | 768x1152, 832x1216, 1024x1024 | No publicado | chatrlabs-model-license-1.0 (otros) | Hugging Face, ComfyUI, Diffusers |
| Stable Diffusion XL 1.0 (Stability AI) | SDXL text-to-image | no disponible en la informacion | 1024x1024 y variantes | No disponible en la informacion | CreativeML OpenRAIL++-M | Widely available |
| Pony Diffusion V6 XL | SDXL/Pony text-to-image | no disponible en la informacion | Resoluciones SDXL | No disponible en la informacion | Licencia Pony (uso restringido) | Hugging Face / Civitai |
| Builds LLM de ChatR Labs (Qwen4-35B-A3B, Muse-Glimmer-1.5-30B) | LLM GGUF para redaccion de prompts | 35B (MoE) y 30B | 36,0 GB y 16,9 GB en Q4_K_M | No disponible en la informacion | No disponible | Hugging Face |

Nota: los datos de los modelos comparables no aparecen en la informacion proporcionada y se reflectan como no disponibles; la tabla muestra la categoria y los atributos verificables. No se han publicado comparativas cuantitativas del rendimiento de ChatrXL Uncensored frente a alternativas.

## Limitaciones y advertencias

- Contenido no apto para todos los publicos: el modelo se etiqueta como `not-for-all-audiences` y se distribuye sin filtro de prompts ni safety checker, por lo que es responsabilidad del usuario aplicar sus propios controles de moderacion y cumplir la normativa aplicable.
- Alucinacion y errores visuales: como todo modelo de difusion, puede producir anatomia incorrecta, manos deformes, texto ilegible y composiciones incoherentes; el autor incluye un embedding negativo anatomico especifico para mitigarlo.
- Licencia no estandar: `chatrlabs-model-license-1.0` es una licencia propia con `license: other`. No se detallan en la informacion disponible las restricciones concretas de uso comercial, redistribucion ni atribucion, por lo que hay que revisar el archivo LICENSE del repositorio antes de usar el modelo en produccion.
- Idiomas no documentados: no se especifica la lista de idiomas soportados para los prompts; los prefijos de puntuacion estilo Pony estan en ingles y no se garantiza el mismo comportamiento con prompts en castellano.
- Diferencias entre builds: la build DMD2 parte de la linea v3.2 y no es una destilacion de la build v3.3 de calidad, por lo que aparecen diferencias pequenas de composicion; no son intercambiables sin validacion propia.
- Configuracion sensible: el modelo espera settings concretos (prefijo de score, dos embeddings propios, pasos y CFG especificos). Usar otra configuracion degrada la calidad de forma no documentada.
- Sin builds cuantificadas oficiales: solo existe FP16; en hardware con menos de 12 GB de VRAM habra que recurrir a offload o a conversiones no soportadas por el autor.
- Sin datos de benchmarks ni de evaluacion de sesgos: no hay metricas publicadas que permitan comparar objetivamente la calidad ni conocer sesgos sistematicos del dataset de entrenamiento.
- Tamanos de repo y modelo: el repositorio completo ocupa 13,9 GB y cada checkpoint 6,94 GB; es necesario prever el almacenamiento antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chatrlabs/ChatrXL-Uncensored
- Playground: https://thechatr.ai/playground
- Build de calidad (20 pasos): https://huggingface.co/chatrlabs/ChatrXL-Uncensored/resolve/main/chatrxl-uncensored-fp16.safetensors?download=true
- Build DMD2 (8 pasos): https://huggingface.co/chatrlabs/ChatrXL-Uncensored/resolve/main/chatrxl-uncensored-dmd2-fp16.safetensors?download=true
- Integridad de archivos (SHA256SUMS): https://huggingface.co/chatrlabs/ChatrXL-Uncensored/blob/main/SHA256SUMS
- Repositorio GitHub con codigo y workflows: https://github.com/chatrlabs/ChatrXL-Uncensored
- LLM Qwen4-35B-A3B Uncensored GGUF: https://huggingface.co/chatrlabs/Qwen4-35B-A3B-Uncensored-GGUF
- LLM Muse-Glimmer-1.5-30B Uncensored GGUF: https://huggingface.co/chatrlabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Licencia: https://huggingface.co/chatrlabs/ChatrXL-Uncensored/blob/main/LICENSE

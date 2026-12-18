# FastVideo/FastVideo-FastH3-Comfy

## Resumen

FastVideo-FastH3-Comfy es un repositorio de empaquetado de pesos (repackaging) para ComfyUI del modelo de generacion de video MiniMax-H3, adaptado por FastVideo. No es un modelo entrenado desde cero: redistribuye los ficheros de un modelo base de MiniMax (MiniMaxAI/MiniMax-H3) en un formato de fichero unico compatible con el cargador de difusion de ComfyUI, junto con los codificadores de texto y los VAE necesarios para ejecutar el pipeline completo.

La relevancia practica del repositorio es de infraestructura: evita al usuario tener que convertir o trocear pesos originales, ofreciendo variantes en bf16, int8 y fp16/fp32 listas para colocar en las carpetas de ComfyUI. El repo ocupa 239,3 GB y acumula 537.239 descargas, lo que indica un uso extendido entre la comunidad de generacion de video local.

Al tratarse de un repackaging, la arquitectura subyacente, los datos de entrenamiento y las capacidades reales corresponden al modelo base MiniMax-H3, no a este repositorio. Esta ficha documenta lo que el repositorio declara explicitamente y marca como no disponible todo lo que no aparece en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card (modelo de difusion para video, segun la libreria `diffusion-single-file` y los ficheros de VAE y codificador de texto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, int8 (variante `int8_convrot`), fp16, fp32, nvfp4_awq (solo en el codificador de texto) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (enlazada en el repo base MiniMaxAI/MiniMax-H3) |
| Formato de pesos | safetensors (ficheros unicos para ComfyUI) |
| Tamano del repositorio | 239,3 GB |
| Libreria | diffusion-single-file |
| Modelo base | MiniMaxAI/MiniMax-H3 |
| Descargas | 537.239 |
| Likes | 176 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Por los ficheros distribuidos se deduce que el pipeline consta de tres componentes separados: un modelo de difusion (`fastvideo_fasth3_8step_v2_pruned_bf16.safetensors` o su variante `int8_convrot`), un codificador de texto basado en Qwen3-VL de 32B (`qwen3vl_32b_minimax_h3_*`) y dos VAE, uno de audio (`minimax_h3_audio_vae_fp32.safetensors`) y otro de video (`minimax_h3_video_vae_fp16.safetensors` o `int8_convrot`). El nombre del fichero de difusion indica un esquema de muestreo en 8 pasos (`8step_v2`) y pesos podados (`pruned`), es decir, una destilacion para reducir el numero de pasos de inferencia.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas. La existencia de un VAE de audio y de un codificador de texto multimodal (Qwen3-VL) sugiere generacion conjunta de video y audio y condicionamiento multimodal, pero la model card no lo detalla. Tampoco se documenta el proceso de destilacion que produce la variante de 8 pasos.

## Capacidades

- Generacion de video a partir de texto (T2V), segun la referencia al nodo ComfyUI-Nuva que menciona T2V.
- Generacion de video a partir de imagen (I2V), segun la misma referencia.
- Condicionamiento multimodal con referencias (Ref2V) con audio nativo, segun la referencia al nodo ComfyUI-Nuva.
- Generacion de audio asociada al video: el pipeline incluye un VAE de audio dedicado (`minimax_h3_audio_vae_fp32.safetensors`).
- Codificacion de texto y vision mediante Qwen3-VL de 32B, lo que implica capacidad de procesar entradas visuales y textuales en el condicionamiento.
- Inferencia en 8 pasos con pesos podados, orientada a reducir el coste computacional por generacion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue explicito.

## Casos de uso

- Generacion de video local en ComfyUI: el usuario descarga los safetensors y los coloca en `models/diffusion_models`, `models/text_encoders` y `models/vae`; el pipeline queda operativo sin conversion previa de pesos, que es el proposito declarado del repositorio.
- Prototipado de video a partir de texto (T2V): util para equipos que quieren evaluar MiniMax-H3 en su propio flujo de trabajo antes de comprometerse con una integracion en produccion.
- Video a partir de imagen (I2V) para marketing y contenidos: la variante I2V permite animar una imagen fija, un caso habitual en piezas cortas para redes.
- Generacion con referencias multimodales (Ref2V) y audio nativo: adecuada para crear clips con una referencia visual concreta y pista de audio generada en el mismo pipeline.
- Despliegue sin GPU local mediante API alojada: la model card apunta a un nodo ComfyUI-Nuva y a una API de NuvaLab para ejecutar el modelo a precision completa sin limites de VRAM local, util para equipos sin hardware dedicado.
- Flujos de trabajo por lotes: la mencion a un descuento del 50 % en la API batch de NuvaLab indica un caso de uso de generacion masiva de clips fuera de linea.
- Evaluacion comparativa de cuantizaciones: el repo ofrece bf16, int8 y nvfp4_awq para el codificador de texto, lo que permite medir el impacto de la cuantizacion en calidad y velocidad dentro de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el repo completo ocupa 239,3 GB y el codificador de texto es un Qwen3-VL de 32B, por lo que la ejecucion local a precision completa (bf16) requiere hardware de clase servidor; las variantes int8 y nvfp4_awq reducen el requisito del codificador de texto.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card sugiere que la ejecucion a precision completa sin limites de VRAM local se realice mediante la API alojada de NuvaLab.
- GPU de consumo: no se confirma que el pipeline completo quepa en GPU de consumo; la existencia de variantes int8 y nvfp4_awq apunta a intentos de reducir el consumo, pero no hay cifras publicadas.
- Opciones de despliegue: ComfyUI (formato nativo del repo), nodo `comfyui-nuva` para ejecucion remota, y API alojada de NuvaLab.
- Latencia y throughput: no disponibles. El nombre `8step_v2` indica 8 pasos de muestreo, pero no se publican tiempos por generacion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de MiniMax-H3 ni de alternativas en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FastVideo-FastH3-Comfy | no disponible | no disponible | minimax-h3-community-license-agreement | Hugging Face, ComfyUI, API NuvaLab |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no disponible | minimax-h3-community-license-agreement | Hugging Face |
| FastVideo/FastVideo-FastH3-8-Step-V2 | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Este repositorio es un repackaging para ComfyUI; no incluye informacion sobre entrenamiento, sesgos ni evaluaciones. Cualquier afirmacion sobre calidad debe verificarse en el repo base MiniMaxAI/MiniMax-H3.
- La licencia es `minimax-h3-community-license-agreement`, no una licencia open source estandar. Es obligatorio revisar el texto enlazado antes de cualquier uso comercial; no se detallan aqui sus restricciones.
- El tamano del repo (239,3 GB) implica un coste de almacenamiento y descarga considerable; conviene descargar solo las variantes de cuantizacion necesarias.
- La model card incluye enlaces a un nodo de terceros (ComfyUI-Nuva) y a una API comercial (NuvaLab) con descuentos anunciados; se trata de contenido promocional del autor y no de una recomendacion tecnica verificada.
- No hay datos publicados de sesgos, tasas de alucinacion, idiomas soportados ni limites de contexto.
- El nombre `pruned` indica pesos podados; no se documenta que impacto tiene la poda en la calidad de generacion.
- No se especifica compatibilidad con versiones concretas de ComfyUI ni requisitos minimos de VRAM, lo que dificulta planificar el despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FastVideo/FastVideo-FastH3-Comfy
- Repositorio original de los ficheros: https://huggingface.co/FastVideo/FastVideo-FastH3-8-Step-V2
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Nodo ComfyUI-Nuva: https://github.com/Nuva-Lab/ComfyUI-Nuva
- NuvaLab: https://nuvalab.ai
- Panel de claves de NuvaLab: https://platform.nuvalab.ai/dashboard/keys

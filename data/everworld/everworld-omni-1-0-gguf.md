# EverWorld/EverWorld-Omni-1.0-GGUF

## Resumen
EverWorld-Omni-1.0-GGUF es la version oficial cuantizada en formato GGUF de los modelos EverWorld-Omni-1.0 (base de 50 pasos) y EverWorld-Omni-1.0-Turbo (destilado de 6 pasos), desarrollados por EverWorld. El modelo base es un transformer multimodal unificado que genera video y audio sincronizados de forma nativa (24 fps de video y audio estereo a 32 kHz) en una sola pasada, cubriendo text-to-video-audio (T2VA), image-to-video-audio (I2VA), first-last frame to video-audio (FL2VA), reference-to-audio-video (Ref2VA) y Compose2VA.

La relevancia de esta publicacion reside en el proceso de cuantizacion: la capa `time_embedder` y las proyecciones AdaLN se han sustituido por una tabla de curva AdaLN exacta calculada con SVD en FP32, eliminando 13.000 millones de parametros redundantes con una perdida relativa L2 inferior a 2,5e-6. Esa poda permite reducir aproximadamente un 39% el tamano del peso y, junto con la cuantizacion Q4_K_M, llevar el modelo Turbo a unos 12 GB, haciendolo viable en GPUs de consumo.

La distribucion esta limitada por la licencia comunitaria de MiniMax-H3, que excluye territorios concretos (UE, Reino Unido, Republica de Corea y Estados Unidos). El modelo soporta ingles y chino como idiomas de prompt, y la inferencia de referencia se valida con `stable-diffusion.cpp` y `ComfyUI-GGUF`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificado (video + audio) con proyecciones AdaLN podadas por curva SVD; sin dimension de parametros publicada de forma verificable |
| Parametros totales | No disponible (el recuento de parametros de la model card esta marcado como no verificado); la poda AdaLN elimina 13.0B de parametros redundantes |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K y Q8_0 (208 capas lineales 2D); tensores en F32 y BF16 sin cuantizar |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MiniMax H3 Community License Agreement (licencia "other") |
| Formato de pesos | GGUF (`gguf`), compatible con `stable-diffusion.cpp` y `ComfyUI-GGUF` |

## Arquitectura y entrenamiento
EverWorld-Omni-1.0 es un transformer multimodal unificado que procesa en un unico checkpoint las tareas T2VA, I2VA, FL2VA, Ref2VA y Compose2VA, sin necesidad de checkpoints separados para FL2VA o Ref2VA. El modelo integra proyecciones de parcheado de video (`video_patch_proj`) y audio (`audio_patch_proj`), capas de normalizacion (210 tensores en BF16) y 208 capas lineales densas 2D del transformer que son las unicas cuantizadas. Las proyecciones AdaLN y la tabla de embedding temporal se mantienen en FP32, al igual que `rope.inv_freq` y las capas finales de salida de video y audio.

La innovacion tecnica mas destacable es la poda exacta de la curva AdaLN en FP32: se sustituyen `time_embedder` (13.000 millones de parametros) y 50 capas `adaln_proj` por una tabla `adaln_t_table` de dimensiones [1025, 12], con una perdida L2 relativa medida de 2,33e-6 para Turbo y 2,41e-6 para Base, mas de 700 veces inferior al redondeo de BF16. La cuantizacion se realiza en una sola pasada desde los pesos BF16 originales (sin recuantizar desde FP8 o INT8). La version Turbo es un destilado de 6 pasos (LCM) frente a los 50 pasos de la version Base. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades
- Generacion de video y audio sincronizados de forma nativa: video a 24 fps y audio estereo a 32 kHz en la misma pasada.
- Generacion text-to-video-audio (T2VA) y image-to-video-audio (I2VA).
- Generacion first-last-frame to video-audio (FL2VA) para interpolar entre fotogramas inicial y final.
- Generacion reference-to-audio-video (Ref2VA) y Compose2VA.
- Modelo unificado: un unico GGUF sirve para todas las variantes de tarea.
- Version Turbo de 6 pasos (LCM) para inferencia de baja latencia.
- Compatibilidad con `stable-diffusion.cpp` y `ComfyUI-GGUF`.
- Soporte de prompts en ingles y chino.
- No se documentan capacidades de tool calling, agentes o razonamiento multi-paso: el modelo es de generacion audiovisual, no de texto o codigo.

## Casos de uso
- Generacion de clips cortos publicitarios: el modelo produce video de 24 fps con audio estereo sincronizado a partir de un prompt de texto, adecuado para prototipado rapido de piezas en redes sociales sin pipeline separado de audio y video.
- Creacion de contenido para videojuegos independientes: con Compose2VA y Ref2VA el modelo puede generar escenas con personajes de referencia, util para storyboards y secuencias de relleno en produccion de bajo presupuesto.
- Interpolacion de fotogramas clave (FL2VA): permite animar una primera y una ultima imagen de una escena, util para transiciones de montaje o animaciones con guion previo.
- Prototipado de efectos audiovisuales en ComfyUI: al integrarse con `ComfyUI-GGUF`, los artistas tecnicos pueden encadenar el modelo en flujos nodales para previsualizar ideas antes de un render de mayor calidad.
- Previsualizacion de storyboards: la version Turbo de 6 pasos permite iterar rapidamente sobre ideas visuales con un coste por iteracion bajo, gracias a que la cuantizacion Q4_K_M cabe en GPU de consumo.
- Demostraciones interactivas en entornos de investigacion: con `stable-diffusion.cpp` se puede desplegar el modelo en estaciones CUDA locales para experimentar con generacion audiovisual sincronizada sin depender de servicios en la nube.
- Generacion de fondos y ambientes para produccion audiovisual: el audio estereo nativo sincronizado con el video facilita crear ambientes de escena con sonido coherente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card si publica mediciones de rendimiento de inferencia end-to-end realizadas en una NVIDIA H20 con CUDA 13.2 y `stable-diffusion.cpp` (commit 400a530) a 768x448, 56 fotogramas (2,33 s a 24 fps) con audio estereo a 32 kHz. Para la variante Turbo Q4_K_M (11,97 GiB de archivo), el consumo maximo de VRAM es de 13,94 GiB en la configuracion de 56 fotogramas, y de 15,68 GiB con 124 fotogramas (5,17 s). La tabla de rendimiento para el resto de cuantizaciones no aparece completa en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada: la variante Turbo Q4_K_M requiere 13,94 GiB de VRAM maxima con 56 fotogramas y 15,68 GiB con 124 fotogramas (medido en NVIDIA H20). Las cuantizaciones Q5_K_M, Q6_K y Q8_0 requieren progresivamente mas VRAM, pero las cifras concretas no estan en la informacion proporcionada.
- GPU recomendadas: NVIDIA H20 (usada en las pruebas de referencia); el modelo esta optimizado para GPUs CUDA con soporte de CUDA 13.2 o compatible.
- GPU de consumo: segun el perfil de VRAM (~14-16 GiB para Q4_K_M Turbo), la cuantizacion mas ligera es viable en tarjetas de gama alta con 16 GB o mas (por ejemplo, RTX 4080, RTX 4090, RTX 5080 o superiores), aunque no se confirma en la model card que se hayan validado en GPUs de consumo concretas.
- Opciones de despliegue: `stable-diffusion.cpp` (con `sd-cli`), `ComfyUI` mediante `ComfyUI-GGUF`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible de forma completa; la model card menciona tiempos de denoising y end-to-end para la configuracion de 56 fotogramas, pero no se incluyen todos los valores en la informacion proporcionada.

## Comparativa con modelos similares
No disponible: en la informacion proporcionada no se identifican modelos comparables de generacion unificada de video y audio sincronizados en formato GGUF con los que establecer una comparacion cuantitativa. El modelo base declarado, MiniMax-H3, es el origen de la licencia y del modelo derivado, pero no se aportan datos de comparacion de parametros, contexto, rendimiento o disponibilidad frente a alternativas.

## Limitaciones y advertencias
- Restriccion de licencia y territorio: los pesos son un derivado de MiniMax-H3 bajo la MiniMax H3 Community License Agreement. El territorio aplicable excluye la UE, el Reino Unido, la Republica de Corea y Estados Unidos. Los usuarios de esas regiones no tienen derecho a descargar los pesos y deben usarlos via la Demo Space alojada o solicitar una licencia comercial/cross-territory a MiniMax o a un distribuidor autorizado.
- El recuento de parametros de la model card esta marcado como no verificado, por lo que no deben inferirse tamanos de peso ni de VRAM a partir de ese dato.
- Riesgo de alucinacion visual o conceptual tipico de los modelos generativos: el resultado puede no reflejar fielmente el prompt, especialmente en prompts detallados o en chino.
- Cobertura idiomatica limitada a ingles y chino; no hay soporte documentado de otros idiomas.
- Longitud de contexto no disponible, lo que limita el diseno de prompts muy extensos.
- El rendimiento validado se ha medido solo en NVIDIA H20 con `stable-diffusion.cpp`; el comportamiento en otras GPUs, backends o en ComfyUI-GGUF puede diferir.
- El modelo base es de 50 pasos y la variante Turbo de 6 pasos; la variante Turbo puede sacrificar calidad a cambio de velocidad.
- Formato GGUF optimizado para `stable-diffusion.cpp` y `ComfyUI-GGUF`; no se garantiza compatibilidad directa con motores de inferencia de texto habituales.
- Tareas futuras anunciadas (`EverWorld-Omni-PE-1.0`, modelo de prompts multimodal, y `EverWorld-Omni-1.1`) no estan incluidas en este repositorio.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-GGUF
- Modelo base EverWorld-Omni-1.0: https://huggingface.co/EverWorld/EverWorld-Omni-1.0
- Variante Turbo: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-Turbo
- ComfyUI Single-File: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI
- Demo Space: https://huggingface.co/spaces/hugging-apps/everworld-omni-1-0
- Repositorio GitHub: https://github.com/everworld-games/EverWorld-Omni
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Checksums SHA256: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-GGUF/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-GGUF/blob/main/LICENSE
- Aviso NOTICE: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-GGUF/blob/main/NOTICE
- MiniMax-H3 (origen de la licencia): https://huggingface.co/MiniMaxAI/MiniMax-H3
- Anuncio y consejos Compose2VA: https://huggingface.co/EverWorld/EverWorld-Omni-1.0/discussions/3

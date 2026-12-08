# GreenGully/LTX-2.5-uncensored-v1.1-FP8

## Resumen

LTX-2.5-uncensored-v1.1-FP8 es una compilación pre-fusionada del modelo de generación de vídeo LTX Video-2.5 de Lightricks, publicada por el usuario GreenGully. Se trata de un build en cuantización FP8 y GGUF que incorpora cinco fine-tunes horneados directamente en los pesos: la LoRA Eros10 NSFW, la LoRA destilada DMD, dos LoRAs oficiales IC-LoRA de LTX Video y un adaptador Img2Vid. El resultado es un modelo de difusión para vídeo orientado a generación rápida (4-8 pasos de muestreo) y sin filtros de contenido.

El modelo parte de LTX-2.5, un sistema de difusión vídeo-audio que soporta múltiples modalidades de entrada y salida (texto a vídeo, imagen a vídeo, vídeo a vídeo, audio a vídeo y variantes FL2VA, T2VA, I2VA y REF2VA). Incluye un text encoder Gemma4 12B "uncensored" con las proyecciones de LTX ya integradas, en cuantización int8, de modo que no requiere ficheros adicionales para funcionar.

La relevancia de esta ficha es acotada: el repositorio tiene cero descargas y cero likes en el momento de la consulta, la licencia figura como "unknown" y el autor no es el desarrollador original del modelo base. Es, por tanto, un artefacto de la comunidad orientado a generación de contenido para adultos, sin garantías de soporte, documentación de entrenamiento ni evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión para vídeo (LTX Video-2.5) con text encoder Gemma4 12B y proyecciones LTX integradas |
| Parametros totales | 21.004.025.600 (~21 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vídeo; no se documenta ventana de tokens) |
| Tipos de cuantizacion | FP8 (fp8_scaled) y GGUF; text encoder en int8 |
| Idiomas soportados | No disponible |
| Licencia | Unknown (desconocida) |
| Formato de pesos | GGUF y FP8 (safetensors); repositorio de 166,9 GB |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusión para vídeo derivado de LTX-2.5, que genera fotogramas (y audio asociado en las variantes T2VA/I2VA/FL2VA) mediante un proceso de denoising iterativo. La compilación incorpora la LoRA DMD (Distribution Matching Distillation) al 1.0 de fuerza, lo que permite reducir el número de pasos de muestreo a 4 (con 8 recomendados para máxima calidad). También integra la LoRA Eros10 NSFW al 0.7, la IC-LoRA oficial de LTXV al 0.7 para adherencia a la imagen de referencia, la IC-LoRA Detailer al 0.45 para control vídeo-a-vídeo y un adaptador Img2Vid al 0.45.

El text encoder es un Gemma4 12B descrito como "uncensored", con las proyecciones de LTX ya horneadas y cuantizado a int8 para velocidad y precisión. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla la arquitectura interna del denoiser (tipo de bloque, atención, compresión temporal) más allá de su pertenencia a la familia LTX Video.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con soporte de múltiples planos y cortes de cámara dentro de un mismo prompt.
- Generación de vídeo a partir de imagen (image-to-video), con preservación facial mejorada gracias a la LoRA DMD.
- Control vídeo-a-vídeo mediante la IC-LoRA Detailer.
- Generación de vídeo a partir de audio (audio-to-video) y variantes con audio integrado (T2VA, I2VA, FL2VA, REF2VA).
- Generación de voz y efectos sonoros sincronizados con el vídeo, con marcado de cues de audio entre corchetes ([screams], [laughs], [sighs], [grunts]).
- Plantilla de prompt estructurada con etiquetas [VISUAL], [SPEECH] y [SOUNDS] para control fino cuando se invoca la IC-LoRA.
- Generación sin música de fondo mediante la palabra clave "unscored" (el modelo ignora "no music").
- Contenido para adultos sin filtrado (NSFW extremo), según declara el autor.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje, sino de generación de vídeo.

## Casos de uso

- Generación rápida de clips para previsualización creativa: con 4 pasos de muestreo y pesos FP8, el modelo permite iterar bocetos de vídeo en pocos segundos, adecuado para equipos de dirección de arte que necesitan explorar variantes antes de producir.
- Creación de vídeo con audio integrado: las variantes T2VA e I2VA generan diálogo y efectos sincronizados, útiles para prototipos de anuncios o escenas con voz en off sin pasar por un pipeline separado de TTS.
- Animar imágenes fijas para redes sociales: la modalidad image-to-video con la LoRA Img2Vid permite convertir ilustraciones o fotografías en clips cortos manteniendo la coherencia del sujeto.
- Control de movimiento sobre vídeo existente: la IC-LoRA Detailer posibilita aplicar transformaciones guiadas por prompt sobre metraje grabado, útil en posproducción para retoques o cambios de estilo.
- Producción de contenido para adultos: es el propósito declarado del fine-tune Eros10; se usaría en estudios de contenido NSFW que necesiten coherencia entre planos y preservación de identidad.
- Generación de escenas multi-plano con cortes: la capacidad de describir transiciones ("start off front view close-up, then cut to a rear wide-view") sirve para construir secuencias narrativas cortas sin montaje manual.
- Prototipado de storyboards animados: guionistas y realizadores pueden convertir descripciones textuales en vídeo con diálogo y sonido para validar ritmo y puesta en escena antes del rodaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 21 mil millones de parámetros, en FP8 el denoiser ronda los 21 GB solo en pesos, a lo que hay que sumar el text encoder Gemma4 12B en int8 (~12 GB) y los buffers de activación para vídeo, por lo que un despliegue completo difícilmente baja de 40-48 GB de VRAM.
- GPU recomendadas: A100 80 GB, H100, L40S o RTX 6000 Ada para el pipeline completo en FP8. Las variantes GGUF permiten repartir capas entre GPU y CPU para reducir el pico de VRAM.
- ¿Cabe en GPU de consumo? No de forma holgada en el pipeline completo. Una RTX 4090 (24 GB) solo es viable con cuantizaciones GGUF agresivas y offloading parcial a RAM del sistema, con penalización de latencia.
- Opciones de despliegue: ComfyUI (los ejemplos del autor son flujos de ComfyUI), llama.cpp/GGUF para el text encoder y runners de difusión compatibles con LTX Video. No se documenta soporte de vLLM ni TGI, que no aplican a modelos de difusión de vídeo.
- Latencia y throughput: no disponibles. El autor indica 4 pasos para generación rápida y 8 para mejor calidad, pero no publica tiempos por clip ni resolución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| LTX-2.5-uncensored-v1.1-FP8 (este) | ~21 mil millones | Vídeo + audio, T2V/I2V/V2V/A2V | Unknown | Hugging Face, 0 descargas |
| Lightricks/LTX-2.5 (base) | ~21 mil millones (según base) | Vídeo + audio, multimodal | Según Lightricks (no verificada aquí) | Hugging Face, modelo oficial |
| TenStrip/LTX2.3-10Eros (base del fine-tune) | No disponible | Vídeo NSFW | No disponible | Hugging Face |
| TenStrip/LTX2.3_DMD_Lora (LoRA base) | No aplica (LoRA) | Aceleración por destilación | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia "unknown": no hay términos legales claros para uso comercial; en la práctica equivale a no poder asumir derechos de explotación.
- Contenido NSFW explícito y etiqueta "not-for-all-audiences": no apto para entornos productivos generalistas ni para públicos no advertidos.
- El autor del repositorio (GreenGully) no es el desarrollador original (Lightricks); no hay garantía de mantenimiento, soporte ni corrección de errores.
- Cero descargas y cero likes: sin validación comunitaria ni evidencia de que el build funcione según lo declarado.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomías incoherentes, texto ilegible en pantalla y artefactos temporales entre fotogramas.
- El modelo ignora instrucciones negativas como "no music"; hay que usar la palabra clave "unscored", lo que limita el control fino del audio.
- Sin documentación de sesgos, composición del dataset ni evaluación de seguridad; el fine-tune NSFW puede amplificar sesgos de los datos de Eros10.
- El repositorio pesa 166,9 GB, lo que exige almacenamiento considerable y descargas largas.
- Idiomas soportados no documentados; el comportamiento multilingüe del text encoder Gemma4 en este contexto no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GreenGully/LTX-2.5-uncensored-v1.1-FP8
- Modelo base oficial: https://huggingface.co/Lightricks/LTX-2.5
- Base del fine-tune NSFW: https://huggingface.co/TenStrip/LTX2.3-10Eros
- LoRA de destilación: https://huggingface.co/TenStrip/LTX2.3_DMD_Lora

# AI-KSK/minimax-h3-digital-human-329

## Resumen

AI-KSK/minimax-h3-digital-human-329 no es un modelo de pesos en el sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados como "Episode 329" de la serie AI-KSK. Contiene cuatro grafos JSON que encadenan modelos de terceros —MiniMax H3 (referencia-a-video), SeedVR2 (restauración y escalado), CosyVoice3 (clonación de voz) y un codificador Qwen3-VL de 32B— para construir un "digital human" parlante a partir de una imagen fija más una pista de audio, clonar la voz y restaurar el resultado hasta 2K.

El repositorio no redistribuye pesos ni entrena modelos: solo aporta el cableado de nodos, los ajustes y la documentación de los fallos encontrados. El tamaño del repositorio es de 0,0 GB, lo que confirma que únicamente contiene archivos de configuración, notas e imágenes de portada. Su relevancia es práctica: sirve como plantilla reproducible para pipelines de generación de vídeo con avatar parlante en ComfyUI, aunque depende completamente de pesos externos que el usuario debe descargar por su cuenta.

La licencia declarada del repositorio (grafos y notas) es Apache-2.0, mientras que los modelos referenciados se rigen por sus propias condiciones, que el autor no especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: orquestación de MiniMax H3 (referencia-a-video), SeedVR2 (restauración), CosyVoice3 (voz) y Qwen3-VL 32B (codificador) mediante grafos ComfyUI |
| Parametros totales | No disponible (depende de los modelos de terceros referenciados; el codificador Qwen3-VL declarado es de 32B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible como modelo; los grafos referencian variantes int8 (`int8_convrot`), fp16, fp32 y bf16 de los modelos externos |
| Idiomas soportados | Inglés (en) y chino (zh), según las etiquetas del repositorio |
| Licencia | Apache-2.0 para los contenidos del repositorio (grafos y notas); los pesos de terceros tienen sus propias licencias, no especificadas |
| Formato de pesos | No aplica al repositorio (0,0 GB); los grafos referencian archivos `.safetensors` externos |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Su "arquitectura" es un conjunto de cuatro grafos de nodos ComfyUI, de los cuales se analizaron nodo a nodo 4 archivos (79 nodos en total). La composición de nodos incluye `VAELoader` ×5, `MarkdownNote` ×4, `UNETLoader` ×3, `LoadAudio` ×3, `ComfySwitchNode` ×3 y `CLIPLoader` ×2, además de un nodo cargador de LoRA que permite intercambiar adaptadores sin recablear el grafo.

Los grafos referencian ocho archivos de pesos por nombre exacto: `fasth3_omniref_8step_pruned_int8_convrot.safetensors`, `minimax_h3_audio_vae_fp32.safetensors`, `minimax_h3_ref2va_pruned_int8_convrot.safetensors`, `minimax_h3_video_vae_fp16.safetensors`, `pika_h3_flex_ref2va_v1_bf16.safetensors`, `qwen3vl_32b_minimax_h3_int8_convrot.safetensors`, `seedvr2_3b_int8_convrot.safetensors` y `seedvr2_ema_vae_fp16.safetensors`. No se documenta el entrenamiento de ninguno de ellos, ni datos de RLHF/DPO, ni innovaciones técnicas propias del autor.

## Capacidades

- Generación de vídeo de avatar parlante ("talking-head digital human") a partir de una imagen fija y una pista de audio.
- Clonación de voz y texto-a-voz mediante CosyVoice3 (grafo dedicado de 4 nodos).
- Restauración y escalado de vídeo hasta 2K mediante SeedVR2 (grafo de 23 nodos).
- Ensamblaje de MP4 mediante VideoHelperSuite (`VHS_VideoCombine`) y exportación de audio.
- Rutas de aceleración: variante OmniRef de 8 pasos y variante Pika de 6 pasos.
- Intercambio de adaptadores LoRA sin recablear el grafo.
- Soporte de entradas multimodales: una o más imágenes fijas, un vídeo fuente y una pista de audio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni matemáticas.

## Casos de uso

- Creación de avatares parlantes para vídeo corporativo: a partir de una fotografía y un guion locutado, el grafo OmniRef de 8 pasos genera un vídeo sincronizado sin necesidad de rodaje.
- Localización de contenido con clonación de voz: el grafo CosyVoice3 permite generar locuciones en inglés o chino y sustituir la pista de audio original manteniendo el hablante.
- Restauración de material de archivo: el grafo SeedVR2 de 23 nodos escala y limpia vídeos existentes hasta 2K antes de reutilizarlos en producción.
- Prototipado rápido de pipelines de vídeo generativo: los cuatro grafos sirven como plantilla reproducible en ComfyUI para equipos que quieran evaluar MiniMax H3 y SeedVR2 sin construir el cableado desde cero.
- Generación de contenido formativo o educativo: un formador puede producir vídeos explicativos a partir de una imagen y un texto, reduciendo el coste de grabación.
- Integración en flujos de postproducción: la salida MP4 vía VideoHelperSuite y la exportación de audio permiten encadenar los grafos con herramientas de edición convencionales.
- Reproducción de experimentos: los grafos conservan el layout original y los ajustes tal como se ejecutaron, lo que facilita auditar qué configuración produjo cada resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio repositorio declara explícitamente que no publica ninguna medición de tiempo de pared ("No wall-clock benchmark is published with this repository") y que el tiempo de ejecución depende de la GPU, la resolución, el número de pasos y la configuración de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende de los modelos de terceros cargados simultáneamente (MiniMax H3, SeedVR2 3B, Qwen3-VL 32B y CosyVoice3); el codificador Qwen3-VL de 32B en int8 es el componente más pesado.
- GPU recomendadas: no disponible en la documentación; el autor no especifica GPU de referencia.
- Compatibilidad con GPU de consumo: no disponible. El uso de variantes int8 y fp16 sugiere que se pretende reducir huella, pero no hay datos confirmados.
- Opciones de despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-VideoHelperSuite, ComfyUI-SeedVR2 y ComfyMath / nodos de extracción JSON. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable a otros modelos de pesos; es una colección de grafos que orquestan modelos de terceros. No se han encontrado en la información proporcionada alternativas equivalentes de repositorios de workflows para digital human con las que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de archivo; si los archivos se renombran o se colocan en otra subcarpeta, los cargadores fallan de forma silenciosa o ruidosa según el nodo. Es la causa más común de fallo.
- Los resultados dependen del hardware y de la versión de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- El repositorio no redistribuye pesos: el usuario debe obtener los ocho archivos `.safetensors` de terceros por su cuenta, y las licencias de esos pesos no están especificadas.
- La licencia Apache-2.0 cubre únicamente los grafos y notas del repositorio, no los modelos referenciados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria.
- El autor declara que no ha entrenado los modelos y no reclama autoría sobre ellos.
- Riesgo de alucinación y sesgos: no evaluables, al no tratarse de un modelo de lenguaje propio.
- El enlace de la plataforma 88API incluido en la model card es un enlace de afiliado con comisión declarada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-digital-human-329
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1qTWJ6kEw3/
- Tutorial en YouTube: https://www.youtube.com/watch?v=2cgAuD5c_vI
- Tutorial en YouTube: https://www.youtube.com/watch?v=4qGqI3iaupg
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2119383924827844609?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2119389472021323777?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2119390479195639809?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2119390483754557441?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2119390488365547522?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/9ec095b95838
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-digital-human-329
- Civitai, CosyVoice3 Voice Clone + Text-to-Speech (Episode 329): https://civitai.com/models/3049304
- Civitai, SeedVR2 Video Restoration + 2K Upscale (Episode 329): https://civitai.com/models/3049307
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3

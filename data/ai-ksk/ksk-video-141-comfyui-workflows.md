# AI-KSK/ksk-video-141-comfyui-workflows

## Resumen

AI-KSK/ksk-video-141-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI que orquestan el modelo LongCat-Video-Avatar de Meituan. El repositorio, publicado por el creador AI-KSK, archiva dos ficheros JSON verificados correspondientes al episodio 141 de su serie de tutoriales: una ruta de texto a vídeo y otra de imagen a vídeo para la generación de humanos digitales controlados por audio.

El valor del repositorio reside en que encapsula una configuración compleja de 154 y 198 nodos respectivamente, que combinan el modelo de difusión LongCat-Video-Avatar, un LoRA de destilación para reducir pasos de muestreo, el VAE de Wan 2.1, el codificador de texto UMT5-XXL, un codificador de audio Wav2Vec2 en chino y un separador vocal MelBandRoFormer. Esto permite a desarrolladores reproducir un pipeline de vídeo largo con continuaciones por solapamiento sin tener que reconstruir el grafo manualmente.

El repositorio no contiene pesos de modelo (tamano de 0.0 GB) y no registra descargas ni interacciones. Su relevancia es práctica y educativa: documenta una receta concreta de generación de vídeo de avatar de código abierto con licencias permisivas (MIT, Apache-2.0) y enlaza a las fuentes upstream de cada componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; repositorio de workflows ComfyUI que orquestan un pipeline de difusión (LongCat-Video-Avatar + VAE Wan 2.1 + UMT5-XXL + Wav2Vec2) |
| Parametros totales | No disponible (el repositorio no contiene pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (ventana de vídeo: continuaciones de 93 fotogramas con 13 fotogramas de solapamiento a 16 fps, que anaden unos 5 segundos por segmento) |
| Tipos de cuantizacion | Los pesos upstream se distribuyen en bf16 (safetensors); fp16 en algunos componentes (Wav2Vec2, MelBandRoFormer). No se documentan otras cuantizaciones en el repositorio |
| Idiomas soportados | No disponible (el codificador de audio es específico para chino: chinese-wav2vec2-base) |
| Licencia | MIT (repositorio y workflow); componentes upstream con licencias MIT y Apache-2.0 |
| Formato de pesos | JSON (workflows); safetensors para los pesos referenciados (bf16/fp16) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio. Distribuye dos grafos de ComfyUI que encadenan componentes de terceros. El núcleo es LongCat-Video-Avatar, un modelo de difusión para generación de vídeo de avatar humano guiado por audio, cargado mediante el wrapper ComfyUI-WanVideoWrapper de Kijai con nodos específicos como WanVideoLongCatAvatarExtendEmbeds y MultiTalkWav2VecEmbeds. El pipeline incorpora un LoRA de destilación (LongCat_distill_lora_alpha64_bf16) para reducir el número de pasos de muestreo, el VAE de Wan 2.1 para codificar y decodificar vídeo, UMT5-XXL como codificador de texto y CLIP Vision H para la ruta de imagen a vídeo.

Para la sincronización labial, el flujo emplea el codificador de audio chinese-wav2vec2-base de TencentGameMate, y opcionalmente un separador vocal MelBandRoFormer para aislar la voz antes de la codificación. La generación de vídeo largo se resuelve por continuación por segmentos: cada bloque de 93 fotogramas comparte 13 fotogramas con el anterior a 16 fps, anadiendo aproximadamente cinco segundos por iteración. El autor advierte en la model card que la ruta de solo texto se degrada antes que la ruta guiada por imagen y recomienda comprobar el cierre labial en las pausas y la deriva en los segmentos tardíos. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF o DPO, ya que corresponden a los modelos upstream y no al repositorio.

## Capacidades

- Generación de vídeo de humano digital a partir de texto (text-to-video) mediante el workflow de 154 nodos.
- Generación de vídeo de humano digital a partir de una imagen de referencia (image-to-video) mediante el workflow de 198 nodos.
- Sincronización labial guiada por audio, con codificación de voz mediante Wav2Vec2 en chino.
- Generación de vídeo largo por continuación con solapamiento de fotogramas (93 fotogramas por segmento, 13 de solapamiento, 16 fps).
- Separación vocal opcional de la pista de audio antes de la codificación, mediante MelBandRoFormer.
- Reducción del coste de muestreo mediante LoRA de destilación.
- Integración en ComfyUI con nodos de carga, muestreo, codificación, decodificación y block swap para gestión de memoria.
- Soporte de torch compile mediante el nodo WanVideoTorchCompileSettings para acelerar la inferencia.

## Casos de uso

- Producción de vídeos de presentador virtual para formación corporativa: el workflow de texto a vídeo permite generar un avatar que locuta un guion, y la continuación por segmentos admite vídeos de varios minutos a 16 fps sin reentrenar nada.
- Doblaje y localización de contenido existente: partiendo de una imagen del ponente y una pista de audio, la ruta de imagen a vídeo genera el movimiento labial sincronizado, útil para adaptar cursos o tutoriales a otro idioma manteniendo la identidad visual.
- Creación de contenido para redes sociales: el pipeline completo en ComfyUI permite iterar rápidamente sobre guiones y voces, combinando el separador vocal para limpiar pistas de audio con música de fondo.
- Prototipado de asistentes virtuales conversacionales: los workflows sirven como base para integrar un motor de diálogo que genere respuestas de audio y las convierta en vídeo de avatar en tiempo de producción por lotes.
- Investigación en generación de vídeo condicionada por audio: el repositorio documenta una configuración reproducible con versiones y hashes SHA-256 de cada workflow, lo que facilita experimentos comparables.
- Automatización de pipelines en RunningHub o Civitai: los workflows están publicados también en esas plataformas, lo que permite ejecutarlos en infraestructura gestionada sin montar las dependencias localmente.
- Docencia y divulgación técnica: al estar el grafo completo disponible en JSON, sirve para estudiar cómo se conectan modelos de difusión, VAE, codificadores de texto y audio en ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta observaciones cualitativas: a 16 fps, una continuación de 93 fotogramas con 13 de solapamiento anade cinco segundos de vídeo, y la ruta de solo texto se degrada antes que la ruta guiada por imagen.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El pipeline carga un modelo de difusión en bf16, un VAE de Wan 2.1, UMT5-XXL y CLIP Vision H, por lo que se requiere una GPU con memoria abundante; el nodo WanVideoBlockSwap está incluido precisamente para descargar bloques a RAM y reducir el pico de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada. Por el conjunto de componentes (difusión de vídeo en bf16 más codificadores de gran tamano), es razonable esperar requisitos de gama alta, pero no se confirma ningún modelo concreto.
- GPU de consumo: no confirmado. La presencia de block swap sugiere que el autor contempla GPUs con memoria limitada, pero no se especifica ninguna.
- Opciones de despliegue: ComfyUI con los nodos personalizados ComfyUI-WanVideoWrapper, ComfyUI-MelBandRoFormer, ComfyUI-VideoHelperSuite y ComfyUI-KJNodes. También se ofrecen entradas en RunningHub y Civitai, y una imagen de despliegue en CompShare (enlace de referido del creador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio es una colección de workflows y no un modelo con parámetros comparables; la comparación relevante sería entre LongCat-Video-Avatar y otros modelos de avatar guiados por audio (por ejemplo, variantes de Wan o MultiTalk), pero la información proporcionada no incluye datos de rendimiento de ninguno de ellos.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; sin descargar los componentes upstream desde Hugging Face, los workflows no son ejecutables.
- El codificador de audio es específico para chino (chinese-wav2vec2-base), lo que limita la sincronización labial a audio en ese idioma salvo sustitución del componente.
- El autor advierte de degradación en la ruta de solo texto y de posibles derivas en segmentos tardíos de vídeos largos; recomienda revisar el cierre labial en las pausas.
- La generación por segmentos con solapamiento puede introducir artefactos en las uniones si no se ajustan los fotogramas de overlap.
- Los enlaces de despliegue en CompShare son referidos del creador, lo que conviene tener en cuenta antes de usarlos.
- No hay datos publicados de sesgos, tasas de alucinación visual ni evaluaciones de calidad; el repositorio tiene cero descargas y cero interacciones, por lo que no cuenta con validación de la comunidad.
- Las licencias de los componentes upstream son MIT y Apache-2.0, pero el uso comercial debe verificar cada componente por separado, incluidos los modelos de terceros enlazados.
- El repositorio no declara idiomas soportados ni requisitos de hardware verificados, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-141-comfyui-workflows
- Vídeo tutorial en Bilibili: https://www.bilibili.com/video/BV1H5BsBeEgx/
- Vídeo tutorial en YouTube: https://www.youtube.com/watch?v=nga34VtsZuA
- Artículo en DEV.to: https://dev.to/ai-ksk/longcat-video-avatar-meituans-unified-audio-driven-character-video-model-450n
- Modelo LongCat-Video-Avatar (Meituan): https://huggingface.co/meituan-longcat/LongCat-Video-Avatar
- Modelo LongCat-Video (Meituan): https://huggingface.co/meituan-longcat/LongCat-Video
- Repack de ComfyUI para LongCat-Video (Kijai): https://huggingface.co/Kijai/LongCat-Video_comfy
- Wan 2.1 I2V 14B 480P: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P
- Repack de WanVideo para ComfyUI (Kijai): https://huggingface.co/Kijai/WanVideo_comfy
- UMT5-XXL: https://huggingface.co/google/umt5-xxl
- Repack de Wan 2.1 para ComfyUI (Comfy-Org): https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged
- Wav2Vec2 chino (TencentGameMate): https://huggingface.co/TencentGameMate/chinese-wav2vec2-base
- Wav2Vec2 en safetensors (Kijai): https://huggingface.co/Kijai/wav2vec2_safetensors
- MelBandRoFormer: https://huggingface.co/KimberleyJSN/melbandroformer
- MelBandRoFormer para ComfyUI (Kijai): https://huggingface.co/Kijai/MelBandRoFormer_comfy
- ComfyUI-WanVideoWrapper: https://github.com/kijai/ComfyUI-WanVideoWrapper
- ComfyUI-MelBandRoFormer: https://github.com/kijai/ComfyUI-MelBandRoFormer
- ComfyUI-VideoHelperSuite: https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite
- ComfyUI-KJNodes: https://github.com/kijai/ComfyUI-KJNodes
- Workflow text-to-video en Civitai: https://civitai.com/models/2252309?modelVersionId=2535436
- Workflow image-to-video en Civitai: https://civitai.com/models/2252316?modelVersionId=2535443
- Entrada text-to-video en RunningHub: https://www.runninghub.ai/post/2003091459949699074/?inviteCode=rh-v1111
- Entrada image-to-video en RunningHub: https://www.runninghub.ai/post/2003091574424764418/?inviteCode=rh-v1111
- Imagen de despliegue en CompShare (referido): https://www.compshare.cn/images/pCqHhn8WyTlZ?referral_code=A7fTQUYY9lCDFJwA6MMvoq

# Eth8/MiniMax-H3-ETH8-Vidal

## Resumen

MiniMax-H3-ETH8-Vidal es un fine-tune comunitario del modelo de generacion de video MiniMax-H3, publicado por el usuario Eth8 bajo el identificador Eth8/MiniMax-H3-ETH8-Vidal. Se trata de un merge "uncensored" del checkpoint FL2VA (frame-to-video con audio) de MiniMax-H3, ajustado por el autor para obtener la mejor apariencia visual y animacion posible. El modelo se distribuye como un unico archivo safetensors en precision fp8 con escalado (fp8scaled), pensado para su uso en flujos de trabajo de ComfyUI.

El modelo resuelve el problema de generacion de video con audio sincronizado a partir de multiples modalidades de entrada (texto, imagen, video, audio o combinaciones), cubriendo tareas de text-to-video, image-to-video, image-text-to-video, video-to-video y variantes con audio. Es relevante porque hereda las capacidades multimodales y de audio sincronizado de la familia MiniMax-H3, pero ofrece una variante fp8 que, segun el autor, produce visuales mas limpios y requiere menos regeneraciones que las builds int8-convrot que probo previamente.

El repositorio ocupa 28,7 GB y esta etiquetado con la libreria diffusion-single-file y el pipeline image-to-video. El modelo base es MiniMaxAI/MiniMax-H3 y la licencia es la MiniMax-H3 Community License Agreement, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo de difusion para generacion de video con audio (derivado de MiniMax-H3); detalles de la arquitectura interna no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 con escalado (fp8scaled); el autor menciona haber probado int8-convrot previamente |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (licencia "other") |
| Formato de pesos | safetensors (archivo unico: MiniMax-H3-FL2V-ETH8_Vidal_fp8.safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Se sabe que deriva de MiniMaxAI/MiniMax-H3, concretamente del checkpoint FL2VA (frame-to-video con audio), y que el autor lo describe como un merge "uncensored" afinado para apariencia y animacion. El pipeline declarado es image-to-video y la libreria es diffusion-single-file, lo que indica un modelo de difusion empaquetado en un unico archivo para su uso en ComfyUI.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. El autor justifica la eleccion de fp8 frente a int8-convrot por la calidad de salida: afirma que las builds int8 producian ruido incluso a 0.9 megapixeles y exigian varias regeneraciones por prompt, mientras que la build fp8 genera visuales mas limpios con menos reintentos. Tambien menciona que, para prompts NSFW, los LoRAs Pika Flex turbo ofrecen mejor calidad sobre este modelo que las alternativas.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video), que es el pipeline declarado.
- Generacion de video a partir de imagen y texto combinados (image-text-to-video).
- Transformacion de video existente (video-to-video).
- Generacion conjunta de audio y video sincronizados (audio-video-generation, synchronized-audio-video).
- Variantes con audio: text-to-audio-video, image-to-audio-video, image-text-to-audio-video, video-to-audio-video, audio-to-audio-video y reference-to-audio-video.
- Modelo multimodal con soporte de referencias visuales.
- Capacidad de generar contenido sin filtros (variante "uncensored" declarada por el autor).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al tratarse de un modelo generativo de video.

## Casos de uso

- Prototipado rapido de clips publicitarios: a partir de una imagen de producto y un prompt de texto, el modelo genera un video con animacion y audio, adecuado para iterar conceptos antes de una produccion final.
- Creacion de contenido para redes sociales: generacion de clips cortos con audio sincronizado desde una sola imagen de referencia, reduciendo el coste frente a rodaje tradicional.
- Animacion de ilustraciones o arte conceptual: uso del pipeline image-to-video para dar movimiento a bocetos y piezas estaticas, aprovechando el ajuste del autor orientado a apariencia y animacion.
- Doblaje y adaptacion de video: las variantes video-to-audio-video y audio-to-audio-video permiten sustituir o generar pistas de audio sobre video existente.
- Generacion de video con audio para videojuegos o previsualizacion: produccion de cinemáticas o material de referencia con pista sonora sincronizada.
- Experimentacion en investigacion creativa: el caracter "uncensored" y la licencia comunitaria lo hacen util para estudiar el comportamiento del modelo en dominios sin restricciones, siempre dentro de los terminos de la licencia.
- Integracion en flujos de ComfyUI: al ser un single-file safetensors, se puede cargar directamente en grafos de ComfyUI junto con los LoRAs Pika Flex turbo recomendados por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 28,7 GB, lo que da una referencia del espacio en disco y de la VRAM necesaria para cargar el archivo fp8 completo; se requiere una GPU con al menos esa capacidad de memoria para inferencia sin offloading.
- No se especifican GPU recomendadas en la informacion disponible.
- Por el tamano del archivo, no cabe en GPUs de consumo con 8-16 GB sin cuantizacion adicional u offloading; seria necesario verificar su funcionamiento en tarjetas de 24 GB o superiores.
- Opciones de despliegue: ComfyUI (flujo previsto por el autor, con el workflow video_pika_h3_flex_fl2va.json), y en general cualquier runtime que cargue safetensors de difusion en un solo archivo.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo es "uncensored", por lo que puede generar contenido no filtrado; es responsabilidad del usuario cumplir la legislacion aplicable.
- La licencia MiniMax-H3 Community License Agreement impone condiciones al uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- No hay informacion sobre sesgos del modelo ni sobre su comportamiento en distintos idiomas.
- Riesgo de alucinacion visual y artefactos propios de los modelos de difusion de video; el autor menciona que las builds int8 producian ruido, lo que sugiere sensibilidad a la cuantizacion.
- El modelo es un fine-tune comunitario con 0 descargas y 1 like en el momento de la consulta, sin validacion independiente conocida.
- No se documentan limitaciones de contexto ni de idioma por falta de datos.
- Al ser un merge no oficial, no cuenta con el respaldo del equipo de MiniMax.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eth8/MiniMax-H3-ETH8-Vidal
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Pesos fp8: https://huggingface.co/Eth8/MiniMax-H3-ETH8-Vidal/resolve/main/MiniMax-H3-FL2V-ETH8_Vidal_fp8.safetensors
- LoRA Pika Flex: https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/pika_h3_flex_fl2va_v1_bf16.safetensors
- Workflow de ComfyUI: https://raw.githubusercontent.com/Comfy-Org/workflow_templates/refs/heads/main/templates/video_pika_h3_flex_fl2va.json
- DOI: 10.57967/hf/12095

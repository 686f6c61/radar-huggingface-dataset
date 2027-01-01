# ibyteohdear/Sulphur-3

## Resumen

Sulphur-3 es un modelo de generación de vídeo a partir de texto e imagen, con capacidad de generar audio de forma conjunta, publicado por el usuario ibyteohdear en Hugging Face. Se trata de un ajuste fino (finetune) del modelo base MiniMax-H3-Pruned de multimodalart, construido sobre la arquitectura MiniMax H3 y distribuido en formato diffusers con pesos safetensors. El repositorio ocupa 40,2 GB y declara 20.111.462.920 parámetros en los metadatos del Hub.

El modelo se orienta a la generación de vídeo con audio sincronizado, con soporte para modalidades text-to-video, image-to-video y audio-video, y está etiquetado como no apto para todos los públicos (not-for-all-audiences). Su relevancia en el momento actual radica en que implementa un pipeline modular de difusión que combina un codificador de texto basado en Qwen3-VL (en sus variantes de 4B, 8B y 32B cuantizado), autoencoders de vídeo y audio (AutoencoderKLMiniMaxH3 y AutoencoderKLMiniMaxH3Audio) y pasos de preparación de keyframes y denoising específicos del modelo.

No obstante, la información pública disponible es escasa: la model card se limita a código de inferencia y etiquetas, sin documentación sobre datos de entrenamiento, benchmarks, licencia explícita ni idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión modular para vídeo y audio (MiniMax H3), con codificador de texto Qwen3-VL y VAE de vídeo y audio |
| Parámetros totales | 20.111.462.920 |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Int8WeightOnly y Float8WeightOnly (torchao); codificador de texto en bnb NF4 (según el código de la model card) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (librería diffusers); 40,2 GB de tamaño de repositorio |

## Arquitectura y entrenamiento

Sulphur-3 es un ajuste fino de MiniMax-H3-Pruned, un modelo de difusión para generación de vídeo con audio. El pipeline se organiza en bloques modulares de diffusers (MiniMaxH3SetupStep, MiniMaxH3TextEncoderStep, MiniMaxH3PrepareLatentsStep, MiniMaxH3PrepareLayoutStep, MiniMaxH3SetTimestepsStep, MiniMaxH3DenoiseStep, MiniMaxH3DecodeStep y MiniMaxH3AutoKeyframeVaeEncoderStep), lo que permite encadenar la codificación del texto, la preparación de keyframes y latentes, el denoising y la decodificación en un flujo composable.

El condicionamiento textual se realiza mediante un modelo Qwen3-VL: el código de la model card referencia una variante de 32B en bnb NF4 por defecto (ibyteohdear/qwen3_vl_32b_bnb_nf4) y variantes abliteradas de 4B y 8B cuando se activan las banderas CLIP y B4. La decodificación de vídeo usa AutoencoderKLMiniMaxH3 y la de audio AutoencoderKLMiniMaxH3Audio. Se aplica cuantización con torchao (Int8WeightOnlyConfig y Float8WeightOnlyConfig) para reducir el consumo de memoria.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas adicionales del ajuste fino. El código de la model card reintroduce desde el repositorio ibyteohdear/diffusers una versión concreta de diffusers, lo que indica dependencia de una implementación no estándar del pipeline.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video), con preparación de keyframes automática mediante el VAE.
- Generación conjunta de audio y vídeo (audio-video).
- Condicionamiento mediante un modelo de lenguaje y visión (Qwen3-VL) que procesa el prompt.
- Encadenamiento de etapas de generación y refinamiento, con seguimiento de progreso por etapas (GENERATE, REFINE, ENCODING) según el código.
- Compatibilidad con el ecosistema diffusers y transformers.
- Soporte de cuantización en tiempo de carga mediante torchao (int8 y fp8) y NF4 para el codificador de texto.
- No se documentan capacidades de tool calling, uso como agente ni razonamiento de múltiples pasos; el modelo no es de texto generativo general.

## Casos de uso

- Producción de clips de vídeo cortos con audio sincronizado a partir de un guion de texto: el pipeline text-to-video con decodificación de audio permite obtener vídeo y sonido en una sola pasada, adecuado para prototipos de anuncios o piezas de redes sociales.
- Animación de imágenes fijas (image-to-video): el codificador de keyframes automático (MiniMaxH3AutoKeyframeVaeEncoderStep) permite partir de una fotografía o ilustración y generar movimiento, útil en edición de vídeo y previsualización de storyboards.
- Doblaje y sincronización de audio-vídeo: la combinación de un VAE de audio y uno de vídeo permite generar secuencias con pista sonora asociada, aplicable en maquetas de contenido audiovisual.
- Investigación en generación de vídeo con difusión: el pipeline modular por bloques facilita experimentar con pasos individuales (preparación de latentes, layout, timesteps) para estudios de ablación y metodología.
- Generación en entornos con memoria GPU limitada mediante cuantización torchao int8/fp8 y NF4 en el codificador de texto, útil en configuraciones de una o dos GPU consumer para prototipado.
- Integración en demos interactivas con Gradio: la model card incluye un script basado en Gradio y el soporte de Hugging Face Spaces (variable SPACES_ZERO_GPU), pensado para publicar demostraciones rápidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo declara 20.111.462.920 parámetros y un repositorio de 40,2 GB en safetensors. En fp16/bf16 los pesos ocupan aproximadamente 40 GB, por lo que la inferencia a precisión completa requiere GPU de alta capacidad (A100 80 GB, H100 80 GB) o varias GPU.
- Con cuantización int8 o fp8 (torchao) los pesos se reducen aproximadamente a 20 GB; el codificador de texto Qwen3-VL en NF4 añade varios GB adicionales según la variante (4B, 8B o 32B).
- En GPU consumer (RTX 4090 24 GB) es posible cargar el modelo cuantizado, pero el margen para decodificación de vídeo y audio es ajustado y la latencia será alta.
- Opciones de despliegue: el script proporcionado usa diffusers (con una copia modificada desde ibyteohdear/diffusers), transformers, torchao y Gradio; soporta Hugging Face Spaces. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a difusión de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Modalidad | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sulphur-3 | 20,1 mil millones | Vídeo + audio (texto/imagen) | No disponible | Hugging Face, diffusers | Finetune de MiniMax-H3-Pruned; etiqueta not-for-all-audiences |
| MiniMax-H3-Pruned | No disponible | Vídeo + audio | No disponible | Hugging Face (multimodalart) | Modelo base podado del que deriva Sulphur-3 |
| MiniMax-H3 (original) | No disponible | Vídeo + audio | No disponible | No disponible en la información | Modelo de referencia de la familia |

No se dispone de datos de rendimiento, contexto ni parámetros de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a la relación de derivación y disponibilidad.

## Limitaciones y advertencias

- La model card está etiquetada como not-for-all-audiences, lo que implica contenido potencialmente sensible; su uso en producción debe evaluarse con cuidado.
- No se especifica licencia, por lo que no se puede confirmar el permiso de uso comercial ni las obligaciones de atribución.
- No se documentan datos de entrenamiento ni evaluación, por lo que no es posible estimar sesgos, tasas de alucinación visuales ni fidelidad del audio generado.
- El código depende de una versión personalizada de diffusers alojada en ibyteohdear/diffusers (importada mediante snapshot_download y sys.path.insert), lo que introduce riesgo de reproducibilidad y de compatibilidad con futuras versiones.
- La variante abliterada del codificador de texto (Qwen3-VL-4B/8B-Instruct-c_abliterated) usada en configuración CLIP puede alterar el comportamiento de seguridad del condicionamiento textual.
- El script incluye rutas locales específicas (/mnt/data/huggingface, ./out) yvariables de entorno para Spaces; en entornos distintos será necesario adaptarlo.
- El tamaño de 40,2 GB en disco y la necesidad de cargar un codificador de texto de hasta 32B cuantizado hacen que el despliegue en entornos con poca memoria sea inviable sin cuantización agresiva.
- No hay información sobre idiomas soportados ni sobre longitud de contexto o duración máxima de los vídeos generados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ibyteohdear/Sulphur-3
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Repositorio diffusers personalizado: https://huggingface.co/ibyteohdear/diffusers
- Codificador de texto por defecto (Qwen3-VL 32B NF4): https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Variante abliterada 4B: https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2
- Variante abliterada 8B: https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3

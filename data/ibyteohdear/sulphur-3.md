# ibyteohdear/Sulphur-3

## Resumen

Sulphur-3 es un modelo de generación de vídeo a partir de texto e imagen, publicado por el usuario ibyteohdear en Hugging Face y construido como un ajuste fino (finetune) del modelo base multimodalart/MiniMax-H3-Pruned. Se distribuye en formato diffusers con pesos safetensors y una tubería modular propia (MiniMax-H3) que integra codificación de texto con un codificador Qwen3-VL, un autoencoder de vídeo y un autoencoder de audio, lo que permite generar clips con audio sincronizado además de vídeo.

El modelo tiene aproximadamente 20.111 millones de parámetros según los metadatos del Hub y ocupa 40,2 GB en el repositorio. Su relevancia actual radica en que cubre tres modalidades de generación (texto a vídeo, imagen a vídeo y vídeo con audio) sobre una arquitectura de difusión, con soporte para cuantización Int8 y Float8 mediante torchao, lo que facilita su despliegue en GPU de consumo con memoria limitada.

La ficha se basa exclusivamente en los metadatos del Hub y en el código de ejemplo de la model card; no se han publicado resultados de benchmarks, licencia explícita ni idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión modular MiniMax-H3 (autoencoder de vídeo + autoencoder de audio + codificador de texto Qwen3-VL) |
| Parámetros totales | 20.111.462.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Int8WeightOnlyConfig, Float8WeightOnlyConfig (torchao); el codificador de texto se carga en bnb NF4 en el ejemplo |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería diffusers) |
| Tamaño del repositorio | 40,2 GB |
| Modelo base | multimodalart/MiniMax-H3-Pruned |
| Pipeline | image-to-video |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de difusión modular denominado MiniMax-H3, compuesto por bloques secuenciales: preparación de latentes y layout, fijado de timesteps, codificación de texto, denoising y decodificación. El codificador de texto es un Qwen3-VL (variantes de 4B, 8B o 32B en NF4 según la configuración del script), y la decodificación emplea AutoencoderKLMiniMaxH3 para vídeo y AutoencoderKLMiniMaxH3Audio para audio. El pipeline incluye además un paso de codificación VAE de keyframes (MiniMaxH3AutoKeyframeVaeEncoderStep) para la modalidad imagen a vídeo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se presenta como un finetune del checkpoint MiniMax-H3-Pruned; la model card no documenta el proceso de ajuste. Como innovación técnica destacable, el código de ejemplo integra cuantización Int8/Float8 con torchao y carga del codificador de texto en NF4, lo que reduce el consumo de VRAM en inferencia.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de una imagen (image-to-video) mediante codificación de keyframes.
- Generación de audio junto con el vídeo (audio-video) mediante un autoencoder de audio dedicado.
- Codificación de prompts con un modelo de lenguaje-visión Qwen3-VL, lo que permite prompts descriptivos complejos.
- Cuantización en inferencia con Int8 y Float8 (torchao) para reducir memoria.
- Integración con la librería diffusers mediante pipelines modulares.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Prototipado de vídeo publicitario: generar clips cortos con audio a partir de un prompt descriptivo para validar conceptos creativos antes de producción, aprovechando la generación conjunta de vídeo y audio.
- Animación de imágenes fijas: convertir fotografías o ilustraciones en clips animados mediante la modalidad image-to-video y el codificador de keyframes.
- Creación de contenido para redes sociales: producir vídeos breves con audio sincronizado en un flujo automatizado con diffusers, reduciendo la dependencia de herramientas de edición externas.
- Generación de material de previsualización en pipelines de VFX: obtener referencias visuales y sonoras rápidas para equipos de dirección antes de rodar.
- Investigación en modelos de difusión multimodal: estudiar el comportamiento de un pipeline que combina codificador de texto Qwen3-VL, VAE de vídeo y VAE de audio en un mismo grafo modular.
- Despliegue en entornos con VRAM limitada: usar las configuraciones de cuantización Int8/Float8 incluidas en el ejemplo para ejecutar el modelo en GPU de consumo o en espacios de Hugging Face con GPU Zero.
- Generación de vídeo con prompts complejos: aprovechar el codificador Qwen3-VL para prompts largos y descriptivos que controlen composición, estilo y audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 20.111 millones de parámetros en precisión completa (fp16/bf16) se requerirían aproximadamente 40 GB solo para pesos; con cuantización Int8 bajaría a unos 20 GB y con Float8 a un rango similar. El codificador de texto Qwen3-VL en NF4 añade varios GB adicionales.
- GPU recomendadas: no disponible. Por tamaño, encajan A100 80 GB, H100 80 GB o GPU con 48 GB o más en precisión completa; con cuantización Int8/Float8 podría caber en GPU de 24-32 GB.
- GPU de consumo: no confirmado. Con cuantización podría ser viable en RTX 4090 (24 GB) o RTX 3090 (24 GB), pero no hay datos verificados en la información proporcionada.
- Opciones de despliegue: diffusers (librería principal), con pipelines modulares MiniMax-H3. El ejemplo menciona ejecución en Hugging Face Spaces con SPACES_ZERO_GPU y uso de /dev/shm como directorio de salida. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base es multimodalart/MiniMax-H3-Pruned, del que Sulphur-3 es un finetune; no se han encontrado en la información disponible otros modelos de la misma familia con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia antes de cualquier despliegue en producción.
- Etiqueta "not-for-all-audiences": el modelo está marcado como no apto para todo público, lo que implica riesgos de contenido sensible o no filtrado.
- Idiomas no disponibles: no se documenta qué idiomas soporta el codificador de texto ni el modelo en general.
- Riesgo de alucinación y artefactos: al ser un modelo de difusión de vídeo, puede generar contenido visual o sonoro incoherente con el prompt; no hay datos de evaluación que cuantifiquen este riesgo.
- Dependencia de un codificador de texto externo: el script de ejemplo carga Qwen3-VL desde repositorios de terceros (prithivMLmods, ibyteohdear), lo que añade dependencias y posibles restricciones de licencia adicionales.
- Requisitos de memoria elevados: 40,2 GB de repositorio y ~20.000 millones de parámetros hacen inviable la ejecución en GPU de consumo sin cuantización.
- Código de ejemplo extenso y específico: el script incluye infraestructura de logging, gestión de sesiones y descarga de un fork de diffusers (ibyteohdear/diffusers), lo que puede complicar la reproducibilidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Fork de diffusers usado en el ejemplo: https://huggingface.co/ibyteohdear/diffusers
- Codificador de texto (NF4): https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4_v2
- Codificador de texto alternativo (4B): https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2
- Codificador de texto alternativo (8B): https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3

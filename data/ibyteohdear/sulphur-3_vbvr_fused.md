# ibyteohdear/Sulphur-3_VBVR_FUSED

## Resumen

Sulphur-3_VBVR_FUSED es un modelo de generación de vídeo (text-to-video, image-to-video y audio-video) publicado por el usuario ibyteohdear en Hugging Face. Se trata de un fine-tune del modelo MiniMax-H3-Pruned de multimodalart, construido sobre la arquitectura MiniMax-H3 y empaquetado para la librería diffusers. El repositorio ocupa 80,5 GB y contiene aproximadamente 20.111 millones de parámetros en formato safetensors, un tamaño coherente con un modelo de difusión de vídeo de gran escala.

El modelo se distribuye con la etiqueta `not-for-all-audiences` y el tag `10eros`, lo que indica que el autor lo orienta a contenido para adultos. Esta circunstancia, junto con la ausencia de información sobre licencia e idiomas, condiciona fuertemente su uso en producción y su evaluación técnica.

La relevancia actual del modelo es limitada desde el punto de vista de investigación: no hay benchmarks publicados, la model card no documenta el proceso de entrenamiento ni los datos utilizados, y el código de ejemplo incluido en el README no es una guía de uso sino un script de inferencia con dependencias específicas (Qwen3-VL como codificador de texto, cuantización con torchao, módulos modulares de diffusers para MiniMax-H3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión para vídeo basada en MiniMax-H3 (pipeline modular de diffusers) |
| Parametros totales | 20.111.462.920 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el script de ejemplo usa Int8WeightOnlyConfig y Float8WeightOnlyConfig de torchao, y un codificador de texto en bnb nf4) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de MiniMax-H3-Pruned, un modelo de difusión para generación de vídeo. El pipeline se organiza en bloques modulares de diffusers (`MiniMaxH3PrepareLatentsStep`, `MiniMaxH3DenoiseStep`, `MiniMaxH3DecodeStep`, `MiniMaxH3TextEncoderStep`, entre otros), lo que sugiere una arquitectura de difusión con codificador de texto externo, VAE de vídeo y VAE de audio separados (`AutoencoderKLMiniMaxH3` y `AutoencoderKLMiniMaxH3Audio`). La presencia de un VAE de audio confirma la capacidad de generar audio junto al vídeo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El autor no documenta el proceso de fine-tune ni las diferencias concretas respecto al modelo base. El código del README muestra soporte para inyección de proyecciones CLIP (`ClipProj-MiniMax-H3` de NicoLab28) y para un codificador de texto Qwen3-VL de 32B cuantizado en nf4, pero no se especifica si estos componentes son obligatorios o alternativos.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de una imagen (image-to-video), que es el pipeline declarado en la ficha de Hugging Face.
- Generación conjunta de audio y vídeo (audio-video), según los tags del repositorio.
- Codificación de texto mediante un modelo Qwen3-VL (32B en el ejemplo, con alternativas de 4B y 8B), lo que implica comprensión multimodal de la entrada de texto e imagen.
- Soporte de keyframes automáticos mediante `MiniMaxH3AutoKeyframeVaeEncoderStep`.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; estas capacidades no aplican a un modelo de difusión de vídeo.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Generación de clips para preproducción audiovisual: el modelo puede crear borradores de vídeo a partir de descripciones textuales o de una imagen de referencia, útil para storyboards y pruebas de concepto antes de rodar.
- Animación de imágenes fijas: mediante el pipeline image-to-video, se pueden animar ilustraciones o fotografías para redes sociales o presentaciones, aprovechando el VAE de vídeo del modelo.
- Creación de vídeo con audio sincronizado: la presencia de un VAE de audio permite generar clips con pista sonora asociada, adecuado para prototipos de anuncios o contenido corto.
- Experimentación en investigación sobre difusión de vídeo: al estar empaquetado en diffusers con bloques modulares, sirve para estudiar variantes de muestreo, keyframes y proyecciones CLIP en un pipeline real.
- Generación de contenido para adultos: el autor etiqueta el modelo como `not-for-all-audiences` y `10eros`, por lo que su uso previsto parece orientado a este nicho; requiere verificación legal y de plataforma antes de cualquier despliegue.
- Pruebas de integración de codificadores de texto alternativos: el script permite intercambiar Qwen3-VL de 4B, 8B o 32B, lo que facilita evaluar el impacto del codificador en la calidad del vídeo generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 20.111 millones de parámetros, en bf16 se necesitan aproximadamente 40 GB solo para los pesos, más el VAE de vídeo, el VAE de audio y el codificador de texto (Qwen3-VL de 32B en nf4 añade varios GB adicionales). El ejemplo del autor usa cuantización Int8/Float8 weight-only para reducir el consumo.
- GPU recomendadas: no disponibles oficialmente. Por tamaño, se requiere al menos una A100 de 80 GB o H100 para bf16 sin cuantizar; con cuantización Int8 podría caber en una RTX 4090 de 24 GB solo si se descargan el codificador de texto y los VAE a CPU o se cuantizan agresivamente, algo no confirmado por el autor.
- ¿Cabe en GPU de consumo? No hay confirmación. El repositorio de 80,5 GB y los 20B parámetros sugieren que no es viable en GPUs de consumo sin cuantización y offloading.
- Opciones de despliegue: diffusers (librería declarada), con soporte de torchao para cuantización y de `spaces` para Hugging Face Spaces con GPU Zero. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no aplican a modelos de difusión de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sulphur-3_VBVR_FUSED | 20,1 B | no disponible | Difusión vídeo+audio | no disponible | Hugging Face (diffusers) |
| multimodalart/MiniMax-H3-Pruned (base) | no disponible | no disponible | Difusión vídeo | no disponible | Hugging Face |
| MiniMax-H3 (original) | no disponible | no disponible | Difusión vídeo+audio | no disponible | no disponible en la información |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Contenido para adultos: el tag `not-for-all-audiences` y `10eros` indican que el modelo está orientado a contenido explícito; su uso en plataformas con políticas de contenido restrictivas puede estar prohibido.
- Licencia no especificada: al no declararse licencia, no hay garantía de uso comercial; en ausencia de licencia explícita, los derechos de uso quedan reservados por defecto.
- Idiomas no documentados: se desconoce si el codificador de texto y el modelo manejan castellano u otros idiomas con calidad.
- Riesgo de alucinación visual y artefactos: como todo modelo de difusión de vídeo, puede generar incoherencias temporales, anatomías incorrectas y desincronización entre audio y vídeo; no hay evaluación publicada que lo cuantifique.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento ni posibles sesgos demográficos o culturales.
- Dependencias frágiles: el script de ejemplo depende de versiones concretas de diffusers, torchao, transformers y de módulos internos (`diffusers.modular_pipelines.minimax_h3`), lo que puede romper con actualizaciones.
- Sin benchmarks ni documentación de entrenamiento: no es posible verificar la calidad frente al modelo base ni auditar el fine-tune.
- Repositorio de gran tamaño (80,5 GB): requiere almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3_VBVR_FUSED
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Codificador de texto alternativo (Qwen3-VL 8B): https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3
- Codificador de texto alternativo (Qwen3-VL 4B): https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2
- Codificador de texto cuantizado del autor: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Proyecciones CLIP para MiniMax-H3: https://huggingface.co/NicoLab28/ClipProj-MiniMax-H3
- Librería diffusers: https://github.com/huggingface/diffusers

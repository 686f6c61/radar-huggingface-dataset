# ibyteohdear/Sulphur-3-raw

## Resumen

Sulphur-3-raw es un modelo de difusion para generacion de video con audio, publicado por el usuario ibyteohdear en Hugging Face el 14 de diciembre de 2026. Es un fine-tuning del modelo base multimodalart/MiniMax-H3-Pruned, que a su vez deriva de la familia MiniMax-H3, y se distribuye en la libreria diffusers con pesos en formato safetensors. La model card lo etiqueta como afinado para text-to-video, image-to-video y audio-video, con la marca "10eros" y la advertencia "not-for-all-audiences".

El problema que aborda es la generacion conjunta de video y audio a partir de prompts de texto o imagenes iniciales, un nicho donde los pipelines de difusion multimodal empiezan a consolidarse. El repositorio ocupa 40,2 GB y declara 20.111.462.920 parametros en los metadatos del Hub, lo que situa al modelo en la categoria de los modelos de video de gran tamano, no aptos para GPU de consumo sin cuantizacion agresiva.

Su relevancia ahora es de tipo practico para quien experimenta con pipelines de video abiertos: el codigo de la model card muestra el uso de bloques modulares de diffusers (MiniMaxH3PrepareLatentsStep, MiniMaxH3DenoiseStep, MiniMaxH3DecodeStep), cuantizacion Int8WeightOnly y Float8WeightOnly con torchao, y un codificador de texto basado en Qwen3-VL (con variantes de 4B, 8B o 32B en 4 bits). No obstante, la documentacion es muy escasa: no hay licencia declarada, ni idiomas, ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para video y audio (pipeline modular MiniMax-H3 sobre diffusers; autoencoders AutoencoderKLMiniMaxH3 y AutoencoderKLMiniMaxH3Audio) |
| Parametros totales | 20.111.462.920 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el codigo de ejemplo usa cuantizacion Int8WeightOnly y Float8WeightOnly con torchao |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria diffusers); repositorio de 40,2 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura en texto, pero el codigo de ejemplo revela la composicion del pipeline. Se trata de un modelo de difusion con bloques modulares de diffusers especificos de MiniMax-H3: preparacion de latentes y layout, fijado de timesteps, denoise, codificacion de texto, autoencoder de video (AutoencoderKLMiniMaxH3) y un autoencoder de audio separado (AutoencoderKLMiniMaxH3Audio), ademas de un bloque de codificacion automatica de keyframes por VAE (MiniMaxH3AutoKeyframeVaeEncoderStep). El codificador de texto es un modelo Qwen3-VL (Qwen3VLForConditionalGeneration con Qwen3VLProcessor) en variantes de 4B, 8B o 32B cuantizadas a 4 bits (ibyteohdear/qwen3_vl_32b_bnb_nf4), lo que integra comprension de imagen y texto en la condicion de generacion.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El modelo es un fine-tuning de multimodalart/MiniMax-H3-Pruned, segun los metadatos del Hub (base_model:finetune), y la propia model card declara soporte para video con audio sincronizado mediante el autoencoder de audio. Tampoco se detalla ninguna innovacion tecnica adicional mas alla del uso de decodificacion por bloques modulares de diffusers y del soporte de cuantizacion con torchao.

## Capacidades

- Generacion de texto a video (text-to-video) a partir de prompts descriptivos.
- Generacion de imagen a video (image-to-video), usando una imagen de entrada como condicion inicial.
- Generacion de video con audio (audio-video), gracias al autoencoder de audio incluido en el pipeline.
- Codificacion de keyframes automatica mediante VAE para condicionar la generacion.
- Condicionamiento multimodal por texto e imagen a traves del codificador Qwen3-VL.
- Cuantizacion en 8 bits (Int8WeightOnly) y 8 bits en punto flotante (Float8WeightOnly) para reducir huella de memoria.
- Soporte de ejecucion en Hugging Face Spaces ZeroGPU mediante el decorador spaces y rutas en /dev/shm.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento (thinking mode).

## Casos de uso

- Generacion de clips publicitarios cortos a partir de texto: el modelo permite crear videos con audio sincronizado directamente desde una descripcion, util para prototipado rapido de piezas creativas sin equipos de grabacion.
- Animacion de storyboards: a partir de una imagen clave (image-to-video) se puede animar un frame estatico de un storyboard, manteniendo coherencia visual mediante el bloque de keyframes por VAE.
- Prototipado de escenas cinematograficas: los equipos de preproducion pueden generar tomas de prueba con audio para evaluar ritmo y encuadre antes de rodar.
- Creacion de contenido para redes sociales: generacion de videos cortos con sonido a partir de prompts, adecuado para pruebas de concepto y demos internas.
- Investigacion en generacion multimodal video-audio: el pipeline modular de diffusers permite sustituir o ajustar pasos (denoise, timesteps, codificacion de texto) para experimentos academicos sobre sincronizacion audiovisual.
- Experimentacion con cuantizacion de modelos de difusion: el codigo de ejemplo con torchao Int8/FP8 permite comparar calidad y consumo de memoria en distintas configuraciones de cuantizacion para modelos de video de gran porte.
- Fine-tuning adicional sobre un modelo ya podado: al partir de MiniMax-H3-Pruned, es una base para quien quiera adaptar el modelo a dominios concretos sin cargar la variante completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de video (FVD, CLIP-score, sincronizacion audio-video u otras), ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 20.111 millones de parametros en precision completa (fp16/bf16) se rozarian los 40 GB solo en pesos, y el repositorio ocupa 40,2 GB. Con cuantizacion Int8 o FP8 via torchao la huella se reduce aproximadamente a la mitad, aunque la model card no aporta cifras medidas.
- GPU recomendadas: no se especifican. Por tamano, el modelo completo en fp16 requeriria GPUs de datacenter como A100 80 GB o H100 80 GB; con cuantizacion podria caber en GPUs de 24-48 GB como RTX 4090, L40S o A6000, aunque no se confirma en la documentacion.
- Cabe en GPU de consumo: no hay confirmacion. El ejemplo de la model card apunta a Hugging Face Spaces con ZeroGPU, lo que sugiere ejecucion en GPUs compartidas de mayor capacidad, no en consumer.
- Opciones de despliegue: pipeline modular de diffusers con torchao para cuantizacion, integracion con Hugging Face Spaces (spaces y /dev/shm), y descarga del repositorio diffusers propio del autor (ibyteohdear/diffusers) para disponer de los bloques MiniMax-H3. No se documentan vLLM, llama.cpp ni Ollama, logicamente por tratarse de un modelo de difusion y no de un LLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sulphur-3-raw (ibyteohdear) | 20,1 B | no disponible | no disponible | no disponible | Hugging Face, diffusers |
| MiniMax-H3-Pruned (multimodalart) | no disponible en la ficha | no disponible | no disponible | no disponible | Hugging Face |
| MiniMax-H3 (familia original) | no disponible en la ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa frente a alternativas de la misma categoria. La comparacion se limita a la relacion de derivacion declarada en los metadatos: Sulphur-3-raw es un fine-tuning de multimodalart/MiniMax-H3-Pruned, y el codigo asume las clases y bloques modulares de MiniMax-H3 en diffusers.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explicita no se puede asumir permiso de uso comercial; conviene contactar con el autor antes de cualquier despliegue en produccion.
- Contenido clasificado como "not-for-all-audiences": la model card advierte de que el modelo no es apto para todo publico, lo que restringe su uso en productos abiertos o plataformas con politicas de contenido estrictas.
- Etiqueta "10eros" en la model card: su significado no se aclara; podria referirse a contenido para adultos y refuerza la advertencia anterior.
- Riesgo de alucinacion audiovisual: como todo modelo de difusion generativa, puede producir artefactos en video y desincronizacion entre audio e imagen; no hay metricas que cuantifiquen este riesgo.
- Idiomas no documentados: no se declara que idiomas acepta el prompt, por lo que el soporte multilingue es incierto.
- Sin datos de entrenamiento ni de alineacion: se desconocen la composicion del dataset y si se aplicaron filtros de seguridad o tecnicas de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos.
- Dependencia de codigo externo: el ejemplo descarga un repositorio diffusers propio del autor (ibyteohdear/diffusers) y encoders Qwen3-VL modificados; hay que revisar y versionar esas dependencias en produccion.
- Requisitos de memoria muy altos: 40,2 GB de repositorio y mas de 20.000 millones de parametros implican una huella dificil de gestionar en entornos no preparados.
- Modelo base podado: al derivar de MiniMax-H3-Pruned, puede heredar perdidas de calidad respecto al modelo original completas, sin que haya datos publicados al respecto.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3-raw
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Repositorio diffusers del autor (referenciado en la model card): https://huggingface.co/ibyteohdear/diffusers
- Encoder de texto Qwen3-VL 32B en 4 bits (usado por defecto): https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Encoder de texto alternativo (Qwen3-VL 8B abliterado): https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3
- Encoder de texto alternativo (Qwen3-VL 4B abliterado): https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2
- Libreria diffusers: https://github.com/huggingface/diffusers
- Libreria torchao (cuantizacion): https://github.com/pytorch/ao

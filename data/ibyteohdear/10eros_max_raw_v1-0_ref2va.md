# ibyteohdear/10Eros_Max_raw_v1.0_ref2va

## Resumen

10Eros_Max_raw_v1.0_ref2va es un modelo de difusion para generacion de video a partir de texto, imagen y audio, publicado en Hugging Face por el usuario ibyteohdear. Se trata de un ajuste fino (finetune) del modelo base multimodalart/MiniMax-H3-Pruned, que a su vez deriva de la familia MiniMax-H3, y esta empaquetado en la libreria diffusers con pesos en formato safetensors.

El modelo ocupa 40,2 GB en el repositorio y sus metadatos del Hub declaran 20.111.462.920 parametros de pesos completos. La etiqueta not-for-all-audiences indica que el ajuste esta orientado a contenido para adultos, y la nomenclatura "ref2va" sugiere un pipeline de referencia a video con audio (referencia + video + audio). El pipeline declarado en el Hub es image-to-video, y las etiquetas incluyen text-to-video, image-to-video y audio-video.

Es relevante porque ejemplifica la practica actual de finetunear modelos de video generativo de gran tamano con codigo personalizado (custom_code) y pipelines modulares de diffusers, ademas de recurrir a cuantizacion (torchao: int8 y float8 weight-only) para reducir el coste de inferencia. La model card no aporta documentacion narrativa: solo incluye un script de Python extenso con la infraestructura de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion modular sobre MiniMax-H3 (pipeline image-to-video / text-to-video / audio-video); tipo exacto de backbone no disponible |
| Parametros totales | 20.111.462.920 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El codigo de ejemplo contempla cuantizacion con torchao (Int8WeightOnlyConfig y Float8WeightOnlyConfig); no se documentan cuantizaciones GGUF publicadas |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo se distribuya como un conjunto de componentes de diffusers para MiniMax-H3: autoencoder de video (AutoencoderKLMiniMaxH3), autoencoder de audio (AutoencoderKLMiniMaxH3Audio), un pipeline modular con pasos de preparacion de latentes, layout, timesteps, denoising y decodificacion, y un codificador de texto basado en Qwen3-VL (el codigo referencia Qwen3-VL-32B cuantizado en NF4, y variantes de 4B y 8B "abliterated" de prithivMLmods). La presencia de Qwen3-VL como encoder sugiere condicionamiento multimodal (texto e imagen) en el proceso de generacion.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La model card no describe el metodo de entrenamiento del ajuste fino; unicamente se sabe que parte de multimodalart/MiniMax-H3-Pruned. El codigo incluye pasos especificos de "AutoKeyframe VAE encoder", lo que apunta a condicionamiento por keyframes ademas de la referencia inicial.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video), pipeline declarado en el Hub.
- Generacion de video con audio (audio-video).
- Condicionamiento por referencia y keyframes (nomenclatura ref2va y pasos de AutoKeyframe VAE).
- Codificacion de prompts mediante Qwen3-VL, lo que permite prompts multimodales (texto e imagen).
- Ejecucion con cuantizacion int8/float8 weight-only mediante torchao.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues explicitas.

## Casos de uso

- Generacion de clips para contenido para adultos: el ajuste esta etiquetado como not-for-all-audiences, por lo que su uso previsto es la produccion de video para adultos a partir de prompts de texto o imagenes de referencia.
- Prototipado de video a partir de una imagen fija: usar el pipeline image-to-video para animar retratos o imagenes de producto con movimiento controlado por prompt.
- Creacion de video con audio sincronizado: la variante audio-video permite generar clips con pista de audio asociada, util para piezas cortas promocionales o musicales.
- Control por keyframes: los pasos de AutoKeyframe VAE permiten fijar fotogramas clave intermedios para dirigir la animacion, util en storyboards y previsualizacion.
- Investigacion en difusion de video: el modelo sirve como caso de estudio de finetuning de MiniMax-H3 con pipelines modulares de diffusers y cuantizacion torchao.
- Experimentacion con condicionamiento multimodal: al usar Qwen3-VL como encoder, permite evaluar prompts que combinan texto e imagen de referencia.
- Despliegue en entornos con VRAM limitada: el codigo de ejemplo aplica cuantizacion int8/float8 weight-only para reducir el consumo de memoria en GPUs de gama alta consumer o profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 20,1 mil millones de parametros, en bfloat16 los pesos rondan los 40 GB, por lo que se requiere al menos una GPU con 48 GB o mas (A100 80 GB, H100, L40S 48 GB) para inferencia sin cuantizar.
- Con cuantizacion int8 o float8 weight-only (contemplada en el codigo) los pesos bajan aproximadamente a 20 GB, lo que podria permitir ejecucion en GPUs de 24 GB (RTX 4090, RTX 3090) segun el overhead del VAE y del encoder Qwen3-VL.
- El encoder de texto por defecto en el codigo es Qwen3-VL-32B cuantizado en NF4 (repo ibyteohdear/qwen3_vl_32b_bnb_nf4), que anade requisitos de memoria adicionales; existen variantes mas pequenas (Qwen3-VL-4B y 8B) si se activa el flag CLIP.
- No cabe en GPUs consumer de 8-16 GB sin cuantizacion agresiva no documentada.
- Opciones de despliegue: diffusers (libreria declarada), con pipelines modulares de MiniMax-H3 y soporte de torchao; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no son habituales para modelos de difusion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| 10Eros_Max_raw_v1.0_ref2va | 20,1 B | No disponible | No disponible | Hugging Face (diffusers, safetensors) |
| multimodalart/MiniMax-H3-Pruned (modelo base) | No disponible | No disponible | No disponible | Hugging Face |
| MiniMax-H3 (familia original) | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Contenido para adultos: la etiqueta not-for-all-audiences indica que el modelo esta ajustado para material sensible; no es apto para uso general ni para entornos sin control de edad.
- Licencia no disponible: al no declararse licencia, no se puede asumir permiso para uso comercial; es necesario contactar con el autor o consultar el repositorio base.
- Documentacion muy escasa: la model card solo contiene codigo de ejecucion sin explicar el entrenamiento, los datos ni las limitaciones conocidas.
- Riesgo de alucinacion visual y artefactos: como todo modelo de difusion de video, puede generar incoherencias temporales, anatomias incorrectas o texto ilegible.
- Dependencia de codigo personalizado: el uso requiere custom_code y un fork de diffusers (ibyteohdear/diffusers), lo que complica la reproducibilidad y el mantenimiento.
- Requisitos de memoria elevados: 40,2 GB de repositorio y 20,1 B parametros implican infraestructura de GPU profesional o cuantizacion.
- Idiomas no declarados: no hay garantia de soporte multilingue en los prompts.
- Sin benchmarks publicados: no es posible evaluar su calidad frente a alternativas con datos objetivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibyteohdear/10Eros_Max_raw_v1.0_ref2va
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Fork de diffusers referenciado en el codigo: https://huggingface.co/ibyteohdear/diffusers
- Encoder de texto por defecto: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Encoders alternativos (Qwen3-VL 4B/8B abliterated): https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2 y https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3

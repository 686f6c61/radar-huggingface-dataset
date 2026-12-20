# ibyteohdear/Sulphur-3

## Resumen

Sulphur-3 es un modelo de generacion de video multimodal publicado por el usuario ibyteohdear en Hugging Face, distribuido en formato diffusers y construido como un ajuste fino (finetune) del modelo base multimodalart/MiniMax-H3-Pruned. Su pipeline declarado es image-to-video, y las etiquetas del repositorio indican soporte para text-to-video, image-to-video y audio-video, es decir, generacion de video con audio asociado.

El modelo cuenta con aproximadamente 20.111.462.920 parametros segun los metadatos del Hub y un tamano de repositorio de 40,2 GB, lo que lo situa en la categoria de modelos de difusion de gran escala para video. La model card incluye un script de inferencia extenso basado en diffusers modular pipelines, con un codificador de texto Qwen3-VL (en variantes de 4B, 8B o 32B cuantizado en NF4) y autoencoders especificos MiniMaxH3 para video y audio.

Es relevante ahora porque ilustra el ecosistema de ajustes finos comunitarios sobre arquitecturas de video-audio de nueva generacion (MiniMax H3), con soporte de cuantizacion Int8/Float8 via torchao y despliegue en Hugging Face Spaces. No obstante, la informacion disponible sobre el modelo es escasa: no hay licencia declarada, no se especifican idiomas y la model card no documenta datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video y audio (pipeline MiniMax-H3, libreria diffusers) |
| Parametros totales | 20.111.462.920 (segun metadatos del Hub) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Int8WeightOnlyConfig y Float8WeightOnlyConfig (torchao); el codificador de texto puede usar NF4 (bnb) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 40,2 GB) |

## Arquitectura y entrenamiento

Sulphur-3 se distribuye como un pipeline modular de diffusers para MiniMax-H3. El script de la model card importa componentes especificos: AutoencoderKLMiniMaxH3 y AutoencoderKLMiniMaxH3Audio (autoencoders separados para video y audio), junto con bloques modulares de preparacion de latentes, layout, timesteps, denoise, codificacion de texto y decodificacion. El codificador de texto es un Qwen3VLForConditionalGeneration, con opciones de 4B, 8B o 32B (este ultimo en cuantizacion NF4 mediante bitsandbytes). El pipeline expone etapas de generacion y refinamiento (REFINE) y soporta codificacion automatica de keyframes mediante MiniMaxH3AutoKeyframeVaeEncoderStep.

No se dispone de informacion sobre el numero de tokens o horas de video utilizados en el entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o preferencia humana. Tampoco se documentan innovaciones tecnicas propias mas alla de las heredadas del pipeline MiniMax-H3 y de las utilidades de cuantizacion torchao incluidas en el codigo de inferencia. El modelo base declarado es multimodalart/MiniMax-H3-Pruned, lo que sugiere que Sulphur-3 es un ajuste fino sobre una version podada de MiniMax-H3.

## Capacidades

- Generacion de video a partir de texto (text-to-video), segun las etiquetas del repositorio.
- Generacion de video a partir de imagen (image-to-video), pipeline principal declarado.
- Generacion conjunta de audio y video (audio-video), con autoencoder de audio dedicado.
- Codificacion automatica de keyframes para control de la generacion.
- Cuantizacion de pesos en Int8 y Float8 para reducir requisitos de memoria.
- Integracion con diffusers modular pipelines y con Hugging Face Spaces (soporte de spaces y SPACES_ZERO_GPU en el script).
- Soporte de etiquetas de contenido para audiencias adultas (not-for-all-audiences) y etiqueta "10eros".
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Prototipado de video generativo a partir de imagenes: el pipeline image-to-video permite animar fotografias o ilustraciones para pruebas de concepto creativas, usando el autoencoder de video MiniMaxH3 para mantener coherencia temporal.
- Generacion de clips con audio sincronizado: gracias al autoencoder de audio dedicado (AutoencoderKLMiniMaxH3Audio), el modelo puede producir video con pista sonora asociada, util en demos de doblaje o ambientes sonoros.
- Investigacion sobre ajustes finos de modelos de video: al ser un finetune de MiniMax-H3-Pruned, sirve como referencia para estudiar tecnicas de poda y ajuste en modelos de difusion de video de gran escala.
- Experimentacion con cuantizacion en difusion de video: el script incluye configuraciones Int8 y Float8 de torchao, lo que permite evaluar el impacto de la cuantizacion en calidad y memoria en pipelines de video.
- Demos interactivas en Hugging Face Spaces: el codigo detecta SPACES_ZERO_GPU y usa /dev/shm como directorio base, facilitando el despliegue en Spaces con GPU zero o limitada.
- Control de generacion mediante keyframes: el bloque MiniMaxH3AutoKeyframeVaeEncoderStep permite condicionar la generacion con fotogramas clave, util para storyboards y animaticos.
- Evaluacion de pipelines modulares de diffusers: el modelo emplea SequentialPipelineBlocks y ModularPipelineBlocks, sirviendo como caso practico de la API modular de diffusers para video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 20.111 millones de parametros en safetensors (40,2 GB en el repo), la inferencia en precision completa requiere del orden de 40 GB o mas solo para pesos, mas activaciones y autoencoders de video y audio. Las opciones de cuantizacion Int8 y Float8 de torchao reducen este requisito aproximadamente a la mitad en pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria esperar GPU de datacenter como A100 80GB o H100 para precision completa; no se confirma en la documentacion.
- Cabe en consumer GPU: no disponible. El script usa device = "cuda" si esta disponible y permite cuantizacion, pero no se documenta si cabe en RTX 4090 (24 GB) u otras consumer GPU.
- Opciones de despliegue: diffusers (modular pipelines), Hugging Face Spaces (con soporte SPACES_ZERO_GPU), torchao para cuantizacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de video.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sulphur-3 | 20.111.462.920 | No disponible | No disponible | No disponible | Hugging Face (ibyteohdear/Sulphur-3) |
| multimodalart/MiniMax-H3-Pruned (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| MiniMax-H3 (arquitectura de referencia) | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria (modelos de difusion de video con audio). Las unicas referencias claras son el modelo base multimodalart/MiniMax-H3-Pruned y la familia MiniMax-H3, de los que no se han proporcionado especificaciones detalladas.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del modelo, lo que impide confirmar si se permite uso comercial o redistribucion. Es un riesgo relevante para produccion.
- Etiqueta not-for-all-audiences y "10eros": el repositorio declara contenido para audiencias adultas, lo que puede limitar su uso en entornos comerciales o publicos y exige controles de moderacion.
- Idiomas no disponibles: no se documenta que idiomas soporta el codificador de texto ni la generacion, aunque el codificador Qwen3-VL sugiere cobertura multilingue no confirmada.
- Sin benchmarks: no hay datos publicados de calidad de generacion, fidelidad temporal ni sincronizacion audio-video, por lo que no se puede evaluar su rendimiento frente a alternativas.
- Sin documentacion de entrenamiento: se desconoce el dataset, el numero de pasos de ajuste y si hubo filtrado de contenido, lo que dificulta evaluar sesgos y riesgo de alucinacion visual.
- Dependencia de codigo personalizado: el repositorio usa custom_code y un snapshot de un repo diffusers propio (ibyteohdear/diffusers), lo que anade fragilidad en la reproducibilidad y en la cadena de suministro.
- Requisitos de memoria elevados: 20.111 millones de parametros y 40,2 GB de repo implican infraestructura de GPU significativa, con incertidumbre sobre si cabe en GPU consumer.
- Riesgo de contenido inapropiado: por las etiquetas de audiencia adulta, el modelo puede generar contenido no apto para todos los publicos sin salvaguardas documentadas.
- Repositorio con 0 likes y 6850 descargas: la adopcion y validacion comunitaria son limitadas, lo que reduce la confianza en su estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Repositorio diffusers referenciado en el script: https://huggingface.co/ibyteohdear/diffusers
- Codificador de texto Qwen3-VL 32B NF4: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4_v2
- Codificador de texto alternativo Qwen3-VL 8B: https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3
- Codificador de texto alternativo Qwen3-VL 4B: https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2

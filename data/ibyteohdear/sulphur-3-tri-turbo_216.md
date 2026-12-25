# ibyteohdear/Sulphur-3-tri-turbo_216

## Resumen

Sulphur-3-tri-turbo_216 es un modelo de difusion para generacion de video (texto a video, imagen a video y audio-video) publicado en Hugging Face por el usuario ibyteohdear. Se distribuye como un ajuste fino (finetune) del checkpoint multimodalart/MiniMax-H3-Pruned, que a su vez deriva del modelo MiniMax-H3. El pipeline declarado en el Hub es image-to-video y la libreria de inferencia es diffusers, con codigo personalizado (custom_code) y pesos en safetensors.

El modelo cuenta con aproximadamente 20.111.462.920 parametros (unos 20,1 mil millones) segun los metadatos completos del Hub, lo que lo situa en la categoria de modelos de video de gran escala. El repositorio ocupa 241,4 GB, coherente con un conjunto de pesos de esa magnitud junto con componentes auxiliares. La model card describe un flujo de inferencia que combina un codificador de texto basado en Qwen3-VL (variantes de 4B, 8B o 32B en cuantizacion, seleccionables mediante el codigo), autoencoders VAE especificos de MiniMax-H3 para video y audio, y etapas modulares de preparacion de latentes, denoising y decodificacion.

Su relevancia actual radica en que extiende un modelo base de video a un ajuste comunitario orientado a contenido para adultos (etiqueta not-for-all-audiences) y con soporte de audio-video, algo poco frecuente en modelos abiertos de este tamano. La licencia no esta declarada en la informacion disponible, lo que condiciona cualquier evaluacion para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion sobre backbone MiniMax-H3 (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 20.111.462.920 (aprox. 20,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Codigo de inferencia con soporte de cuantizacion torchao Int8WeightOnly y Float8WeightOnly; el codificador de texto se referencia en variantes bnb nf4 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 241,4 GB) |
| Pipeline declarado | image-to-video |
| Modelo base | multimodalart/MiniMax-H3-Pruned |
| Libreria | diffusers (con custom_code) |
| Descargas / likes | 1715 descargas / 0 likes |

## Arquitectura y entrenamiento

El modelo se construye como un ajuste fino del checkpoint MiniMax-H3-Pruned dentro del ecosistema diffusers. El codigo de la model card muestra un pipeline modular compuesto por bloques secuenciales: preparacion de latentes, preparacion de layout, fijacion de timesteps, denoising y decodificacion. Los componentes incluyen AutoencoderKLMiniMaxH3 (video) y AutoencoderKLMiniMaxH3Audio (audio), lo que confirma que el modelo genera y decodifica tanto video como pista de audio en el mismo flujo.

El codificador de texto se selecciona dinamicamente entre variantes de Qwen3-VL (4B, 8B o 32B), con la variante de 32B en cuantizacion NF4 como opcion por defecto en el codigo publicado. Esto sugiere un condicionamiento multimodal del prompt, aunque la model card no detalla si el finetune entrena tambien el codificador o solo el modulo de difusion. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica de atencion o decodificacion especulativa.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de una imagen de referencia (image-to-video), que es el pipeline declarado.
- Generacion conjunta de audio y video (audio-video) mediante el autoencoder de audio dedicado.
- Condicionamiento de prompt multimodal a traves de un codificador Qwen3-VL seleccionable.
- Ejecucion sobre GPU consumer o de datacenter con cuantizacion Int8/Float8 (torchao) y NF4 (bitsandbytes) para el codificador de texto.
- Compatibilidad con Hugging Face Spaces (el codigo detecta SPACES_ZERO_GPU y usa /dev/shm como directorio base).
- Ajuste orientado a contenido para adultos (etiqueta not-for-all-audiences).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni thinking mode.

## Casos de uso

- Generacion de clips para publicidad y redes sociales: el modelo produce video a partir de una imagen clave, lo que permite crear variaciones de un anuncio fijo con prompts de texto y mantener la coherencia visual de la escena.
- Prototipado de storyboards audiovisuales: la generacion conjunta de video y audio (via AutoencoderKLMiniMaxH3Audio) permite obtener borradores con pista sonora sin un pipeline separado de audio.
- Animacion de ilustraciones y conceptos: el pipeline image-to-video es adecuado para dar movimiento a ilustraciones fijas en flujos de preproduccion, manteniendo la composicion de la imagen de entrada.
- Contenido creativo para adultos: la etiqueta not-for-all-audiences y el ajuste sobre MiniMax-H3-Pruned indican que el modelo esta pensado para este nicho, con la advertencia de que la licencia no esta declarada.
- Investigacion en difusion de video: investigadores pueden usar el checkpoint para estudiar el efecto de finetunes comunitarios sobre MiniMax-H3, comparando contra el modelo base.
- Experimentacion con cuantizacion en produccion: el codigo soporta Int8WeightOnly, Float8WeightOnly y NF4, lo que permite medir el compromiso entre calidad de video y memoria GPU en entornos limitados.
- Generacion de audio-video sincronizado en pipelines de postproduccion: el autoencoder de audio puede decodificar pistas generadas junto al video, aunque no hay documentacion sobre sincronizacion exacta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se reportan metricas de calidad de video (FVD, CLIP-score), ni tiempos de generacion, ni evaluaciones comparativas contra MiniMax-H3-Pruned u otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 20,1 mil millones de parametros, en precision completa (fp32) se superan los 80 GB; en bf16 se situa alrededor de 40 GB solo para los pesos de difusion, a lo que se suma el codificador Qwen3-VL (hasta 32B en NF4) y los VAE de video y audio.
- GPU recomendadas: A100 80GB o H100 80GB para ejecucion en bf16 sin compresion agresiva. El repo de 241,4 GB sugiere que la descarga completa requiere espacio en disco equivalente.
- GPU consumer: no cabe en RTX 4090 (24 GB) en bf16 con los pesos completos; seria necesario cuantizar (Int8/Float8 con torchao, NF4 para el codificador) y probablemente descargar pesos en streaming.
- Opciones de despliegue: diffusers (libreria declarada), con bloques modulares minimax_h3. El codigo referencia Hugging Face Spaces y usa /dev/shm cuando SPACES_ZERO_GPU esta activo, lo que indica despliegue en Spaces con GPU Zero.
- Latencia y throughput: no disponible. El codigo incluye barras de progreso por etapas (ENCODING, GENERATE, REFINE) pero no publica tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sulphur-3-tri-turbo_216 | 20,1 mil millones | no disponible | no disponible | Hugging Face (1715 descargas) |
| MiniMax-H3-Pruned (base) | no disponible | no disponible | no disponible | Hugging Face (multimodalart/MiniMax-H3-Pruned) |
| MiniMax-H3 (modelo original) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento (benchmarks, FVD, tiempos) para estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad. Otros modelos de video de tamano comparable (por ejemplo, familias de difusion de video de 10 a 20 mil millones de parametros) no se han podido verificar con los datos disponibles.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido. Cualquier despliegue en produccion requiere aclarar la licencia con el autor.
- Etiqueta not-for-all-audiences y tag 10eros: el modelo esta orientado a contenido para adultos; puede generar material no apto para todos los publicos y no se documentan filtros de seguridad.
- Riesgo de alucinacion visual y artefactos: al ser un modelo de difusion, puede producir incoherencias temporales, deformaciones y audio desincronizado; no hay evaluacion publicada de calidad.
- Sin datos de entrenamiento: se desconoce la composicion del dataset, posibles sesgos y si se aplicaron tecnicas de mitigacion.
- Tamano del repo (241,4 GB) y dependencia de codigo personalizado (custom_code): la inferencia requiere descargar un repositorio muy grande y ejecutar codigo no auditado del autor, lo que introduce riesgo de seguridad.
- Dependencia de un codificador Qwen3-VL externo: el codigo apunta a repositorios de terceros (prithivMLmods/Qwen3-VL-*, ibyteohdear/qwen3_vl_32b_bnb_nf4_v2) cuya disponibilidad y licencia condicionan el funcionamiento.
- Idiomas no especificados: no hay garantia de calidad multilingue en los prompts.
- Sin benchmarks ni tiempos de inferencia publicados: no es posible estimar SLA de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3-tri-turbo_216
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Repositorio de diffusers referenciado en el codigo: https://huggingface.co/ibyteohdear/diffusers
- Codificador de texto por defecto referenciado: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4_v2
- Codificadores alternativos referenciados: https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2 y https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3

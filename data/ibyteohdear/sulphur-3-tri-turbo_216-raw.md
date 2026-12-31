# ibyteohdear/Sulphur-3-tri-turbo_216-raw

## Resumen

Sulphur-3-tri-turbo_216-raw es un modelo de difusion para generacion de video, publicado por el usuario ibyteohdear en Hugging Face el 15 de diciembre de 2026, con una actualizacion el 30 de diciembre de 2026. Se trata de un ajuste fino (finetune) del modelo base multimodalart/MiniMax-H3-Pruned y se distribuye con la libreria diffusers, con un pipeline declarado de image-to-video. Los tags de la model card lo clasifican como soporte de text-to-video, image-to-video y audio-video, ademas de llevar la etiqueta not-for-all-audiences y la marca 10eros.

El modelo ocupa 80,5 GB en el repositorio y sus metadatos del Hub indican 20.111.462.920 parametros de pesos completos, es decir, en torno a 20.100 millones de parametros. El codigo publicado en la model card no es una descripcion tecnica, sino un script de inferencia que revela parte de la arquitectura: usa autoencoders especificos de MiniMax-H3 para video y audio (AutoencoderKLMiniMaxH3 y AutoencoderKLMiniMaxH3Audio), un encoder de texto basado en la familia Qwen3-VL y un pipeline modular de diffusers con pasos de preparacion de latentes, layout, timesteps, denoising y decodificacion.

Es relevante ahora porque ejemplifica una tendencia creciente en modelos open source: adaptaciones cuantizadas y fintuneadas de modelos de video con audio integrado, empaquetadas en repositorios de gran tamano, ejecutadas en tarjetas de consumo o en Hugging Face Spaces mediante scripts de inferencia personalizados. La informacion tecnica publicada por el autor es escasa: no hay descripcion de dataset, hiperparametros, benchmarks ni licencia explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion multimodal (video y audio) basado en MiniMax-H3, con autoencoders VAE para video y audio y encoder de texto condicional; el codigo de inferencia usa AutoencoderKLMiniMaxH3, AutoencoderKLMiniMaxH3Audio y Qwen3VLForConditionalGeneration |
| Parametros totales | 20.111.462.920 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el script de inferencia contempla Int8WeightOnlyConfig y Float8WeightOnlyConfig de torchao, asi que soporta cuantizacion int8 y fp8 weight-only de forma implicita |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo con libreria diffusers; tamano 80,5 GB) |

## Arquitectura y entrenamiento

El modelo se apoya en MiniMax-H3, que el pipeline de diffusers expone como un modelo de difusion modular con modulos especificos: MiniMaxH3SetupStep, MiniMaxH3TextEncoderStep, MiniMaxH3PrepareLatentsStep, MiniMaxH3PrepareLayoutStep, MiniMaxH3SetTimestepsStep, MiniMaxH3DenoiseStep, MiniMaxH3AutoKeyframeVaeEncoderStep y MiniMaxH3DecodeStep. La generacion combina latentes de video y de audio, lo que confirma que la arquitectura es multimodal en salida (video con pista de audio). El encoder de texto condicional pertenece a la familia Qwen3-VL: el script usa por defecto un checkpoint de 32B en cuantizacion NF4 y bnb (ibyteohdear/qwen3_vl_32b_bnb_nf4) y ofrece variantes abliteradas de 4B y 8B de prithivMLmods como alternativas cuando el flag CLIP esta activo.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si hubo RLHF, DPO o cualquier otra etapa de alineacion. El modelo es un finetune de multimodalart/MiniMax-H3-Pruned, por lo que hereda la base de MiniMax-H3 reducida; el nombre "tri-turbo_216" sugiere un ajuste orientado a inferencia rapida (menos pasos) y a una configuracion de 216, aunque el autor no documenta el significado de estos sufijos. Tampoco se documentan innovaciones tecnicas propias, como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de video a partir de texto (tag text-to-video).
- Generacion de video a partir de una imagen (pipeline image-to-video, declarado en el Hub).
- Generacion conjunta de audio y video (tag audio-video y presencia de AutoencoderKLMiniMaxH3Audio).
- Condicionamiento de texto mediante un encoder de la familia Qwen3-VL, con variantes de 4B, 8B y 32B cuantizado a NF4.
- Pipeline de diffusers en formato modular, con pasos encadenados de layout, latentes, timesteps y denoising.
- Soporte de cuantizacion int8 y fp8 weight-only via torchao en el script de inferencia.
- Ejecucion en Hugging Face Spaces ZeroGPU reflejada en el codigo (uso de spaces y torchao).
- Contenido marcado como not-for-all-audiences y asociado a la etiqueta 10eros, lo que implica generacion de contenido para adultos no apto para todos los publicos.

## Casos de uso

- Prototipado de cortos audiovisuales: el modelo genera video y audio de forma conjunta, por lo que puede usarse para crear clips breves con pista sonora en una sola pasada y evaluar ideas de guion antes de invertir en produccion.
- Generacion de video desde imagen fija para redes sociales: admite image-to-video, lo que permite animar un fotograma clave o un producto en una pieza vertical; encaja en flujos de marketing donde la entrada es una fotografia.
- Experimentacion de investigadores en difusion multimodal: los modulos MiniMax-H3 expuestos en diffusers permiten sustituir el encoder de texto (Qwen3-VL de 4B, 8B o 32B) y estudiar el impacto en la salida sin reentrenar el modelo completo.
- Integracion en aplicaciones de generacion creativa para adultos: la etiqueta not-for-all-audiences y 10eros identifican el modelo como apto para contenido para adultos; conviene usarlo en plataformas con verificacion de edad y moderacion.
- Generacion de video en entornos con GPU limitada mediante cuantizacion int8 o fp8: el script ya contempla torchao con Int8WeightOnlyConfig y Float8WeightOnlyConfig, de modo que se puede reducir el peso del checkpoint en memoria a costa de calidad.
- Evaluacion comparativa de checkpoints: al ser un finetune de MiniMax-H3-Pruned, sirve como variante de referencia para comparar ajustes ligeros sobre el modelo base en tareas de texto a video con audio.
- Demostraciones en Hugging Face Spaces ZeroGPU: el codigo incluye logica especifica para SPACES_ZERO_GPU y almacenamiento en /dev/shm, lo que facilita montar una demo interactiva sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 20.111.462.920 parametros y pesos en fp16/bf16, el modelo requiere aproximadamente 40 GB solo para pesos, mas los autoencoders de video y audio y el encoder de texto condicional, que anaden decenas de GB si se ejecuta el checkpoint Qwen3-VL de 32B en NF4. La cuantizacion int8 o fp8 reduce el peso del modelo principal a unos 20 GB, pero no elimina la huella del encoder y los VAE.
- GPU recomendadas: no disponibles. Por tamano del repositorio (80,5 GB) y el numero de parametros, hacen falta accelerators de centro de datos como A100 80 GB, H100 80 GB o H200; el script contempla Hugging Face Spaces ZeroGPU, que puede encajar en perfiles de 40 a 80 GB.
- Cabe en GPU de consumo: no hay datos oficiales. Con cuantizacion int8/fp8 y descargando a disco el encoder de texto podria intentarse en una RTX 4090 (24 GB) solo si se trocea el pipeline, algo que la model card no documenta ni garantiza.
- Opciones de despliegue: diffusers con el pipeline modular minimax_h3, torchao para cuantizacion, accelerate para offload y Hugging Face Spaces; el codigo explicito no usa vLLM, llama.cpp ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sulphur-3-tri-turbo_216-raw | 20.111.462.920 | No disponible | No disponible | No disponible | 1.631 descargas, 0 likes |
| multimodalart/MiniMax-H3-Pruned (base) | No disponible | No disponible | No disponible | No disponible | Disponible en Hugging Face |
| Otros modelos de video con audio (p. ej. familia MiniMax-H3 original) | No disponible en esta ficha | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se especifica si el modelo admite uso comercial; en produccion hay que asumir restricciones hasta que el autor lo aclare.
- Contenido para adultos (not-for-all-audiences, 10eros): no es apto para todos los publicos y puede requerir moderacion, verificacion de edad y filtros en la aplicacion que lo integre.
- Model card practicamente vacia: solo contiene el script de inferencia, sin descripcion de entrenamiento, dataset, hiperparametros ni evaluaciones; la reproducibilidad tecnica es baja.
- Sin idiomas declarados: no se puede garantizar calidad multilingue en las instrucciones de texto.
- Riesgo de alucinacion y artefactos propio de los modelos de difusion de video: no hay benchmarks que permitan cuantificarlo.
- Hereda del modelo base MiniMax-H3-Pruned cualquier sesgo y limitacion, sin que exista documentacion publicada al respecto en esta ficha.
- Requisitos de hardware elevados: 80,5 GB de repositorio y en torno a 20.100 millones de parametros implican infraestructura de centro de datos o cuantizacion agresiva con perdida de calidad.
- El codigo de la model card descarga dependencias personalizadas (ibyteohdear/diffusers) y tokens de Hugging Face: conviene auditar ese codigo antes de ejecutarlo en produccion.
- No hay soporte documentado de tool calling, function calling ni agentes, que no aplican a un modelo de generacion de video.

## Enlaces

- Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3-tri-turbo_216-raw
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Repositorio de diffusers referenciado en la model card: https://huggingface.co/ibyteohdear/diffusers
- Encoder de texto Qwen3-VL 32B en NF4: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Variante de encoder Qwen3-VL 4B (abliterada v2): https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2
- Variante de encoder Qwen3-VL 8B (abliterada v3): https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3

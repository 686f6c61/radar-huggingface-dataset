# DewTechAI/HunyuanVideo-Avatar

## Resumen

HunyuanVideo-Avatar es un modelo de difusion multimodal basado en un transformer MM-DiT para animacion de humanos guiada por audio. Lo desarrolla Tencent Hunyuan y esta publicado en el repositorio de Hugging Face `tencent/HunyuanVideo-Avatar`; la copia bajo el identificador `DewTechAI/HunyuanVideo-Avatar` es un espejo de terceros (0 descargas, 0 likes) con el mismo contenido descrito en la model card.

El modelo resuelve tres problemas concretos de la animacion de avatares: generar videos dinamicos manteniendo la consistencia del personaje, alinear la emocion facial con el audio de entrada y soportar dialogos con multiples personajes en un mismo plano. Para ello introduce un modulo de inyeccion de imagen del personaje, un Audio Emotion Module (AEM) que transfiere emociones desde una imagen de referencia y un Face-Aware Audio Adapter (FAA) que aísla cada personaje a nivel de latentes mediante mascaras faciales.

Es relevante por su relevancia practica en la generacion de videos talking avatar de alta fidelidad con control de emocion y multiples personajes. El repositorio pesa 80,8 GB y el pipeline declarado es `image-to-video`. La informacion disponible no detalla el numero de parametros, la longitud de contexto ni la licencia exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer multimodal (MM-DiT) con Character Image Injection, Audio Emotion Module (AEM) y Face-Aware Audio Adapter (FAA) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Soporte de inferencia en fp8 (`--use-fp8`, checkpoint `mp_rank_00_model_states_fp8.pt`) y modo `--infer-min` para muy poca VRAM |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio); checkpoints `.pt` en el codigo de referencia (`mp_rank_00_model_states.pt`, `mp_rank_00_model_states_fp8.pt`) |
| Tamano del repositorio | 80,8 GB |
| Pipeline | image-to-video |

## Arquitectura y entrenamiento

HunyuanVideo-Avatar se construye sobre un diffusion transformer multimodal (MM-DiT), la misma familia arquitectonica que el transformer de HunyuanVideo-720p segun los checkpoints referenciados en el codigo (`ckpts/hunyuan-video-t2v-720p/transformers/`). Tres modulos son innovaciones propias: la inyeccion directa de la imagen del personaje en lugar de la suma aditiva clasica, lo que elimina el desajuste entre entrenamiento e inferencia y mejora la consistencia de identidad; el Audio Emotion Module (AEM), que extrae pistas emocionales de una imagen de referencia y las transfiere al video generado; y el Face-Aware Audio Adapter (FAA), que aplica mascaras faciales a nivel de latentes para inyectar el audio de cada personaje de forma independiente mediante atencion cruzada.

El entrenamiento se describe de forma general en el informe tecnico (arXiv:2505.20156): el modelo se evalua sobre benchmarks publicos y sobre un nuevo dataset "wild". La model card no detalla el numero de tokens, la composicion del dataset ni si se aplico RLHF/DPO. El pipeline declarado es image-to-video y la generacion funciona con parametros como `--sample-n-frames 129`, `--image-size 704`, `--infer-steps 50` y `--cfg-scale 7.5`, ademas de `--use-deepcache 1` y `--flow-shift-eval-video 5.0`.

## Capacidades

- Generacion de video de avatar guiada por audio desde una imagen de entrada.
- Animacion de avatares de multiples estilos: fotorrealistas, cartoon, renderizado 3D y personajes antropomorficos.
- Generacion multi-escala: retrato, plano medio y cuerpo completo.
- Control de emocion facial condicionado al audio, con transferencia desde imagen de referencia emocional mediante AEM.
- Generacion con multiples personajes y dialogo, con inyeccion de audio independiente por personaje mediante FAA.
- Videos con movimiento dinamico tanto en primer plano como en fondo.
- Soporte para inferencia paralela en multiples GPU (hasta 8 GPU via `torchrun`) y modo single-GPU con fp8.
- Soporte para VRAM muy baja mediante el script `sample_gpu_poor.py`, `--use-fp8` y `--infer-min`.
- No se indica soporte de tool calling, razonamiento multi-paso, codigo o capacidades de vision conversacional: el modelo es exclusivamente de generacion de video.

## Casos de uso

- Creacion de contenido para redes sociales: generar videos talking avatar a partir de una foto y una locucion con emocion controlada, util para publicar piezas verticales sin rodaje.
- E-commerce: producir videos de presentacion de producto con un avatar que hable y reaccione al guion, automatizando la exportacion de variantes por idioma o campana.
- Streaming o atencion virtual: generar avatares de presentadores en formato retrato o plano medio con audio en tiempo diferido para contenidos informativos.
- Doblaje y localizacion: sustituir la pista de audio de un personaje y regenerar su animacion facial manteniendo la identidad gracias a la inyeccion de imagen del personaje.
- Cortometrajes y dialogos multi-personaje: escenas con dos o mas personajes donde cada uno recibe su propia pista de audio mediante FAA, util en prototipado de guiones y animatic.
- Formacion y e-learning: generar lecciones con un instructor virtual y control de emocion facial para reforzar el mensaje.
- Prototipado de personajes 3D/anime: convertir disenos cartoon o renderizados en clips animados con sincronia labial sin pipeline de captura de movimiento.

## Benchmarks y rendimiento

La model card no proporciona cifras numericas en tablas de benchmark; solo indica que el modelo supera al estado del arte en benchmarks y en un nuevo dataset "wild". No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica; el repositorio de 80,8 GB sugiere que la descarga completa ocupa decenas de GB y que la inferencia en fp8 requiere un checkpoint reducido.
- Soporte multi-GPU: el script `sample_batch.py` permite ejecutar con `torchrun --nproc_per_node=8`, pensado para nodos con 8 GPU.
- Inferencia en una sola GPU: `sample_gpu_poor.py` con `DISABLE_SP=1`, `--use-fp8` y `--infer-min` para entornos con VRAM limitada.
- Configuracion por defecto en ejemplos: `--image-size 704`, `--sample-n-frames 129`, `--infer-steps 50`, `--cfg-scale 7.5`.
- Opciones de despliegue: scripts Python del repositorio de Tencent (`hymm_sp/sample_batch.py` y `hymm_sp/sample_gpu_poor.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HunyuanVideo-Avatar | no disponible | no disponible | Supera al SOTA segun la model card, sin cifras numericas | no disponible | Pesos en Hugging Face (copia DewTechAI); peso del repo 80,8 GB |
| Otros modelos de audio-driven human animation | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial libre sin consultar el repositorio original de Tencent Hunyuan.
- Idioma: la model card solo declara ingles (`en`); puede degradarse con otros idiomas.
- Riesgo de artefactos y alucinacion visual en caras, manos y fondos dinamicos, habitual en modelos de difusion para video.
- No se han publicado cifras de benchmarks ni de latencia, lo que dificulta estimar el coste de produccion.
- El repositorio `DewTechAI/HunyuanVideo-Avatar` tiene 0 descargas y 0 likes; conviene verificar integridad frente a la fuente original `tencent/HunyuanVideo-Avatar` antes de descargar 80,8 GB.
- Los ejemplos de inferencia usan `mp_rank_00_model_states.pt`, un formato de checkpoint distinto del `safetensors` anunciado en los tags; verificar la compatibilidad antes de integrar.
- Requiere recursos significativos (multi-GPU o modo fp8/min) para inferencia practica.
- El control de emocion depende de una imagen de referencia; sin ella, la alineacion emocional es limitada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DewTechAI/HunyuanVideo-Avatar
- Modelo original: https://huggingface.co/tencent/HunyuanVideo-Avatar
- Codigo en GitHub: https://github.com/Tencent-Hunyuan/HunyuanVideo-Avatar
- Pagina de proyecto: https://HunyuanVideo-Avatar.github.io/
- Playground: https://hunyuan.tencent.com/modelSquare/home/play?modelId=126
- Informe tecnico: https://arxiv.org/pdf/2505.20156

# Banshee511/MiniMax-H3-Pruned

## Resumen

MiniMax-H3-Pruned es una variante podada del modelo de generacion de video y audio MiniMax-H3, publicada por el usuario Banshee511 sobre el checkpoint original de MiniMaxAI. No es un modelo nuevo entrenado desde cero, sino una refactorizacion numerica del DiT (Diffusion Transformer) original que reduce las proyecciones AdaLN de entrada a su rango alcanzable, eliminando 13.030 millones de parametros (el 39,3% del checkpoint) sin cambios visibles en la salida. El resultado son dos particiones de transformer de 40,24 GB cada una frente a los 66,28 GB originales, es decir, 52 GB menos en total.

El modelo conserva todas las capacidades del H3 original: generacion texto-a-video, imagen-a-video, imagen-texto-a-video, texto-audio-video, imagen-audio-video y referencia-a-audio-video, con soporte multimodal de audio y video. La arquitectura subyacente es un DiT con condicionamiento sobre el estado oculto no normalizado de la capa 50 del codificador Qwen3-VL, que se incluye truncado en este repositorio (52,48 GB frente a 66,71 GB).

Es relevante porque demuestra una via de compresion de modelos de difusion basada en analisis de rango efectivo de las proyecciones de condicionamiento temporal, con mediciones de fidelidad que situan el error de la poda unas 250 veces por debajo de un paso de redondeo en bfloat16. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y esta publicado bajo la licencia comunitaria de MiniMax-H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con proyecciones AdaLN podadas a rango 8; condicionador Qwen3-VL truncado en la capa 50 |
| Parametros totales | 20.111.462.920 (por particion del DiT) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; cuantizacion del condicionador planificada como variante separada) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors (formato diffusers) |

## Arquitectura y entrenamiento

El modelo es una poda del DiT de MiniMax-H3, no un reentrenamiento. Cada uno de los 50 bloques del transformer contiene una proyeccion `adaln_proj.linear` de tipo `Linear(2688 -> 96768)`, y `norm_out.linear` anade una mas: en total 51 proyecciones que suman 13.030 millones de parametros. Todas leen el mismo vector, `silu(time_embedder(t))`, funcion unicamente del paso de tiempo escalar, de modo que el conjunto de valores que pueden tomar vive en una curva unidimensional dentro de R^2688. El autor ajusta un subespacio afín de 8 dimensiones que cubre esa curva con un error RMS relativo de 1,45e-5, y pliega las proyecciones sobre el: `W @ x + b` con `x = mean + c @ basis` pasa a `(W @ basis.T) @ c + (b + W @ mean)`. El MLP de time embedding se sustituye por una tabla de 1025 entradas de coordenadas `c(t)` con interpolacion lineal, y cada proyeccion AdaLN acepta una entrada de 8 dimensiones en lugar de 2688.

El condicionador se trunca porque H3 condiciona sobre el estado oculto no normalizado tras la capa 50 del decodificador de Qwen3-VL (`hidden_states[50]`), por lo que las capas 51-63 y la cabeza del modelo de lenguaje nunca alcanzan la senal de condicionamiento. Se conservan las capas 0-50 (la 51 se mantiene para que `hidden_states[50]` siga siendo un intermedio pre-norm) y los embeddings son identicos bit a bit a los del condicionador publicado. No se duplican los dos VAE, los dos schedulers, el tokenizador ni el procesador: `modular_model_index.json` los apunta al repositorio original.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video).
- Generacion conjunta a partir de imagen y texto (image-text-to-video).
- Generacion de audio y video simultaneos a partir de texto (text-to-audio-video).
- Generacion de audio y video a partir de imagen (image-to-audio-video).
- Generacion de audio y video a partir de referencias (reference-to-audio-video).
- Carga de LoRAs publicados para H3: los entrenados sobre la version podada de forma nativa y los entrenados sobre la version publicada mediante proyeccion.
- Compatibilidad con el pipeline `ModularPipeline` de diffusers y con `ComponentsManager`.

## Casos de uso

- Prototipado de video generativo en una sola GPU: la reduccion de 66,28 GB a 40,24 GB por particion del DiT permite cargar el transformer en aceleradores de 80 GB con margen para el condicionador truncado y los VAE, algo inviable con el checkpoint completo en la misma configuracion.
- Generacion de clips con audio sincronizado: el pipeline text-to-audio-video produce pista de audio y video en una sola pasada, util para previsualizaciones de anuncios o cortinillas sin postproduccion de sonido.
- Animacion de imagenes fijas para marketing: el modo image-to-video parte de un fotograma clave y genera movimiento, adecuado para convertir catalogo estatico en piezas animadas.
- Iteracion con LoRAs de estilo: al cargar los LoRAs publicados de H3 (nativos o proyectados), se pueden aplicar estilos concretos sobre la base podada sin reentrenar el DiT completo.
- Investigacion sobre compresion de modelos de difusion: el repositorio incluye las mediciones de fidelidad (residual de rango, comparacion contra float64 exacto y control de FlashAttention-3 frente a backend nativo), lo que lo convierte en material de referencia para estudiar poda por rango efectivo.
- Evaluacion comparativa de kernels de atencion: el control end-to-end con FA3 y backend nativo documenta como cambia la trayectoria de difusion segun el orden de acumulacion en bfloat16, util para calibrar pipelines de inferencia.
- Despliegue en entornos con almacenamiento limitado: el repo pesa 133,1 GB frente a los aproximadamente 185 GB del original, lo que reduce los requisitos de disco y de transferencia en nodos de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el transformer podado ocupa 40,24 GB por particion en bfloat16; con el condicionador truncado (52,48 GB) y los VAE, la huella completa supera los 90 GB en bfloat16, por lo que se requiere offload o ejecucion por etapas en GPUs de 80 GB.
- GPU recomendadas: H100 80 GB o A100 80 GB para carga completa con offload parcial; multiples GPUs para mantener todas las particiones residentes.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en bfloat16 sin cuantizacion agresiva, que no esta publicada para este repositorio.
- Opciones de despliegue: diffusers con `ModularPipeline` y `ComponentsManager` (unico camino documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de difusion de video.
- Latencia y throughput: no disponibles. La model card cita una configuracion de referencia de 10 pasos a 960x544 y 124 fotogramas, sin tiempos de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros (DiT) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-H3-Pruned | 20,11 B por particion | no disponible | minimax-h3-community-license-agreement | Hugging Face (Banshee511) |
| MiniMax-H3 (original) | 33,14 B por particion | no disponible | minimax-h3-community-license-agreement | Hugging Face (MiniMaxAI) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es una reencodificacion sin perdidas: el redondeo de los pesos plegados a bfloat16 produce bits distintos a los del checkpoint publicado. El autor lo describe como efectivamente sin perdidas en bfloat16, con un error de aproximacion unas 250 veces por debajo de un paso de redondeo.
- La fidelidad se mide sobre latentes finales con una semilla y una configuracion concretas (seed 42, 10 pasos, 960x544, 124 fotogramas); no hay garantia de equivalencia en otras resoluciones, longitudes o pasos de muestreo.
- La licencia es la acuerdia comunitaria de MiniMax-H3, no una licencia permisiva; las restricciones de uso comercial deben consultarse en el enlace de licencia del repositorio original.
- El repositorio depende de `MiniMaxAI/MiniMax-H3` para los VAE, schedulers, tokenizador y procesador, por lo que no es autocontenido.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion proporcionada; al ser una poda del modelo original, hereda los sesgos de su dataset de entrenamiento, que no se detalla.
- Idiomas soportados: no disponibles.
- Cuantizacion: no hay variantes cuantizadas publicadas; la del condicionador esta anunciada como trabajo futuro pendiente de medicion de calidad.
- El modelo tiene 0 descargas y 0 likes, sin validacion independiente de la comunidad en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Banshee511/MiniMax-H3-Pruned
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE

# johnlockejrr/Swift-1.5-Qwen3.8-Flash-Next-heretic-HGN

## Resumen

Swift 1.5 Flash-Next Heretic HGN es una conversión comunitaria del checkpoint BF16 `jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic` al formato de pesos propietario HGN v2, empleado por el servidor de inferencia halogen-flash-server sobre hardware AMD Strix Halo (arquitectura gfx1151). El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) derivado de la arquitectura Qwen 3.8 Flash-Next, sometido a un post-entrenamiento Swift 1.5 y posteriormente "abliterado" mediante la técnica Heretic V2, que elimina deliberadamente el comportamiento de rechazo. El autor de la conversión es johnlockejrr, no vinculado a los proyectos upstream.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de cuantización a 4 bits orientada a un acelerador integrado concreto (Strix Halo), con métricas de error de conversión publicadas tensor a tensor. Por otro lado, advierte de que los pesos en formato `.hgn` no son cargables por transformers, vLLM ni llama.cpp, lo que rompe la portabilidad habitual del ecosistema Hugging Face y limita su uso al contenedor halogen-flash-server. El repositorio ocupa 118,8 GB e incluye el checkpoint principal, una tabla n-gram de 51B parámetros en FP8 y una torre de visión opcional.

El modelo está pensado para generación de texto en inglés y chino, sin filtros de seguridad, y su licencia swift-open-license-1.0 impone condiciones adicionales que deben revisarse antes de cualquier uso comercial. No se han publicado benchmarks de calidad sobre esta conversión concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal y mecanismo de hyper-connections (perfil Qwen 3.8 Flash-Next); incluye cabeza MTP (multi-token prediction) |
| Parametros totales | no disponible (el repo incluye una tabla n-gram de 51B parámetros adicional; el checkpoint principal no declara recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (I4R para expertos enrutados, HT4 para proyecciones densas); FP8 para la tabla n-gram; BF16 para la torre de visión |
| Idiomas soportados | en, zh |
| Licencia | swift-open-license-1.0 (etiqueta `license: other`) |
| Formato de pesos | `.hgn` (HGN v2, hgn-spec 1.1.0); no compatible con safetensors, GGUF ni el widget del Hub |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen 3.8 Flash-Next, un transformer de mezcla de expertos que incorpora atención lineal en determinadas capas, proyecciones de expertos compartidos y mezcladores de hyper-connections. La conversión preserva además la cabeza MTP (tensores `mtp.*`), utilizada para decodificación especulativa o predicción multi-token. El pipeline de entrenamiento declarado es: base Qwen 3.8 Flash-Next, post-entrenamiento Swift 1.5 (ukisai), edición Heretic V2 en BF16 (jeffpeng3) y, finalmente, conversión a HGN v2 mediante la herramienta Quat3rnion/bf16-to-hgn con perfil `v2` y `--ht-beam 128`.

La edición Heretic V2 consiste, según la model card del checkpoint fuente, en un adaptador de rango 1 (`A_r1_lam4.0`) fusionado en 7 tensores de salida de atención de las capas 30 a 37; el resto de pesos es idéntico byte a byte a Swift 1.5. La conversión procesó 1.658 tensores de origen en 2.349 tensores de salida. El informe `verify` documenta un error relativo de energía de decodificación máximo del 5 %, con 52 de 100 familias de tensores a error cero: expertos enrutados al 0,94 %, cabeza MTP al 0,68 %, proyecciones densas y embeddings entre el 0,61 % y el 0,79 %, proyecciones auxiliares de gating hasta el 1,12 %, mezcladores de hyper-connections entre el 0,07 % y el 0,10 % y tabla n-gram al 0,07 %. No se detalla el volumen de tokens de entrenamiento ni la composición del dataset, que corresponden a los proyectos upstream y no se reproducen aquí.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento multi-paso y conversación multi-turno (heredado de la familia Qwen 3.8).
- Generación de código y matemáticas (capacidad declarada por la familia base; sin benchmarks en esta conversión).
- Decodificación especulativa mediante la cabeza MTP incluida en el checkpoint.
- Capacidad de visión opcional si se monta `qwen38-flash-next-vision.hgn` (torre BF16, 0,84 GiB); sin ella el motor es solo texto.
- Tabla n-gram de 51B parámetros en FP8 para lookup de secuencias, probablemente orientada a acelerar la generación.
- Sin comportamiento de rechazo: el modelo no declina peticiones por contenido (abliterated).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo permite estudiar cómo afecta la eliminación del rechazo a las respuestas en dominios sensibles, comparando contra el checkpoint BF16 original sin cuantizar.
- Evaluación de cuantización 4-bit en hardware integrado: sirve para medir la degradación real de calidad de I4R/HT4 sobre un MoE frente al BF16 fuente, usando las métricas de error publicadas como referencia.
- Despliegue en estaciones AMD Strix Halo: al estar empaquetado para halogen-flash-server sobre gfx1151, es adecuado para prototipos locales en equipos con memoria unificada y unos 62 GiB residentes más la tabla n-gram mapeada.
- Generación de texto creativo sin filtros en inglés y chino: para entornos controlados donde se requiera ausencia de rechazos, con revisión humana posterior.
- Procesamiento de documentos con componente visual: si se monta la torre de visión, puede emplearse en tareas de descripción de imágenes o extracción de información, aunque no hay benchmarks que lo validen.
- Experimentación con decodificación especulativa: la cabeza MTP incluida permite probar técnicas de aceleración en el motor halogen-flash-server.
- Traducción y generación bilingüe en, zh: uso realista limitado a esos dos idiomas declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "quality benchmarks pending" y deja como TODO el número de tokens por segundo, la latencia de prefill y las pruebas de concurrencia. Lo único medible publicado es el error de conversión (ver sección de arquitectura), que no equivale a rendimiento de calidad.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 62 GiB residentes para `model.hgn` más la tabla n-gram de 47,7 GiB mapeada en memoria; total en disco de unos 110,6 GiB.
- GPU recomendadas: AMD Strix Halo con gfx1151 es el objetivo declarado; el conversor documenta CUDA como cualificado en sm_89, pero la ejecución concreta de esta conversión no se ha validado en CUDA.
- GPU de consumo: no cabe en GPUs consumer tipo RTX 4090 (24 GB) por el tamaño del checkpoint; requiere memoria unificada de gran capacidad o múltiples aceleradores.
- Opciones de despliegue: exclusivamente halogen-flash-server (contenedor); no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles (marcados como TODO en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8 Flash-Next Heretic HGN (este) | no disponible (MoE + 51B n-gram) | no disponible | `.hgn` | swift-open-license-1.0 | Solo halogen-flash-server |
| jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic (fuente BF16) | mismo modelo base | no disponible | safetensors BF16 | no disponible | transformers, vLLM, llama.cpp |
| ukisai/Swift1.5-Qwen3.8-Flash-Next (post-train sin abliterar) | mismo modelo base | no disponible | safetensors | swift-open-license-1.0 | transformers, vLLM, llama.cpp |
| Qwen/Qwen3.8-Flash-Next (base original) | mismo modelo base | no disponible | safetensors | no disponible | transformers, vLLM, llama.cpp |

La comparativa relevante es de formato y portabilidad más que de rendimiento: este repositorio es el único de la cadena que no se puede cargar con las herramientas estándar, y a cambio ofrece una cuantización 4-bit optimizada para Strix Halo.

## Limitaciones y advertencias

- Modelo sin censura: el rechazo se ha eliminado de forma deliberada; el autor declara que el usuario es el único responsable del uso y debe cumplir la legislación aplicable.
- Formato no portable: los pesos `.hgn` no cargan en transformers, vLLM ni llama.cpp, ni en el widget del Hub; quedan atados al contenedor halogen-flash-server.
- Conversión no cualificada: es una conversión comunitaria sin validación por parte de los autores upstream; faltan pruebas de carga, generación y calidad.
- Comparación CUDA pendiente: no se ha comparado la salida CUDA con el backend CPU byte a byte; el conversor solo documenta sm_89 como cualificado.
- Error de cuantización: hasta un 5 % de error relativo en algunas familias de tensores, con expertos enrutados al 0,94 %; puede degradar tareas sensibles a precisión.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Riesgo de alucinación: no cuantificado en esta conversión; el modelo base no publica tasas de alucinación en la información disponible.
- Licencia swift-open-license-1.0 con etiqueta `other`: es imprescindible revisar el texto completo antes de uso comercial, ya que puede imponer restricciones adicionales.
- Sesgos: no documentados en la información proporcionada; la abliteración puede amplificar respuestas sesgadas o dañinas.
- Sin benchmarks de calidad ni métricas de throughput: no es posible estimar su rendimiento frente a alternativas sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Swift-1.5-Qwen3.8-Flash-Next-heretic-HGN
- Checkpoint fuente BF16: https://huggingface.co/jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic
- Post-entrenamiento Swift 1.5: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next/blob/main/LICENSE
- Servidor de inferencia: https://github.com/peonist-ai/halogen-flash-server
- Conversor: https://github.com/Quat3rnion/bf16-to-hgn
- Especificación del formato: https://github.com/jtsylve/hgn-spec

# mlx-community/Swift-Inkling-2-Mini-oQ5e

## Resumen

Swift-Inkling-2-Mini-oQ5e es una version cuantizada del modelo Swift-Inkling-2-Mini, publicada por la comunidad mlx-community para su uso con el framework MLX de Apple. El checkpoint original es un modelo multimodal de aproximadamente 26.400 millones de parametros (26,388B en el modulo de lenguaje y 0,318B en el modulo de vision), lo que lo situa en la categoria de modelos de tamano medio con capacidad de procesamiento de imagen y texto. La cuantizacion se ha realizado con la herramienta oQ (oMLX v0.8.5), que aplica precision mixta por tensor.

El resultado es un checkpoint de 17,4 GB en disco con un promedio efectivo de 5,199 bits por peso, lo que reduce el peso del modelo original en mas de un 60 por ciento respecto a un equivalente en BF16 (que rondaria los 53 GB). La distribucion de bits es heterogenea: la mayor parte de los pesos (76,3 por ciento) se almacena en NVFP4 con grupo 16 a 4,50 bits efectivos, mientras que las capas mas sensibles se conservan en affine 5-bit, affine 8-bit, BF16 e incluso FP32.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 26B multimodal en hardware Apple Silicon con memoria unificada moderada, algo imposible con el checkpoint original en BF16. No obstante, la informacion publicada por el autor es muy escasa: no se documentan datos de entrenamiento, benchmarks, licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal (modulo de lenguaje + modulo de vision); tag de libreria `inkling2_loop` |
| Parametros totales | 26.388.646.400 (modulo de lenguaje) + 0,318B (vision) = 26,707B logicos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixed-precision: NVFP4 grupo 16, affine 5-bit grupo 64, affine 8-bit grupo 64, BF16, FP32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original. Los metadatos indican el tag `inkling2_loop`, que sugiere una variante de la familia Inkling 2 con algun tipo de mecanismo recurrente o de bucle en las capas, pero no se aporta detalle tecnico. El checkpoint incluye dos componentes diferenciados: un modulo de lenguaje de 26,388B de parametros y un modulo de vision de 0,318B, lo que confirma que se trata de un modelo multimodal de entrada de imagen.

Respecto al entrenamiento, no se dispone de informacion sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. La unica informacion tecnica disponible es la relativa a la cuantizacion: oMLX v0.8.5 aplica precision mixta asignando NVFP4 (grupo 16) a la mayoria de los tensores, affine 5-bit y 8-bit a subconjuntos mas sensibles, y mantiene 0,637B de parametros en BF16 y 0,036B en FP32, presumiblemente para capas de normalizacion, embeddings o cabezas de salida.

## Capacidades

- Generacion de texto y razonamiento: el modulo de lenguaje de 26,4B soporta tareas generativas generales, aunque no se documentan capacidades especificas.
- Procesamiento de vision: incluye un encoder visual de 0,318B de parametros, por lo que puede aceptar imagenes como entrada ademas de texto.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos con imagen y texto: el modulo de vision permite procesar capturas, diagramas o formularios junto con instrucciones en texto, y el modulo de lenguaje de 26B genera resumenes o extrae datos estructurados.
- Asistente local en macOS: al estar empaquetado para MLX, puede desplegarse en un Mac con memoria unificada suficiente y funcionar sin conexion, util para entornos con requisitos de privacidad.
- Prototipado de aplicaciones multimodales: desarrolladores que quieran validar pipelines de vision-lenguaje en Apple Silicon antes de escalar a infraestructura con GPU pueden usar este checkpoint como banco de pruebas.
- Descripcion automatica de imagenes en catalogos: el modelo puede generar descripciones textuales de productos o imagenes tecnicas, aprovechando la cuantizacion para reducir el coste de memoria.
- Investigacion sobre cuantizacion: el checkpoint sirve como caso de estudio de precision mixta oQ, comparando la calidad frente al modelo original en BF16 en tareas concretas.
- Chat multimodal de proposito general: conversaciones multi-turno con soporte de imagenes, siempre que la ventana de contexto del modelo original sea suficiente (dato no publicado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 17,4 GB en disco y 16,165 GiB de almacenamiento de tensores; en ejecucion se necesita ademas memoria para el contexto KV, por lo que se recomienda un minimo de 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max). No es compatible de forma nativa con CUDA sin conversion previa.
- Cabe en GPU de consumo: si, en equipos Apple con 32 GB o mas de memoria unificada. En GPUs NVIDIA consumer (RTX 4090 con 24 GB) requeriria conversion del formato MLX a otro runtime.
- Opciones de despliegue: MLX (mlx-lm, mlx-vlm), mlx-community tooling. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-oQ5e | 26,7B (0,318B vision) | no disponible | MLX safetensors, 5,199 bits/peso | no disponible | Cuantizacion mixta oQ |
| Swift-Inkling-2-Mini (original) | 26,7B | no disponible | safetensors BF16 | no disponible | Referencia sin cuantizar, ~53 GB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La licencia no esta publicada, por lo que no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar los terminos del modelo original antes de desplegarlo en produccion.
- No se documentan sesgos conocidos, pero al no haber informacion sobre el dataset de entrenamiento no es posible evaluar su comportamiento en dominios sensibles.
- Riesgo de alucinacion: inherente a los modelos generativos; la cuantizacion a 4,5 bits en la mayoria de pesos puede incrementar la degradacion en tareas de razonamiento largo o matematicas.
- La cuantizacion mixta oQ introduce perdida de precision no uniforme; las capas en NVFP4 (76,3 por ciento del total) son las mas afectadas y conviene validar la calidad frente al modelo original.
- El checkpoint esta empaquetado exclusivamente para MLX; no es directamente usable en CUDA, ROCm ni CPU sin conversion.
- El tag `inkling2_loop` sugiere una arquitectura con mecanismo de bucle que puede no estar soportada por todas las versiones de mlx-lm; verificar compatibilidad del runtime.
- La fecha de creacion (2026-12-06) y la actualizacion indican un artefacto reciente con cero descargas y cero likes, por lo que no hay validacion comunitaria de su calidad.

## Enlaces

- [Hugging Face: mlx-community/Swift-Inkling-2-Mini-oQ5e](https://huggingface.co/mlx-community/Swift-Inkling-2-Mini-oQ5e)
- [oQ / oMLX (herramienta de cuantizacion)](https://github.com/jundot/omlx)
- Modelo original Swift-Inkling-2-Mini: no disponible en la informacion proporcionada
- Paper, blog o demo oficial: no disponible en la informacion proporcionada

# donedynamics/Inkling-2-Mini-Uncensored-MLX

## Resumen

Inkling-2-Mini-Uncensored-MLX es una conversión a MLX del modelo multimodal Inkling-2-Mini de Thinking Machines, con la edición de eliminación de rechazos ("abliteration") de AtomicChat aplicada sobre los pesos originales. El modelo base es un transformer de mezcla de expertos (MoE) de 26.400 millones de parámetros totales y 3.400 millones activos por token, con un núcleo "looped" (iterativo) y capacidad de entrada de texto e imagen. Esta versión está pensada exclusivamente para Apple Silicon y se distribuye en formato MLX con cuantización mixta.

La relevancia de esta ficha radica en dos aspectos. Primero, es una de las pocas conversiones MLX publicadas de un MoE multimodal con decodificación especulativa integrada (cabecera DSpark de predicción multi-token). Segundo, el proceso de edición de pesos está documentado con rigor: el autor detalla cómo aplicó un LoRA de rango 1 sobre 49 tensores del flujo residual, cómo dequantizó y recuantizó los expertos enrutados y por qué eligió 8 bits afines con grupo 64 para preservar la edición. El resultado ocupa 22,2 GB en disco y requiere un Mac con al menos 32 GB de memoria unificada.

El modelo está etiquetado como "uncensored" y "abliterated", lo que implica que se ha eliminado la dirección de rechazo de los pesos. La licencia es Apache 2.0 y el único idioma declarado es el inglés. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo looped, torre de vision y cabecera de prediccion multi-token (DSpark) |
| Parametros totales | 26.388.559.360 (26,4B) |
| Parametros activos | 3,4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: NVFP4 (expertos enrutados, capas 0-19), MXFP8 (capas 20-23), 8 bits afines grupo 64 (down projection editada, atencion, embedding, cabeza de salida), float32 (router, compuertas de bucle, queries de atencion de profundidad), bf16 (torre de vision) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), mas mtp.safetensors para la cabecera DSpark |
| Tamano en disco | 22,2 GB (0,6 GB corresponden al drafter DSpark) |
| Memoria pico estimada | ~21,7 GB para prompts cortos |
| Modelo base | thinkingmachines/Inkling-2-Mini; AtomicChat/Inkling-2-Mini-Uncensored-GGUF (adaptador) |
| Libreria | mlx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 24 capas, 26,4B de parametros totales y 3,4B activos por token. Incorpora un "nucleo looped" (inkling2_loop), es decir, un bloque central que se aplica de forma iterativa, y una torre de vision que procesa imagenes en bf16 sin cuantizar. La cabeza de prediccion multi-token DSpark (mtp.safetensors) actua como drafter para decodificacion especulativa, lo que permite generar varios tokens por paso de verificacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. Lo que si esta documentado es el proceso de edicion de esta version: AtomicChat publico un LoRA de rango 1 sobre 49 tensores que escriben en el flujo residual (o_proj de atencion y down_proj de los expertos enrutados en las 24 capas, mas el embedding de tokens). La edicion elimina una direccion de rechazo unitaria d mediante W' = W - d(dᵀW). El autor verifico que la matriz A del adaptador coincide con -dᵀW de los pesos originales con similitud coseno 1.0000, confirmando mapeo, orientacion y signo.

El detalle tecnico mas relevante es la recuantizacion. Los expertos enrutados estaban en NVFP4 (capas 0-19) y MXFP8 (capas 20-23). Al reempaquetar la edicion en la rejilla original se perdia entre el 21% y el 73% de la proyeccion de rechazo segun la capa. El autor opto por almacenar las down projections editadas en 8 bits afines con grupo 64, lo que deja aproximadamente un 1% de proyeccion de rechazo residual en el conjunto de las 24 capas, con un error relativo de pesos del 0,7%. Las gate/up projections conservan los bytes originales del release.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat propia.
- Razonamiento con esfuerzo configurable: la plantilla acepta `none`, `minimal`, `low`, `medium`, `high` (por defecto), `xhigh` y `max`. El modelo escribe un bloque de razonamiento incluso con `none`.
- Entrada de imagen: la torre de vision esta incluida en bf16 y el servidor mlx_lm acepta imagenes como partes `image_url` de un mensaje de chat.
- Prediccion multi-token mediante la cabecera DSpark, que actua como drafter para decodificacion especulativa en el runtime oMLX.
- Capacidad de seguir instrucciones y responder en ingles.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documenta soporte de audio ni otras modalidades distintas de texto e imagen.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener conversaciones multi-turno en ingles con un consumo pico de ~21,7 GB, lo que lo hace viable en un Mac de 32 GB o comodo en uno de 48 GB o mas. Adecuado para prototipos y uso personal sin conexion.
- Procesamiento de documentos con imagenes: al aceptar entradas `image_url`, puede describir o extraer informacion de capturas, diagramas y fotos en flujos de trabajo locales sobre Apple Silicon, sin enviar datos a la nube.
- Generacion de texto con control de razonamiento: el parametro `reasoning_effort` permite ajustar el coste computacional por consulta, desde respuestas rapidas con `none` hasta razonamiento profundo con `max`, util para pipelines donde la latencia importa.
- Servicio local multiusuario: con oMLX y 32 peticiones concurrentes se alcanzan hasta 284 tok/s agregados en un M3 Ultra, lo que permite montar un endpoint interno para un equipo pequeno.
- Investigacion sobre alineacion y edicion de pesos: el repositorio documenta el proceso de abliteration con verificacion coseno y analisis de recuantizacion, lo que lo convierte en material de referencia para estudiar como se degrada una edicion al comprimir pesos.
- Evaluacion de decodificacion especulativa: la cabecera DSpark incluida permite medir la ganancia de throughput frente a mlx-lm estandar (84 tok/s frente a 38 tok/s en M3 Ultra) en entornos de investigacion sobre tecnicas de aceleracion.
- Despliegue en produccion de baja escala con licencia Apache 2.0: al no tener restricciones de uso comercial, puede integrarse en productos internos o prototipos comerciales, siempre que el caso de uso no requiera contenido filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de velocidad de inferencia:

| Entorno | Runtime | Throughput |
|---|---|---|
| Mac Studio M3 Ultra, 512 GB | oMLX con drafter DSpark | 84 tok/s (single-stream) |
| Mac Studio M3 Ultra, 512 GB | oMLX sin drafter | 67 tok/s (single-stream) |
| Mac Studio M3 Ultra, 512 GB | mlx-lm | 38 tok/s (single-stream) |
| Mac Studio M3 Ultra, 512 GB | oMLX, 32 peticiones concurrentes | hasta 284 tok/s agregados |
| Mac M4 Pro, 48 GB | no especificado | ~30 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada: ~21,7 GB de pico para prompts cortos; 22,2 GB en disco. Funciona en un Mac de 32 GB con contexto modesto; 48 GB o mas es la configuracion comoda.
- GPU recomendadas: Apple Silicon exclusivamente (M3 Ultra, M4 Pro y superiores). No es compatible con CUDA ni con GPUs NVIDIA.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 32 GB o superior. No aplica a GPUs dedicadas convencionales.
- Opciones de despliegue: mlx-lm (rama del PR ml-explore/mlx-lm#2086, probado en el commit e2b5bbd con mlx 0.32.5) y oMLX 0.8.6rc1, que es el runtime que aprovecha la cabecera DSpark. El servidor `mlx_lm.server` soporta entrada de imagenes.
- Latencia y throughput: ver tabla de benchmarks. La decodificacion especulativa con DSpark multiplica por ~2,2 el throughput de mlx-lm en M3 Ultra.
- Nota: Inkling 2 no esta en una version publicada de mlx-lm; es necesario instalar la rama del PR indicado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparacion de calidad con modelos alternativos. A continuacion se comparan caracteristicas estructurales con alternativas plausibles de la misma categoria (MoE multimodal de ~25-30B para inferencia local), marcando como "no disponible" los datos que no se han publicado en la informacion proporcionada.

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MLX | 26,4B / 3,4B | no disponible | Apache 2.0 | MLX, Apple Silicon | Version abliterated, vision, MTP |
| Inkling-2-Mini (original) | 26,4B / 3,4B | no disponible | no disponible | safetensors | Sin edicion de rechazos |
| AtomicChat/Inkling-2-Mini-Uncensored-GGUF | 26,4B / 3,4B | no disponible | Apache 2.0 | GGUF | Misma edicion, para llama.cpp y derivados |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": la direccion de rechazo se ha eliminado de los pesos, por lo que el modelo puede generar contenido que los modelos alineados rechazarian. No es apto para aplicaciones dirigidas a menores ni para entornos donde se exija filtrado de contenido.
- La edicion no es perfecta: queda aproximadamente un 1% de proyeccion de rechazo residual tras la recuantizacion, y el error relativo de pesos es del 0,7% en las down projections editadas. El comportamiento puede ser inconsistente.
- Solo ingles: el unico idioma declarado es `en`; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual. Al ser un modelo de 3,4B activos, cabe esperar una tasa de alucinacion superior a la de modelos densos de mayor tamano activo.
- Limitaciones de contexto: la longitud de contexto no esta documentada. El autor indica que en un Mac de 32 GB solo cabe un contexto modesto, lo que sugiere que la ventana efectiva en esa configuracion es reducida.
- Dependencia de software no publicado: requiere la rama del PR ml-explore/mlx-lm#2086; no funciona con una version estable de mlx-lm. Ademas, sin el parser de respuesta del PR mlx-lm#2115, el servidor devuelve razonamiento y respuesta mezclados con marcadores crudos.
- Plataforma unica: solo Apple Silicon. No hay soporte CUDA, ROCm ni CPU generica.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero el usuario asume la responsabilidad legal sobre el contenido generado por un modelo sin filtros de rechazo.
- Sin benchmarks de calidad publicados: no es posible verificar el rendimiento en tareas estandar antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Inkling-2-Mini-Uncensored-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador de abliteration (GGUF): https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- PR de mlx-lm con soporte Inkling 2: https://github.com/ml-explore/mlx-lm/pull/2086
- PR del parser de respuesta Inkling 2: https://github.com/ml-explore/mlx-lm/pull/2115
- Runtime oMLX: https://github.com/jundot/omlx
- Script de incorporacion de DSpark: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/mtp/add_dspark_inkling.py
- Benchmarks de referencia del mismo autor: https://github.com/devrim-1283/qwen38-27b-heretic-mlx/blob/main/BENCHMARKS.md

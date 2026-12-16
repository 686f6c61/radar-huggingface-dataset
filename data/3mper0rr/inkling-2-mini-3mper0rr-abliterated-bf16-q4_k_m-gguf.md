# 3MPER0RR/Inkling-2-mini-3MPER0RR-Abliterated-BF16-Q4_K_M-GGUF

## Resumen

Inkling-2-mini-3MPER0RR-Abliterated-BF16-Q4_K_M-GGUF es una distribucion en formato GGUF del modelo multimodal Inkling-2-Mini, publicada por el usuario 3MPER0RR. El modelo original procede de Thinking Machines y ha pasado por dos transformaciones previas: una ablacion direccional (abliteration) realizada por OpenUncensored para eliminar rechazos, y una conversion a BF16 en precision mixta tambien obra de 3MPER0RR. Esta release concreta ofrece dos variantes GGUF: BF16 (16 bits, 52,2 GB) y Q4_K_M (4 bits, 17,5 GB).

Arquitectonicamente es un Transformer autoregresivo multimodal con arquitectura de bucle (looped Transformer) y Mixture-of-Experts disperso: 26,4B parametros totales, 5,4B activos considerando las tres pasadas del bucle, 24 capas de decoder (las 12 centrales se ejecutan tres veces con pesos compartidos) y 128 expertos por capa. Acepta texto e imagen de forma nativa y el modelo original anuncia hasta 1M tokens de contexto.

Su relevancia radica en ser una distribucion GGUF de un modelo con arquitectura recurrente y MoE, pensada para investigacion de inferencia local, pruebas de compatibilidad con llama.cpp y experimentacion con checkpoints convertidos desde precision mixta. No se ha realizado entrenamiento adicional ni nueva abliteration en esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo multimodal con bucle (looped Transformer) y Mixture-of-Experts disperso |
| Parametros totales | 26,4B (26.070.385.152 segun metadatos del Hub) |
| Parametros activos | 5,4B considerando las tres pasadas del bucle |
| Longitud de contexto | Hasta 1M tokens anunciados en el modelo original; la capacidad real depende del runtime y del hardware |
| Tipos de cuantizacion | BF16 (16 bits, 52,2 GB) y Q4_K_M (4 bits, 17,5 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde Safetensors BF16 con el conversor oficial de llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un Transformer autoregresivo con dos rasgos estructurales destacados. Por un lado, emplea una arquitectura de bucle: de las 24 capas de decoder, las 12 centrales se ejecutan tres veces compartiendo pesos, lo que da lugar a un modelo recurrente en profundidad efectiva. Por otro, utiliza enrutamiento MoE disperso con 128 expertos por capa, lo que explica la diferencia entre los 26,4B parametros totales y los 5,4B activos contando las tres pasadas. La arquitectura admite entrada nativa de texto e imagen.

Sobre el entrenamiento no hay informacion disponible en la documentacion proporcionada: no se indican tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es la cadena de transformaciones: el checkpoint original de Thinking Machines paso por una abliteration direccional de OpenUncensored, luego por una conversion a BF16 en precision mixta de 3MPER0RR y finalmente por la conversion a GGUF mediante llama.cpp. La model card advierte explicitamente de que el checkpoint de OpenUncensored contenia pesos mixtos NVFP4, MXFP8 y BF16, de modo que convertir tensores ya cuantizados a BF16 no recupera la informacion perdida en la cuantizacion original; esta release no debe interpretarse como una reconstruccion de los pesos en precision completa. Tampoco se incluyen los pesos de decodificacion especulativa MTP.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (pipeline image-text-to-text).
- Entrada multimodal nativa de texto e imagen en la arquitectura original; la inferencia de imagen requiere un proyector de vision y un runtime compatibles.
- Razonamiento en profundidad efectiva gracias a la arquitectura de bucle con pesos compartidos.
- Enrutamiento MoE disperso con 128 expertos por capa, que reduce los parametros activos a 5,4B.
- Contexto anunciado de hasta 1M tokens en el modelo original, sujeto a la implementacion del runtime.
- Comportamiento sin rechazos heredado de la abliteration del checkpoint fuente OpenUncensored.
- Compatibilidad con endpoints y runtimes que acepten GGUF.

## Casos de uso

- Investigacion de inferencia local: ejecutar un modelo MoE con arquitectura de bucle en llama.cpp para estudiar el comportamiento de modelos recurrentes en profundidad y medir el coste real de las tres pasadas sobre las capas centrales.
- Pruebas de compatibilidad de formato GGUF: validar que el conversor oficial de llama.cpp maneja correctamente checkpoints con enrutamiento MoE y pesos compartidos entre pasadas del bucle.
- Experimentacion con checkpoints convertidos desde precision mixta: analizar el impacto de convertir tensores NVFP4 y MXFP8 a BF16 y luego a Q4_K_M sobre la calidad de salida, comparando ambas variantes del repositorio.
- Prototipado de pipelines imagen-texto: siempre que se disponga de un proyector de vision compatible, usar el modelo para tareas de descripcion de imagenes o preguntas visuales en entornos de investigacion.
- Evaluacion de modelos abliterated: comparar el comportamiento del checkpoint con y sin ablacion direccional para estudiar el efecto de la abliteration sobre la calidad y los sesgos.
- Despliegue en hardware de consumo con la variante Q4_K_M: los 17,5 GB del cuantizado de 4 bits permiten probar el modelo en GPU con 24 GB de VRAM, algo inviable con la variante BF16 de 52,2 GB.
- Conversaciones multi-turno de contexto largo en investigacion: aprovechar el contexto anunciado de hasta 1M tokens para experimentos de recuperacion en documentos extensos, verificando antes la ventana efectiva del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,5 GB para la variante Q4_K_M y 52,2 GB para la variante BF16, segun los tamanos de fichero indicados en la model card; hay que anadir el overhead del runtime y, en su caso, del proyector de vision.
- GPU recomendadas: la variante BF16 requiere GPU de clase A100 80 GB, H100 o similar; la variante Q4_K_M cabe en GPU de 24 GB como la RTX 4090.
- Cabe en GPU de consumo: si, la variante Q4_K_M en tarjetas de 24 GB o superiores; la BF16 no cabe en GPU de consumo.
- Opciones de despliegue: llama.cpp (conversor y runtime de referencia de esta release); otros runtimes compatibles con GGUF no estan confirmados en la documentacion.
- Latencia y throughput: no disponibles; la model card indica que la inferencia en runtime aun no ha sido validada por el publicador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-mini-3MPER0RR-Abliterated-BF16-Q4_K_M-GGUF | 26,4B totales / 5,4B activos | Hasta 1M tokens anunciados | Apache 2.0 | GGUF (BF16 y Q4_K_M) | Conversion de un checkpoint abliterated; sin benchmarks publicados |
| Thinking Machines Inkling-2-Mini | 26,4B totales / 5,4B activos | Hasta 1M tokens anunciados | No disponible | No disponible | Modelo original; arquitectura y pesos de referencia |
| OpenUncensored Inkling-2-Mini-Uncensored | 26,4B totales / 5,4B activos | No disponible | No disponible | Safetensors en precision mixta (NVFP4, MXFP8, BF16) | Checkpoint fuente con ablacion direccional |
| 3MPER0RR Inkling-2-mini-BF16 | 26,4B totales / 5,4B activos | No disponible | Apache 2.0 | Safetensors BF16 | Checkpoint intermedio del que deriva esta release GGUF |

No se dispone de datos de benchmarks ni de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- No se realizo entrenamiento adicional ni nueva abliteration en esta release; el comportamiento sin rechazos se hereda del checkpoint OpenUncensored y puede conllevar sesgos y respuestas inapropiadas en produccion.
- La conversion desde precision mixta (NVFP4, MXFP8, BF16) a BF16 no recupera informacion perdida en la cuantizacion original; la calidad puede ser inferior a la del modelo original.
- La inferencia en runtime no ha sido validada por el publicador.
- La inferencia de imagen requiere un proyector de vision y un runtime compatibles, no incluidos ni confirmados.
- Los pesos de decodificacion especulativa MTP no estan incluidos.
- La capacidad real de contexto depende de la implementacion del runtime y del hardware; el limite de 1M tokens es el anunciado para el modelo original, no una garantia de esta conversion.
- Riesgo de alucinacion: no hay datos publicados sobre el comportamiento del modelo en tareas factuales.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero el publicado no ofrece garantias sobre la calidad del checkpoint convertido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/3MPER0RR/Inkling-2-mini-3MPER0RR-Abliterated-BF16-Q4_K_M-GGUF
- Checkpoint BF16 intermedio: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated
- Checkpoint fuente con abliteration: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- llama.cpp (herramienta de conversion): https://github.com/ggml-org/llama.cpp
- Aviso de investigacion del autor: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated/blob/main/Disclaimer.md

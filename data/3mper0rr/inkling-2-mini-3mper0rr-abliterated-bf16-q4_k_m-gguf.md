# 3MPER0RR/Inkling-2-mini-3MPER0RR-Abliterated-BF16-Q4_K_M-GGUF

## Resumen

Inkling-2-mini-3MPER0RR-Abliterated-BF16-Q4_K_M-GGUF es una distribucion en formato GGUF del modelo multimodal Inkling-2-Mini, publicada por el usuario 3MPER0RR. El modelo original procede de Thinking Machines y emplea una arquitectura poco habitual: un transformer recurrente ("looped transformer") con mezcla de expertos dispersa, en el que las 12 capas centrales de un total de 24 se ejecutan tres veces compartiendo pesos. El checkpoint distribuido aqui es una conversion a GGUF (BF16 y Q4_K_M) del checkpoint BF16 intermedio de 3MPER0RR, que a su vez deriva de la version "abliterated" (ablacion direccional de rechazos) de OpenUncensored.

El modelo cuenta con 26.070.385.152 parametros totales segun los safetensors, con 5,4B parametros activos al contabilizar las tres pasadas del bucle segun la documentacion del autor original. La arquitectura es multimodal nativa (texto e imagen) y el modelo original anuncia hasta 1M tokens de contexto. Esta publicacion concreta no anade entrenamiento ni nueva abliteration: es puramente una conversion de formato pensada para inferencia local, pruebas de compatibilidad GGUF e investigacion sobre arquitecturas recurrentes.

Su relevancia es fundamentalmente practica y de investigacion: permite ejecutar en runtimes compatibles con llama.cpp un modelo MoE recurrente de ~26B, algo poco comun en el ecosistema GGUF. Conviene subrayar que el autor declara que la inferencia en runtime no ha sido validada aun y que el checkpoint de origen mezclaba pesos NVFP4, MXFP8 y BF16, por lo que la conversion a BF16 no recupera la precision original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo recurrente ("looped") con mezcla de expertos dispersa (MoE) |
| Parametros totales | 26.070.385.152 (~26,4B segun model card) |
| Parametros activos | 5,4B (contabilizando las tres pasadas del bucle) |
| Longitud de contexto | Hasta 1M tokens anunciados en el modelo original; la capacidad real depende del runtime y del hardware |
| Tipos de cuantizacion | BF16 (16 bits, sin cuantizacion) y Q4_K_M (4 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (origen: safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo con 24 capas de decoder, de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos, lo que da lugar a la denominacion de "looped transformer". El enrutamiento MoE es disperso y emplea 128 expertos por capa. La entrada es multimodal nativa (texto e imagen) en la arquitectura original. Esta estructura recurrente procede del modelo original de Thinking Machines y no ha sido introducida por la conversion GGUF.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original en la informacion proporcionada. La version distribuida aqui incorpora una abliteration heredada del checkpoint de OpenUncensored, y el checkpoint BF16 intermedio de 3MPER0RR es una conversion de precision mixta dominada por BF16 a partir de pesos que originalmente mezclaban NVFP4, MXFP8 y BF16. No se realizo entrenamiento adicional ni nueva abliteration en esta publicacion. Tampoco se incluyen los pesos de decodificacion especulativa MTP.

## Capacidades

- Generacion de texto conversacional y razonamiento autoregresivo.
- Procesamiento de entrada de imagen y texto (pipeline image-text-to-text), sujeto a disponibilidad de un proyector de vision y un runtime compatible.
- Soporte de contexto largo en el modelo original (hasta 1M tokens anunciados), limitado en la practica por el runtime y el hardware.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Comportamiento sin rechazos (abliterated) heredado del checkpoint de origen.

## Casos de uso

- Inferencia local de investigacion: ejecutar un MoE recurrente de ~26B en formato GGUF con llama.cpp para estudiar el comportamiento de arquitecturas con capas repetidas y pesos compartidos.
- Pruebas de compatibilidad de formato: validar como los runtimes GGUF (llama.cpp y derivados) manejan un modelo con bucle de capas y enrutamiento MoE de 128 expertos por capa.
- Investigacion sobre checkpoints convertidos de precision mixta: analizar el impacto de convertir pesos NVFP4/MXFP8/BF16 a BF16 en la calidad de salida.
- Experimentos de vision-lenguaje: probar la entrada de imagen con un proyector de vision compatible para tareas de descripcion o respuesta a preguntas sobre imagenes.
- Estudio de abliteration: comparar el comportamiento del modelo abliterated frente al original en tareas de rechazo y seguridad.
- Despliegue en entornos con VRAM limitada: usar la variante Q4_K_M para caber en GPUs de consumo y evaluar latencia y throughput en hardware asequible.
- Evaluacion de contexto largo: someter el modelo a entradas de muchas decenas de miles de tokens para medir la degradacion real frente al 1M anunciado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para BF16: en torno a 52 GB solo para pesos (26,07B parametros a 16 bits), mas overhead de contexto y activaciones; requiere GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- VRAM estimada para Q4_K_M: aproximadamente 15-16 GB para pesos, con margen adicional para contexto; viable en RTX 4090 (24 GB), RTX 3090 (24 GB) y GPUs de 16 GB con contexto reducido.
- GPU recomendadas: A100/H100 para BF16; RTX 4090, RTX 3090 o A6000 para Q4_K_M.
- Cabe en GPU de consumo: si, la variante Q4_K_M en GPUs de 16-24 GB; la BF16 no.
- Opciones de despliegue: llama.cpp y runtimes basados en GGUF (Ollama, LM Studio, servidores compatibles). vLLM y TGI no estan confirmados para este formato y arquitectura.
- Latencia y throughput: no disponibles; el autor declara que la inferencia en runtime no ha sido validada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-mini-3MPER0RR (este) | ~26,4B totales / 5,4B activos | Hasta 1M (original) | Apache 2.0 | GGUF | MoE recurrente, multimodal, abliterated |
| OpenUncensored/Inkling-2-Mini-Uncensored | ~26,4B totales | Hasta 1M (original) | No disponible | Safetensors | Checkpoint de origen con abliteration |
| Thinking Machines/Inkling-2-Mini | ~26,4B totales | Hasta 1M (original) | No disponible | Safetensors | Modelo original sin abliteration |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La inferencia en runtime no ha sido validada por el publicador; el funcionamiento real en llama.cpp u otros runtimes es incierto.
- La conversion a BF16 no recupera la informacion perdida en la cuantizacion original (NVFP4/MXFP8); no debe tratarse como reconstruccion de los pesos de precision completa.
- La inferencia de imagen requiere un proyector de vision y un runtime compatibles, no incluidos necesariamente en el repositorio.
- No se incluyen los pesos de decodificacion especulativa MTP.
- El contexto real depende de la implementacion del runtime y del hardware; el 1M anunciado no esta garantizado.
- La abliteration elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino o inapropiado y reduce las salvaguardas de seguridad.
- Riesgo de alucinacion inherente a los modelos generativos; no se dispone de evaluaciones especificas.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Licencia Apache 2.0 permite uso comercial, pero el estado de validacion del checkpoint desaconseja su uso en produccion sin evaluacion previa.
- El repo ocupa 69,7 GB, lo que implica requisitos de almacenamiento considerables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/3MPER0RR/Inkling-2-mini-3MPER0RR-Abliterated-BF16-Q4_K_M-GGUF
- Checkpoint BF16 intermedio: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated
- Checkpoint de origen (OpenUncensored): https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Aviso legal del autor: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated/blob/main/Disclaimer.md

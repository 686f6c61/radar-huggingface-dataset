# 3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated-GGUF

## Resumen

Inkling-2-mini-BF16-3MPER0RR-Abliterated-GGUF es una distribucion en formato GGUF (BF16 y Q4_K_M) del modelo multimodal Inkling-2-Mini, publicada por el usuario 3MPER0RR. El modelo original procede de Thinking Machines y se distribuye a traves de la cadena de derivacion Thinking Machines/Inkling-2-Mini, OpenUncensored/Inkling-2-Mini-Uncensored (abliteracion direccional) y 3MPER0RR/Inkling-2-mini-BF16 (conversion a BF16). Esta release concreta no anade entrenamiento ni nueva abliteracion: es una conversion de formato y cuantizacion orientada a la inferencia local.

El modelo subyacente es un Transformer autorregresivo multimodal con arquitectura de bucle (looped Transformer) y mezcla dispersa de expertos (MoE): 26,4B parametros totales, 24 capas de decodificador, con las 12 capas centrales ejecutadas tres veces con pesos compartidos, y 128 expertos por capa. Admite entrada nativa de texto e imagen y anuncia hasta 1M de tokens de contexto en el modelo original. La relevancia de esta ficha radica en que facilita el despliegue en runtimes compatibles con GGUF (llama.cpp y derivados) de una arquitectura recurrente poco comun, ademas de ofrecer una variante Q4_K_M de 17,5 GB apta para hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo multimodal con bucle (looped Transformer) y MoE disperso |
| Parametros totales | 26,4B (metadatos del Hub: 26.070.385.152) |
| Parametros activos | 5,4B contabilizando las tres pasadas del bucle |
| Longitud de contexto | Hasta 1M tokens anunciados en el modelo original; la capacidad real depende del runtime y del hardware |
| Tipos de cuantizacion | GGUF BF16 (16 bits, sin cuantizacion adicional) y Q4_K_M (4 bits) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (convertido desde Safetensors BF16 con el conversor oficial de llama.cpp) |

## Arquitectura y entrenamiento

Inkling-2-Mini es un Transformer autorregresivo multimodal con arquitectura recurrente: 24 capas de decodificador en las que las 12 capas centrales se ejecutan tres veces compartiendo pesos, lo que da lugar a un modelo de 26,4B parametros totales y 5,4B activos contando las tres pasadas. El bloque MoE emplea enrutamiento disperso con 128 expertos por capa. La arquitectura recurrente y el enrutamiento provienen del modelo original de Thinking Machines y no han sido introducidos por esta conversion GGUF.

La cadena de derivacion es la siguiente: el modelo original de Thinking Machines fue sometido a una abliteracion direccional en OpenUncensored/Inkling-2-Mini-Uncensored; posteriormente 3MPER0RR genero un checkpoint BF16 de precision mixta dominante y, finalmente, la release GGUF con variantes BF16 y Q4_K_M mediante el conversor oficial de llama.cpp. Esta release no realizo entrenamiento adicional ni nueva abliteracion. El checkpoint intermedio de OpenUncensored contiene pesos mixtos NVFP4, MXFP8 y BF16, por lo que la conversion a BF16 no recupera informacion perdida en la cuantizacion original y no debe interpretarse como una reconstruccion de los pesos en precision completa.

## Capacidades

- Generacion de texto conversacional en formato multimodal de entrada texto-imagen (pipeline image-text-to-text).
- Razonamiento multi-paso mediante arquitectura recurrente con tres pasadas sobre las capas centrales.
- Procesamiento de imagenes como entrada nativa, siempre que el runtime disponga de un proyector de vision compatible.
- Compatibilidad con endpoints y runtimes que acepten GGUF.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Decodificacion especulativa MTP: los pesos MTP no estan incluidos en esta release.

## Casos de uso

- Inferencia local en equipos de consumo: la variante Q4_K_M (17,5 GB) permite ejecutar el modelo en GPUs con 24 GB de VRAM o en configuraciones con offload a CPU mediante llama.cpp, algo inviable con los pesos BF16 completos.
- Investigacion sobre arquitecturas recurrentes: el modelo permite experimentar con Transformers en bucle y comparar el comportamiento de las tres pasadas compartidas frente a arquitecturas estandar de profundidad equivalente.
- Pruebas de compatibilidad GGUF: util para validar que runtimes (llama.cpp, Ollama, LM Studio y derivados) cargan correctamente checkpoints con arquitectura MoE recurrente y pesos convertidos desde precision mixta.
- Integracion en pipelines de distribucion de modelos: al estar en formato GGUF con licencia Apache 2.0, se puede empaquetar en imagenes de contenedor o entornos de investigacion sin restricciones adicionales de licencia.
- Analisis de checkpoints convertidos: permite estudiar el impacto de la cadena de cuantizacion NVFP4/MXFP8/BF16 sobre el comportamiento final del modelo.
- Experimentos de alineacion y abliteracion: al heredar la abliteracion del checkpoint OpenUncensored, sirve como punto de partida para estudiar el efecto de la ablacion direccional en modelos MoE multimodales.
- Prototipado de asistentes multimodal en local: con un proyector de vision compatible, se pueden construir demos de pregunta-respuesta sobre imagenes sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17,5 GB para la variante Q4_K_M y 52,2 GB para la variante BF16, segun los tamanos indicados en la model card.
- GPU recomendadas: la variante Q4_K_M cabe en GPUs de 24 GB (RTX 4090, RTX 3090, A5000) con margen para contexto adicional; la variante BF16 requiere GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- GPU de consumo: si, la variante Q4_K_M es apta para RTX 4090 y RTX 3090; en GPUs de 16 GB seria necesario offload parcial a CPU o cuantizaciones mas agresivas no incluidas en esta release.
- Opciones de despliegue: llama.cpp (conversor y runtime de referencia), Ollama y cualquier runtime que soporte GGUF; el pipeline image-text-to-text requiere un proyector de vision compatible con el runtime.
- Latencia y throughput: no disponible; el editor indica que la inferencia en runtime aun no ha sido validada por el publicador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-mini-BF16-3MPER0RR-Abliterated-GGUF | 26,4B totales / 5,4B activos | Hasta 1M anunciados | Apache 2.0 | GGUF BF16 y Q4_K_M | MoE recurrente multimodal, abliterado |
| OpenUncensored/Inkling-2-Mini-Uncensored | 26,4B totales / 5,4B activos | Hasta 1M anunciados | no disponible en esta ficha | Safetensors (precision mixta NVFP4/MXFP8/BF16) | Checkpoint fuente de la abliteracion |
| Thinking Machines/Inkling-2-Mini | 26,4B totales / 5,4B activos | Hasta 1M anunciados | no disponible en esta ficha | Safetensors | Modelo original sin abliterar |
| 3MPER0RR/Inkling-2-mini-BF16 | 26,4B totales / 5,4B activos | Hasta 1M anunciados | Apache 2.0 | Safetensors BF16 | Conversion intermedia previa al GGUF |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La release no ha realizado entrenamiento adicional ni nueva abliteracion; los efectos de la abliteracion se heredan del checkpoint OpenUncensored.
- La inferencia en runtime no ha sido validada por el publicador, por lo que el comportamiento en produccion es incierto.
- La conversion a BF16 desde pesos mixtos NVFP4/MXFP8 no recupera informacion perdida en la cuantizacion original; la calidad puede ser inferior a la del modelo original en precision completa.
- La inferencia de imagen requiere un proyector de vision y un runtime compatibles; no todos los runtimes GGUF lo soportan.
- Los pesos de decodificacion especulativa MTP no estan incluidos, por lo que no se puede aprovechar esa aceleracion.
- La capacidad real de contexto depende de la implementacion del runtime y del hardware; el anuncio de 1M tokens corresponde al modelo original y no esta garantizado en esta conversion.
- El modelo es una variante abliterada: puede generar contenido que los modelos alineados rechazarian, lo que exige controles adicionales en despliegues de produccion.
- No hay informacion disponible sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion especifico de esta variante.
- La licencia Apache 2.0 permite uso comercial, pero el publicador no ofrece garantias sobre el comportamiento del modelo convertido.

## Enlaces

- Hugging Face: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint fuente abliterado: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Checkpoint BF16 intermedio: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated
- Conversor llama.cpp: https://github.com/ggml-org/llama.cpp
- Aviso de investigacion: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated/blob/main/Disclaimer.md

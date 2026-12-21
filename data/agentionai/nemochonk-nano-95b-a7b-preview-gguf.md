# agentionai/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Mistral AI, con 95.192.439.439 parámetros totales y 6.7B parámetros activos por token. Combina capas gated delta-net con capas de atención dispersa (sparse attention) y emplea un vocabulario tekken de 262.000 tokens. Esta ficha cubre la conversión a GGUF publicada por AgentionAI, que reproduce fielmente los pesos oficiales para su uso en llama.cpp.

La relevancia de esta publicación radica en que permite ejecutar los pesos oficiales de Mistral en el ecosistema llama.cpp sin recuantización adicional: los expertos se mantienen en MXFP4 bit a bit, las capas de atención pasan de FP8 a BF16 (ensanchado, no recuantizado) y el resto permanece en BF16. El repositorio ocupa 63.1 GB e incluye un archivo opcional con la cabeza de predicción multi-token (MTP) para decodificación especulativa.

Es un modelo solo de texto (sin proyector de visión en esta versión) orientado a generación conversacional, con plantilla de chat que acepta el parámetro `reasoning_effort` y etiquetas think para razonamiento explícito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con capas gated delta-net y capas de atención dispersa |
| Parametros totales | 95.192.439.439 (95.2B) |
| Parametros activos | 6.7B por token (512 expertos, 10 activos por token) |
| Longitud de contexto | no disponible (vocabulario de 262.000 tokens) |
| Tipos de cuantizacion | MXFP4 (expertos, copiado bit a bit), BF16 (atención y resto); cuantizaciones menores no publicadas todavía |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | GGUF (dos shards: 44.5 GB + 13.5 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 95.2B parámetros totales y 6.7B activos por token, distribuidos en 512 expertos con 10 activos por token. La arquitectura mezcla capas gated delta-net (lineales recurrentes) con capas de atención dispersa, una combinación híbrida que reduce el coste de atención en contextos largos. El vocabulario tekken tiene 262.000 tokens.

La conversión a GGUF preserva los pesos expertos en MXFP4 sin modificar y ensancha las capas de atención de FP8 a BF16. Incluye además una cabeza de predicción multi-token (MTP) separada (`mtp-Nano-95B-A7B.gguf`, 5.1 GB, bloque `blk.40`, 29 tensores) que predice 3 tokens por adelantado y puede usarse como draft especulativo, aunque el autor no ha medido velocidad ni tasa de aceptación. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia (requiere `--jinja` en llama.cpp).
- Modo de razonamiento configurable mediante el parámetro `reasoning_effort` de la plantilla y etiquetas think.
- Decodificación especulativa opcional mediante la cabeza MTP separada (3 tokens de anticipación).
- Soporte de contextos largos gracias al vocabulario de 262.000 tokens y a la combinación de capas delta-net con atención dispersa.
- Solo texto: esta versión no incluye proyector de visión.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en llama.cpp: el modelo puede ejecutarse con `llama-server` apuntando al primer shard, que carga automáticamente el segundo, ideal para equipos con suficiente VRAM o RAM que quieran usar los pesos oficiales de Mistral sin recuantizar.
- Base para cuantizaciones propias: al ser una conversión fiel en BF16/MXFP4, sirve como fuente para `llama-quantize` y generar versiones Q4, Q5 o Q8 adaptadas a hardware con menos memoria.
- Razonamiento conversacional con esfuerzo ajustable: la plantilla acepta `reasoning_effort`, lo que permite regular la profundidad de razonamiento según la tarea (consultas rápidas frente a problemas complejos).
- Decodificación especulativa en producción: el archivo MTP opcional permite configurar un draft de 3 tokens para acelerar la generación en runtimes que lo soporten, aunque el autor no ha publicado cifras de rendimiento.
- Procesamiento de documentos largos: el vocabulario de 262.000 tokens y las capas híbridas delta-net/atención dispersa lo hacen adecuado para tareas con contextos extensos.
- Evaluación comparativa de arquitecturas MoE híbridas: útil para investigadores que quieran medir el comportamiento de capas gated delta-net frente a transformers clásicos en el ecosistema llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 58 GB en la conversión BF16/MXFP4 (dos shards de 44.5 GB y 13.5 GB); el archivo MTP añade 5.1 GB.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, requiere GPUs de gama alta (A100 80GB, H100) o configuraciones multi-GPU.
- GPU de consumo: no cabe en GPUs consumer de 24 GB en esta conversión; sería necesario generar cuantizaciones menores con `llama-quantize`.
- Opciones de despliegue: llama.cpp con el PR #35028 (obligatorio, ya que la versión principal aún no soporta esta arquitectura); `llama-server` con `--jinja`. vLLM, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponible; el autor indica que no ha medido la velocidad ni la tasa de aceptación del draft MTP.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Requiere una build específica de llama.cpp (PR #35028); la versión principal no carga el modelo todavía.
- Licencia Mistral 5 Ecosystem Open-Weight License: exige licencia comercial separada de Mistral AI si se ofrece el modelo como servicio (Model-as-a-Service) o si la empresa supera los 1.000 millones de dólares de ingresos.
- Solo texto en esta versión: no hay proyector de visión.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- La cabeza MTP se distribuye por separado y no se ha medido su rendimiento; no es necesaria para ejecutar el modelo.
- Es una conversión de formato, no un modelo afinado: el comportamiento depende íntegramente de los pesos oficiales de Mistral AI.
- Tamaño de 58 GB en dos shards: requiere espacio en disco y memoria considerables; las cuantizaciones menores aún no están publicadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil del autor: https://huggingface.co/agentionai
- Perfil de Mistral AI: https://huggingface.co/mistralai
- PR de llama.cpp con soporte de arquitectura: https://github.com/ggml-org/llama.cpp/pull/35028
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/LICENSE.md

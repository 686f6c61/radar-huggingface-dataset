# 3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated-GGUF

## Resumen

Inkling-2-mini-BF16-3MPER0RR-Abliterated-GGUF es una distribucion en formato GGUF con precision BF16 del modelo multimodal Inkling-2-Mini, un transformer autorregresivo con arquitectura recurrente ("looped transformer") y mezcla de expertos dispersa (MoE), originalmente desarrollado por Thinking Machines. Este repositorio concreto lo publica el usuario 3MPER0RR y deriva de una cadena de conversiones: el modelo original, una version "abliterated" (ablacion direccional para eliminar mecanismos de rechazo) de OpenUncensored, un checkpoint BF16 intermedio de 3MPER0RR y, finalmente, esta conversion a GGUF mediante la herramienta oficial de llama.cpp.

El modelo cuenta con 26.070.385.152 parametros totales (aproximadamente 26,4B segun la documentacion del autor original) y 5,4B parametros activos considerando las tres pasadas del bucle recurrente. Su arquitectura ejecuta tres veces las 12 capas centrales de un total de 24, comparte pesos entre pasadas y enruta mediante 128 expertos por capa. Admite entrada nativa de texto e imagen y declara hasta 1M de tokens de contexto en el modelo original.

Es relevante para investigadores interesados en arquitecturas recurrentes, en el formato GGUF como via de despliegue local y en el estudio de checkpoints convertidos desde precisiones mixtas. Conviene subrayar que no se trata de un modelo nuevo ni reentrenado: es una conversion de formato, y el propio autor advierte que la inferencia en tiempo de ejecucion aun no ha sido validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo recurrente (looped transformer) con mezcla de expertos dispersa (MoE) |
| Parametros totales | 26.070.385.152 (~26,4B) |
| Parametros activos | 5,4B (considerando las tres pasadas del bucle) |
| Longitud de contexto | Hasta 1M tokens anunciados en el modelo original; la capacidad real depende del runtime y del hardware |
| Tipos de cuantizacion | Esta release es BF16 (16 bits, sin cuantizacion adicional); el checkpoint upstream contiene pesos mixtos NVFP4, MXFP8 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (BF16); origen en Safetensors |
| Capas del decoder | 24 (las 12 centrales se ejecutan tres veces con pesos compartidos) |
| Expertos por capa | 128 |
| Modalidades | Texto e imagen (image-text-to-text) |
| Tamano del repositorio | 52,2 GB |
| Herramienta de conversion | Convertidor oficial de Hugging Face de llama.cpp |

## Arquitectura y entrenamiento

Inkling-2-Mini emplea una arquitectura de transformer autorregresivo con recurrencia estructural: de sus 24 capas de decoder, las 12 centrales se ejecutan tres veces reutilizando los mismos pesos, lo que incrementa la profundidad efectiva sin aumentar el numero de parametros. El modelo es de tipo MoE disperso con 128 expertos por capa, lo que explica la diferencia entre los 26,4B parametros totales y los 5,4B activos por token (contabilizando las tres pasadas). La arquitectura admite de forma nativa entradas de texto e imagen y declara un contexto de hasta 1M de tokens en su version original.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion en la informacion proporcionada. La "abliteracion" (ablacion direccional para suprimir el comportamiento de rechazo) no fue realizada por el autor de esta release, sino que se hereda del checkpoint de OpenUncensored. Esta publicacion no introduce ningun entrenamiento nuevo: es exclusivamente una conversion de formato desde Safetensors a GGUF mediante llama.cpp. El autor advierte que los pesos de origen mezclan precisiones NVFP4, MXFP8 y BF16, por lo que la conversion a BF16 no recupera la informacion perdida en las cuantizaciones originales; el GGUF resultante no debe interpretarse como una reconstruccion de los pesos en precision completa. Tampoco se incluyen los pesos de decodificacion especulativa MTP.

## Capacidades

- Generacion de texto conversacional en formato multimodal image-text-to-text.
- Procesamiento de imagenes junto con texto en la misma entrada (requiere un proyector de vision y un runtime compatible).
- Razonamiento multi-paso potenciado por la recurrencia de las capas centrales.
- Contexto largo de hasta 1M de tokens en la arquitectura original, sujeto a la implementacion del runtime.
- Comportamiento "abliterated": supresion del mecanismo de rechazo heredada del checkpoint de OpenUncensored.
- Compatibilidad con endpoints segun los tags del repositorio.
- No se especifica soporte de tool calling ni de function calling en la informacion disponible.
- No se especifica soporte de audio ni de modo "thinking" explicito en la informacion disponible.

## Casos de uso

- Investigacion en arquitecturas recurrentes: el modelo permite experimentar con transformers en bucle y analizar como la reutilizacion de pesos en las 12 capas centrales afecta a la calidad frente a modelos de profundidad equivalente con pesos independientes.
- Pruebas de compatibilidad del formato GGUF: sirve para validar que el convertidor de llama.cpp y los runtimes compatibles manejan correctamente arquitecturas MoE recurrentes y checkpoints multimodales.
- Estudio de checkpoints convertidos desde precisiones mixtas: util para medir la degradacion introducida al pasar pesos NVFP4/MXFP8 a BF16 y documentar el impacto en la calidad de generacion.
- Despliegue local en investigacion: con 26,4B parametros totales y 5,4B activos, la inferencia en GGUF BF16 permite ejecutar el modelo en estaciones de trabajo con suficiente memoria, sin depender de servicios en la nube.
- Analisis de alineacion y seguridad: al ser una variante abliterated, es adecuado para estudiar como la ablacion direccional afecta al comportamiento de rechazo y a la distribucion de respuestas.
- Procesamiento multimodal de documentos: la combinacion de entrada de imagen y texto con contexto largo permite experimentar con tareas de comprension de documentos extensos que incluyan figuras, siempre que se disponga del proyector de vision adecuado.
- Evaluacion comparativa de formatos: comparar esta release GGUF BF16 con el checkpoint Safetensors original para cuantificar diferencias de rendimiento y fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de BF16 (16 bits), los 26,07B parametros totales ocupan aproximadamente 52 GB solo en pesos, a los que hay que sumar la cache KV y el proyector de vision. No cabe en GPUs de consumo de 24 GB sin cuantizacion adicional (que esta release no incluye).
- GPU recomendadas: para BF16 completo se necesitan aceleradores con 80 GB o mas por unidad (A100 80 GB, H100 80 GB) o configuraciones multi-GPU. Una RTX 4090 (24 GB) no puede alojar el modelo completo en BF16.
- Cabe en GPU de consumo: no en BF16. Seria necesario generar cuantizaciones GGUF adicionales (Q4, Q5, Q8) que reduzcan el peso por debajo de los 24 GB, algo que esta release no proporciona.
- Opciones de despliegue: llama.cpp y runtimes basados en GGUF (por ejemplo, Ollama o llama-cpp-python) son los entornos naturales para este formato. vLLM y TGI no consumen GGUF directamente para esta arquitectura.
- Latencia y throughput: no disponibles; el autor indica que la inferencia en runtime aun no ha sido validada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-mini-BF16-3MPER0RR-Abliterated-GGUF | ~26,4B | 5,4B | Hasta 1M (original) | GGUF BF16 | Apache-2.0 | Conversion sin validacion de runtime; abliterated |
| OpenUncensored/Inkling-2-Mini-Uncensored | ~26,4B | 5,4B | Hasta 1M (original) | Safetensors (NVFP4/MXFP8/BF16) | No disponible | Checkpoint fuente de la abliteracion |
| 3MPER0RR/Inkling-2-mini-BF16 | ~26,4B | 5,4B | Hasta 1M (original) | Safetensors BF16 | No disponible | Checkpoint BF16 intermedio de la cadena |
| Thinking Machines/Inkling-2-Mini | ~26,4B | 5,4B | Hasta 1M (original) | Safetensors | No disponible | Modelo original sin abliterar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No se realizo ningun entrenamiento adicional para esta release; es solo una conversion de formato.
- La abliteracion se hereda del checkpoint de OpenUncensored y no fue reproducida por el autor de esta release.
- El autor declara que la inferencia en runtime aun no ha sido validada.
- La inferencia de imagen requiere un proyector de vision y un runtime compatibles que no se incluyen.
- No se incluyen los pesos de decodificacion especulativa MTP.
- La capacidad real de contexto depende de la implementacion del runtime y del hardware disponible; el 1M de tokens es una cifra anunciada del modelo original.
- El checkpoint upstream mezcla NVFP4, MXFP8 y BF16; la conversion a BF16 no recupera la informacion perdida en las cuantizaciones originales, por lo que la calidad puede diferir de los pesos en precision completa.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible; la eliminacion del mecanismo de rechazo puede incrementar el riesgo de generar contenido inapropiado o danino.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el comportamiento del modelo abliterated en produccion.
- Idiomas soportados: no disponibles, lo que dificulta planificar despliegues multilingues.
- Cero descargas y cero likes en el momento de la consulta: no existe validacion de la comunidad sobre esta release.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated-GGUF
- Checkpoint BF16 intermedio: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated
- Modelo fuente abliterated: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Aviso legal del autor: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated/blob/main/Disclaimer.md
- llama.cpp (herramienta de conversion): https://github.com/ggml-org/llama.cpp

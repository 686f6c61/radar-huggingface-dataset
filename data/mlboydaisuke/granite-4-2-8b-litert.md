# mlboydaisuke/granite-4.2-8b-LiteRT

## Resumen

`mlboydaisuke/granite-4.2-8b-LiteRT` es una conversión cuantizada a int8 del modelo `ibm-granite/granite-4.2-8b` de IBM, empaquetada en un único archivo `.litertlm` para su ejecución con LiteRT-LM, el runtime de inferencia en dispositivo de Google AI Edge. El objetivo del repositorio no es entrenar un modelo nuevo, sino ofrecer una versión portable del modelo Granite 4.2 de 8.000 millones de parámetros que pueda ejecutarse localmente en GPU de Apple (vía Metal/WebGPU) o en CPU x86-64 sin necesidad de un stack de servidor de inferencia tradicional.

La cuantización aplicada es int8 con una escala por canal de salida en todas las capas totalmente conectadas (incluida la cabeza de salida) y una escala por fila en el embedding de entrada. El repositorio ocupa 9,0 GB y el archivo principal es `granite-4.2-8b_int8.litertlm`. La model card documenta explícitamente el soporte de modo "thinking" (razonamiento previo a la respuesta, con etiquetas think) y una ventana de contexto efectiva de 4.096 tokens en esta conversión.

Es relevante porque demuestra un patrón de distribución muy concreto: modelos abiertos de 8B cuantizados a int8 en un formato de archivo único pensado para inferencia local en portátiles y estaciones de trabajo, con licencia Apache 2.0 y sin dependencia de infraestructura cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de ibm-granite/granite-4.2-8b; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 8B (segun el nombre del modelo base, ibm-granite/granite-4.2-8b) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (limite del archivo .litertlm documentado en la model card) |
| Tipos de cuantizacion | int8: pesos de capas fully connected con una escala por canal de salida; embedding de entrada int8 con una escala por fila |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, archivo unico); tamano del repo 9,0 GB |
| Modelo base | ibm-granite/granite-4.2-8b (relacion: quantized) |
| Libreria | litert-lm (LiteRT-LM 0.21.0 documentado) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El repositorio es una conversión de cuantizacion, no un entrenamiento desde cero. La arquitectura subyacente corresponde a `ibm-granite/granite-4.2-8b`, un transformer decoder-only de 8.000 millones de parámetros. La model card no aporta detalles sobre el dataset de entrenamiento, el número de tokens vistos, ni si hubo fases de RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La innovación técnica destacable de esta conversión es el esquema de cuantizacion int8 por canal y por fila, que reduce el peso del modelo a un único archivo de 9,0 GB manteniendo una escala independiente por canal de salida en las capas fully connected y por fila en el embedding. El runtime LiteRT-LM añade dos mecanismos relevantes: el modo thinking con presupuesto de tokens (`thinking_token_budget`, 1.024 tokens en el ejemplo de la model card) y la opción `filter_channel_content_from_kv_cache`, que mantiene el contenido del razonamiento fuera de la caché KV por defecto. Como el template de prompt de este archivo abre una etiqueta think al final de la pregunta, tras una respuesta con razonamiento LiteRT-LM rebobina la caché al inicio del turno y vuelve a prellenar pregunta y respuesta sin el razonamiento; ese refill se ejecuta en segundo plano y el siguiente mensaje espera a que termine.

## Capacidades

- Generacion de texto en ingles con modo thinking opcional: el modelo razona antes de responder y el razonamiento llega por un canal separado de la respuesta.
- Razonamiento aritmetico y de sentido comun de varios pasos: la model card muestra una resolucion correcta de un problema de duracion de viaje (9:40 a 13:15) tanto en GPU de Mac como en CPU Linux.
- Decodificacion en streaming por canales, con separacion entre el canal de pensamiento y el de respuesta.
- Conversaciones multi-turno gestionadas por LiteRT-LM mediante `create_conversation`, con gestion de caché KV entre turnos.
- Ejecucion en dos backends: GPU (WebGPU sobre Metal en Apple M4 Max) y CPU (x86-64 en AMD Ryzen 7 5800X).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no documentadas explicitamente; el modo thinking cubre razonamiento previo a la respuesta, pero no se describe uso agéntico.
- Capacidades multilingues: solo ingles declarado (`language: en`).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Inferencia local en portatiles Apple Silicon: el modelo se ejecuta sobre la GPU de un Apple M4 Max con LiteRT-LM 0.21.0 y el acelerador WebGPU sobre Metal, lo que permite usar un 8B cuantizado a int8 sin servidor ni conexión a la nube.
- Ejecucion en estaciones de trabajo Linux sin GPU: la model card valida el archivo en un AMD Ryzen 7 5800X (x86-64) con Python 3.12.3, útil para entornos de desarrollo o CI donde no hay acelerador disponible.
- Prototipado de asistentes con razonamiento explícito: el modo thinking con presupuesto de 1.024 tokens permite inspeccionar el razonamiento del modelo en aplicaciones de tutoría o depuración de prompts, ya que el pensamiento llega por un canal separado.
- Resolucion de problemas aritmeticos y de planificacion corta: el ejemplo validado de cálculo de duración de viaje muestra que el modelo es adecuado para tareas de matemáticas elementales con verificación paso a paso.
- Aplicaciones de texto en ingles con ventana de hasta 4.096 tokens: resúmenes de documentos cortos, clasificación, extracción de campos y generación de respuestas en chats de varias interacciones dentro de ese límite.
- Distribución de un modelo en un único archivo para demos offline: el formato `.litertlm` y la descarga con `hf download` simplifican la entrega de una demo reproducible en un portátil, sin instalar vLLM ni TGI.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como referencia int8 frente a la variante int4 de `litert-community/granite-4.2-8b` (5,16 GB por archivo), permitiendo medir el compromiso entre tamaño y calidad en el mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta comprobaciones cualitativas: una pregunta aritmética resuelta correctamente en GPU de Mac y en CPU Linux, y cuatro preguntas aritméticas cortas con decodificacion greedy y sin tope de pensamiento que terminaron con respuesta correcta en dos ejecuciones (activaciones float16 y float32).

## Requisitos de hardware

- Tamano en disco: 9,0 GB para el repositorio; el archivo `granite-4.2-8b_int8.litertlm` es el artefacto principal.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; por el tamaño del archivo int8 y la ventana de 4.096 tokens, el modelo requiere del orden de 9-10 GB de memoria para pesos más overhead de caché KV y activaciones.
- GPU validadas: GPU de Apple M4 Max con macOS 27.0, Python 3.14.6 y LiteRT-LM 0.21.0 usando el acelerador WebGPU sobre Metal.
- CPU validada: AMD Ryzen 7 5800X (x86-64) con LiteRT-LM 0.21.0 y Python 3.12.3.
- No validado: CPU de Mac, Windows y GPU bajo Linux (indicado explícitamente en la model card).
- Cabe en GPU de consumo: no hay confirmación para RTX 4090 u otras GPU consumer; solo se documenta la GPU integrada de Apple M4 Max.
- Opciones de despliegue: LiteRT-LM 0.21.0 (instalación con `pip install litert-lm==0.21.0`), backends `lm.Backend.GPU()` y `lm.Backend.CPU()`, con `max_num_tokens=4096`, `max_output_tokens=2048` y `thinking_token_budget=1024` en el ejemplo. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no están soportados por este formato.
- Latencia y throughput: no disponibles como cifras; la model card menciona que en CPU Linux una respuesta en streaming superó los 10 minutos (895 segundos) antes de completarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mlboydaisuke/granite-4.2-8b-LiteRT | 8B (int8) | 4.096 tokens | `.litertlm` (9,0 GB) | Apache 2.0 | Conversion int8 para LiteRT-LM; solo ingles |
| litert-community/granite-4.2-8b | 8B (int4) | no disponible | LiteRT-LM (5,16 GB por archivo, dos archivos) | no disponible en la informacion proporcionada | Variante int4 del mismo modelo base, citada en la model card |
| ibm-granite/granite-4.2-8b | 8B | no disponible en la informacion proporcionada | safetensors (formato original de Hugging Face, no confirmado en la informacion) | Apache 2.0 (heredada) | Modelo base original de IBM |

## Limitaciones y advertencias

- Contexto limitado a 4.096 tokens en este archivo: una entrada de 9.017 tokens provoca `RESOURCE_EXHAUSTED` con el mensaje `Input token ids are too long. Exceeding the maximum number of tokens allowed: 9017 >= 4096`. Tras ese error hay que iniciar una conversación nueva con una entrada más corta.
- Razonamiento largo: el pensamiento consume del presupuesto de `max_output_tokens` (2.048 en el ejemplo). Sin tope, en la GPU de Mac la respuesta se cortó a mitad de frase dentro del razonamiento y no se imprimió respuesta; con tope de 1.024 tokens el pensamiento se truncó pero la respuesta se emitió.
- Solo inglés declarado: no hay soporte multilingüe documentado.
- Plataformas no validadas: CPU de Mac, Windows y GPU bajo Linux no se han probado; el comportamiento en esos entornos es desconocido.
- Latencia alta en CPU: respuestas en streaming pueden superar los 10 minutos en CPU x86-64, lo que descarta su uso interactivo en ese backend.
- Gestión de caché KV: el rebobinado y relleno en segundo plano tras cada turno con razonamiento introduce una espera antes del siguiente mensaje.
- Riesgo de alucinación y sesgos: no hay evaluación publicada en la información disponible; al ser una cuantización int8 de un modelo base, la pérdida de precisión frente al original no está cuantificada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; no se documentan restricciones adicionales específicas de esta conversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/granite-4.2-8b-LiteRT
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Variante int4 de la comunidad LiteRT: https://huggingface.co/litert-community/granite-4.2-8b
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM

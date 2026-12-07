# ledddev/Qwen3.8-27B-antislop-oQ5-mtp

## Resumen

Qwen3.8-27B-antislop-oQ5-mtp es una cuantizacion de 5 bits del fine-tune AlexWortega/Qwen3.8-27B-antislop, publicada por el usuario ledddev. El modelo base es un ajuste fino de Qwen3.8-27B orientado a escritura creativa, y esta version anade empaquetado especifico para Apple Silicon mediante el formato oQ5 de oMLX, con cuantizacion de precision mixta (capas empaquetadas a 5, 6 y 8 bits) y tamano de grupo 64. El checkpoint conserva tanto el codificador de vision como la cabeza de prediccion multi-token (MTP), de modo que no requiere un proyector separado ni un modelo borrador externo.

El resultado es un unico paquete de 20,45 GB (5 shards safetensors) que se ejecuta sobre oMLX y ofrece entrada de texto e imagen, decodificacion especulativa nativa opcional y una API compatible con OpenAI. Con 27.781.427.952 parametros totales, es un modelo denso de clase 27B, no un MoE, y su licencia es Apache 2.0.

Su relevancia practica es acotada pero clara: permite desplegar un modelo de 27B multimodal con decodificacion especulativa en un Mac con memoria unificada de 48 GiB, algo que en BF16 requeriria aproximadamente el doble de memoria. No obstante, es una publicacion comunitaria con cero descargas y cero likes en el momento de la consulta, validada unicamente por el autor y sin evaluacion comparativa de calidad de escritura entre las variantes oQ4 y oQ5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con codificador de vision y cabeza de prediccion multi-token (MTP); familia Qwen3.8 (tag `qwen3_5`), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ5 de oMLX: afin de precision mixta, grupo 64, capas empaquetadas a 5, 6 y 8 bits; existe variante oQ4 (17,52 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 20,45 GB en decimal); no es GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parametros de la familia Qwen3.8, con un codificador de vision integrado que habilita la tarea image-text-to-text, y una cabeza MTP que permite decodificacion especulativa sin modelo borrador separado. Sobre el checkpoint base, AlexWortega aplico un post-entrenamiento orientado a escritura (etiquetado como antislop), aunque los detalles de ese ajuste fino (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada y remiten a la model card original.

La innovacion tecnica de esta publicacion concreta es el proceso de cuantizacion: un pase oQ5 separado con calibracion sobre 64 capas y 128 muestras de 256 tokens, que empaqueta las capas a 5, 6 u 8 bits segun su sensibilidad. El autor indica que la cuantizacion se hizo directamente desde el checkpoint BF16 completo, preservando vision y MTP en la misma descarga. La validacion reportada se limita a oMLX 0.8.5 sobre un Apple M5 Max con 48 GiB de memoria unificada.

## Capacidades

- Generacion de texto y escritura creativa, con enfasis declarado en prosa de calidad (fine-tune antislop).
- Entrada multimodal de imagen y texto: lectura de codigos y contenido impreso en imagenes, verificado con dos imagenes de prueba.
- Decodificacion especulativa nativa mediante MTP, activable por perfil (`mtp_enabled`) en oMLX.
- Modo thinking controlable por plantilla de chat (`enable_thinking`), desactivado en los ejemplos de la model card.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`, `/v1/models`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible.
- Entrada de video: no probada segun el autor.

## Casos de uso

- Asistencia a la escritura creativa en local: el fine-tune antislop esta orientado a prosa, y el paquete de 20,45 GB permite generar narrativa, dialogos y revisiones estilisticas en un Mac sin enviar texto a servicios externos.
- Lectura de documentos escaneados y capturas: la verificacion con imagenes que contienen codigos impresos demuestra capacidad de extraer texto de imagenes, aplicable a digitalizacion de formularios o tickets.
- Prototipado de asistentes conversacionales en Apple Silicon: la API compatible con OpenAI permite sustituir un endpoint remoto por un servidor local sin reescribir el cliente.
- Generacion de texto con baja latencia en hardware de consumo: con MTP activo el autor midio 7,89 s frente a 14,58 s para 96 tokens de salida en la misma peticion, lo que resulta util en interfaces interactivas donde la latencia percibida importa.
- Entornos con requisitos de privacidad: al ejecutarse integramente en local, es adecuado para procesar material confidencial (borradores editoriales, documentacion interna) sin salida de datos.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida y las metricas de aceptacion (68 de 75 tokens borrador aceptados) sirven para estudiar y ajustar estrategias de aceleracion en oMLX.
- Evaluacion de tecnicas de cuantizacion mixta: comparar oQ4 y oQ5 sobre el mismo checkpoint permite medir el impacto de la precision en tareas de escritura y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta validaciones locales de caracter funcional, no comparativas de calidad:

| Prueba | MTP desactivado | MTP activado |
|---|---|---|
| Codigo leido de una imagen de prueba distinta en cada modo | K7 | M4 |
| Mismo prompt de codigo, 96 tokens de salida (tiempo real) | 14,58 s | 7,89 s |
| Tokens borrador MTP aceptados | desactivado | 68 / 75 |

Estas cifras corresponden a peticiones unicas ya calentadas, con thinking desactivado y temperatura cero. El autor advierte explicitamente que verifican la entrada de imagen y la decodificacion especulativa real, no la calidad comparativa del modelo ni el throughput tipico.

## Requisitos de hardware

- Memoria: el autor probo el modelo en un Apple M5 Max con 48 GiB de memoria unificada. El peso en disco es de 20,45 GB, pero el autor subraya que el tamano en disco no equivale a la memoria necesaria para una longitud de contexto concreta; no se publican cifras de memoria por contexto.
- GPU: el formato oQ5 de oMLX esta pensado para Apple Silicon; no hay soporte documentado para GPU NVIDIA ni AMD en esta publicacion.
- GPU de consumo: cabe en equipos Apple Silicon con memoria unificada suficiente (48 GiB verificados); no se documenta el comportamiento en configuraciones de 24 o 32 GiB.
- Despliegue: unicamente oMLX (version probada 0.8.5). No es un checkpoint GGUF, por lo que llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible. Para vLLM no hay indicacion de compatibilidad.
- Latencia: 14,58 s sin MTP y 7,89 s con MTP para 96 tokens de salida en una peticion unica calentada sobre M5 Max; no se reporta throughput agregado ni latencia bajo concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-antislop-oQ5-mtp (este) | 27,78B | No disponible | safetensors oQ5 (oMLX) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.8-27B-antislop-oQ4-mtp | No disponible (17,52 GB) | No disponible | safetensors oQ4 (oMLX) | Apache 2.0 | Hugging Face |
| AlexWortega/Qwen3.8-27B-antislop (BF16) | No disponible | No disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | No disponible | No disponible | safetensors | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo checkpoint porque la informacion proporcionada no incluye datos de rendimiento de modelos alternativos de la misma categoria. No hay evaluacion de calidad que permita afirmar que oQ5 sea mejor que oQ4 mas alla de la mayor precision de pesos.

## Limitaciones y advertencias

- Publicacion comunitaria sin traccion: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion independiente.
- Validacion minima: solo se comprobaron dos imagenes y una peticion de codigo; el autor reconoce que no hay evaluacion comparativa de calidad de escritura entre oQ4 y oQ5.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un fine-tune orientado a escritura creativa, la generacion de hechos verificables requiere supervision.
- Idiomas: no se declara cobertura linguistica, por lo que no puede asumirse un rendimiento solido en castellano sin pruebas propias.
- Contexto: la longitud de ventana no esta documentada, lo que impide planificar aplicaciones con documentos largos.
- Compatibilidad restringida: solo oMLX; no es GGUF y no hay soporte declarado para llama.cpp, Ollama, TGI ni vLLM.
- Memoria: el consumo real depende de la longitud de contexto y no se publican tablas de memoria; 20,45 GB en disco no garantiza funcionamiento en equipos de 24 GiB.
- Video no probado; tool calling, agentes y razonamiento multi-paso no documentados.
- Licencia Apache 2.0: permite uso comercial y redistribucion con atribucion, pero el autor remite a la model card original para los terminos del fine-tune y no se detallan las condiciones del dataset de entrenamiento.
- Fecha de publicacion futura (2026-12-07) en los metadatos, lo que conviene verificar antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ledddev/Qwen3.8-27B-antislop-oQ5-mtp
- Modelo base del fine-tune: https://huggingface.co/AlexWortega/Qwen3.8-27B-antislop
- Checkpoint BF16 de referencia: https://huggingface.co/AlexWortega/Qwen3.8-27B-antislop/tree/395c2c057ac4d7d6fa333dd9774a652039ebddb6
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante oQ4: https://huggingface.co/ledddev/Qwen3.8-27B-antislop-oQ4-mtp
- Resto de cuantizaciones del checkpoint: https://huggingface.co/models?other=base_model%3Aquantized%3AAlexWortega%2FQwen3.8-27B-antislop
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Licencia Apache 2.0: https://huggingface.co/ledddev/Qwen3.8-27B-antislop-oQ5-mtp/blob/main/LICENSE

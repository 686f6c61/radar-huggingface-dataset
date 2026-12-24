# litert-community/Shieldstral-1.0-3B

## Resumen
Shieldstral-1.0-3B es un clasificador de seguridad y moderacion de 3 000 millones de parametros derivado de `mistralai/Shieldstral-1.0-3B`, redistribuido por la comunidad `litert-community` en formato `.litertlm` para el runtime LiteRT-LM de Google. No es un modelo conversacional: responde a una unica pregunta de si o no sobre un documento, emitiendo un solo token (`yes` o `no`) en un unico forward pass, y la politica de moderacion se le entrega en lenguaje natural en tiempo de inferencia.

Su relevancia radica en que permite ejecutar un clasificador de politicas adaptativo integramente en dispositivo (telefono, tableta, portatil o Raspberry Pi) sin llamada de red, lo que habilita moderacion en el borde con requisitos de privacidad y latencia estrictos. Se publican variantes solo texto (int4 e int8) y multimodal texto+imagen con torre de vision Pixtral, todas bajo licencia Apache 2.0 y con soporte para 12 idiomas.

El repositorio ocupa 37,3 GB e incluye pesos en formato propietario `.litertlm`; no se ofrece GGUF ni safetensors en esta redistribucion. La ficha se centra en esta conversion de LiteRT-LM, no en el modelo base de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivado de Mistral; version multimodal con torre de vision Pixtral) |
| Parametros totales | 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion (mediciones con contexto de 4 096 y 2 048 tokens) |
| Tipos de cuantizacion | int4 blockwise-32 (OCTAV) + embedding int8; int8 dinamico en export; int4-b32 decodificador + torre pixtral int8 (vision) |
| Idiomas soportados | Ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano, arabe, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); sin GGUF ni safetensors en este repo |

## Arquitectura y entrenamiento
El modelo base es `mistralai/Shieldstral-1.0-3B`, un transformer decoder de 3B especializado en clasificacion binaria de seguridad. El uso previsto no es generar texto libre, sino responder una pregunta de si o no sobre un documento en un unico forward pass con un token de salida. El prompt se compone de tres campos (`<Instruct>`, `<Query>` y `<Document>`) que se envian en un unico mensaje; la plantilla del archivo aporta el system prompt fijo y las etiquetas `[INST]` de Mistral.

La conversion a LiteRT-LM aplica cuantizacion asimetrica por bloques de 32 en el decodificador (esquema OCTAV) con la seccion de embeddings en int8 externalizada. No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; esa informacion corresponde al model card del modelo base de Mistral, no a esta redistribucion. Las variantes de vision integran la torre Pixtral en int8 con resolucion estatica de 560x560. Un detalle de ingenieria relevante: la variante `vision_int4_gpu` reexporta el decodificador para que el softmax de atencion se baje a un builtin, ya que la original no carga en GPU movil.

## Capacidades
- Clasificacion binaria de politicas de seguridad y moderacion de contenido (un `yes` o `no` por documento).
- Politica definida en tiempo de inferencia en lenguaje natural: un mismo checkpoint cubre politicas nuevas sin reentrenamiento.
- Modo continuo de puntuacion mediante `softmax` sobre los logits de `yes`/`no`, con umbral 0,5 como referencia del model card original.
- Clasificacion multimodal texto+imagen en las variantes con torre Pixtral (imagenes a 560x560).
- Soporte multilingue en 12 idiomas: en, fr, es, de, it, pt, nl, zh, ja, ko, ar, ru.
- Ejecucion en dispositivo con WebGPU, GPU movil o CPU mediante LiteRT-LM.
- No es un modelo de chat ni de generacion libre; no soporta tool calling ni agentes multi-paso.

## Casos de uso
- Moderacion en el borde sin red: aplicaciones moviles que deben filtrar texto generado o enviado por usuarios sin salir del dispositivo, usando la variante `int4` (2,20 GiB) a unos 8,6 tok/s en GPU de Galaxy S26.
- Cumplimiento de privacidad por diseno: sistemas que no pueden enviar contenido sensible a servicios en la nube y necesitan una verificacion binaria local de politica con el prompt de tres campos.
- Filtrado de contenido generado en pipelines de texto: clasificar respuestas de un modelo mayor antes de mostrarlas, aprovechando que la politica se cambia en el prompt sin reentrenar.
- Moderacion de imagenes enviadas por usuarios: variante `vision_int4_gpu` para revisar fotos de perfil o adjuntos en dispositivos con GPU y resolver una pregunta de si o no sobre la imagen.
- Pasarela de ingreso en chats de terceros: clasificar mensajes entrantes contra categorias definidas en `<Instruct>` para bloquear antes de procesar con el modelo principal.
- Auditoria y registro de politicas: usar la puntuacion continua (`softmax`) para preservar una probabilidad en lugar de un veredicto fijo, util cuando se requiere registro de moderacion.
- Filtrado en Raspberry Pi o portatiles sin GPU: mediante LiteRT-LM en CPU, con el archivo `int4` o `int8` segun memoria disponible (int8 en 3,71 GiB para equipos de escritorio).
- Demo de navegador: chat web de LiteRT-LM con WebGPU, util para validar politicas antes de integrar en una app.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta mediciones de inferencia en dispositivo:

| Medicion | Dispositivo / runtime | Resultado |
|---|---|---|
| Decode int8 | Galaxy S26, GPU, LiteRT-LM 0.16.0 | 8,6 tok/s |
| Prefill int8 | Galaxy S26, GPU, LiteRT-LM 0.16.0 | 289 tok/s |
| TTFT int8 | Galaxy S26, GPU, LiteRT-LM 0.16.0 | 910 ms |
| Delegacion de operadores | Galaxy S26, GPU, int8 | 1 187 ops delegadas |
| Decode int8 | Galaxy S26, CPU, LiteRT-LM 0.16.0 | 8,3 tok/s |
| Prefill int8 | Galaxy S26, CPU, LiteRT-LM 0.16.0 | 129 tok/s |
| TTFT int8 | Galaxy S26, CPU, LiteRT-LM 0.16.0 | 1,91 s |
| Decode vision int4 | Galaxy S26, CPU, LiteRT-LM 0.16.0 | 1,9 tok/s |
| Prefill vision int4 | Galaxy S26, CPU, LiteRT-LM 0.16.0 | 33 tok/s |
| TTFT vision int4 | Galaxy S26, CPU, LiteRT-LM 0.16.0 | 7,48 s |
| Carga vision int4 | Galaxy S26, GPU, LiteRT-LM 0.16.0 | Fallo: `engine_create_failed` |
| Prompt 1 024 tokens (Mac file) | Apple M5 Max, LiteRT-LM 0.21.0, ctx 4 096 | 1,25x mas rapido que `int4.litertlm` |

## Requisitos de hardware
- Tamanos de archivo: `int4` segun model card 2,20 GiB (2,36 GB de descarga en la demo web), `int4_mac_gpu_v0200` 2,18 GiB, `int8` 3,71 GiB, `vision_int4` y `vision_int4_gpu` 2,78 GB.
- Cabe en moviles y dispositivos tipo Raspberry Pi con la variante int4; int8 solo para escritorio y alta memoria; vision int4 en moviles con GPU y en CPU (con latencia alta: 7,48 s de TTFT).
- GPU recomendadas: GPU movil Snapdragon SM8850 (Galaxy S26), Pixel 9 Pro, GPU de Apple M5 Max para `int4_mac_gpu_v0200`; no hay datos publicados sobre A100, H100 o RTX 4090.
- En iPhone: la variante `int4` con ese nombre corrio en iPhone 17 Pro segun el model card; la int8 no se ejecuto en iPhone. La variante `vision_int4` no carga en GPU movil por un problema de lowering del softmax; usar `vision_int4_gpu`.
- Runtime: LiteRT-LM (probado con 0.16.0, 0.20, 0.21.0), con WebGPU en navegador. No hay soporte documentado en la informacion para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ver tabla de benchmarks; en el caso de uso real el prefill domina, ya que el veredicto es un solo token.

## Comparativa con modelos similares
No hay informacion de comparativa en la documentacion proporcionada. Como referencia de la misma familia, el propio repo ofrece variantes que difieren en tamano y modalidad:

| Variante | Modalidad | Receta | Tamano | Uso recomendado |
|---|---|---|---|---|
| `Shieldstral-1.0-3B_int4.litertlm` | Texto | int4-b32 + emb int8 | 2,20 GiB | Por defecto; moviles y superior |
| `Shieldstral-1.0-3B_int4_mac_gpu_v0200.litertlm` | Texto | Mismos pesos, grafo nuevo | 2,18 GiB | GPU de Mac con LiteRT-LM 0.20 o 0.21 |
| `Shieldstral-1.0-3B_int8.litertlm` | Texto | int8 dinamico | 3,71 GiB | Escritorio y alta memoria |
| `Shieldstral-1.0-3B-vision_int4.litertlm` | Texto+imagen | int4-b32 + torre pixtral int8 | 2,78 GB | Moderacion de imagenes en moviles |
| `Shieldstral-1.0-3B-vision_int4_gpu.litertlm` | Texto+imagen | Igual, decodificador reexportado | 2,78 GB | Vision en GPU |

Respecto a alternativas externas de modelos de moderacion de tamano similar, no se han aportado datos; indiquese "no disponible".

## Limitaciones y advertencias
- No es un modelo conversacional: un prompt como pregunta simple devuelve solo `yes` o `no`; debe respetarse el formato de tres campos.
- La prediccion es un unico token, por lo que el prefill determina la latencia; con documentos largos la latencia crece de forma proporcional.
- La variante de vision original falla en GPU movil (`engine_create_failed`); usar `vision_int4_gpu`.
- Solo se ofrecen pesos en `.litertlm`; no hay GGUF ni safetensors, lo que limita la portabilidad fuera de LiteRT-LM.
- Riesgo de alucinacion o error de clasificacion no documentado con cifras en la informacion disponible; no se aportan metricas de rendimiento publicadas.
- El modelo base es de Mistral; su comportamiento, sesgos y controles de seguridad dependen del checkpoint original y no se detallan en esta redistribucion.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la cadena de licencias del modelo base y de los pesos redistribuidos.
- La puntuacion continua requiere la API de scoring de LiteRT-LM y dos prefills (uno por candidato), lo que duplica el coste de inferencia frente al veredicto binario.

## Enlaces
- Hugging Face: https://huggingface.co/litert-community/Shieldstral-1.0-3B
- Modelo base: https://huggingface.co/mistralai/Shieldstral-1.0-3B
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Shieldstral-1.0-3B
- Registro edge-compat int8 (Galaxy S26): https://github.com/john-rocky/edge-compat/blob/main/cards/shieldstral-1.0-3b-int8/CARD.md
- Registro edge-compat vision int4: https://github.com/john-rocky/edge-compat/blob/main/cards/shieldstral-1.0-3b-vision-int4/CARD.md

# corysus/Qwen4-35B-A3B-abliterated-Sushi-STQ-8bpw

## Resumen

Qwen4-35B-A3B-abliterated-Sushi-STQ-8bpw es una conversión cuantizada del modelo abliterado `orcarouter/Qwen4-35B-A3B-abliterated`, que a su vez deriva del Qwen4-35B-A3B del equipo Qwen. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35B parámetros nominales y unos 3B activos por token, equipado con torre de visión y una ventana de contexto nativa de 1M tokens. La conversión la firma el usuario corysus y su objetivo es permitir la inferencia de este modelo en hardware Apple Silicon mediante el motor sushi, un runtime específico para Mac con soporte de cuantización STQ.

La innovación principal de este pack es su esquema de cuantización híbrido: los expertos enrutados de las 40 capas usan STQ `SPEC1` con `K=8.0` y ventana 15 (`spec1-w15`) calibrado con LDLQ, mientras que el tronco, `lm_head` y `embed_tokens` se guardan en 8 bits afín. Además incorpora una cabeza MTP (multi-token prediction) también en STQ y una tabla N-gram PLE de aproximadamente 41 GB en BF16 que se mapea desde SSD, lo que explica que el pack completo ocupe unos 78 GB en disco aunque los shards de pesos sin esa tabla ronden los 37 GB.

El modelo es relevante para quienes quieren ejecutar un MoE grande con capacidades multimodales y contexto muy largo en un Mac, sin GPU dedicada, aceptando las limitaciones de un ecosistema de inferencia todavía joven y específico de plataforma. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial, aunque la naturaleza "abliterated" (sin censura) introduce consideraciones de seguridad importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con torre de visión y cabeza MTP |
| Parametros totales | 40.395.090.579 (dato real de safetensors) |
| Parametros activos | ~3B (según denominación A3B del modelo base) |
| Longitud de contexto | 1M tokens nativo (según model card) |
| Tipos de cuantizacion | STQ `SPEC1` K=8.0 w15 (expertos y MTP), 8-bit afín (tronco, lm_head, embed_tokens), BF16 (tabla N-gram PLE, torre de visión), F32 (routers y norms) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pack STQ para el motor sushi) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de tipo qwen4_moe, con 40 capas de expertos enrutados según la model card. El modelo base Qwen4-35B-A3B emplea aproximadamente 3B parámetros activos por token sobre un total nominal de 35B, e incorpora una torre de visión para entrada multimodal y una cabeza de predicción multi-token (MTP) que puede aprovecharse para decodificación especulativa. La ventana de contexto nativa es de 1M tokens.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original, ya que la model card proporcionada no los detalla. La variante "abliterated" implica que se han eliminado o atenuado direcciones de activación asociadas a rechazos de contenido, un proceso de post-entrenamiento que altera el comportamiento de seguridad del modelo. La conversión de corysus no reentrena pesos: solo recuantiza y empaqueta para el runtime sushi, preservando routers, norms y torre de visión en precisión alta.

## Capacidades

- Generación de texto y razonamiento general, heredados del Qwen4-35B-A3B.
- Procesamiento de imágenes mediante torre de visión preservada en BF16.
- Ventana de contexto de 1M tokens, adecuada para documentos largos y conversaciones extensas.
- Predicción multi-token (MTP) que habilita decodificación especulativa en el motor sushi.
- Comportamiento sin censura ("abliterated"): el modelo no aplica los rechazos típicos del modelo original.
- Soporte de tool calling y agentes: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos en local: con 1M tokens de contexto, el modelo puede ingerir informes completos, expedientes o bases de código y responder preguntas sobre ellos sin fragmentación, ejecutándose en un Mac con suficiente RAM y SSD rápido.
- Procesamiento de imágenes con descripción y extracción de información: la torre de visión permite tareas de captioning, OCR asistido o preguntas sobre capturas y diagramas en un flujo local.
- Asistencia de investigación sin restricciones de contenido: la variante abliterated resulta útil en entornos de investigación que requieren respuestas sin filtros de rechazo, siempre que se apliquen salvaguardas externas.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP y el flag `--mtp` del motor sushi permiten acelerar la generación en tareas de múltiples pasos, útil para experimentar con pipelines agénticos.
- Despliegue en estaciones de trabajo Apple Silicon: equipos Mac Studio o MacBook Pro con memoria unificada amplia pueden servir el modelo sin GPU dedicada, reduciendo costes de infraestructura.
- Experimentación con cuantización STQ: desarrolladores interesados en evaluar el esquema `spec1-w15` y el motor sushi pueden usar este pack como referencia para medir calidad frente a otras cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada: el pack completo ocupa ~78 GB en disco (73 GiB); los shards de pesos sin la tabla N-gram suman ~37 GB. La tabla PLE de ~41 GB se mapea desde SSD, por lo que se requiere RAM unificada suficiente para los pesos activos más el estado KV y un SSD con espacio y velocidad adecuados.
- GPU recomendadas: el pack está diseñado para Apple Silicon (memoria unificada); no se documenta soporte para A100, H100 ni RTX 4090 con este formato.
- Consumer GPU: no aplicable en el formato STQ; para GPU NVIDIA habría que recurrir a otras cuantizaciones del modelo base.
- Opciones de despliegue: motor sushi 1.9.2 o superior, con el comando `sushi serve --model <pack-dir> --mtp --kv-quant 8 --mtp-head-kv-quant --qwen-gdn 16`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Sushi-STQ-8bpw | 40,4B totales / ~3B activos | 1M | Apache 2.0 | Hugging Face (8 descargas) |
| orcarouter/Qwen4-35B-A3B-abliterated | ~35B totales / ~3B activos | 1M | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | ~35B totales / ~3B activos | 1M | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la información disponible no incluye datos de rendimiento que permitan contrastarlo con alternativas de otros fabricantes. La diferencia clave de este pack frente a sus predecesores es el formato STQ optimizado para Apple Silicon y la preservación de la cabeza MTP para decodificación especulativa.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido dañino, ilegal o sesgado sin advertencia; requiere filtros y políticas de uso externas.
- Riesgo de alucinación inherente a los modelos de lenguaje, no mitigado por la cuantización.
- Idiomas soportados no documentados en la información disponible.
- Ecosistema restringido: depende del motor sushi y de hardware Apple Silicon; no es portable a vLLM, llama.cpp ni TGI en este formato.
- La tabla N-gram PLE de ~41 GB requiere SSD rápido y espacio libre considerable; el rendimiento puede degradarse si el almacenamiento es lento.
- Solo 8 descargas y 0 likes: pack reciente y poco validado por la comunidad, sin garantías de estabilidad.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura conlleva responsabilidad legal y reputacional sobre el contenido generado.
- No se han publicado benchmarks que permitan estimar la pérdida de calidad frente al modelo base en BF16.

## Enlaces

- Hugging Face: https://huggingface.co/corysus/Qwen4-35B-A3B-abliterated-Sushi-STQ-8bpw
- Modelo base abliterado: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor sushi: https://github.com/beamivalice/sushi
- Documentación de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- Perfil del autor: https://huggingface.co/corysus

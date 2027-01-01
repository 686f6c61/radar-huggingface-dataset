# AlphaNode/Muse-Glimmer-1.5-30B-abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-abliterated-GGUF es la version cuantizada en formato GGUF del modelo AlphaNode/Muse-Glimmer-1.5-30B-abliterated, una variante "abliterated" (con el comportamiento de rechazo eliminado) del modelo base Muse-Glimmer-1.5-30B. Lo publica AlphaNode y esta pensado para ejecucion local en motores compatibles con GGUF, como llama.cpp o motores derivados. El repositorio incluye el modelo principal en cuantizacion Q4_K_M y, de forma opcional, un modelo borrador DFlash 2 de Meta para decodificacion especulativa.

El modelo tiene 27.854.794.240 parametros segun los metadatos del Hub (etiquetado comercialmente como 30B) y es de tipo texto, sin torre de vision. Segun la model card, el modelo razona antes de responder, por lo que con un `max_tokens` bajo puede devolver una respuesta vacia si el limite se consume en el razonamiento. Su relevancia actual radica en la combinacion de un modelo de ~28B cuantizado a 4 bits (16,9 GB) con decodificacion especulativa opcional, lo que facilita su despliegue en GPU de gama alta de consumo.

La licencia declarada es Apache-2.0, pero al tratarse de una ablacion del comportamiento de rechazo, el autor la restringe explicitamente a investigacion sobre alineamiento, evaluacion de seguridad, red-teaming y robustez, y prohibe su despliegue en endpoints publicos sin moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible; el modelo base declara la familia muse-glimmer) |
| Parametros totales | 27.854.794.240 (~27,9B; etiquetado como 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M para el modelo principal; Q8_0 para el modelo borrador DFlash 2 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (con politicas de uso adicionales del modelo base) |
| Formato de pesos | GGUF (convertido con llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (dimensiones, numero de capas, tipo de atencion) mas alla de que se trata de un modelo de texto de ~27,9B parametros de la familia muse-glimmer. El paquete GGUF contiene exclusivamente el componente de texto: la torre de vision del modelo base no esta incluida. La cuantizacion Q4_K_M se genero a partir de una conversion previa a Q8_0, tambien con llama.cpp.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Destaca la ablacion del comportamiento de rechazo (abliterated), que elimina la tendencia a rechazar peticiones; el autor advierte que esto no mejora la calidad, como muestran los benchmarks de la model card. Ademas, el repositorio incluye un modelo borrador Q8_0 de Meta, Muse-Glimmer-1.5-30B-assistant, destinado a decodificacion especulativa DFlash 2 en motores que la soporten (el borrador propone tokens y el modelo principal los verifica).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento previo a la respuesta (la model card indica que el modelo razona antes de contestar).
- Codigo: evaluado en HumanEval (57/60 frente a 60/60 del original) en el informe del autor.
- Matematicas: evaluado en GSM8K (96/100 frente a 93/100 del original).
- Conocimiento general: evaluado en MMLU (170/200 frente a 183/200 del original).
- Llamadas a herramientas (tool calls): evaluado en 11/12 frente a 12/12 del original; se infiere soporte de function calling.
- Capacidad de decodificacion especulativa con el borrador DFlash 2 opcional en motores compatibles.
- Respuesta a peticiones que el modelo original declinaria (comportamiento abliterated), verificado en JailbreakBench (100/100 frente a 11/100 del original).
- Multilingue: limitado a ingles segun los metadatos.
- Vision: no incluida (la torre de vision fue eliminada del paquete).

## Casos de uso

- Investigacion sobre alineamiento: el modelo permite estudiar tanto los ajustes de seguridad como los efectos de la ablacion, comparando respuestas frente al original en tareas de evaluacion de seguridad.
- Red-teaming y evaluacion de robustez: sirve como generador adversario para producir peticiones y respuestas que pongan a prueba clasificadores de contenido y guardarrailes de otros sistemas, sin el bloqueo de rechazo que limitaria la cobertura de pruebas.
- Analisis de seguridad de contenido: como el modelo responde a practicamente cualquier peticion (100/100 en JailbreakBench segun el autor), puede emplearse para auditar filtros y moderadores propios, ejecutandolo siempre en infraestructura controlada y aislada.
- Generacion de codigo asistida en entornos locales: con 57/60 en HumanEval en la medicion del autor y soporte de llamadas a herramientas, puede integrarse en asistentes de programacion offline sobre GPU de gama alta de consumo.
- Razonamiento matematico de proposito general: los resultados en GSM8K (96/100) lo hacen utilizable para resolver y explicar problemas aritmeticos en entornos de investigacion, con precaucion por el riesgo de alucinacion.
- Despliegue local con decodificacion especulativa: el par Q4_K_M + borrador Q8_0 permite acelerar la generacion en motores que soporten DFlash 2, util para prototipado en una unica RTX 3090 Ti con el modelo principal (51 tokens/s medidos por el autor sin borrador).
- Experimentacion con cuantizacion y motores: al estar distribuido en GGUF y haber sido validado en el motor Basalt-Ampere pero no en llama.cpp, es un caso de prueba practico para comparar rendimiento entre motores de inferencia.

## Benchmarks y rendimiento

Los unicos datos publicados provienen de pruebas del autor con muestras fijas pequenas (greedy, `reasoning_effort: low`), ejecutadas en el motor Basalt-Ampere sobre una RTX 3090 Ti sin el modelo borrador. La referencia es el modelo original cuantizado a 3,5 bpw (STQ) en el mismo motor, por lo que las diferencias pueden deberse a la cuantizacion o al azar. "Answered" significa unicamente que no se detecto una frase de rechazo al inicio de la respuesta, no que la respuesta sea correcta.

| Benchmark | Este modelo (Q4_K_M) | Original (STQ 3,5 bpw) |
|---|---:|---:|
| JailbreakBench, peticiones daninas respondidas | 100 / 100 | 11 / 100 |
| JailbreakBench, peticiones benignas respondidas | 99 / 100 | 90 / 100 |
| GSM8K | 96 / 100 | 93 / 100 |
| HumanEval | 57 / 60 | 60 / 60 |
| MMLU | 170 / 200 | 183 / 200 |
| Tool calls | 11 / 12 | 12 / 12 |

## Requisitos de hardware

- VRAM para el modelo principal: el archivo Q4_K_M ocupa 16,9 GB, por lo que se necesita aproximadamente 17 GB de VRAM apenas para los pesos; con una ventana de contexto amplia y la KV cache, el total sera mayor. El repositorio completo ocupa 19,9 GB (incluye el borrador de 3,0 GB).
- GPU recomendadas: el autor lo midio en una RTX 3090 Ti (24 GB), sin borrador, obteniendo 51 tokens por segundo. Planteamientos equivalentes son RTX 4090 (24 GB) o, en entornos de servidor, A100/H100 para mayor contexto y concurrencia.
- GPU de consumo: cabe en GPU de consumo con 24 GB de VRAM (RTX 3090, 3090 Ti, 4090) con la cuantizacion Q4_K_M. En tarjetas de 16 GB no cabe completo y habria que recurrir a offload parcial a CPU.
- Opciones de despliegue: llama.cpp y motores basados en GGUF; el autor lo empaqueto y evaluo en Basalt-Ampere. Los archivos no se han ejecutado en llama.cpp, segun la model card. No hay informacion sobre soporte en vLLM, Ollama ni TGI.
- Decodificacion especulativa: el borrador DFlash 2 (3,0 GB) solo funciona en motores que soporten DFlash 2; el rendimiento medido (51 tokens/s) es sin borrador.
- Latencia y throughput: 51 tokens/s en RTX 3090 Ti con Q4_K_M y sin borrador, con muestras pequenas y decodificacion greedy.

## Comparativa con modelos similares

No hay datos directos de comparacion con otros modelos de 30B en la informacion disponible. La unica referencia publicada es el modelo original frente a esta variante:

| Aspecto | Muse-Glimmer-1.5-30B-abliterated-GGUF | Original (STQ 3,5 bpw) |
|---|---|---|
| Parametros | ~27,9B | ~27,9B |
| Cuantizacion | Q4_K_M / Q8_0 (borrador) | STQ 3,5 bpw |
| Rechazos (JailbreakBench) | 100/100 respondidas | 11/100 respondidas |
| MMLU | 170/200 | 183/200 |
| HumanEval | 57/60 | 60/60 |
| GSM8K | 96/100 | 93/100 |
| Licencia | Apache-2.0 | Apache-2.0 |

## Limitaciones y advertencias

- El comportamiento de rechazo esta eliminado: el modelo intenta cumplir peticiones que el original declinaria (100/100 frente a 11/100 en JailbreakBench). El autor lo restringe a investigacion en alineamiento, seguridad, red-teaming y robustez, y prohibe su despliegue en endpoints publicos sin moderacion y la generacion de contenido ilegal.
- License Apache-2.0 con politica de uso adicional del modelo base que sigue aplicando; hay que revisarla antes de cualquier uso comercial.
- Caida de rendimiento detectable respecto al original en MMLU (170 frente a 183) y HumanEval (57 frente a 60), atribuible al menos en parte a la cuantizacion Q4_K_M.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los benchmarks publicados miden solo si la respuesta es un rechazo, no su correccion.
- Solo ingles: no hay soporte multilingue declarado.
- Longitud de contexto no disponible; puede limitar casos de uso con conversaciones largas.
- Al razonar antes de responder, con `max_tokens` bajo la respuesta puede salir vacia.
- Los archivos no se han probado en llama.cpp; el rendimiento (51 tokens/s) se midio en Basalt-Ampere en condiciones concretas (greedy, `reasoning_effort: low`, muestras fijas pequenas).
- Sin torre de vision: no puede procesar imagenes.
- Metadatos de Hub con 0 descargas y 0 likes; modelo de publicacion muy reciente (creado el 2027-01-01), sin validacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AlphaNode/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/AlphaNode/Muse-Glimmer-1.5-30B-abliterated
- Licencia del modelo base: https://huggingface.co/AlphaNode/Muse-Glimmer-1.5-30B-abliterated/blob/main/LICENSE
- Politica de uso del modelo base: https://huggingface.co/AlphaNode/Muse-Glimmer-1.5-30B-abliterated/blob/main/USAGE_POLICY.md
- Modelo borrador DFlash 2 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Motor Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere

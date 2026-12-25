# abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-SNAP-GGUF

## Resumen

Gemma-4-12B-it-FITQ2-2.5bpw-SNAP-GGUF es un paquete cuantizado en formato GGUF publicado por abliter8-ai el 24 de diciembre de 2026, derivado del checkpoint Gemma-4-12B-it-FITQ2-2.5bpw del mismo autor. El identificador del paquete indica que mantiene la asignacion de bits por peso (2,5 bpw) del checkpoint padre y que se distribuye en cuatro shards orientados a ejecucion con llama.cpp en plataformas Snapdragon, segun la propia model card.

El modelo base es una variante "it" (instruction-tuned) de Gemma-4 con 12,9 mil millones de parametros segun los metadatos del Hub. El export nativo ocupa 12,796 GiB y esta compuesto por 338 tensores en F32 y 330 en Q8_0, lo que implica que la cuantizacion agresiva a 2,5 bpw se aplica en el checkpoint padre y que este paquete reempaqueta los pesos como export de texto en Q8_0 pensado para el formato SNAP-GGUF.

El interes practico del paquete es que permite llevar un modelo de aproximadamente 12,9B de parametros a una memoria de 12,796 GiB, un umbral viable para hardware movil o de gama consumer con NPU Snapdragon, a costa de una perdida de calidad que el autor advierte explicitamente: "its native encoding can change quality" y los scores de perplejidad y KL del checkpoint padre solo son aplicables a ese checkpoint. No hay descargas ni likes registrados en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador indica familia Gemma-4; llama.cpp debe compilarse con soporte `gemma4`) |
| Parametros totales | 12.913.983.536 (~12,9B) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Paquete nativo con 338 tensores F32 y 330 tensores Q8_0; asignacion de 2,5 bpw heredada del checkpoint padre (FITQ2) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (SNAP-GGUF), dividido en 4 shards |
| Tamano del repo | 13,7 GB |
| Tamano de los pesos nativos | 12,796 GiB (sin contar buffers de runtime ni KV cache) |
| Herramienta de inferencia | llama.cpp con soporte `gemma4` |
| Integridad | Fichero `SHA256SUMS` incluido para verificacion con `sha256sum -c` |

## Arquitectura y entrenamiento

No se dispone de informacion detallada del checkpoint padre en la documentacion proporcionada. Los metadatos del Hub y el identificador situan el modelo en la familia Gemma-4, en su variante instruction-tuned ("it") con aproximadamente 12,9B de parametros. La unica confirmacion arquitectonica indirecta es que el paquete exige una build de llama.cpp con soporte `gemma4`, lo que indica que no se puede cargar con versiones genericas de llama.cpp.

En cuanto al proceso de cuantizacion, el paquete es un export en formato SNAP-GGUF derivado de un checkpoint FITQ2 a 2,5 bpw. El paquete contiene tensores F32 y Q8_0, y el autor advierte que la codificacion nativa de este export puede alterar la calidad respecto al checkpoint padre: los valores de perplejidad y divergencia KL publicados para el padre no se pueden extrapolar a este GGUF. No se proporcionan datos sobre dataset de entrenamiento, tokens consumidos, etapas de RLHF/DPO ni innovaciones tecnicas del modelo base.

## Capacidades

- Generacion de texto conversacional: la etiqueta de pipeline incluye `conversational` y el tag `endpoints_compatible`, lo que sugiere compatibilidad con endpoints tipo text-generation-inference.
- Instrucciones y dialogos multi-turno: la variante "it" del modelo base esta orientada a seguir instrucciones.
- Generacion autoregresiva en modo greedy: verificada por el autor sobre llama.cpp x86-64 (salida "62" para la entrada "37 + 25").
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Multilinguismo: no disponible (no se listan idiomas).
- Ejecucion en Snapdragon: el objetivo declarado del export es Snapdragon, aunque el autor indica que la velocidad y el margen de memoria en Snapdragon "remain unmeasured".

## Casos de uso

- Inferencia en hardware portatil con NPU Snapdragon: el paquete en cuatro shards y 12,796 GiB permite cargar un modelo de ~12,9B en dispositivos con memoria limitada, usando llama.cpp compilado para `gemma4`. Es el escenario principal declarado por el autor.
- Prototipado de chat local en portatiles consumer: con 12,796 GiB de pesos y cuantizacion a 2,5 bpw, el modelo se puede desplegar en una GPU consumer con 16 GB o en CPU con suficiente RAM, para pruebas de conversacion de baja fidelidad.
- Evaluacion de calidad de cuantizaciones extremas: util para medir empíricamente la degradacion introducida por FITQ2 2,5 bpw frente al modelo original, repitiendo checks greedy como el que reporta el autor ("37 + 25" -> "62").
- Integracion en pipelines de CI/CD de llama.cpp: el paquete incluye `SHA256SUMS` y verificacion reproducible, lo que facilita usarlo como smoke test de builds con soporte `gemma4` o como artefacto de regresion.
- Despliegue servido con endpoints compatibles: el tag `endpoints_compatible` permite exponerlo mediante servidores compatibles con la API de text-generation-inference o similares que consuman GGUF, para demos internas de chat.
- Entorno offline y de privacidad: ejecucion completamente local sin dependencias de red, adecuada para procesar texto confidencial en equipos sin conectividad externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una comprobacion de generacion greedy en x86-64 con llama.cpp: entrada "37 + 25", salida "62", leidos los 4 shards. No hay datos de perplejidad, KL, MMLU, HumanEval ni GSM8K para este paquete; el propio autor recuerda que los valores de perplejidad y KL del checkpoint padre solo aplican a ese checkpoint.

## Requisitos de hardware

- VRAM/RAM para inferencia: 12,796 GiB solo para los pesos, mas buffers de runtime y KV cache. El autor no proporciona cifras concretas de sobrecoste.
- GPU recomendadas: no se indican modelos concretos en la informacion disponible.
- GPU consumer: en principio viable en GPUs con 16 GB o mas, siempre que el runtime de llama.cpp acepte la arquitectura `gemma4`; el autor no lo confirma.
- Movil Snapdragon: objetivo declarado, aunque "Snapdragon speed and memory headroom remain unmeasured".
- Opciones de despliegue: llama.cpp con soporte `gemma4` (requerido); endpoints compatibles segun el tag `endpoints_compatible`. Se debe mantener los cuatro shards juntos. Verificacion con `sha256sum -c SHA256SUMS`.
- Ficheros esperados: cuatro shards, del tipo `Gemma-4-12B-it-FITQ2-2.5bpw-SNAP-GGUF-00001-of-00004.gguf` en adelante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni referencias a modelos comparables que permitan una tabla rigurosa.

## Limitaciones y advertencias

- Degradacion de calidad: el autor advierte explicitamente de que la codificacion nativa del export "can change quality". Al tratarse de una asignacion de 2,5 bpw, es esperable una perdida notable frente al modelo original, aunque no se cuantifica.
- Perplejidad y KL no extrapolables: los valores del checkpoint padre FITQ2-2.5bpw no aplican a este SNAP-GGUF.
- Soporte limitado de runtime: requiere una build de llama.cpp con soporte `gemma4`; versiones sin ese soporte no cargarán el modelo.
- Shards acoplados: hay que mantener los cuatro ficheros juntos; una descarga incompleta impide la carga.
- Rendimiento en Snapdragon no medido: no hay datos de velocidad ni de margen de memoria en el hardware objetivo.
- Licencia no especificada: no se indica la licencia en el repo ni se hereda explicitamente de Gemma-4 en la informacion disponible. No se debe asumir permiso de uso comercial sin comprobar la licencia del modelo base original.
- Idiomas no listados: no se declaran idiomas soportados.
- Sin benchmarks publicados: no hay evidencia objetiva en el repo de capacidades de codigo, matematicas, razonamiento o multilingüismo.
- Riesgo de alucinacion: no cuantificado; aplica el riesgo general de modelos instruction-tuned sin datos de evaluacion.
- Repo sin adopción: 0 descargas y 0 likes en el momento de la ficha; no existe validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-SNAP-GGUF
- Checkpoint padre: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw

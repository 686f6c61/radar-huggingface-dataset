# mikan-research/massive-ja-qwen3-0.6b-lora

## Resumen

massive-ja-qwen3-0.6b-lora es un adaptador LoRA de 40 MB que se monta sobre el modelo base Qwen/Qwen3-0.6B para realizar una tarea muy concreta: el analisis semantico de peticiones dirigidas a un asistente de voz en japones. A partir de una frase en lenguaje natural, el modelo devuelve un frame JSON con la intencion (una de 60 posibles) y los slots relevantes (55 tipos, como persona, evento o fecha), citando los valores tal como se dijeron en japones. Lo desarrolla mikan-research dentro del proyecto Mikan, una iniciativa de codigo abierto centrada en destilar el comportamiento de un modelo grande en uno pequeno sobre una tarea estrecha y verificar la no inferioridad con un criterio pre-registrado.

El modelo resuelve un problema de coste y privacidad: un modelo grande puede hacer esta tarea, pero es caro de ejecutar, lento y normalmente implica enviar el texto del usuario a un servidor ajeno. Este adaptador es aproximadamente 50 veces mas pequeno que el profesor (Qwen3-30B-A3B) y, segun el autor, mantiene una precision practicamente identica. La relevancia actual esta en el enfoque metodologico: se fijo de antemano una regla de aceptacion (con un 95 % de confianza, el pequeno no debe quedar mas de 3 puntos por debajo del grande) y se evaluo una sola vez sobre un conjunto de test con anotaciones humanas que ninguno de los dos habia visto.

El resultado declarado es un exact frame match del 56,2 % frente al 56,1 % del profesor en el split de test de MASSIVE ja-JP (2.974 ejemplos). Es una metrica estricta: un solo detalle erroneo o ausente invalida toda la respuesta. El adaptador se distribuye con licencia Apache 2.0 y esta pensado para integrarse en pipelines de Python con transformers y peft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen3-0.6B) |
| Parametros totales | Modelo base Qwen3-0.6B; adaptador LoRA de aproximadamente 40 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No se publican versiones 4-bit (vLLM ni llama.cpp); el autor indica que perdian demasiada precision. El adaptador en si se distribuye en safetensors |
| Idiomas soportados | Japones (ja-JP) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parametros. La intervencion es un LoRA: solo se entrena un conjunto reducido de matrices de bajo rango, no el modelo completo, de modo que el entrenamiento y la inferencia caben en una sola GPU. La tarea se formula como generacion de texto condicionada por un mensaje de sistema que pide el frame JSON y por la peticion del usuario; el modo thinking de Qwen3 se desactiva en el ejemplo de uso.

El entrenamiento es una destilacion supervisada (SFT) sin anotacion manual. El profesor, Qwen3-30B-A3B, respondio a 10.568 peticiones de voz de ejemplo y esas respuestas se usaron como etiquetas. La evaluacion se hizo sobre 2.974 peticiones del split de test de MASSIVE ja-JP con frames verificados por personas. La innovacion destacable no es arquitectonica sino metodologica: el margen de no inferioridad se fijo antes de entrenar y el test se ejecuto una sola vez, lo que reduce el riesgo de sobreajuste al conjunto de evaluacion. El conjunto de datos de entrenamiento y las predicciones estan publicados en mikan-research/massive-ja-distill.

## Capacidades

- Analisis semantico de intenciones y slots (semantic parsing) para peticiones de asistente de voz en japones.
- Clasificacion en 60 intenciones predefinidas y extraccion de 55 tipos de slot.
- Salida estructurada en JSON directamente consumible por una aplicacion.
- Extraccion de valores literales en japones tal como aparecen en la peticion (personas, eventos, horas, tipos de negocio, etc.).
- Generacion de texto autoregresiva convencional heredada del modelo base Qwen3-0.6B.
- No soporta tool calling ni function calling de forma nativa para esta tarea.
- No se documentan capacidades de agente, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al japones; no se declaran otros idiomas.

## Casos de uso

- Asistente de voz para dispositivos del hogar: el adaptador convierte la frase del usuario en un frame JSON que el firmware del altavoz interpreta para ejecutar acciones como poner alarmas, consultar el correo o buscar lugares cercanos, sin enviar el audio transcrito a la nube.
- Enrutado de intenciones en un bot conversacional japones: cada mensaje entrante se clasifica en una de las 60 intenciones y se extraen los slots necesarios para derivarlo al flujo o al backend adecuado.
- Extraccion de entidades para aplicaciones de calendario: peticiones como "金曜日の朝九時に起こして" se transforman en el slot de fecha y hora que el sistema de agenda necesita, con el valor literal en japones.
- Procesamiento por lotes de registros de voz: al ser un modelo pequeno y barato, permite analizar grandes volumenes de transcripciones historicas para construir etiquetas de intencion y slot a escala.
- Prototipado rapido de interfaces de voz en japones: el adaptador de 40 MB se carga sobre el base abierto y permite iterar sobre el esquema de intenciones sin depender de una API externa de pago.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en hardware propio, el texto del usuario no sale del perimetro de la organizacion, algo relevante en asistencia sanitaria o financiera con usuarios japoneses.
- Base para fine-tuning posterior: al ser un adaptador PEFT, un equipo puede continuar el entrenamiento con su propio esquema de intenciones o con datos de dominio especifico partiendo de este punto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card. La metrica es exact frame match (intencion y todos los slots correctos) sobre el split de test de MASSIVE ja-JP con 2.974 ejemplos.

| Modelo | Exact frame match |
|---|---|
| massive-ja-qwen3-0.6b-lora (este adaptador) | 56,2 % |
| Qwen3-30B-A3B (profesor) | 56,1 % |

El criterio de aceptacion pre-registrado exigia que el modelo pequeno no quedase mas de 3 puntos por debajo del grande con un 95 % de confianza; segun el autor, el adaptador lo cumple. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-0.6B en precision completa ocupa aproximadamente 1,2 GB en bf16/fp16; con el adaptador LoRA de 40 MB el total ronda 1,3 GB. En cuantizacion de 8 bits o 4 bits del base (si se aplica externamente) baja a menos de 1 GB, aunque el autor advierte que las versiones 4-bit probadas perdian demasiada precision para esta tarea.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. El cuello de botella no es la VRAM sino la latencia de generacion.
- Cabe en GPU consumer: si, practicamente en cualquier GPU dedicada de los ultimos anos, e incluso en CPU para uso de baja concurrencia.
- Opciones de despliegue: transformers + peft (via oficial documentada), y sobre el base Qwen3-0.6B tambien vLLM, TGI, llama.cpp u Ollama, aunque el autor no publica versiones 4-bit especificas para vLLM ni llama.cpp porque no superaban el criterio de precision.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al generar respuestas JSON cortas (max_new_tokens de 96 en el ejemplo) y usar decodificacion greedy, la latencia esperada es baja, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact frame match (MASSIVE ja-JP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| massive-ja-qwen3-0.6b-lora | 0,6B base + LoRA 40 MB | No disponible | 56,2 % | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-30B-A3B (profesor) | 30B totales (MoE) | No disponible | 56,1 % | No disponible en la informacion | Hugging Face |
| Qwen/Qwen3-0.6B (base sin adaptar) | 0,6B | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa directa con otros adaptadores de analisis semantico para japones no esta disponible en la informacion proporcionada. El propio autor senala que las versiones 4-bit de este mismo modelo no superaron el criterio de precision y por eso no se publicaron.

## Limitaciones y advertencias

- El modelo solo entiende japones; no se declaran capacidades en otros idiomas.
- La tarea esta acotada a 60 intenciones y 55 tipos de slot del esquema MASSIVE; fuera de ese vocabulario la salida puede ser incorrecta o inventar etiquetas.
- La metrica estricta de exact frame match implica que un unico slot mal extraido invalida toda la respuesta; en produccion conviene validar el JSON contra un esquema antes de actuar sobre el.
- Riesgo de alucinacion en los valores de slot: al generarse como texto libre en japones, el modelo puede citar fragmentos que no aparecen literalmente en la peticion.
- Las versiones 4-bit no se publican porque perdian demasiada precision; desplegar con cuantizacion agresiva puede degradar el rendimiento por debajo del umbral aceptado.
- El adaptador depende del modelo base Qwen/Qwen3-0.6B; cambios en ese base o su tokenizador pueden alterar el comportamiento.
- El autor declara que el resultado de 56,2 % no esta verificado de forma independiente en el model-index (verified: false).
- No se documentan sesgos especificos, pero al entrenarse sobre respuestas de un profesor y un dataset de voz, puede heredar sesgos de cobertura de dominios y de vocabulario del corpus MASSIVE.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar tambien la licencia del modelo base Qwen3-0.6B antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-research/massive-ja-qwen3-0.6b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento y predicciones: https://huggingface.co/datasets/mikan-research/massive-ja-distill
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Repositorio del proyecto Mikan: https://github.com/mikan-research/mikan
- Guia de contribucion y reproduccion: https://github.com/mikan-research/mikan/blob/master/CONTRIBUTING.md

# inclusionAI/LLaDA3.0-Live

## Resumen

LLaDA3.0-Live es un modelo abierto de voz a voz en modo full-duplex para chino e ingles, desarrollado por Inclusion AI, AntAfu y Venus Team (Ant Group). Resuelve un problema especifico de los asistentes de voz: escuchar y hablar de forma simultanea, de modo que pueda seguir hablando ante un "mm-hmm", callarse si el usuario interrumpe y aceptar nuevas instrucciones por voz mientras un agente trabaja en segundo plano. Se publica bajo licencia Apache 2.0, con pesos en safetensors (22,1 GB de repositorio) y una variante GGUF.

La arquitectura separa dos modulos sobre la misma revision de Transformers: un Thinker con backbone mixture-of-experts de 7,9B parametros totales y 1,3B activos por token, que ingiere audio mono de 16 kHz en fragmentos de 400 ms convertidos en cinco embeddings; y un Talker que convierte texto en audio mono de 24 kHz en tramas de 80 ms mediante un predictor temporal y un decodificador de forma de onda. El Thinker emplea difusion por bloques con decodificacion autospeculativa: redacta tokens y los verifica de forma autorregresiva sobre el mismo backbone, con una media de 2,63 tokens por pasada.

Su relevancia actual esta en la interaccion en tiempo real: 94,3/100 en el indice de dinamica conversacional de Artificial Analysis, 600 ms hasta dejar de hablar tras una interrupcion y 990 ms hasta responder cuando termina, y hasta 53,0% Pass@1 en delegacion de tareas de Full-Duplex-Bench v3, la mejor puntuacion entre los sistemas abiertos evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Thinker (mixture-of-experts con difusion por bloques y decodificacion autospeculativa) + Talker (predictor temporal y decodificador de forma de onda) |
| Parametros totales | 7,9B (Thinker); total del checkpoint completo no disponible |
| Parametros activos | 1,3B por token (Thinker) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variante LLaDA3.0-Live-GGUF publicada); niveles concretos no disponibles |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Transformers, custom_code); GGUF |

## Arquitectura y entrenamiento

El modelo se divide en dos submodelos cargables por separado desde sus propios directorios. El Thinker recibe audio mono de 16 kHz en fragmentos de 400 ms que un encoder transforma en cinco embeddings, y procesa el estado de la conversacion con un backbone mixture-of-experts de 7,9B parametros totales y 1,3B activos por token. Genera el texto de la respuesta y eventos de control, y emplea difusion por bloques: redacta tokens en bloque y los verifica autorregresivamente sobre el mismo backbone, lo que en la variante autospeculativa rinde 2,63 tokens por pasada de avance. El Talker transforma el texto en tramas de audio de 80 ms a 24 kHz con un predictor temporal y un decodificador de forma de onda, con control sobre tono, velocidad, volumen, emocion, dialecto y sonidos no verbales. Un router mapea los IDs de token del Thinker a los del Talker durante el streaming, y el runtime envia las peticiones de tarea validadas a un agente externo.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones de atencion distintas de la decodificacion especulativa.

## Capacidades

- Conversacion full-duplex de voz a voz: escucha mientras habla, tolera interrupciones breves ("mm-hmm") y se detiene y responde tras ellas.
- Recepcion de nuevas instrucciones por voz mientras un agente externo ejecuta una tarea en segundo plano, para corregir o matizar la peticion.
- Sintesis de voz expresiva a 24 kHz en tramas de 80 ms, con control de tono, velocidad, volumen, emocion, dialecto y sonidos no verbales; primera trama unos 10 ms despues de iniciar la sintesis.
- Delegacion asincrona a agentes (integracion con Agent-Venus) y enrutado de peticiones de tarea a un backend.
- Reconocimiento de voz y razonamiento conversacional en chino e ingles.
- Capacidad de generacion de texto mediante el Thinker, con etiquetas think solo si la model card las menciona (no aparece detalle al respecto).
- Streaming continuo mediante runtime de servicio que combina ambos tokenizadores.

## Casos de uso

- Asistentes de voz de atencion al cliente: el modelo puede gestionar conversaciones multi-turno sin cortar al usuario y reaccionar a interrupciones, con latencias de 0,60 s para dejar de hablar y 0,99 s para responder, adecuado para telefonica o soporte en tiempo real.
- Delegacion en escritorio a un agente: el usuario dicta una tarea a Agent-Venus y la corrige por voz mientras se ejecuta ("en vez de eso, mira el viernes"), lo que reduce el numero de turnos escritos en tareas largas.
- Asistentes personales en tiempo real: integracion en aplicaciones de movil o altavoces inteligentes que requieren barge-in y respuesta continua en chino o ingles.
- Automatizacion de busquedas y consultas con contexto hablado: el Thinker enruta peticiones validadas a un backend (por ejemplo, consultas de tiempo) mientras mantiene el estado de la conversacion.
- Interfaz de voz para agentes de programacion o automatizacion: la delegacion por voz permite lanzar y ajustar pipelines sin abandonar una llamada, con Pass@1 de hasta 53,0% en Full-Duplex-Bench v3.
- Accesibilidad y traduccion hablada en entornos controlados: sintesis expresiva y reconocimiento en dos idiomas, con control de trascripcion a texto o salida directa de voz.
- Demos y estudio academico de interaccion full-duplex: las metricas publicadas permiten comparar tecnicas de barge-in, parada y reanudacion frente a baselines en investigacion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Artificial Analysis Intelligence Index Conversational Dynamics | 94,3/100 | Dinamica conversacional |
| Full-Duplex-Bench v1.5 (turn-taking medio) | 0,73 s | Tiempo medio de cambio de turno |
| Full-Duplex-Bench v1.5 (stop tras interrupcion) | 0,60 s | Tiempo medio hasta parar de hablar |
| Full-Duplex-Bench v1.5 (reply tras interrupcion) | 0,99 s | Tiempo medio hasta responder |
| Full-Duplex-Bench v3 (delegacion) | hasta 53,0% Pass@1 | Con DeepSeek4.1-Flash o Ling3.3-Flash; 49,0% con Qwen3.5-9B |
| Decodificacion autospeculativa | 2,63 tokens por pasada | Variante autospeculativa |
| Primera trama de audio sintetizada | 10 ms aprox. | Talker a 24 kHz, tramas de 80 ms |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 22,1 GB en safetensors; con 7,9B parametros del Thinker mas el Talker, se necesitan al menos varias decenas de GB en precisión de checkpoint, aunque no hay cifra oficial.
- GPU recomendadas: no disponibles. La informacion no indica modelos concretos de GPU; solo menciona latencias del benchmark, excluyendo el round-trip de red en APIs.
- Uso en GPU de consumo: no disponible; solo consta la disponibilidad de una variante GGUF en Hugging Face y ModelScope que habitualmente permite cuantizacion local, sin niveles detallados.
- Opciones de despliegue: Transformers con custom_code (`AutoProcessor` y `AutoModelForCausalLM` para el Thinker; `AutoModel` para el Talker), runtime de servicio con ambos tokenizadores para el router, y pesos GGUF. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 10 ms hasta la primera trama de audio; 0,73/0,60/0,99 s en Full-Duplex-Bench v1.5; 2,63 tokens por pasada en decodificacion autospeculativa.

## Comparativa con modelos similares

| Aspecto | LLaDA3.0-Live | DeepSeek4.1-Flash | Ling3.3-Flash | Qwen3.5-9B |
|---|---|---|---|---|
| Rol en la comparacion | Modelo full-duplex abierto | Backend para delegacion | Backend para delegacion | Backend para delegacion |
| Parametros totales | 7,9B (Thinker) | no disponible | no disponible | 9B |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Pass@1 Full-Duplex-Bench v3 | 53,0% | 53,0% (como backend) | 53,0% (como backend) | 49,0% (como backend) |
| Licencia | Apache 2.0 | no disponible | no disponible | no disponible |
| Disponibilidad | Hugging Face y ModelScope | API/hosted | API/hosted | no disponible |

Nota: DeepSeek4.1-Flash, Ling3.3-Flash y Qwen3.5-9B aparecen unicamente como backends evaluados con LLaDA3.0-Live, no como alternativas equivalentes de voz full-duplex. No hay datos de otros sistemas comparables de voz full-duplex en la informacion disponible.

## Limitaciones y advertencias

- Solo cubre chino e ingles; no hay soporte declarado para otras lenguas.
- La longitud de contexto no esta publicada, lo que impide garantizar conversaciones largas sin prueba previa.
- Las metricas publicadas en Full-Duplex-Bench v3 se obtuvieron con backends externos (DeepSeek4.1-Flash, Ling3.3-Flash, Qwen3.5-9B); el rendimiento de delegacion depende del backend elegido.
- La prueba de interrupcion descansa en una deteccion parcial de barge-in; tiempos de parada de 600 ms implican que no es instantaneo.
- Sesgos demograficos o linguisticos no documentados en la informacion disponible.
- Riesgo de alucinacion en la delegacion de tareas y en el reconocimiento de entidades no medido en el material proporcionado.
- El repositorio se carga desde dos directorios y no tiene `AutoModel` en la raiz; no es un checkpoint de Transformers estandar y requiere cargar Thinker y Talker por separado. Los pesos GGUF siguen disponibles para opciones mas ligeras.
- Licencia Apache 2.0 permite uso comercial, pero no hay declaracion de garantias sobre aplicaciones de produccion con datos de terceros.
- El material de inferencia requiere un runtime de servicio para el router y ambos tokenizadores; el quick-start con Transformers no cubre por si solo el streaming completo.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/LLaDA3.0-Live
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.44721
- Blog: https://www.inclusion-ai.org/LLaDA-Research/blog/llada3-live/
- ModelScope: https://modelscope.cn/models/inclusionAI/LLaDA3.0-Live
- Hugging Face GGUF: https://huggingface.co/inclusionAI/LLaDA3.0-Live-GUFF
- ModelScope GGUF: https://modelscope.cn/models/inclusionAI/LLaDA3.0-Live-GUFF
- GitHub: https://github.com/inclusionAI/LLaDA3.0-Live
- Inference Cookbook: https://github.com/inclusionAI/LLaDA3.0-Live/tree/HEAD/docs/cookbook
- Agent-Venus: https://github.com/inclusionAI/Agent-Venus

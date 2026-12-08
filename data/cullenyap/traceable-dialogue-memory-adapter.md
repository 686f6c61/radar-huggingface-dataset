# CullenYap/traceable-dialogue-memory-adapter

## Resumen

Traceable Dialogue Memory Adapter es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base inclusionAI/Ling-3.0-tiny, desarrollado por CullenYap. Su proposito no es la generacion de texto general, sino la gestion estructurada de la memoria en sistemas de agentes conversacionales en chino: dado un historial de mensajes con marcas de tiempo e identificadores, junto con las memorias ya almacenadas, el adaptador decide que cambios deben aplicarse y los emite como JSON estrictamente validado contra un esquema.

El adaptador resuelve un problema concreto de los agentes con memoria persistente: distinguir entre hechos duraderos, excepciones temporales con intervalo de validez, correcciones, olvidos solicitados y situaciones en las que no conviene escribir nada. Cada operacion propuesta queda vinculada a los identificadores de los mensajes del usuario que la justifican, lo que permite auditar y mostrar al usuario el origen de cada recuerdo.

La relevancia practica reside en su tamano: solo 10,7 MiB de pesos incrementales sobre un modelo base ligero, entrenado con QLoRA NF4 en una unica GPU de consumo (RTX 4090, pico de 10,67 GiB). El autor reporta un 99,8 % de validacion estricta de JSON y esquema en su conjunto de prueba reservado, frente al 13,8 % del modelo base sin adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (base Ling-3.0-tiny) |
| Parametros totales | no disponible (adaptador de 10,7 MiB; parametros del base no disponibles) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (QLoRA, con doble cuantizacion) para entrenamiento e inferencia; pesos del adaptador en safetensors |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT); el base se carga con transformers |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre inclusionAI/Ling-3.0-tiny. El entrenamiento se realizo con QLoRA en cuantizacion NF4 de 4 bits, con tipo de computo bfloat16 y doble cuantizacion, sobre el dataset CullenYap/traceable-dialogue-memory-zh. El pico de memoria reservada durante el entrenamiento fue de 10,67 GiB, lo que permite reproducirlo en una RTX 4090. El adaptador resultante pesa 10,7 MiB.

La innovacion tecnica no esta en la arquitectura del transformer, sino en el diseno de la tarea y del esquema de salida. El modelo emite un objeto JSON con un campo `status` de tres estados (`propose`, `noop`, `defer`) y una lista de operaciones, cada una con `kind` (`add`, `update`, `delete`), `reason` (`new_fact`, `temporary_exception`, `correction`, `state_change`, `forget_request`), `target_id`, `evidence_ids` y un objeto `memory` con `slot`, `value`, `scope` (`durable` o `interval`) y fechas de validez en formato `[valid_from, valid_until)`. La separacion entre memoria duradera e intervalos temporales, con vinculacion del intervalo a la memoria duradera que exceptua, es el mecanismo central para no sobrescribir el perfil permanente del usuario con excepciones puntuales. La inferencia se realiza con decodificacion greedy y `enable_thinking=False` en la plantilla de chat del base.

## Capacidades

- Decision de escritura de memoria en tres estados: propuesta de cambio, no operacion (duplicados, hipotesis, hechos de terceros, conjeturas del asistente) y aplazamiento (referencias ambiguas o informacion en conflicto).
- Generacion de JSON estrictamente conforme a esquema, sin Markdown ni texto adicional, con campos y valores controlados.
- Razonamiento temporal sobre intervalos de fechas con semantica de intervalo cerrado en el inicio y abierto en el fin, usando la fecha y zona horaria proporcionadas en la entrada.
- Distincion entre correccion de hechos y cambio de estado, con etiquetas de motivo separadas.
- Separacion de memoria duradera e intervalos temporales, con asociacion del intervalo a la memoria duradera correspondiente.
- Trazabilidad por evidencia: cada operacion referencia los identificadores de los mensajes del usuario que la respaldan.
- Procesamiento de solicitudes de olvido dirigidas, con eliminacion de la memoria coincidente.
- Manejo de instrucciones compuestas con multiples operaciones en una misma salida.
- Capacidad multilingue: limitada al chino segun la model card.

## Casos de uso

- Asistentes personales con memoria persistente: el adaptador actua como capa de decision entre la conversacion y la base de datos de recuerdos, decidiendo si un mensaje genera un hecho nuevo, una correccion o ninguna escritura, lo que evita que la memoria del agente se contamine con confirmaciones repetidas o especulaciones.
- Gestion de excepciones temporales en agendas: cuando el usuario indica un cambio puntual ("esta semana cambia la cita a viernes"), el adaptador crea un registro `interval` con fechas de inicio y fin y lo vincula al recuerdo duradero, de modo que el sistema puede consultar el valor vigente en una fecha dada sin perder la preferencia original.
- Auditoria y explicabilidad de la memoria: al incluir `evidence_ids` en cada operacion, la aplicacion puede mostrar al usuario el mensaje exacto que origino cada recuerdo y una vista previa antes y despues del cambio, lo que facilita el cumplimiento de requisitos de transparencia en asistentes desplegados.
- Cumplimiento de solicitudes de olvido: el modelo identifica la memoria objetivo de una peticion de borrado explicita y emite una operacion `delete` con la evidencia correspondiente, util para flujos de privacidad y derecho al olvido en productos con memoria de usuario.
- Enriquecimiento de agentes de atencion al cliente en chino: integrado en un pipeline que recibe el historial reciente y el perfil almacenado, el adaptador actualiza preferencias y datos de contacto sin sobrescribir el perfil con datos transitorios, lo que reduce errores en conversaciones multi-turno.
- Validacion previa a la escritura en bases de datos de recuerdos: el estado `defer` permite derivar a revision humana o a una segunda pasada cuando la referencia es ambigua o hay conflicto entre mensajes, lo que actua como filtro de calidad antes de persistir datos.
- Investigacion sobre memoria de agentes: el adaptador y su dataset sirven como punto de partida reproducible para experimentar con politicas de escritura de memoria, dado su bajo coste de entrenamiento en una GPU de consumo y su licencia permisiva.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de prueba reservado de 450 muestras, comparando el modelo base con el adaptador cargado, en las mismas condiciones de cuantizacion NF4, prompt de sistema, entradas y decodificacion greedy:

| Metrica | Ling-3.0-tiny (base) | + LoRA Adapter | Diferencia |
|---|---:|---:|---:|
| Validacion estricta de JSON y esquema | 13,8 % (62/450) | 99,8 % (449/450) | +86,0 pts |
| Precision del estado de memoria tras aplicar cambios | 8,0 % (36/450) | 80,0 % (360/450) | +72,0 pts |
| Coincidencia exacta de estado y conjunto de operaciones | 5,3 % (24/450) | 79,6 % (358/450) | +74,3 pts |
| Precision en consultas de estado tras 5 turnos (500 sondas) | 14,0 % (70/500) | 81,4 % (407/500) | +67,4 pts |

El conjunto de prueba incluye 18 temas no vistos durante el entrenamiento, que representan el 68,0 % de las muestras (306 de 450). La evaluacion multi-turno replica 50 grupos de 5 turnos, propagando el estado de memoria resultante de cada turno al siguiente y verificando 500 sondas de fecha. No se han publicado otros benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento con QLoRA NF4 reservo un pico de 10,67 GiB en una RTX 4090; la inferencia en 4 bits con el mismo esquema de cuantizacion queda por debajo de esa cifra, aunque el autor no publica una medicion especifica de inferencia.
- GPU recomendadas: RTX 4090 para entrenamiento e inferencia en una sola tarjeta; A100 o H100 no son necesarias por el tamano del adaptador y del base.
- Cabe en GPU de consumo: si, segun la model card, en una RTX 4090 con cuantizacion NF4; no se documenta el comportamiento en GPUs con menos VRAM.
- Opciones de despliegue: transformers con peft y bitsandbytes (flujo documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la naturaleza de adaptador PEFT sobre un base con `trust_remote_code` limita las alternativas directas.
- Latencia y throughput: no disponibles. La generacion se limita a 256 tokens nuevos con decodificacion greedy y `use_cache=False`, lo que sugiere salidas cortas y coste de decodificacion contenido, pero no se publican cifras de latencia.

## Comparativa con modelos similares

No se dispone de informacion sobre adaptadores comparables de memoria de dialogo en la documentacion proporcionada. La comparacion mas directa disponible es con el propio modelo base sin adaptador:

| Modelo | Parametros | Contexto | Validacion JSON | Precision de estado | Licencia |
|---|---|---|---|---|---|
| Traceable Dialogue Memory Adapter | adaptador de 10,7 MiB sobre Ling-3.0-tiny | no disponible | 99,8 % | 80,0 % | MIT |
| Ling-3.0-tiny (sin adaptador) | no disponible | no disponible | 13,8 % | 8,0 % | no disponible en esta ficha |

No se identifican en la informacion disponible otros adaptadores de memoria conversacional con los que establecer una comparativa de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- El adaptador solo soporta chino; no se documenta rendimiento en castellano ni en otros idiomas.
- Esta disenado exclusivamente para la tarea de decision de escritura de memoria con el esquema JSON descrito; no es un modelo de proposito general y su uso fuera de ese formato degradara la calidad de salida.
- La evaluacion se limita al conjunto de prueba del autor (450 muestras y 500 sondas multi-turno); no hay validacion independiente ni benchmarks estandar publicados.
- La precision del estado de memoria tras aplicar cambios es del 80,0 %, lo que implica que aproximadamente una de cada cinco muestras del conjunto de prueba produce un estado incorrecto; en produccion conviene anadir validacion de esquema en la aplicacion y, para operaciones criticas, revision o confirmacion.
- El estado `defer` traslada la decision a la aplicacion; sin una politica clara de resolucion de aplazamientos, los recuerdos ambiguos pueden quedar sin gestionar.
- El modelo base requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del repositorio del base; conviene auditar ese codigo antes de desplegar.
- Riesgo de sesgo y alucinacion: no se documenta analisis de sesgos; el modelo puede proponer operaciones incorrectas si la evidencia es ambigua, aunque el diseno de `evidence_ids` permite detectarlo a posteriori.
- La licencia del adaptador es MIT, pero el uso comercial depende tambien de la licencia del modelo base inclusionAI/Ling-3.0-tiny, que no se detalla en la informacion disponible.
- El repositorio no registra descargas ni interacciones en el momento de la consulta, por lo que no existe evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CullenYap/traceable-dialogue-memory-adapter
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/CullenYap/traceable-dialogue-memory-zh

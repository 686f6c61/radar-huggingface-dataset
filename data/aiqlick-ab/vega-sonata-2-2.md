# aiqlick-ab/vega-sonata-2.2

## Resumen

Vega Sonata 2.2 es un modelo de lenguaje de 9.409.813.744 parametros (aproximadamente 9,4B) desarrollado por aiqlick-ab, especializado en tareas de recursos humanos y reclutamiento en sueco e ingles. Deriva de Qwen3.5 (licencia Apache-2.0) mediante un ajuste fino supervisado sobre los pesos de la version 2.1, con soporte para razonamiento previo a la respuesta, uso de herramientas (tool calling) y generacion de texto conversacional.

El modelo se publica como version de archivo ("archive release") en BF16, con una ventana de contexto de 32.768 tokens segun la configuracion de servicio recomendada. Su relevancia radica en que cubre un nicho concreto —procesamiento de CV, anuncios de empleo y documentos de RRHH— con capacidades de agente sobre 74 herramientas de plataforma, aunque el propio autor califica la evaluacion de "mixta" y recomienda migrar a versiones posteriores de la familia.

La ficha se basa exclusivamente en la informacion disponible en el repositorio de Hugging Face; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer; detalles internos no disponibles) |
| Parametros totales | 9.409.813.744 (aprox. 9,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun `--max-model-len 32768` recomendado) |
| Tipos de cuantizacion | BF16 (pesos publicados); versiones cuantizadas de la familia en AWQ y NVFP4, no para esta version |
| Idiomas soportados | sueco (sv) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Vega Sonata 2.1 y se entrena en una sola pasada de 3.295 pasos (27 de noviembre de 2026) mediante LoRA de rango 256 fusionado a escala 1, con tasa de aprendizaje 1e-4 y decaimiento coseno hasta 1e-5, sobre 8 GPU H100. El conjunto de entrenamiento consta de 354.133 filas depuradas que cubren chat de agente contra 74 herramientas de plataforma, planificacion, atencion al cliente, documentos, contexto largo, seguimiento de instrucciones y matematicas. La arquitectura subyacente es Qwen3.5 (transformer), aunque la model card no detalla innovaciones internas como atencion lineal o decodificacion especulativa.

Los datos de entrenamiento no se publican. Segun el autor, incluyen CV sinteticos, anuncios de empleo y documentos de RRHH generados para esta tarea, datasets con licencia abierta (JobTech Sweden CC0, Djinni MIT, resume-atlas MIT, Resume-Dataset Apache-2.0, EMSCAD CC0, frases de habilidades ESCO y TechWolf CC BY 4.0) y CV y anuncios reales procedentes de la plataforma AIQLick y de una coleccion sueca de CV. Las etiquetas supervisadas fueron escritas por modelos de pesos abiertos (Qwen3.8-27B, gpt-oss-120b, DeepSeek, Inkling-2-Mini), versiones anteriores de Sonata, personas, datasets publicos y 70 filas escritas a mano por un modelo Claude. No se menciona RLHF ni DPO para esta version.

## Capacidades

- Generacion de texto conversacional en sueco e ingles.
- Razonamiento previo a la respuesta ("thinking"), con etiquetas think; el autor advierte de que el pensamiento a veces no termina.
- Uso de herramientas (tool calling / function calling) contra 74 herramientas de plataforma.
- Comportamiento de agente y planificacion multi-paso.
- Redaccion y revision de texto de RRHH.
- Explicacion de rankings de candidatos.
- Seguimiento de instrucciones sobre formato y longitud.
- Contexto largo (hasta 32.768 tokens en servicio).
- Matematicas basicas y resolucion de problemas cuantitativos.
- Capacidades de imagen-texto a texto declaradas en los tags del Hub (`image-text-to-text`), sin detalle adicional en la model card.

## Casos de uso

- Redaccion de anuncios de empleo: el modelo genera y revisa descripciones de puesto en sueco o ingles a partir de requisitos estructurados, aprovechando su entrenamiento sobre anuncios reales y su capacidad de seguir instrucciones de formato y longitud.
- Analisis y extraccion de CV: procesa curriculos en contexto largo (hasta 32.768 tokens) para extraer habilidades, experiencia y formacion, con validacion humana obligatoria por el riesgo de alucinacion.
- Asistente de reclutamiento con herramientas: integrado via vLLM, puede invocar las 74 herramientas de plataforma para consultar, crear o actualizar registros, siempre con validacion y aprobacion antes de ejecutar acciones.
- Explicacion de rankings de candidatos: genera justificaciones textuales de por que un candidato ocupa una posicion, como apoyo a un revisor humano y nunca como decision automatizada.
- Atencion al cliente interna de RRHH: gestiona conversaciones multi-turno sobre politicas y procesos internos en sueco e ingles, con contexto largo para hilos extensos.
- Revision de documentos de RRHH: comprueba coherencia, formato y longitud de contratos, descripciones y comunicaciones internas.
- Planificacion de tareas de seleccion: descompone procesos de contratacion en pasos y propone secuencias de acciones con herramientas.
- Soporte a tareas administrativas con matematicas basicas: calculos de fechas, plazos y metricas sencillas, con advertencia conocida de errores en fechas de calendario.

## Benchmarks y rendimiento

| Benchmark | Vega Sonata 2.2 | Nota |
|---|---|---|
| IFEval | 0,832 | Puerta interna 0,85: no superada |
| IFBench | 0,466 | Sin puerta indicada |
| Respuestas vacias | 6,7 % | Puerta 1 %: no superada (pensamiento que no termina) |
| HR-Bench (familia agent-work) | -7,3 puntos frente a 2.1 | Peor que la version anterior |
| 17 benchmarks de tareas nuevas | mejor que 2.1 | Sin cifras detalladas |

El autor califica la evaluacion global como "mixta". No se publican resultados de MMLU, HumanEval, GSM8K ni comparativas numericas con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19 GB solo para pesos (9,4B x 2 bytes), mas cache KV; el repositorio ocupa 18,8 GB. Con contexto de 32.768 tokens la VRAM total supera con holgura los 24 GB.
- GPU recomendadas: el entrenamiento se hizo en 8x H100; para inferencia en BF16 se recomienda A100 40/80 GB, H100 o L40S.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16 con contexto completo; requeriria cuantizacion (no publicada para esta version) o reducir contexto.
- Despliegue: vLLM 0.28 o superior, con `vllm serve aiqlick-ab/vega-sonata-2.2 --max-model-len 32768`; el autor recomienda reservar margen para el razonamiento y limitarlo en el servidor. Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas para esta version.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Vega Sonata 2.2 | 9,4B | 32.768 | Apache-2.0 | Version de archivo |
| Vega Sonata 2.6 AWQ | no disponible | no disponible | Apache-2.0 | Ultima release 2.x, 4 bits |
| Vega Symphony 3.0 | no disponible | no disponible | no disponible | Modelo actual recomendado |
| Vega Sonata 2.1 | no disponible | no disponible | Apache-2.0 | Version base de 2.2 |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Version de archivo: el autor recomienda usar Vega Symphony 3.0 o Vega Sonata 2.6 AWQ para trabajo nuevo.
- Fallos conocidos: envia a veces el tipo incorrecto de identificador a una herramienta, copia mal identificadores largos, afirma haber guardado un cambio sin invocar la herramienta y calcula mal fechas de calendario.
- 6,7 % de respuestas vacias por razonamiento que no termina; conviene limitar el presupuesto de pensamiento en el servidor.
- Alucinacion: puede afirmar hechos ausentes en la entrada; validar siempre contra la fuente.
- Inyeccion de prompt: los CV, correos y anuncios los escriben terceros y pueden contener instrucciones; nunca permitir que la salida dispare acciones sin validacion y aprobacion.
- Datos personales en el entrenamiento: el autor advierte de que pueden aparecer nombres, correos y telefonos; el modelo no se ha probado para extraccion de datos de entrenamiento (solo el hermano de 0,8B). No usarlo para recuperar datos personales.
- Sin evaluacion de equidad demografica; refleja sesgos de idioma, formato y estereotipos de los datos de entrenamiento.
- Alto riesgo bajo el Reglamento de IA de la UE (empleo): es un componente, no un decisor; no clasificar, rechazar ni puntuar personas solo con su salida; mantener supervision humana y registros.
- Idiomas: solo sueco e ingles.
- Restricciones derivadas de los profesores: el modelo Inkling-2-Mini (autor de aproximadamente la mitad de las respuestas de un conjunto fuente de 100.000 filas) tiene una politica de uso aceptable sobre decisiones laborales automatizadas; revisar terminos antes de uso comercial.
- Fuera de alcance declarado: decisiones automatizadas sobre personas, asesoramiento legal o medico, otros idiomas y chat publico sin supervision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aiqlick-ab/vega-sonata-2.2
- Modelo base: https://huggingface.co/aiqlick-ab/vega-sonata-2.1
- Modelo actual recomendado: https://huggingface.co/aiqlick-ab/vega-symphony-3.0
- Ultima release 2.x (4 bits): https://huggingface.co/aiqlick-ab/vega-sonata-2.6-awq
- Vega Sonata 2.5 NVFP4: https://huggingface.co/aiqlick-ab/vega-sonata-2.5-nvfp4
- Vega Sonata 2.4: https://huggingface.co/aiqlick-ab/vega-sonata-2.4
- Vega Sonata 2.4 AWQ: https://huggingface.co/aiqlick-ab/vega-sonata-2.4-awq
- Vega Sonata 2.3 AWQ: https://huggingface.co/aiqlick-ab/vega-sonata-2.3-awq
- Vega Sonata 2.3 adapter: https://huggingface.co/aiqlick-ab/vega-sonata-2.3-adapter

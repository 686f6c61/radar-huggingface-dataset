# Kestrel-AI/Kestrel-GGUF

## Resumen

Kestrel (GGUF) es una distribucion cuantizada en formato GGUF de un modelo de lenguaje de aproximadamente 9.000 millones de parametros (8.953.803.264 segun los metadatos del Hub), afinado especificamente para flujos de trabajo agenticos: ejecucion de herramientas en varios pasos, automatizacion de tareas y uso como asistente local. Lo publica el usuario Kestrel-AI bajo licencia Apache 2.0 y esta etiquetado como compatible con endpoints conversacionales.

El modelo cubre un nicho concreto: agentes que necesitan llamar a funciones de forma fiable en local. La model card recomienda servir el GGUF con el motor `llama-server` de llama.cpp activando el parseo de plantillas Jinja (`--jinja`), de modo que los esquemas de funciones y los bloques de llamada a herramientas se interpreten de forma nativa. Declara compatibilidad directa con OpenCode, Cline, LM Studio, vLLM y SGLang.

Su relevancia actual es la de una alternativa de ~9B en cuantizacion de 4 bits (el repositorio ocupa unos 5,6 GB), orientada a despliegue en hardware de consumo y a integracion sencilla en clientes de agentes ya existentes, sin necesidad de infraestructura de servidor dedicada. No obstante, el modelo es muy reciente (creado el 28 de diciembre de 2026) y, en el momento de redactar esta ficha, no presenta descargas ni documentacion tecnica publicada sobre entrenamiento o evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como modelo conversacional de tipo transformer en GGUF; no se detalla) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado; la model card cita Q4_K_M como ejemplo, sin listar el conjunto completo disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 5,6 GB) |

## Arquitectura y entrenamiento

La informacion publicada no describe la arquitectura interna: no se especifica si es un transformer denso estandar, un modelo hibrido ni detalles de capas de atencion. Los metadatos confirman el numero de parametros (8.953.803.264) y que el artefacto distribuido es un GGUF, es decir, pesos preparados para inferencia en CPU y GPU con llama.cpp y motores compatibles.

Tampoco se publican datos sobre el numero de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de alineamiento como RLHF, DPO o SFT. El unico dato funcional relevante es el ajuste declarado para uso agentico y llamada a herramientas, ademas del soporte de plantilla Jinja para parsear esquemas de funciones, lo que sugiere un formato conversacional con bloques de tool-call estructurados. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a asistencia local.
- Llamada a funciones y uso de herramientas con parseo nativo via plantilla Jinja (`--jinja`), incluyendo esquemas de funciones y bloques de tool-call.
- Ejecucion de herramientas en varios pasos (multi-step tool execution) y automatizacion de tareas, segun declara el autor.
- Flujos de trabajo agenticos: el modelo esta etiquetado como `agentic` y `tool-use`.
- Compatible con clientes y frameworks de agentes: OpenCode, Cline, LM Studio, vLLM y SGLang.
- Soporte de endpoints compatibles (etiqueta `endpoints_compatible`), lo que permite exponerlo tras una API estilo OpenAI servida por llama.cpp.
- No se documenta vision, audio, modo de razonamiento explicito ni soporte multilingue mas alla del ingles.

## Casos de uso

- **Asistente local de agentes de codigo**: conectado a Cline o OpenCode con `--jinja`, el modelo recibe esquemas de funciones (lectura/escritura de archivos, ejecucion de comandos) y devuelve llamadas estructuradas, por lo que puede operar sobre un repositorio desde una maquina de desarrollo sin enviar codigo a la nube.
- **Automatizacion de tareas con tool calling**: para orquestar acciones en varios pasos (consultar una API, transformar el resultado y ejecutar una accion) el modelo encadena tool-calls en una sola sesion gracias a su ajuste agentico; es adecuado porque el parseo de plantillas Jinja garantiza extraccion fiable de los bloques de llamada.
- **API local estilo OpenAI**: sirviendolo con `llama-server --port 11434`, se obtiene un endpoint HTTP local que aplicaciones existentes pueden consumir sin cambios de codigo; util para entornos sin conectividad o con requisitos de privacidad de datos.
- **Asistente offline en portatil con GPU de consumo**: al ocupar ~5,6 GB en cuantizacion Q4_K_M, el modelo cabe en GPUs de 8 GB y puede ejecutarse integramente en local, lo cual sirve para prototipado y pruebas de agentes sin coste de servicio.
- **Copiloto de tareas administrativas multi-paso**: el modelo puede interpretar comandos en lenguaje natural y traducirlos en una secuencia de llamadas a funciones internas (crear recordatorio, consultar estado, notificar), adecuado porque su datum de idioma es el ingles y su ventana de contexto se desconoce, por lo que conviene limitar las cadenas largas.
- **Sustitucion de modelos mayores en pipelines de agentes sensibles a latencia**: al ser un ~9B denso, la inferencia es mas barata que la de modelos de 30B+; sirve como capa de enrutamiento de tool-calling en lugar de generar textos largos, donde el modelo solo debe decidir la llamada correcta.
- **Evaluacion comparativa de capacitacion agentica**: dado que la model card declara compatibilidad con vLLM y SGLang ademas de llama.cpp, es un candidato util para pruebas A/B de agentes en banco de pruebas propio. Pendiente de validacion empirica, al no haber benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: el repo ocupa 5,6 GB; con la cuantizacion Q4_K_M citada, el peso en memoria sera del orden de 5,5–6 GB mas overhead de contexto KV, no documentado. Para contexto amplio habra que reservar margen adicional, que el autor no cuantifica.
- **GPU recomendadas**: no se indica; por tamano, cabria en GPUs de consumo de 8 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) y en aceleradores de datacenter como A100 o H100, aunque el modelo no esta pensado para despliegue multiusuario por su tamano.
- **Cabe en GPU de consumo**: si, al ser un ~9B en GGUF de ~5,6 GB; la ejecucion en GPU requiere volcar capas con `-ngl 99`, parametro que aparece en el ejemplo de la model card.
- **Opciones de despliegue**: llama.cpp (`llama-server --jinja`), Ollama y LM Studio para uso local; vLLM y SGLang para despliegues de servidor, segun la model card.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se han facilitado modelos comparables en la informacion disponible. Como referencia unicamente de categoria, Kestrel comparte tamano (~9B) con la familia de modelos abiertos de 8–9B de uso general, pero no hay datos de rendimiento ni de contexto del modelo como para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Kestrel (GGUF) | ~8,95B | No disponible | Apache 2.0 | GGUF | Sin benchmarks publicados |
| Alternativas de 8–9B | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Idioma**: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta verificado y no debe asumirse.
- **Ausencia de documentacion tecnica**: no se publican arquitectura, longitud de contexto, corpus de entrenamiento ni proceso de alineamiento, lo que impide evaluar sesgos y riesgos de alucinacion con rigor.
- **Sin benchmarks**: no hay evidencia publicada de calidad en tool-calling ni de tasas de exito en tareas agenticas; cualquier afirmacion de rendimiento debe validarse en pruebas propias.
- **Riesgo de alucinacion en llamadas a herramientas**: en modelos afinaos para agentes, los modos de fallo tipicos incluyen argumentos inventados o llamadas mal formadas; conviene activar `--jinja` y validar los esquemas en servidor.
- **Ventana de contexto desconocida**: sujeta a confirmar antes de disenar agentes que acumulen historiales o resultados de herramientas largos.
- **Licencia**: Apache 2.0 permite uso comercial y derivados con obligaciones de atribucion y sin garantias; leer el texto completo antes de produccion.
- **Muy reciente y poco validado**: creado el 28 de diciembre de 2026, con 0 descargas y 1 me gusta en el momento de esta ficha, por lo que la fiabilidad en produccion no esta contrastada por la comunidad.
- **Cuantizacion**: la model card no lista las variantes GGUF publicadas ni las recomendaciones de nivel de cuantizacion para calidad maxima; los nombres de fichero citados (por ejemplo Q4_K_M) deben verificarse en el repo.

## Enlaces

- Hugging Face: https://huggingface.co/Kestrel-AI/Kestrel-GGUF
- Model card/README del repositorio: https://huggingface.co/Kestrel-AI/Kestrel-GGUF/blob/main/README.md
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.

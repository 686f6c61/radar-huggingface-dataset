# narasimha-17/Neonic-Pico-22B

## Resumen
Neonic-Pico-22B es un modelo de lenguaje causal de tipo transformer, resultado de un merge de pesos y un ajuste fino sobre `openai/gpt-oss-20b` combinado con una capa personalizada de 2B. Lo desarrolla Budde Narasimha Surya Teja bajo el paraguas de Neonic (Agentosys), un proyecto autofinanciado orientado a agentes de voz empresariales de baja latencia en flujos conversacionales en tiempo real y llamada estructurada a herramientas. El problema que aborda es la generacion de turnos de dialogo, deteccion de intencion y emision de JSON valido para acciones como check-ins de seguridad, verificacion de prestamos o EMI y seguimiento de seguros medicos.

El modelo se publica en Hugging Face con licencia Apache 2.0, en formato safetensors, con un total de 4.022.468.096 parametros segun los metadatos del Hub y un tamano de repositorio de 8,0 GB. Aunque el nombre comercial indica "22B", los metadatos de pesos apuntan a una huella efectiva de unos 4B parametros; esta discrepancia debe verificarse en el config.json antes de dimensionar despliegues. El contexto recomendado en la configuracion de servicio de la model card es de 4096 tokens.

Es relevante ahora porque cubre un nicho concreto: modelos pequenos, desplegables en infraestructura propia, pensados para integrarse en stacks de voz (STT y TTS locales con orquestadores como Pipecat o LiveKit) mediante una API compatible con OpenAI servida con vLLM u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (merge de pesos + ajuste fino sobre `openai/gpt-oss-20b` con capa personalizada de 2B) |
| Parametros totales | 4.022.468.096 segun metadatos del Hub; el nombre comercial indica 22B (discrepancia no aclarada) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de servicio con `--max-model-len 4096`) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; la model card no enumera variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles (`en`); disenado para flujos de negocio en India |
| Licencia | Apache 2.0, sujeta a compatibilidad con los terminos del modelo base |
| Formato de pesos | safetensors (repo de 8,0 GB) |

## Arquitectura y entrenamiento
La model card describe un modelo de lenguaje causal construido mediante un merge de pesos y ajuste fino a partir de `openai/gpt-oss-20b`, emparejado con una capa personalizada de 2B. Los tags de la ficha en el Hub incluyen `qwen3`, lo que sugiere que el pipeline de merge puede haber incorporado componentes de esa familia, aunque la documentacion no detalla la composicion exacta ni la metodologia del merge (por ejemplo, si se uso SLERP, TIES o DARE). Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La configuracion de servicio incluida en la model card recomienda `--enable-prefix-caching` en vLLM, lo que apunta a optimizacion de reutilizacion de prefijos para turnos conversacionales repetidos con el mismo system prompt y contexto de llamada.

## Capacidades
- Generacion de texto y dialogo multi-turno para agentes de voz en tiempo real.
- Llamada estructurada a herramientas y function calling con emision de JSON para disparar webhooks, escalar alertas de seguridad o programar callbacks.
- Deteccion de intencion en conversaciones telefonicas de negocio.
- Resumen posterior a la llamada y extraccion de campos estructurados a partir de transcripciones.
- Soporte de despliegue como endpoint compatible con OpenAI (chat y completion).
- Capacidades multilingues limitadas al ingles segun los metadatos; la model card menciona ajuste fino posterior para idiomas regionales indios y code-mixing como Hinglish o Tenglish, pero no como capacidad nativa declarada.
- No se declaran capacidades de vision, audio nativo, modo think ni razonamiento matematico avanzado.

## Casos de uso
- Check-in de seguridad automatizado: el modelo gestiona llamadas de verificacion, detecta intencion y emite una accion estructurada para escalar alertas si el usuario no responde correctamente, gracias al tool calling y al contexto de 4096 tokens.
- Verificacion de prestamos y EMI en atencion telefonica: extrae datos del cliente de la conversacion y genera argumentos JSON para consultar el sistema de core bancario mediante webhooks, apoyandose en el soporte de function calling.
- Seguimiento de seguros medicos: realiza llamadas de recordatorio y recogida de informacion, resumiendo el resultado al finalizar y rellenando un esquema de campos mediante extraccion estructurada.
- Agente de voz integrado con Pipecat o LiveKit: el modelo se sirve con vLLM cifrado como backend de generacion en un pipeline STT-LLM-TTS local; la recomendacion de `--enable-prefix-caching` reduce la latencia en turnos consecutivos con el mismo prefijo de sistema.
- Resumen y enriquecimiento de transcripciones post-llamada: procesa el transcript completo y devuelve un JSON con campos de negocio, reutilizable en pipelines de CRM o ticketing.
- Orquestacion multiagente en fintech, salud y movilidad: el modelo actua como nodo de decision que enruta la conversacion a otros agentes o servicios, con permisos de herramienta de minimo privilegio.
- Base para ajuste fino en scripts de llamada regionales: la model card lo propone explicitamente como punto de partida para code-mixing indio y dominio especifico de atencion al cliente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en fp16/bf16: aproximadamente 8 GB solo para pesos (4B parametros a 2 bytes), mas cache KV y overhead de servidor; con contexto de 4096 la reserva adicional es moderada.
- VRAM estimada si se aplica cuantizacion de 8 bits o 4 bits: alrededor de 4 GB y 2-2,5 GB respectivamente para los pesos, aunque la model card no publica variantes cuantizadas.
- GPU recomendadas para produccion: A100, H100 o L40S para servir con vLLM en concurrencia; una RTX 4090 (24 GB) cubre con holgura la inferencia del modelo en bf16.
- Cabe en GPU de consumo: si, en cualquier tarjeta con 12 GB o mas en bf16 y en tarjetas de 8 GB si se cuantiza.
- Opciones de despliegue: vLLM (recomendado por el autor), Ollama y Hugging Face Transformers; la libreria declarada es `transformers` y el tag `endpoints_compatible` indica compatibilidad con endpooints de Hugging Face.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.
- Si la cifra real de parametros fuese de 22B en lugar de 4B, las necesidades de memoria en bf16 subirian a aproximadamente 44 GB de pesos y exigirian multi-GPU o cuantizacion de 4 bits; conviene verificar el config.json.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neonic-Pico-22B | 4,02B segun metadatos (nombre comercial 22B) | 4096 tokens | Agentes de voz y tool calling | Apache 2.0 | Hugging Face (`narasimha-17/Neonic-Pico-22B`) |
| openai/gpt-oss-20b | Segun el modelo base | no disponible | Modelo base; el ajuste hereda su tokenizador y comportamiento | no disponible en la informacion | Hugging Face (`openai/gpt-oss-20b`) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que procede, `openai/gpt-oss-20b`, que actua como antecesor directo y define gran parte del comportamiento heredado. No se identifican en la informacion proporcionada otros modelos comparables de la misma categoria y tamano; por tanto, la comparacion con terceros queda como "no disponible".

## Limitaciones y advertencias
- Riesgo de alucinacion: como cualquier LLM generativo, puede producir afirmaciones inexactas o argumentos de herramienta mal formados si no se aplica validacion estricta de JSON schema y guardrails.
- Prompt injection: al conectarse a webhooks o transcripciones en vivo, el habla de la persona que llama debe tratarse como entrada no confiable y protegerse con permisos de API de minimo privilegio.
- Cobertura de idioma y acento: el rendimiento en prompts fuertemente code-mixed o en idiomas regionales depende del pipeline de STT emparejado y puede requerir ajuste fino especifico de dominio.
- Discrepancia de tamano: el nombre del modelo indica 22B pero los metadatos del Hub reportan 4.022.468.096 parametros; es necesario verificar el config.json antes de planificar infraestructura.
- Licencia: Apache 2.0, pero sujeta a compatibilidad con los terminos del modelo base; conviene revisar la licencia de `openai/gpt-oss-20b` para uso comercial.
- Uso fuera de alcance: no esta pensado para decisiones autonomas de alto riesgo (diagnostico medico, asesoramiento legal final, desembolsos financieros no verificados) ni para suplantacion de voz no consentida o spam/robocalling que vulnere la normativa TRAI DND.
- Contenido de etiquetas: la model card no menciona etiquetas think ni modo de razonamiento extendido; el comportamiento de razonamiento heredado del modelo base no se documenta.
- Cumplimiento normativo: se recomienda revelar que la llamada es automatizada y cumplir con normativa local de privacidad y telecomunicaciones (DPDP Act y TRAI en India).
- Trazabilidad limitada: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin evaluaciones publicadas ni benchmarks, lo que reduce la evidencia sobre su rendimiento real.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/narasimha-17/Neonic-Pico-22B
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio del proyecto: https://huggingface.co/narasimha-17/Neonic-Pico-22B (unico enlace citado en la model card)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.

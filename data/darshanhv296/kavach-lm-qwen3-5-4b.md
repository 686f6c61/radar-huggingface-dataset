# darshanhv296/kavach-lm-qwen3.5-4b

## Resumen

KAVACH-LM v2 es un ajuste fino mediante LoRA del modelo Qwen3.5-4B, desarrollado por el usuario darshanhv296, orientado a la deteccion y analisis de fraude cibernetico en comunicaciones digitales del contexto indio. El modelo clasifica mensajes en tres categorias (SCAM, SUSPICIOUS, LEGITIMATE) y genera una respuesta estructurada en JSON con evidencia de soporte, tacticas de manipulacion detectadas, indicadores observables y pasos recomendados.

El modelo parte de una arquitectura transformer de la familia Qwen3.5 con 4.539.265.536 parametros totales, y se distribuye como checkpoint compatible con Transformers en formato safetensors. Su propuesta diferencial es el razonamiento sobre el contexto completo del mensaje en lugar de la deteccion por palabras clave aisladas: la mera mencion de un banco, UPI, OTP o servicio gubernamental no basta para etiquetar un mensaje como fraudulento.

Es relevante por su enfasis en la fiabilidad del formato de salida (JSON valido) y por cubrir un nicho concreto como es el fraude digital en India, incluyendo mensajes en ingles y hinglish. El modelo declara licencia Apache-2.0 y esta pensado para investigacion, educacion y flujos de soporte a la decision, no como servicio oficial de denuncia de fraude.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), ajuste fino con LoRA |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; el autor no documenta GGUF ni otras) |
| Idiomas soportados | Ingles (en), hindi (hi); evaluacion en ingles y hinglish |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint compatible con Transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen/Qwen3.5-4B mediante LoRA, segun indican las etiquetas del repositorio y la model card. La arquitectura subyacente corresponde a la familia Qwen3.5, un transformer de 4.539.265.536 parametros. El pipeline declarado es text-generation, aunque las etiquetas del repositorio incluyen image-text-to-text, lo que sugiere que el modelo base podria tener capacidades multimodales; la model card del ajuste no documenta uso de vision.

La model card reconoce explicitamente que los artefactos de evaluacion no permiten documentar de forma independiente todos los detalles del ajuste fino: rango de LoRA, optimizador, tasa de aprendizaje, duracion del entrenamiento y configuracion completa de hardware no se especifican y el autor declara no inventarlos. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset, mas alla de la cobertura tematica y de canales descrita en la evaluacion. Tampoco se documenta si hubo RLHF o DPO. La innovacion tecnica destacable es el entrenamiento orientado a salida estructurada JSON fiable (100% de JSON valido en la evaluacion reportada frente al 8,67% del modelo base).

## Capacidades

- Clasificacion de mensajes en tres etiquetas: SCAM, SUSPICIOUS y LEGITIMATE.
- Generacion de respuestas estructuradas en JSON con evidencia de soporte, tacticas de manipulacion, indicadores observables y pasos siguientes sugeridos.
- Razonamiento sobre el contexto completo del mensaje, evitando la clasificacion por palabras clave aisladas (banco, UPI, OTP, agencia de mensajeria, servicio gubernamental, pago).
- Analisis de multiples canales: SMS, WhatsApp, correo electronico, transcripciones de llamadas de voz, notificaciones UPI, alertas en aplicaciones, redes sociales y chats de soporte al cliente.
- Capacidades multilingues limitadas a ingles e hinglish (y hindi declarado en las etiquetas).
- Extraccion de indicadores explicitamente presentes en el texto proporcionado.
- Preparacion de listas de verificacion iniciales para revision humana.
- No se documenta soporte de tool calling, function calling, uso como agente multi-paso, vision ni audio en la model card del ajuste.

## Casos de uso

- Triaje de SMS y mensajes de WhatsApp sospechosos: el modelo clasifica el mensaje y devuelve un JSON con la etiqueta y la evidencia, lo que permite encolar automaticamente los casos SCAM para revision humana y descartar los LEGITIMATE con bajo coste operativo.
- Analisis de notificaciones UPI y trampas de QR: dado que la evaluacion cubre un 12,67% de casos de UPI Collect y QR, el modelo puede integrarse en el flujo de una aplicacion de pagos para advertir al usuario antes de confirmar una transaccion.
- Soporte a centros de atencion al cliente: analisis de chats de soporte (9,33% del benchmark) para detectar suplantacion de identidad o acceso remoto fraudulento en conversaciones multi-turno.
- Revision de transcripciones de llamadas de voz: el modelo procesa transcripciones (12,67% de la evaluacion) para detectar patrones de ingenieria social como el "arresto digital" (10,67% del conjunto).
- Educacion y concienciacion ciudadana: generacion de explicaciones estructuradas sobre por que un mensaje es fraudulento, reutilizables en campanas de concienciacion publica (10% del benchmark corresponde a este canal).
- Deteccion de APK maliciosos y estafas de empleo o criptomonedas: analisis de mensajes con enlaces a APK (9,33%) y de ofertas de trabajos VIP o cripto (8%) para alimentar listas de bloqueo o alertas.
- Investigacion sobre fiabilidad de salida estructurada: el modelo sirve como caso de estudio de ajuste fino para forzar JSON valido en tareas de clasificacion con evidencia.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion Base-vs-v2 aportada por el autor. La comparacion se realiza contra el modelo base Qwen3.5-4B sobre las mismas etiquetas de referencia y ejemplos.

| Metrica | Qwen3.5-4B base | KAVACH-LM v2 |
|---|---:|---:|
| Accuracy | 42,00% | 98,67% |
| Macro F1 | 47,99% | 98,22% |
| Recall SCAM | 37,70% | 98,36% |
| Recall SUSPICIOUS | 65,38% | 100,00% |
| Recall LEGITIMATE | 36,51% | 98,41% |
| Tasa de JSON valido | 8,67% | 100,00% |
| Tasa de salida no parseada | 25,33% | 0,00% |

La model card incluye ademas una conversion normalizada a 1.500 equivalentes (1.480/1.500 clasificaciones correctas y 1.500/1.500 JSON validos para v2), que el propio autor aclara que es una conversion proporcional y no un recuento observado de 1.500 mensajes independientes. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud para un modelo de 4.539 millones de parametros, en FP16 se requeririan aproximadamente 9 GB solo para pesos; en cuantizacion de 8 bits unos 4,5-5 GB y en 4 bits unos 2,5-3 GB, mas overhead de contexto y activaciones.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU con 16-24 GB (RTX 4090, A10G, L4) cubriria FP16 con holgura; una A100 o H100 permitiria mayor throughput y lotes mas grandes.
- Cabe en GPU de consumo: previsiblemente si en tarjetas de 8-12 GB si se cuantiza a 8 o 4 bits, aunque el repositorio solo distribuye safetensors y el autor no documenta conversiones GGUF.
- Opciones de despliegue: Transformers (formato nativo del repositorio). vLLM, TGI, llama.cpp u Ollama no estan documentados por el autor; su viabilidad depende de la conversion de pesos y del soporte de la arquitectura Qwen3.5 en cada herramienta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KAVACH-LM v2 | 4.539 millones | no disponible | Clasificacion de fraude cibernetico India (JSON) | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4.000 millones | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| Alternativas especializadas en deteccion de scam | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos especializados comparables en la documentacion proporcionada. La comparacion mas directa disponible es con el modelo base Qwen3.5-4B, sobre el que KAVACH-LM v2 mejora de forma sustancial en accuracy (42,00% a 98,67%) y en fiabilidad de formato JSON (8,67% a 100,00%) dentro del benchmark del autor.

## Limitaciones y advertencias

- Los resultados de benchmarks proceden de una evaluacion aportada por el propio autor, sin publicacion independiente ni verificacion externa; deben interpretarse con cautela.
- El conjunto de evaluacion esta compuesto por ocho grupos de escenarios y solo dos variedades linguisticas (62,67% ingles, 37,33% hinglish); no representa todas las lenguas, regiones, plataformas ni patrones de fraude de India.
- Riesgo de alucinacion en la generacion de evidencia e indicadores: el modelo puede citar elementos no presentes en el mensaje original.
- Cobertura limitada a ingles, hindi y hinglish; el rendimiento en otras lenguas o en variedades regionales no esta documentado.
- Longitud de contexto no documentada, lo que dificulta planificar su uso en conversaciones o documentos largos.
- El modelo no es un servicio oficial de denuncia de fraude y no debe autorizar por si solo decisiones financieras, legales o policiales; requiere revision humana.
- No se documentan sesgos especificos, pero al entrenarse sobre un contexto cultural y linguistico concreto puede desviarse en comunicaciones de otras geografias.
- La licencia declarada es Apache-2.0, lo que permite uso comercial, pero el autor no detalla las condiciones del dataset de ajuste ni posibles restricciones derivadas de este.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un modelo reciente y sin adopcion documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darshanhv296/kavach-lm-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.

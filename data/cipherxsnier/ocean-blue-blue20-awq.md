# cipherxsnier/ocean-blue-blue20-awq

## Resumen

Ocean Blue Blue-20 (4-bit AWQ) es una version cuantizada a 4 bits mediante AWQ con grupo 128 del modelo base `cipherxsnier/ocean-blue-blue20`, publicado por el usuario cipherxsnier. La cuantizacion tiene como objetivo reducir el peso del modelo lo suficiente para que pueda servirse en una GPU de 24 GB de VRAM, segun indica el propio autor en la model card. El repositorio ocupa 19,3 GB y se distribuye en formato safetensors con licencia Apache 2.0.

El modelo se presenta como el "champion" de la familia Ocean Blue y esta pensado para alimentar Ocean Code, un agente de programacion de terminal gratuito del mismo autor. La ficha tecnica del modelo base enlazada contiene los resultados de evaluacion y el detalle completo, aunque esa informacion no se incluye en el repositorio cuantizado. La model card advierte de que la cuantizacion a 4 bits "puede costar algo de precision".

La relevancia actual de esta publicacion es limitada pero concreta: ofrece una variante ejecutable en hardware de consumo o de gama profesional de 24 GB de un modelo que, en su version original, presumiblemente no cabria en ese perfil de GPU. No obstante, la ausencia de datos verificables sobre arquitectura, parametros, contexto y benchmarks en la informacion disponible obliga a tratar la mayoria de especificaciones como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen2 (segun tag de Hugging Face) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ 4-bit, group size 128 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 19,3 GB |
| Modelo base | cipherxsnier/ocean-blue-blue20 |

## Arquitectura y entrenamiento

El tag `qwen2` indica que el modelo deriva de la familia arquitectonica Qwen2, un transformer decoder-only con atencion por query groups y normalizacion RMSNorm, aunque la model card no detalla configuracion de capas, dimensiones ocultas ni cabezas de atencion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF, DPO o similares en el modelo base.

La unica innovacion tecnica documentada en este repositorio es la cuantizacion AWQ (Activation-aware Weight Quantization) a 4 bits con tamano de grupo 128, aplicada sobre el modelo `ocean-blue-blue20`. La model card tambien menciona un mecanismo de verificacion denominado AgentProof, que ancla el hash SHA-256 de la model card en una cadena firmada y append-only con registro publico, lo que permite recomputar el hash y comprobarlo contra la entrada firmada sin confiar en el autor. Esta es una capa de procedencia documental, no una innovacion de modelado.

## Capacidades

- Generacion de texto autoregresiva mediante `AutoModelForCausalLM` y `apply_chat_template`, segun el ejemplo de la model card.
- Formato de chat con plantilla de mensajes (`role`/`content`), lo que sugiere soporte de conversaciones multi-turno.
- Uso previsto como motor de un agente de programacion de terminal (Ocean Code), lo que implica capacidad de generacion de codigo y de interaccion con herramientas, aunque no se documenta explicitamente el soporte de function calling.
- Capacidades multilingues: no disponibles.
- Vision, audio, modo de razonamiento explicito o etiquetas think: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion en terminal: el modelo esta disenado para alimentar Ocean Code, un agente que opera desde la linea de comandos; su cuantizacion a 4 bits permite ejecutarlo en una GPU de 24 GB, lo que facilita su uso en estaciones de trabajo personales.
- Asistencia a la generacion de codigo en local: el ejemplo de la model card (funcion de Fibonacci en Python) muestra el flujo tipico de peticion-respuesta con plantilla de chat, adecuado para autocompletado y generacion de funciones en entornos sin acceso a la nube.
- Despliegue en GPU de consumo de gama alta: al caber en 24 GB segun el autor, puede servirse en tarjetas como la RTX 4090 o la RTX 3090, lo que reduce el coste frente a instancias A100/H100.
- Evaluacion y prototipado de agentes: el flujo de instalacion de Ocean Code y la existencia de un tier gratuito permiten probar el modelo como backend de un agente antes de comprometerse con infraestructura mayor.
- Verificacion de procedencia en pipelines de confianza: el mecanismo AgentProof permite integrar la comprobacion del hash de la model card en un pipeline de aprovisionamiento de modelos, de modo que un equipo pueda auditar que la ficha no ha sido alterada.
- Fine-tuning o destilacion sobre la variante cuantizada: no es un caso recomendado por el autor, pero la licencia Apache 2.0 permite derivar trabajos; conviene partir del modelo base en lugar de la version AWQ para evitar acumular perdida de precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base `cipherxsnier/ocean-blue-blue20` para consultar puntuaciones y advierte de que la cuantizacion a 4 bits puede reducir ligeramente la precision, sin cuantificar esa perdida.

## Requisitos de hardware

- VRAM estimada: el autor indica que la cuantizacion 4-bit AWQ permite servir el modelo en una GPU de 24 GB. El repositorio pesa 19,3 GB, por lo que la VRAM minima realista se situa en torno a 20-24 GB incluyendo cache KV y overhead de runtime, aunque no se especifica la longitud de contexto que cabe en ese presupuesto.
- GPU recomendadas: RTX 4090, RTX 3090, A6000, L40S o cualquier GPU con 24 GB o mas. No se recomienda para GPUs de 16 GB o menos sin reducir contexto o aplicar cuantizacion adicional.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090 o la RTX 3090.
- Opciones de despliegue: la model card muestra un ejemplo con `transformers` (`AutoModelForCausalLM.from_pretrained` con `device_map="auto"`). No se documenta soporte verificado de vLLM, llama.cpp, Ollama ni TGI; AWQ es compatible con vLLM y con kernels AWQ de AutoAWQ, pero no hay confirmacion en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento del modelo base que permitan establecer una comparativa fundamentada. Como referencia estructural, el tag `qwen2` sugiere que el modelo pertenece a la familia Qwen2, pero no se dispone de parametros, contexto ni benchmarks para contrastarlo con variantes Qwen2 de tamano equivalente.

## Limitaciones y advertencias

- Perdida de precision por cuantizacion: el propio autor advierte de que la cuantizacion AWQ a 4 bits puede reducir la precision respecto al modelo base; no se cuantifica el impacto.
- Ausencia de datos tecnicos: no se publican parametros, longitud de contexto, idiomas ni benchmarks en este repositorio, lo que impide evaluar el modelo con rigor antes de desplegarlo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; todo modelo generativo de texto presenta este riesgo y no hay datos que lo acoten.
- Sesgos: no documentados.
- Idiomas: no disponibles; no se puede asumir un buen rendimiento en castellano.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene revisar las condiciones del modelo base y de los servicios asociados (Ocean Code Pro, pilotos de AgentProof) que se promocionan en la model card.
- Contenido promocional: la model card incluye enlaces a servicios de pago (piloto de AgentProof por 998 USD, suscripcion Pro de Ocean Code por 15 USD/mes) y un comando de instalacion mediante `curl | sh`; se recomienda revisar el script antes de ejecutarlo.
- Procedencia: el modelo lo publica un autor individual (`cipherxsnier`) sin historial verificable en la informacion disponible; el mecanismo AgentProof solo acredita la integridad de la model card, no la calidad ni la seguridad del modelo.
- Recuento de parametros no verificado: Hugging Face advierte de que no se debe inferir el tamano del modelo ni la VRAM a partir del recuento de parametros del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue20-awq
- Modelo base: https://huggingface.co/cipherxsnier/ocean-blue-blue20
- Ocean Code (agente de terminal): https://huggingface.co/cipherxsnier/ocean-code
- Verificacion AgentProof del modelo: https://aioceanblue.com/agentproof/log/usoll2ps3lzbu
- Documentacion de AgentProof: https://aioceanblue.com/agentproof/
- Prueba de AgentProof: https://aioceanblue.com/agentproof/prove/
- Piloto de AgentProof (pago): https://buy.stripe.com/fZu6oG7UH9Nr0cPdosa7E3j

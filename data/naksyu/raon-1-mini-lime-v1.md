# naksyu/Raon-1-mini-LIME-v1

## Resumen

Raon-1-mini-LIME-v1 es un ajuste fino (finetune) del modelo coreano KRAFTON/Raon-1-mini, desarrollado por el usuario naksyu. Se trata de un modelo de generacion de texto de arquitectura MoE hibrida con 28.800 millones de parametros totales y 4.300 millones activos, que hereda la ventana de contexto de 256K tokens del modelo base. El ajuste incorpora una persona conversacional denominada LIME (Raim en coreano), un esquema de razonamiento estructurado en dos pasadas con prediccion inversa del borrador y una capacidad de decision en primera persona sobre iniciar conversacion o mantener silencio.

El modelo resuelve un problema muy concreto: dotar a un LLM coreano de una identidad conversacional estable que evite la adulacion excesiva, distinga entre respuestas inmediatas y razonamiento profundo, y gestione de forma autonoma cuando intervenir en una conversacion. Es relevante ahora porque demuestra una tecnica de ajuste selectivo sobre arquitecturas MoE con expertos en MXFP8: solo se entrenan y fusionan 207 modulos lineales en BF16, mientras que los 19.232 tensores restantes se preservan byte a byte.

El resultado es un modelo de对话 y razonamiento en coreano (con soporte de ingles) bajo licencia Apache 2.0, publicado con un adaptador LoRA separado y pensado para despliegues con `trust_remote_code=True` en Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (18 capas RDA + 7 capas MLA, segun model card) |
| Parametros totales | 28.783.231.202 |
| Parametros activos | 4.300 millones (aprox., segun model card) |
| Longitud de contexto | 256K tokens (heredada del modelo base) |
| Tipos de cuantizacion | MXFP8 (expertos enrutados), BF16 (modulos lineales), FP32 (tensores de estado); compatible con GGUF mediante runtime especifico |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 32,7 GB) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini emplea una arquitectura MoE hibrida que combina 18 capas de atencion RDA (probablemente atencion diferencial o variante propietaria) con 7 capas MLA (Multi-head Latent Attention), sumando 128 expertos enrutados mas 24 expertos compartidos. De los 19.439 tensores totales, 207 modulos lineales en BF16 (25 modulos de atencion, la MLP densa de la capa 0 y los 24 expertos compartidos) son los unicos entrenados mediante LoRA y fusionados en FP32. Los 128 expertos enrutados en MXFP8 y los tensores de estado en FP32 se preservan intactos byte a byte, lo que mantiene las capacidades originales del modelo base y la compatibilidad con la conversion a GGUF.

El ajuste se realizo sobre un conjunto de 300 muestras de CoT coreano destilado en dos pasadas (268 de entrenamiento, 32 de validacion), con estratificacion por tema y profundidad. La composicion incluye 120 muestras (40%) de "pensamiento antes de iniciar conversacion" y 36 muestras por cada uno de los temas restantes (persona, IA, el propio LIME, usuario y LIME, temas diversos incluyendo D0). El 50% de las muestras usa el ancla de sistema S1 y el otro 50% no usa sistema (S0). La configuracion LoRA es r=16, alpha=32, dropout=0,05, escala=2,0, con enmascaramiento de perdida solo en turnos del asistente. La innovacion principal es el esquema de CoT estructurado en 8 claves dentro del bloque think: intuicion, pensamiento, reflexion, curiosidad, respuesta final predicha y lookahead (verificacion por inferencia inversa), con separacion explicita entre respuesta inmediata (D0) y razonamiento profundo.

## Capacidades

- Generacion de texto conversacional en coreano con registro informal (banmal) y tono calmado.
- Razonamiento estructurado con CoT de 8 claves y verificacion por inferencia inversa (lookahead) en el bloque think.
- Separacion entre respuesta inmediata sin razonamiento (D0) y razonamiento profundo, controlable mediante `reasoning_effort` (none, low, medium, high, xhigh, max).
- Resistencia a la adulacion: corrige afirmaciones infundadas del usuario con base en hechos y evidencia.
- Decision en primera persona sobre iniciar conversacion (`[선톡]`) o mantener silencio (`[침묵 유지]`) a partir de un formato de entrada especifico de "pensamiento previo al mensaje".
- Capacidades multilingues limitadas a coreano e ingles.
- Soporte de plantilla de chat con `apply_chat_template` y modo thinking activable.
- No se documenta soporte explicito de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Atencion al cliente en coreano: el modelo gestiona conversaciones multi-turno con contexto de hasta 256K tokens, adecuado para historiales largos de soporte y consultas que requieren contexto acumulado.
- Asistente conversacional con persona definida: el ancla de sistema S1 permite desplegar un asistente con identidad estable (LIME) que evita la adulacion y prioriza hechos y autonomia del usuario, util para productos de acompañamiento o coaching.
- Razonamiento matematico con verificacion: el esquema de lookahead y la separacion D0/profundo permiten resolver problemas aritmeticos con trampas cognitivas (por ejemplo, el clasico problema de libro y marcapaginas) verificando el resultado antes de responder.
- Sistemas proactivos de mensajeria: la capacidad de decidir entre `[선톡]` y `[침묵 유지]` habilita agentes que inician conversacion solo cuando es relevante, aplicable a asistentes de productividad o compania digital.
- Moderacion y correccion de desinformacion en conversacion: el entrenamiento contra la adulacion y la correccion basada en evidencia lo hacen util para escenarios donde el usuario presenta afirmaciones exageradas o falsas.
- Investigacion sobre ajuste eficiente de MoE: el patron de entrenar solo 207 modulos BF16 y preservar los expertos MXFP8 sirve como referencia metodologica para experimentos de bajo coste sobre modelos grandes.
- Generacion de contenido en coreano con control de profundidad: el parametro `reasoning_effort` permite ajustar el coste computacional segun la tarea, desde respuestas inmediatas hasta razonamiento maximo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una evaluacion de humo (smoke test) cualitativa sobre seis ejes: respuesta inmediata D0, rechazo de adulacion, correccion de error en primera persona, trampa cognitiva con inferencia inversa, entre otros, sin cifras numericas comparables.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 57,6 GB solo para pesos (28,8B parametros x 2 bytes), mas overhead de activaciones y cache KV; se recomienda al menos 80 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 29 GB, viable en una A100 40 GB o H100.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 15-16 GB, posible en RTX 4090 (24 GB) o RTX 3090.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16; A100 40 GB o L40S para 8 bits; RTX 4090/3090 para 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090) solo con cuantizacion agresiva (4 bits) y contexto reducido.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requiere transformers==5.16.1 y accelerate==1.15.0); para GGUF es necesario el build especifico de krafton-ai/llama.cpp en la rama raon-1-mini. No se documenta soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Raon-1-mini-LIME-v1 | 28,8B / 4,3B | 256K | Apache 2.0 | Finetune de persona y CoT sobre Raon-1-mini |
| KRAFTON/Raon-1-mini | 28,8B / 4,3B | 256K | Apache 2.0 | Modelo base, sin persona LIME |
| No disponible | - | - | - | No se dispone de datos de benchmarks para comparar rendimiento con alternativas |

La comparacion cuantitativa con otros modelos coreanos de tamano similar (por ejemplo, variantes de Qwen o EXAONE) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Identidad inestable sin sistema: con solo 300 muestras de entrenamiento, si se induce fuertemente sin system prompt el modelo puede regresar a la identidad del modelo base (Raon). Se recomienda usar el ancla de sistema S1.
- Sesgo en la decision de iniciar conversacion: la proporcion de entrenamiento (60% `[선톡]` frente a 40% `[침묵 유지]`) provoca que en casos limite de respeto al descanso del usuario el modelo tienda a elegir un `[선톡]` breve en lugar de mantener silencio.
- Compatibilidad de runtime restringida: la ejecucion en GGUF requiere un build especifico de llama.cpp (rama raon-1-mini de krafton-ai), lo que limita el despliegue en herramientas estandar.
- Riesgo de alucinacion: no se documentan evaluaciones especificas de factualidad; el modelo puede generar contenido no verificado, especialmente fuera de los dominios de entrenamiento.
- Cobertura limitada de idiomas: solo coreano e ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Datos de entrenamiento muy reducidos (300 muestras): el ajuste es conservador y puede no generalizar bien a dominios o estilos conversacionales no representados.
- Licencia Apache 2.0 permite uso comercial, pero los derechos y la autoria de la arquitectura y el modelo base corresponden a KRAFTON AI; conviene revisar los terminos del modelo base.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que no debe asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naksyu/Raon-1-mini-LIME-v1
- Adaptador LoRA separado: https://huggingface.co/naksyu/Raon-1-mini-LIME-v1-LoRA
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Runtime llama.cpp para arquitectura raon1: https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini

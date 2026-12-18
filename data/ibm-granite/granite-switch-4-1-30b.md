# ibm-granite/granite-switch-4.1-30b

## Resumen

Granite Switch 4.1 30B es un modelo de lenguaje de IBM (familia `ibm-granite`) construido sobre Granite 4.1 30B, un transformer de 30.000 millones de parametros con 128K tokens de contexto. Su particularidad es que integra en un unico checkpoint siete adaptadores especializados (aLoRA y LoRA) y un modelo de reconocimiento de voz, de modo que el usuario invoca el modelo una sola vez y selecciona el especialista mediante el parametro `adapter_name` en `chat_template_kwargs`.

Los adaptadores cubren funciones de sistema: clasificacion de decisiones con probabilidades por opcion, moderacion de seguridad (Guardian Core) y cinco utilidades de RAG (answerability, query clarification, query rewrite, citations y deteccion de alucinaciones). El modelo de voz es Granite Speech 5.0 TurboCTC, que soporta siete idiomas. La revision 4.1.2 (17 de diciembre de 2026) anade el toolkit RAG completo y un adaptador Decision renovado.

Es relevante porque propone un patron distinto al de encadenar modelos pequenos y grandes: un solo endpoint OpenAI-compatible en vLLM resuelve chat general, seguridad, enrutado de decisiones y verificacion de respuestas, lo que simplifica la infraestructura de aplicaciones RAG y de agentes. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Granite 4.1 30B) con adaptadores aLoRA/LoRA y modulo de voz Granite Speech 5.0 TurboCTC |
| Parametros totales | 30.000 millones (modelo base); el recuento del repo no esta verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Voz: ingles, frances, aleman, espanol, portugues, italiano y japones. Texto: no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`; tamano del repo 186,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Granite 4.1 30B, un transformer decoder-only de 30.000 millones de parametros con ventana de 128K tokens. Sobre esa base se anaden siete adaptadores: `decision`, `guardian-core`, `answerability`, `query_clarification`, `query_rewrite` (todos aLoRA) y `citations` y `hallucination_detection` (LoRA). La diferencia tecnica clave es que un aLoRA solo se activa para su propia respuesta, de modo que el modelo reutiliza el calculo ya realizado sobre la conversacion y responde con menor latencia; un LoRA convencional permanece activo sobre todo el prompt.

El modulo de voz es Granite Speech 5.0 TurboCTC, un modelo speech-to-text de aproximadamente 470 millones de parametros que transcribe el audio a texto antes de pasarlo al modelo de lenguaje. En la revision 4.1.2 el checkpoint de voz se incluye dentro del propio checkpoint, sin descargas adicionales. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. El adaptador Decision se evalua con una metrica propia, el Decision Index, que sube de 46,7 a 61,9 en la variante de 8B y de 51,3 a 66,1 en la de 30B respecto a la revision anterior.

## Capacidades

- Generacion de texto conversacional multi-turno con 128K tokens de contexto.
- Clasificacion de decisiones: el adaptador `decision` responde a preguntas con opciones etiquetadas y devuelve una probabilidad por opcion; en vLLM 0.32 puede invocarse directamente en el endpoint `/v1/systemone` con el estado de la conversacion y las preguntas, sin construir el prompt a mano.
- Moderacion de seguridad con `guardian-core`: detecta dano, jailbreaks, lenguaje soez, violencia, contenido sexual, sesgo social y comportamiento no etico.
- Utilidades RAG: `answerability` (si los documentos pueden responder la pregunta), `query_clarification` (detectar preguntas vagas y proponer que preguntar), `query_rewrite` (convertir seguimientos como "y cuantos viven alli?" en preguntas autonomas), `citations` (enlazar cada frase de la respuesta con las frases del documento que la sustentan) y `hallucination_detection` (verificar cada frase contra los documentos).
- Entrada de voz en siete idiomas mediante Granite Speech 5.0 TurboCTC.
- API compatible con OpenAI para chat completions; los adaptadores se seleccionan con `chat_template_kwargs.adapter_name`, sin tokens especiales escritos por el usuario.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con enrutado automatico: el adaptador `decision` clasifica cada ticket (por ejemplo, pagos frente a acceso a cuenta) devolviendo probabilidades por opcion, lo que permite umbrales de confianza y escalado a humano cuando la probabilidad es baja.
- Moderacion de entradas y salidas en produccion: `guardian-core` actua como filtro previo al modelo generativo y como verificador posterior, con respuestas cortas del tipo `{"score": "yes"}` que reducen coste y latencia frente a un LLM juez generico.
- Pipelines RAG con control de calidad: `answerability` descarta preguntas que los documentos no pueden responder antes de gastar una generacion; `citations` y `hallucination_detection` verifican la respuesta frase a frase contra las fuentes recuperadas.
- Asistentes conversacionales con seguimiento: `query_rewrite` transforma preguntas dependientes del contexto ("y cuantos viven alli?") en consultas autonomas para el buscador, manteniendo la coherencia multi-turno gracias a los 128K tokens de contexto.
- Dictado y transcripcion en aplicaciones multilingues: la entrada de voz integrada en siete idiomas permite construir interfaces habladas sin un servicio de STT separado, con el audio transcrito alimentando directamente el chat.
- Despliegue unificado en vLLM: al instalarse `granite-switch`, un unico `vllm serve` expone chat, seguridad, decisiones y RAG en el mismo endpoint OpenAI-compatible, lo que simplifica la infraestructura frente a orquestar varios modelos.
- Analisis de documentos largos: con 128K tokens de contexto el modelo puede procesar contratos o informes extensos y, combinado con `citations`, devolver respuestas trazables a fragmentos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion aportado por la model card es el Decision Index del adaptador `decision`:

| Metrica | Granite Switch 4.1.2 8B | Granite Switch 4.1.2 30B |
|---|---|---|
| Decision Index (4.1.1) | 46,7 | 51,3 |
| Decision Index (4.1.2) | 61,9 | 66,1 |

No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de calidad de los adaptadores RAG en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El modelo base tiene 30.000 millones de parametros y el repositorio ocupa 186,5 GB, lo que indica pesos en precision alta (probablemente BF16); el calculo exacto de VRAM no debe inferirse del recuento de parametros del repo.
- GPU recomendadas: no disponible. Por el tamano del modelo base, el despliegue en precision completa requiere GPUs de centro de datos (clase A100/H100), aunque no se confirma en la documentacion.
- GPU de consumo: no disponible. No se documentan variantes cuantizadas (GGUF, AWQ, GPTQ) que permitan ejecucion en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: vLLM (con `granite-switch[vllm,audio]>=0.1.2` y vLLM 0.32 para el endpoint `/v1/systemone`) y Hugging Face Transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card afirma que los aLoRA responden mas rapido que un LoRA convencional porque reutilizan el calculo previo de la conversacion, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Switch 4.1 30B | 30B | 128K | Chat + 7 adaptadores (decision, seguridad, RAG) + voz | Apache 2.0 | Hugging Face, vLLM, Transformers |
| Granite Switch 4.1 8B | 8B | No disponible | Misma familia de adaptadores y voz | Apache 2.0 | Hugging Face |
| Granite 4.1 30B | 30B | 128K | Modelo base sin adaptadores | Apache 2.0 | Hugging Face |
| Granite Speech 5.0 TurboCTC | ~470M | No disponible | Speech-to-text, modulo de voz de Switch | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; el adaptador `guardian-core` esta disenado para detectar sesgo social, pero no se publican evaluaciones de sesgo del modelo base.
- Riesgo de alucinacion: el modelo incluye un adaptador especifico de deteccion de alucinaciones, lo que presupone que el modelo base puede alucinar; su eficacia no esta cuantificada en la documentacion.
- Limitaciones de contexto e idioma: el contexto es de 128K tokens; los idiomas de texto no estan especificados y solo se confirman siete idiomas para la entrada de voz.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no se indican restricciones adicionales.
- Caveats de produccion: la revision `main` cambia con cada release, por lo que conviene fijar una etiqueta (`granite-switch-4.1.2-30b`) para reproducibilidad; el cambio de prompt entre 4.1.1 y 4.1.2 en el adaptador Decision obliga a actualizar integraciones existentes; el endpoint `/v1/systemone` requiere vLLM 0.32; el recuento de parametros del repositorio no esta verificado y no debe usarse para dimensionar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibm-granite/granite-switch-4.1-30b
- Modelo base Granite 4.1 30B: https://huggingface.co/ibm-granite/granite-4.1-30b
- Variante 8B: https://huggingface.co/ibm-granite/granite-switch-4.1-8b
- Modelo de voz Granite Speech 5.0 TurboCTC: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Blog de lanzamiento: https://huggingface.co/blog/ibm-granite/granite-switch-4-1-2
- Repositorio granite-switch: https://github.com/generative-computing/granite-switch
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

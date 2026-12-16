# ggufvault/Bienenelfe-Mini-GGUF

## Resumen

Bienenelfe-Mini-GGUF es la version cuantizada en formato GGUF del modelo Aleph-Alpha/Bienenelfe-Mini, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 11.924.513.024 parametros totales y una ventana de contexto de 262.144 tokens. La cuantizacion ha sido realizada por ggufvault mediante llama.cpp con el metodo de K-Quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M), lo que permite ejecutar el modelo en entornos locales con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo esta orientado a generacion de texto conversacional y soporta plantilla ChatML compatible con razonamiento (thinking) y llamadas a herramientas (tool calling). Su licencia Apache 2.0 y su tamano compacto (11,92B parametros) lo hacen adecuado para despliegues en hardware consumer de gama alta o GPUs de centro de datos de gama media. Los idiomas oficialmente soportados son aleman e ingles.

La relevancia de esta ficha radica en que se trata de una version cuantizada especificamente calibrada con un corpus hibrido (chat, herramientas, codigo y cadena de pensamiento) que busca preservar el rendimiento del modelo base en tareas de razonamiento y uso de herramientas tras la compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bienenelfe1ForCausalLM (MoE, transformer causal decoder-only) |
| Parametros totales | 11.924.513.024 (11,92B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Bienenelfe1ForCausalLM, un transformer causal decoder-only con capas de mezcla de expertos (MoE), segun indican las etiquetas del repositorio. El modelo cuenta con 11,92B parametros totales, aunque no se ha publicado el numero de parametros activos por token ni el numero total de expertos. La longitud de contexto maxima es de 262.144 tokens, lo que permite procesar documentos extensos o conversaciones multi-turno muy largas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion fue realizada por ggufvault mediante llama.cpp con K-Quants estaticos, calibrando con el corpus `bartowski_v6` (mezcla de chat multi-turno, llamadas a funciones, razonamiento matematico con GSM8K y codigo Python) usando 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). La plantilla de chat es ChatML compatible con razonamiento (thinking) y tool calling, con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno en aleman e ingles.
- Razonamiento con modo thinking configurable mediante el parametro `reasoning_effort` (valores: none, minimal, low, medium, high, xhigh, max).
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con argumentos JSON.
- Soporte de agentes y razonamiento multi-paso, gracias al modo thinking y a la ventana de contexto de 256K tokens.
- Capacidades multilingues limitadas a aleman e ingles.
- Compatibilidad con plantillas Jinja2 (`--jinja` en llama.cpp) y con el formato ChatML de Qwen.
- No se dispone de informacion sobre capacidades de vision, audio o generacion de imagenes.

## Casos de uso

- Atencion al cliente automatizada en aleman e ingles: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 256K tokens) manteniendo el historial completo de la interaccion sin truncar, lo que es util para soporte tecnico con documentacion extensa adjunta.
- Generacion de codigo en produccion: el soporte de tool calling y la calibracion con codigo Python permiten integrar el modelo en pipelines de CI/CD para generar tests, revisar codigo o invocar herramientas externas mediante function calling.
- Asistentes locales en escritorio: al estar disponible en GGUF con cuantizaciones Q4_K_M a Q8_0, puede ejecutarse en Ollama, LM Studio o Jan en un portatil con GPU consumer, ofreciendo un asistente conversacional privado sin conexion a la nube.
- Razonamiento matematico y resolucion de problemas: el modo thinking con `reasoning_effort` alto y la calibracion con GSM8K permiten usar el modelo para problemas de varios pasos donde se requiere cadena de pensamiento explicita.
- Procesamiento de documentos largos en aleman: la ventana de 256K tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o documentacion tecnica en aleman sin dividir el texto en fragmentos.
- Agentes autonomos con herramientas: el formato de tool calling permite construir agentes que consulten APIs, bases de datos o servicios externos, con el modo thinking controlando la profundidad de planificacion segun la tarea.
- Despliegue en entornos con requisitos de privacidad: al ser un modelo Apache 2.0 ejecutable en local, es adecuado para sectores regulados (sanidad, legal, administracion publica) que no pueden enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (11,92B parametros): aproximadamente 12-13 GB en Q8_0, 9-10 GB en Q6_K, 8-9 GB en Q5_K_M y 7-8 GB en Q4_K_M, mas overhead de contexto KV cache (que crece con la ventana utilizada; a 256K tokens el KV cache puede requerir decenas de GB adicionales).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para contexto completo; RTX 4080/4070 Ti o superiores para cuantizaciones Q4_K_M con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con Q8_0 y contexto moderado; en RTX 4070 (12 GB) con Q4_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien compatible con vLLM (segun etiquetas del repo) y con endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bienenelfe-Mini-GGUF | 11,92B (MoE) | 256K | Apache 2.0 | GGUF | Cuantizacion K-Quants, chat + tool calling |
| Aleph-Alpha/Bienenelfe-Mini | 11,92B (MoE) | 256K | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| ggufvault/Bienenelfe-Mini-i1-GGUF | 11,92B (MoE) | 256K | Apache 2.0 | GGUF | Cuantizaciones IQ (iQuants) alternativas |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha publicado informacion sobre sesgos del modelo base; al estar entrenado principalmente en aleman e ingles, puede presentar sesgos culturales y linguisticos de esos idiomas.
- Riesgo de alucinacion: como todo modelo de lenguaje generativo, puede producir contenido facturado incorrecto, especialmente en tareas de conocimiento factual o con contexto muy largo.
- Limitaciones de contexto o idioma: solo soporta aleman e ingles de forma oficial; el rendimiento en otros idiomas no esta garantizado. El contexto de 256K tokens requiere memoria KV cache considerable, lo que puede limitar su uso practico en hardware consumer.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero se recomienda verificar los terminos del modelo base Aleph-Alpha/Bienenelfe-Mini.
- Caveats para produccion: las cuantizaciones K-Quants introducen perdida de precision respecto al modelo base; se recomienda validar el rendimiento en la tarea concreta antes de desplegar en produccion. El modo thinking y el tool calling dependen de que el runtime respete la plantilla ChatML y los tokens de parada correctamente. No se han publicado benchmarks que cuantifiquen la degradacion por cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Bienenelfe-Mini-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Cuantizaciones iQuants alternativas: https://huggingface.co/ggufvault/Bienenelfe-Mini-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

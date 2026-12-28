# ggufvault/zet-1-granite-v4-GGUF

## Resumen

`ggufvault/zet-1-granite-v4-GGUF` es la distribucion en formato GGUF del modelo `dryson/zet-1-granite-v4`, una variante cuantizada de la familia IBM Granite 4.2 (linaje `ibm-granite/granite-4.2-3b`) con arquitectura `GraniteForCausalLM` y 3.659.737.600 parametros. El repositorio lo publica el usuario `ggufvault` y ofrece conversiones estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) generadas con `llama.cpp`, listas para su uso en entornos locales como Ollama, LM Studio, Jan, Open WebUI o llama.cpp directamente.

El modelo esta orientado a generacion de texto conversacional con soporte de tool calling, con etiquetas de razonamiento (plantilla "thinking-ready" en formato ChatML) y una ventana de contexto maxima declarada de 131.072 tokens. Los tags del repositorio destacan casos de uso de revision de codigo y correccion de bugs, ademas de un modelo derivado con fusion de pesos ("merged-model"). La licencia es Apache 2.0, lo que facilita el uso comercial sin restricciones adicionales conocidas.

Su relevancia practica reside en que permite desplegar un modelo de 3,66 B en GPU de consumo con cuantizaciones de 4 a 8 bits, manteniendo una ventana de contexto muy amplia y una plantilla de chat compatible con function calling, algo poco habitual en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal, familia IBM Granite 4.2) |
| Parametros totales | 3.659.737.600 (3,66 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); familia iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repo separado `ggufvault/zet-1-granite-v4-i1-GGUF` |
| Idiomas soportados | no disponible (los metadatos del Hub no declaran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); modelo base en safetensors segun el Hub (`library_name: transformers`) |

## Arquitectura y entrenamiento

La arquitectura es `GraniteForCausalLM`, un transformer causal de 3,66 B de parametros con ventana de contexto de 131.072 tokens. El modelo procede de `dryson/zet-1-granite-v4`, a su vez derivado de `ibm-granite/granite-4.2-3b`, con relacion `base_model_relation: quantized` respecto a ese modelo base. Los tags indican `merged-model`, lo que sugiere que el checkpoint previo a la cuantizacion fue el resultado de una fusion de pesos, aunque no se detalla la tecnica de merge ni los datasets usados en esa fase.

Sobre el entrenamiento original no hay detalles en la informacion proporcionada (no consta numero de tokens, composicion del dataset, ni uso de RLHF/DPO). Lo unico documentado respecto al procesado es el corpus de calibracion empleado para generar los GGUF: `bartowski_v6` ("GGUFVault v6 Hybrid"), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada de chat multi-turno, function calling, razonamiento matematico con cadena de pensamiento y codigo orienta las ponderaciones de las cuantizaciones hacia tareas de conversacion, herramientas y codigo. La generacion se realizo mediante conversion estatica K-Quant con `llama.cpp`.

La plantilla de chat es ChatML estilo Qwen, con soporte de etiquetas de razonamiento (controlada por las variables `enable_thinking`, `low_effort` y `reasoning_effort` en el Jinja2 embebido en `tokenizer.chat_template`) y con bloque `<tools>` para definiciones de funciones JSON. Los tokens de parada configurados son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con modo "thinking" configurable mediante la variable `enable_thinking` y el nivel `reasoning_effort` (con soporte de modo de esfuerzo bajo).
- Tool calling / function calling mediante un bloque `<tools>` en el mensaje de sistema y respuestas del asistente con marca `<tool_call>` y argumentos en JSON.
- Generacion y revision de codigo: los tags del repositorio y la composicion del corpus de calibracion apuntan explicitamente a `code-review` y `bugfix`, con datos de `python_code_instructions_18k_alpaca` e `gsm8k` (razonamiento matematico).
- Razonamiento matematico de tipo cadena de pensamiento (dato de `openai/gsm8k` en el corpus de calibracion).
- Ventana de contexto larga: hasta 131.072 tokens, lo que permite repositorios grandes o conversaciones extensas.
- Multilingue: no disponible (no se declaran idiomas en los metadatos).
- Vision y audio: no disponible.
- Capacidades de agente: la combinacion de tool calling y modo thinking habilita flujos de multiples pasos, aunque no hay documentacion especifica del autor sobre desempeño en tareas agenticas.

## Casos de uso

- Asistente de revision de codigo en flujos locales: el modelo se puede cargar en LM Studio u Ollama y evaluar diffs o archivos completos gracias a los 131.072 tokens de contexto y a la orientacion `code-review` del corpus de calibracion.
- Correccion automatizada de bugs en repositorios pequenos o medianos: la ventana de 131K permite incluir varios archivos de un paquete en el mismo prompt y solicitar un parche puntual, manteniendo el modelo dentro de una GPU angostamente dimensionada gracias a las cuantizaciones Q4_K_M o Q5_K_M.
- Agentes de automatizacion con function calling: la plantilla expone un bloque `<tools>` con definiciones JSON y respuestas `<tool_call>`, por lo que puede integrarse en un orquestador que ejecute herramientas locales (shell, busqueda de archivos, APIs internas) en bucles multi-paso.
- Generacion de codigo en pipelines de CI/CD: la licencia Apache 2.0 permite integrarlo en herramientas internas; el bajo requisito de VRAM en Q4_K_M lo hace viable en runners con GPU de gama media o incluso en CPU con llama.cpp.
- Atencion al cliente o chatbots de producto en entornos con requisitos de privacidad: la inferencia local evita enviar datos a APIs externas y la plantilla ChatML con `enable_thinking` permite ajustar el coste de razonamiento segun la complejidad de la consulta.
- Resumen y analisis de documentos tecnicos largos: manuales, especificaciones o logs extensos caben en la ventana de 131K tokens, y las cuantizaciones K-Quant reducen la huella de memoria a unos pocos GB.
- Tutorizacion de matematicas basicas a intermedias: la presencia de `gsm8k` en el corpus de calibracion encaja con el uso del modo thinking para problemas de varios pasos, sin depender de un modelo de mas de 30 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente detalla el corpus de calibracion (`bartowski_v6`, mezcla de chat, tool calling, `gsm8k` y codigo Python), que es un descriptor del proceso de cuantizacion y no de las prestaciones del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, segun cuantizacion y overhead de contexto KV): Q8_0 ~ 4 GB de pesos; Q6_K ~ 3,1 GB; Q5_K_M ~ 2,7 GB; Q4_K_M ~ 2,3 GB. A ellos hay que sumar la cache KV, que crece con la longitud de contexto; con 131.072 tokens el coste de KV puede superar ampliamente al de los pesos en GPU de consumo, por lo que en practica se suele reducir el contexto o activar cuantizacion de KV.
- GPU recomendadas: cualquier GPU con 8 GB o mas para cuantizaciones Q4_K_M-Q8_0 con contextos moderados (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090). Para contextos cercanos a 128K en una sola GPU hacen falta modelos con 24 GB o mas (RTX 3090/4090, A10, L40S); en servidor, A100 40/80 GB o H100 si se busca margen para batching.
- Cabe en GPU de consumo: si, en cualquier GPU de 8 GB o superior con Q4_K_M/Q5_K_M y contexto razonable; tambien es viable en CPU con llama.cpp, aunque el throughput sera bajo para contextos largos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos con soporte GGUF nativo); vLLM y TGI pueden servir el modelo base en safetensors pero no consumen directamente los ficheros GGUF.
- Latencia y throughput: no disponible (no se publican mediciones).
- Tamano del repositorio: 12,3 GB en total, con las cuatro cuantizaciones K-Quant mas los ficheros auxiliares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/zet-1-granite-v4-GGUF (este) | 3,66 B | 131.072 | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M | Apache 2.0 | Hub de Hugging Face |
| dryson/zet-1-granite-v4 (base) | 3,66 B | 131.072 | safetensors (transformers) | Apache 2.0 (heredada) | Hub |
| ibm-granite/granite-4.2-3b (linaje) | ~3 B | no disponible en la informacion | safetensors | Apache 2.0 | Hub |
| ggufvault/zet-1-granite-v4-i1-GGUF | 3,66 B | 131.072 | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M, ...) | Apache 2.0 | Hub |

No se dispone de datos comparativos de rendimiento (benchmarks) frente a otros modelos de la misma categoria, ni de alternativas cuantizadas de terceros (por ejemplo, conversiones de bartowski o unsloth) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no disponibles. No se documenta auditoria de sesgos para el modelo base ni para la variante fusionada.
- Riesgo de alucinacion: inherente a modelos de 3,66 B; no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion. Conviene validar salidas en tareas de codigo y tool calling antes de automatizarlas.
- Idiomas: los metadatos no declaran idiomas soportados; el castellano de Espana no esta explicitamente verificado en la documentacion.
- Contexto: aunque la ventana maxima es de 131.072 tokens, la calidad en rangos muy largos no esta documentada y el coste de KV en GPU de consumo puede hacer inviable usar todo el contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se mencionan restricciones adicionales.
- Caveat de cuantizacion: los K-Quants estaticos pueden degradar ligeramente las capacidades en comparacion con el repo base en safetensors; la calibracion se realizo con una mezcla especifica (chat, tool, `gsm8k`, codigo Python) que puede no representar dominios muy distintos.
- Plantilla de chat: version del Jinja2 puede requerir `--jinja` en llama.cpp u Ollama; sin esa opcion, el soporte de tool calling y de las etiquetas think no se aplica correctamente.
- Modelo derivado: al ser un `merged-model` sobre una base de terceros, se recomienda alinear las expectativas con la documentacion de `ibm-granite/granite-4.2-3b` y probar en dominio propio antes de produccion.
- Nivel de soporte: repositorio con 1.536 descargas y 0 likes en el momento de la consulta; puede carecer de mantenimiento activo mas alla del autor `ggufvault`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/zet-1-granite-v4-GGUF
- Version iQuant (IQ4_NL, IQ4_XS, IQ3_M, ...): https://huggingface.co/ggufvault/zet-1-granite-v4-i1-GGUF
- Modelo base: https://huggingface.co/dryson/zet-1-granite-v4
- Linaje upstream: https://huggingface.co/ibm-granite/granite-4.2-3b
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion referenciado: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibracion referenciado: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibracion referenciado: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca

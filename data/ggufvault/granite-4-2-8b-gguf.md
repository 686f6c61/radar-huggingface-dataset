# ggufvault/granite-4.2-8b-GGUF

## Resumen

`ggufvault/granite-4.2-8b-GGUF` es la conversion a formato GGUF de los pesos de `ibm-granite/granite-4.2-8b`, un modelo de lenguaje de 8.791.592.960 parametros (8,79B) desarrollado por IBM y publicado bajo licencia Apache 2.0. La version GGUF la mantiene el usuario ggufvault y esta pensada para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter ni de infraestructura de servido.

El modelo emplea la arquitectura `GraniteForCausalLM` (transformer causal de tipo decoder-only) con una ventana de contexto maxima de 131.072 tokens (128K). Segun los metadatos del repositorio, esta orientado a generacion de texto conversacional, razonamiento con modo thinking (via etiquetas think en la plantilla ChatML) y tool calling o function calling. Soporta ocho idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe y checo.

Su relevancia practica es que traduce las capacidades del modelo base de IBM a un formato portable y ampliamente soportado por el ecosistema de inferencia local, con cuatro niveles de cuantizacion estatica K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) que permiten ajustar el consumo de memoria y la calidad segun el hardware disponible. El repositorio suma 2.429 descargas y 29,1 GB de tamano total, repartidos entre las distintas variantes cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal decoder-only) |
| Parametros totales | 8.791.592.960 (8,79B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado `ggufvault/granite-4.2-8b-i1-GGUF` |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base `ibm-granite/granite-4.2-8b`) |

## Arquitectura y entrenamiento

La informacion disponible en la model card no detalla la composicion del dataset de preentrenamiento ni si hubo fases de RLHF, DPO o SFT, ni el numero de tokens de entrenamiento. Lo que si se indica es la arquitectura `GraniteForCausalLM`, con 8,79B de parametros y ventana de contexto de 131.072 tokens. La plantilla de chat es ChatML (compatible con Qwen y preparada para razonamiento), con tokens de parada `<|im_end|>` y `<|im_start|>`, y parametros de muestreo por defecto en `generation_config.json` de `temperature=1.0` y `top_p=0.95`.

La model card tambien describe la plantilla Jinja2 embebida en el GGUF, que gestiona tres variables de control relevantes: `enable_thinking` (activado por defecto), `low_effort` y `reasoning_effort` (que permite fijar `"low"` para reducir el esfuerzo de razonamiento), ademas de `truncate_history_thinking` (activado por defecto) para truncar el razonamiento de turnos anteriores en el historial. La plantilla incluye macros para serializar la lista de herramientas (`tools`) en JSON y soporta el bloque `<tool_call>` con nombre y argumentos.

Sobre la cuantizacion, el repositorio usa conversion estatica K-Quant via llama.cpp con un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool, codigo y chain-of-thought). La composicion indicada es `Bartowski calibration_datav5.txt` + `teknium/OpenHermes-2.5` + `openai/gsm8k` + `iamtarun/python_code_instructions_18k_alpaca`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con modo thinking, controlable mediante las variables de plantilla `enable_thinking`, `reasoning_effort` y `low_effort`.
- Tool calling / function calling con formato `<tool_call>` y serializacion JSON de herramientas.
- Soporte de agentes y razonamiento multi-paso, segun los tags `tool-calling` y `reasoning`.
- Capacidades multilingues en ocho idiomas: en, de, es, fr, ja, pt, ar, cs.
- Ventana de contexto de 128K tokens, adecuada para documentos largos y conversaciones extensas.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con la libreria `transformers`.
- No se indica soporte de vision, audio ni modalidades distintas de texto en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: con 128K tokens de contexto puede mantener conversaciones multi-turno largas, recordar el historial de un cliente y consultar herramientas (estado de pedido, base de conocimiento) mediante function calling.
- Asistente local en escritorio sin conexion: las variantes Q4_K_M y Q5_K_M caben en GPU de consumo, lo que permite desplegar un asistente que no envia datos a la nube, relevante para entornos con requisitos de privacidad.
- Agentes de automatizacion con herramientas: el formato `<tool_call>` y la plantilla ChatML permiten integrar el modelo en pipelines donde debe decidir que funcion invocar y con que argumentos (calendario, correo, APIs internas).
- Analisis de documentos extensos: la ventana de 131.072 tokens permite resumir, extraer datos o responder preguntas sobre contratos, informes o bases de codigo que no caben en modelos con contexto de 8K o 32K.
- Generacion y revision de codigo asistida: los tags del repositorio y la mezcla de calibracion incluyen codigo Python (`python_code_instructions_18k_alpaca`), lo que lo hace util para autocompletado, explicacion y refactorizacion en editores con integracion local.
- Razonamiento matematico con cadena de pensamiento: el modo thinking y la calibracion con `gsm8k` lo orientan a problemas aritmeticos y de varios pasos donde interesa ver el razonamiento intermedio.
- Soporte multilingue en Europa y mercados internacionales: los ocho idiomas cubren espanol, aleman, frances, portugues, arabe, japones y checo, lo que permite atencion y traduccion asistida sin cambiar de modelo.
- Despliegue en entornos de investigacion con presupuesto de GPU limitado: al ser GGUF con cuantizacion K-Quant, puede ejecutarse en una sola GPU de consumo o incluso en CPU con llama.cpp, lo que facilita la experimentacion academica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos; unicamente describe el corpus de calibracion de la cuantizacion, que no equivale a resultados de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia (8,79B de parametros, aproximada segun la cuantizacion; no confirmada en la model card):
  - Q8_0: aproximadamente 9-10 GB de pesos mas overhead de contexto KV.
  - Q6_K: aproximadamente 7-8 GB.
  - Q5_K_M: aproximadamente 6-7 GB.
  - Q4_K_M: aproximadamente 5-6 GB.
- GPU recomendadas: para las cuantizaciones mas altas, una RTX 4090 (24 GB) o una A100/H100 dejan margen amplio para contexto largo; para Q4_K_M y Q5_K_M, una RTX 4070 Ti o RTX 4080 (12-16 GB) son suficientes con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con cuantizaciones Q4_K_M o Q5_K_M y ventanas de contexto reducidas; con 128K de contexto el KV cache incrementa notablemente el consumo y puede requerir 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con el formato GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: con 131.072 tokens de contexto, el coste de memoria del KV cache puede superar el de los propios pesos en configuraciones de contexto completo; se recomienda cuantizar el KV cache o limitar la ventana efectiva en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| granite-4.2-8b (GGUF, este repo) | 8,79B | 131.072 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M); llama.cpp, Ollama, LM Studio |
| ibm-granite/granite-4.2-8b (base) | 8,79B | 131.072 | apache-2.0 | safetensors; transformers |
| ggufvault/granite-4.2-8b-i1-GGUF | 8,79B | 131.072 | apache-2.0 | GGUF con iQuants (IQ4_NL, IQ4_XS, IQ3_M) |
| ibm-granite/granite-4.1-8b-base (linea upstream) | no disponible | no disponible | no disponible | safetensors |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo (benchmarks) frente a modelos de otros fabricantes de tamano similar, por lo que la comparativa se limita a parametros, contexto, licencia y formato de distribucion.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; como modelo entrenado con datos web y de codigo, es esperable un sesgo hacia el ingles y hacia dominios representados en el corpus, pero no hay evidencia cuantitativa en la model card.
- Riesgo de alucinacion: no se reporta tasa de alucinacion; en tareas de tool calling conviene validar los argumentos JSON generados antes de ejecutar acciones externas.
- Limitaciones de contexto o idioma: aunque soporta ocho idiomas, el ingles es el idioma principal segun los tags; el rendimiento en arabe, checo o japones no esta cuantificado. El contexto de 128K puede degradar la calidad de recuperacion en posiciones intermedias, algo habitual en transformers, pero no confirmado para este modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia; no impone restricciones de campo de uso, pero conviene revisar la licencia del modelo base `ibm-granite/granite-4.2-8b` por si anade condiciones adicionales.
- Caveats para produccion: la cuantizacion K-Quant introduce perdida de precision respecto a los pesos originales en safetensors; para tareas sensibles a exactitud (matematicas, codigo critico) se recomienda Q8_0 o el modelo base. El corpus de calibracion es una mezcla generalista y puede no representar dominios muy especializados. La plantilla ChatML y las etiquetas think requieren que el cliente de inferencia respete el formato; un prompt mal formateado degrada el rendimiento. El repositorio tiene 0 likes y 2.429 descargas, por lo que la validacion comunitaria es limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Linea upstream: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Repositorio de iQuants: https://huggingface.co/ggufvault/granite-4.2-8b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

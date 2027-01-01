# ggufvault/granite-4.2-8b-GGUF

## Resumen

granite-4.2-8b-GGUF es la distribucion cuantizada en formato GGUF del modelo ibm-granite/granite-4.2-8b de IBM, publicada por ggufvault el 20 de diciembre de 2026. Empaqueta los pesos del modelo base en cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, orientadas al despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo subyacente es un transformer causal de 8,79 mil millones de parametros (arquitectura GraniteForCausalLM) con una ventana de contexto de 131.072 tokens, plantilla de chat ChatML preparada para modo pensamiento y soporte de tool calling. La licencia Apache 2.0 y el soporte para ocho idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe y checo) lo hacen relevante para equipos que necesitan un LLM de tamano medio ejecutable en hardware consumer o en servidores de gama media sin dependencia de APIs externas.

El repositorio ocupa 29,1 GB e incluye metadatos completos de Hugging Face (tokenizer, chat template Jinja2 embebida en el GGUF y configuracion de generacion con temperature=1.0 y top_p=0.95). Es una alternativa practica a la version original en safetensors cuando el objetivo es inferencia cuantizada en CPU o GPU con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal denso) |
| Parametros totales | 8.791.592.960 (8,79B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticas); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF separado |
| Idiomas soportados | Ingles (en), aleman (de), espanol (es), frances (fr), japones (ja), portugues (pt), arabe (ar), checo (cs) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base, ibm-granite/granite-4.2-8b, es un transformer causal denso de 8,79B de parametros con ventana de contexto de 131.072 tokens. La gestion del chat se realiza mediante plantilla ChatML (compatible con Qwen y "Thinking-Ready") embebida en el archivo GGUF como tokenizer.chat_template, con tokens de parada `<|im_start|>` y `<|im_end|>` y soporte para `--jinja` en llama.cpp. La plantilla incluye macros para `enable_thinking`, `low_effort` y `reasoning_effort`, ademas de la generacion de bloques `<tool_call>` con argumentos JSON.

La cuantizacion la realiza ggufvault con llama.cpp aplicando K-Quants estaticas sobre los pesos en safetensors del modelo base. El corpus de calibracion es "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratifica multi-turno, function calling, razonamiento matematico encadenado y fragmentos de codigo para minimizar la degradacion de precisión en todas las cuantizaciones. No se proporcionan detalles sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo multi-turno con ventana de 128K tokens.
- Razonamiento con modo pensamiento activable mediante `enable_thinking` y control de esfuerzo con `reasoning_effort` (`low` para reducir el presupuesto de pensamiento); la plantilla gestiona etiquetas think en el historial.
- Tool calling y function calling con formato JSON (`{"name": ..., "arguments": {...}}`) invocado desde el system prompt mediante el bloque `<tools>`.
- Razonamiento de cadena de pensamiento y matemáticas, reforzado por la inclusion de gsm8k en el corpus de calibracion.
- Generacion de codigo, con fragmentos de Python presentes en la calibracion.
- Multilingue en ocho idiomas: en, de, es, fr, ja, pt, ar y cs.
- Compatibilidad con pipelines que esperan endpoints tipo OpenAI gracias al tag `endpoints_compatible` de Hugging Face.
- Plantilla Jinja2 embebida que permite alinear el comportamiento del modelo con la version original a traves de llama.cpp `--jinja`.

## Casos de uso

- Atencion al cliente automatizada: el modelo sostiene conversaciones de multiples turnos con hasta 131K tokens de contexto e invoca herramientas de CRM o pedidos mediante el formato `<tool_call>`; su cuantizacion Q8_0 mantiene calidad y la Apache 2.0 permite uso comercial sin fricciones.
- Asistentes de programacion en local: con generacion de codigo y plantilla ChatML compatible con LM Studio y Open WebUI, se puede desplegar como asistente de IDE interno sin enviar codigo propietario a servicios externos.
- Automatizacion de operaciones con function calling: integracion en orquestadores que requieren que el LLM emita llamadas a APIs estructuradas (por ejemplo, gestion de tickets o consultas SQL) a traves de las herramientas declaradas en el system prompt.
- Razonamiento matematico asistido: la inclusion de gsm8k en la calibracion y el modo pensamiento con `reasoning_effort` permiten tareas de resolucion de problemas paso a paso para plataformas de formacion o evaluaciones.
- Despliegue en entornos con CPU o GPU consumer: la disponibilidad de Q4_K_M y Q5_K_M permite ejecutar el modelo en portatiles con 16-24 GB de RAM o GPUs de 8-12 GB VRAM, algo inviable con la version safetensors en fp16.
- Procesamiento de documentos largos y analisis de logs: la ventana de 128K tokens permite resumir contratos, informes o logs completos en una sola llamada en Q4_K_M sin fragmentar el contexto.
- Asistencia multilingue para mercados europeos: el soporte de espanol, aleman, frances, portugues y checo permite integrar el modelo en aplicaciones de soporte regional con una sola instancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF solo describe el corpus de calibracion, no cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + cache KV a contexto moderado):
  - Q8_0: aproximadamente 9,5-10 GB.
  - Q6_K: aproximadamente 7-8 GB.
  - Q5_K_M: aproximadamente 6-7 GB.
  - Q4_K_M: aproximadamente 5-6 GB.
- GPU recomendadas: A100 40GB o H100 para servir multiples instancias o contexto completo de 128K; L40S o RTX A6000 para uso profesional; RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) para Q5_K_M o Q6_K.
- Cabe en GPU consumer: si, en Q4_K_M y Q5_K_M incluso en tarjetas de 8-12 GB (RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070) y en equipos con 16-24 GB de RAM si se ejecuta en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, LM Studio, Jan, Open WebUI; el repositorio esta etiquetado como `endpoints_compatible`, lo que facilita su uso con clientes compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.2-8b-GGUF (este) | 8,79B | 131.072 | Apache 2.0 | GGUF K-Quants | Hugging Face (ggufvault) |
| ibm-granite/granite-4.2-8b | 8,79B | 131.072 | Apache 2.0 | safetensors | Hugging Face (IBM) |
| ggufvault/granite-4.2-8b-i1-GGUF | 8,79B | 131.072 | Apache 2.0 | GGUF iQuants (IQ4_NL, IQ4_XS, IQ3_M) | Hugging Face (ggufvault) |
| ibm-granite/granite-4.1-8b-base | no disponible | no disponible | no disponible | safetensors | Hugging Face (IBM) |

El modelo base safetensors requiere mayor VRAM (aproximadamente 17-18 GB en bf16) y esta orientado a fine-tuning; las versiones i1-GGUF ofrecen tamanos menores con cuantizacion de calibracion ponderada iMatrix, a costa de mayor variabilidad en tareas sensibles. No se dispone de datos comparativos de rendimiento entre estas variantes.

## Limitaciones y advertencias

- La model card no documenta sesgos especificos del modelo base ni del proceso de cuantizacion; deben evaluarse por caso de uso, especialmente en los idiomas minoritarios (checo y arabe).
- Riesgo de alucinacion inherente a modelos de 8,79B en tareas de conocimiento abierto; el modo pensamiento puede mitigar pero no eliminar el problema.
- La cuantizacion Q4_K_M reduce calidad frente a Q8_0; para tareas sensibles a precision (matematicas, codigo) se recomienda Q6_K o Q8_0.
- La ventana de 128K tokens no garantiza atencion uniforme en posiciones medias; conviene validar con pruebas propias antes de produccion.
- El soporte de tool calling depende de que el cliente respete el formato `<tool_call>` de la plantilla ChatML; no es compatible sin adaptacion con plantillas de otros modelos.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo derivado hereda las condiciones del modelo base de IBM; conviene revisar el LICENSE completo en el repositorio original.
- El repositorio GGUF no incluye los pesos iQuants ponderados; para cuantizaciones IQ hay que acudir al repo i1-GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio i1-GGUF (iQuants ponderadas): https://huggingface.co/ggufvault/granite-4.2-8b-i1-GGUF
- Linaje del modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Perfil del autor de las cuantizaciones: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp

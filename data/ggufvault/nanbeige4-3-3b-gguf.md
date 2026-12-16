# ggufvault/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la version cuantizada en formato GGUF del modelo Nanbeige4.3-3B, desarrollado por Nanbeige y empaquetado por ggufvault para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo original emplea la arquitectura NanbeigeForCausalLM y cuenta con 4,17 mil millones de parametros, una ventana de contexto maxima de 524.288 tokens y soporte nativo de conversacion multi-turno mediante plantilla ChatML compatible con modo de razonamiento.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) calibradas con un corpus hibrido multidominio (chat, tool calling, codigo y chain-of-thought), lo que permite ejecutar un modelo de contexto muy largo en hardware de consumo. El modelo esta orientado a casos de uso de agente conversacional y function calling, con licencia Apache 2.0 y soporte de los idiomas ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer causal) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 14,4 GB), con plantilla Jinja2 embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer causal identificada como NanbeigeForCausalLM, con 4,17B de parametros y una ventana de contexto declarada de 524.288 tokens. La plantilla de chat es ChatML (compatible con Qwen y con modo de razonamiento), con tokens de parada `<|im_end|>` y `<|im_start|>`, y plantilla Jinja2 embebida en el GGUF que gestiona la formacion de prompts con herramientas.

Los archivos GGUF se generaron mediante conversion K-Quant estatica con llama.cpp, usando el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La calibracion se ejecuto con `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens, con el objetivo de cubrir chat multi-turno, function/tool calling, matematicas con chain-of-thought y fragmentos de codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y chino con plantilla ChatML.
- Modo de razonamiento (thinking-ready) segun la plantilla de chat declarada.
- Soporte de tool calling / function calling mediante etiquetas `<tool_call>` con formato XML o JSON configurable.
- Capacidad de agente multi-paso: la plantilla incluye instrucciones para encadenar varias llamadas a funciones y resumir resultados.
- Contexto muy largo de 524.288 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Generacion de codigo y resolucion de problemas matematicos (el corpus de calibracion incluye GSM8K y Python code instructions).
- No dispone de capacidades multimodales: la propia plantilla Jinja2 indica que el modelo no puede procesar imagen, video o audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 524.288 tokens de contexto, lo que permite mantener historial extenso y consultar documentacion adjunta sin truncar.
- Agentes con function calling: la plantilla ChatML con bloque `<tools>` y `<tool_call>` permite integrar el modelo en orquestadores que invocan APIs externas, con soporte para multiples llamadas encadenadas.
- Asistente de codigo local: las cuantizaciones Q4_K_M y Q5_K_M caben en GPU de consumo y permiten autocompletado y explicacion de codigo en entornos sin conexion, gracias al entrenamiento de calibracion con instrucciones Python.
- Analisis de documentos largos: la ventana de 512K tokens permite resumir, extraer informacion y responder preguntas sobre contratos, informes o bases de codigo completas en una sola pasada.
- Razonamiento matematico con chain-of-thought: el modelo incorpora modo de razonamiento y el corpus de calibracion incluye GSM8K, lo que lo hace apto para tutoria o resolucion paso a paso.
- Despliegue en estaciones de trabajo con Ollama o LM Studio: al estar en GGUF con plantilla embebida, se puede cargar directamente en Open WebUI o Jan para prototipado rapido de asistentes conversacionales.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece cuatro niveles K-Quant mas un repo separado de iQuants, util para medir el compromiso entre calidad y VRAM en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero la model card no presenta tablas con metricas (MMLU, HumanEval, GSM8K u otras) ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB en Q8_0, 3,5 GB en Q6_K, 3,0 GB en Q5_K_M y 2,5 GB en Q4_K_M, mas overhead de contexto KV (que crece de forma significativa con ventanas cercanas a 512K tokens).
- GPU recomendadas: RTX 4090, RTX 3090 o RTX 4070 para cuantizaciones Q4_K_M a Q8_0 con contexto moderado; A100 o H100 si se necesita explotar la ventana completa de 524.288 tokens.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o mas para cuantizaciones Q4_K_M y Q5_K_M con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card); el repo tambien declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF (este) | 4,17B | 524.288 | Apache 2.0 | GGUF | Cuantizaciones K-Quant e iQuants; chat + tool calling |
| Nanbeige4.2-3B | no disponible | no disponible | no disponible | no disponible | Lineage directo del modelo base |
| Nanbeige4.3-3B (original) | 4,17B | 524.288 | Apache 2.0 | safetensors (formato no confirmado) | Modelo base sin cuantizar |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Solo soporta ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad en tareas factuales.
- La ventana de 524.288 tokens exige memoria KV considerable; en GPU de consumo habra que reducir el contexto efectivo.
- El modelo no es multimodal: la plantilla rechaza explicitamente entradas de imagen, video y audio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base no documenta restricciones adicionales; conviene verificar la model card original de Nanbeige.
- Las cuantizaciones Q4_K_M y Q6_K pueden degradar la calidad en tareas de razonamiento o codigo; no hay evaluaciones publicadas del impacto de la cuantizacion.
- El repositorio tiene un volumen de 14,4 GB y solo 910 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es limitada.
- Los parametros de muestreo recomendados (temperature 0,6, top_p 0,95, top_k 20) provienen de `generation_config.json` del modelo base; desviarse puede afectar la estabilidad de las respuestas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Lineage anterior: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Repositorio iQuants: https://huggingface.co/ggufvault/Nanbeige4.3-3B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

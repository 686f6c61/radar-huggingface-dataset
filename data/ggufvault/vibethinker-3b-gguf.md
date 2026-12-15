# ggufvault/VibeThinker-3B-GGUF

## Resumen

VibeThinker-3B-GGUF es la version cuantizada en formato GGUF del modelo WeiboAI/VibeThinker-3B, un modelo de lenguaje de 3.085.938.688 parametros (3,09B) orientado a razonamiento matematico, generacion de codigo e instruction-following. Lo publica el usuario ggufvault, que actua como cuantizador, no como autor del modelo original. La arquitectura subyacente es Qwen2ForCausalLM y la linea de ascendencia declarada por el autor es Qwen/Qwen2.5-Coder-3B, lo que situa al modelo en la familia Qwen2 con una ventana de contexto maxima de 131.072 tokens.

El modelo resuelve el problema de desplegar un modelo de razonamiento pequeno en hardware local sin GPU de datacenter: al estar en GGUF con cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), es ejecutable en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Su relevancia practica radica en la combinacion de tamano reducido (3,09B), contexto largo de 128K y soporte explicito de tool calling mediante plantilla ChatML con etiquetas XML de llamada a herramientas.

La licencia es MIT, lo que permite uso comercial sin restricciones de atribucion mas alla de la propia licencia. El repositorio ocupa 10,2 GB e incluye unicamente archivos cuantizados; el modelo base original se distribuye por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (generado con llama.cpp) |
| Plantilla de chat | ChatML (2.426 caracteres, compatible con --jinja) |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Modelo base | WeiboAI/VibeThinker-3B |
| Linea de ascendencia | Qwen/Qwen2.5-Coder-3B |
| Tamano del repositorio | 10,2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es Qwen2ForCausalLM, un transformer decoder-only con atencion por ventana deslizante y RoPE, la misma familia empleada por Qwen2.5-Coder-3B. El modelo tiene 3,09B de parametros totales y no emplea mezcla de expertos, por lo que todos los parametros participan en cada paso de inferencia. La ventana de contexto declarada alcanza 131.072 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original; esos datos no aparecen en la informacion proporcionada. Lo que si se documenta es el corpus de calibracion empleado para la cuantizacion: bartowski_v6, una mezcla hibrida de chat, tool calling, codigo y chain-of-thought compuesta por el fichero calibration_datav5.txt de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta calibracion estratificada busca preservar calidad en conversacion multi-turno, llamadas a funciones, matematicas razonadas y fragmentos de codigo tras la cuantizacion.

La innovacion tecnica destacable de este repositorio no esta en el modelo sino en el proceso de cuantizacion: conversion estatica K-quant mediante llama.cpp con plantilla Jinja2 embebida en el campo tokenizer.chat_template del GGUF, lo que habilita tool calling nativo en runtimes compatibles sin necesidad de plantillas externas.

## Capacidades

- Generacion de texto conversacional en ingles con formato ChatML.
- Razonamiento matematico y resolucion de problemas tipo GSM8K, segun los tags declarados (math, reasoning).
- Generacion y edicion de codigo, heredada de la linea Qwen2.5-Coder-3B.
- Instruction-following y respuestas conversacionales multi-turno.
- Soporte de tool calling y function calling mediante etiquetas XML `<tool_call>` y `<tools>`, con respuestas de herramienta en `<tool_response>`.
- Razonamiento de tipo GPQA, segun los tags del repositorio.
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones largas.
- Capacidad de chain-of-thought implicita en el entrenamiento (el corpus de calibracion incluye CoT), aunque no se documenta un modo de pensamiento explicito con etiquetas think.

## Casos de uso

- Asistente de programacion local: el modelo puede ejecutarse en llama.cpp u Ollama en un portatil con GPU consumer y generar fragmentos de codigo, explicar funciones y proponer refactors, aprovechando su herencia de Qwen2.5-Coder-3B y su bajo requisito de VRAM.
- Agente con tool calling en pipelines internos: la plantilla ChatML embebida define el formato de llamada a funciones, por lo que el modelo puede integrarse en flujos de automatizacion que consulten APIs o bases de datos mediante function calling sin infraestructura adicional.
- Resolucion de problemas matematicos paso a paso: el entrenamiento incluye GSM8K en la calibracion y el modelo esta etiquetado para razonamiento, lo que lo hace util para tutoria automatica o generacion de explicaciones matematicas en ingles.
- Procesamiento de documentos largos: con 131.072 tokens de contexto, el modelo puede resumir, extraer informacion o responder preguntas sobre contratos, informes o codigo fuente extenso en una sola pasada.
- Chatbot de atencion al cliente en ingles: la ventana de 128K permite mantener historiales largos de conversacion multi-turno, y el formato ChatML con system prompt facilita definir la personalidad y las restricciones del asistente.
- Prototipado rapido en LM Studio o Jan: al existir cuantizaciones Q4_K_M y Q5_K_M, investigadores pueden evaluar el modelo en escritorio sin configurar entornos de servidor, comparando respuestas antes de decidir un despliegue mayor.
- Generacion de codigo en entornos con requisitos de privacidad: al ser MIT y ejecutable en local, encaja en organizaciones que no pueden enviar codigo a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio unicamente declara tags tematicos (math, code, reasoning, gpqa) y describe el corpus de calibracion, pero no incluye tablas de MMLU, HumanEval, GSM8K ni GPQA con valores numericos. Tampoco se documentan metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en Q8_0, 2,7 GB en Q6_K, 2,3 GB en Q5_K_M y 2,0 GB en Q4_K_M, calculados a partir de los 3,09B de parametros y el overhead de la ventana KV cache; el contexto de 128K incrementa sustancialmente el consumo de memoria KV.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4070 y superiores son suficientes. Para contexto completo de 128K se recomienda una GPU con 16 GB o mas (RTX 4090, A100, H100) o bien descarga en CPU con RAM abundante.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM usando Q4_K_M o Q5_K_M, y en 8 GB con Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien es compatible con endpoints tipo OpenAI segun el tag endpoints_compatible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VibeThinker-3B-GGUF | 3,09B | 131.072 | MIT | GGUF | Cuantizado por ggufvault, base WeiboAI/VibeThinker-3B |
| WeiboAI/VibeThinker-3B | 3,09B | 131.072 | MIT | safetensors (presumible) | Modelo original sin cuantizar |
| Qwen/Qwen2.5-Coder-3B | 3,09B | 32.768 | Apache 2.0 | safetensors, GGUF | Linea de ascendencia declarada; orientado a codigo |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache 2.0 | safetensors, GGUF | Alternativa generalista de la misma familia |

La comparativa se limita a datos estructurales, ya que no hay resultados de benchmarks publicados para VibeThinker-3B en la informacion disponible. Frente a Qwen2.5-Coder-3B, el contexto declarado es cuatro veces mayor (131.072 frente a 32.768) y la licencia es MIT en lugar de Apache 2.0. No se dispone de datos para comparar rendimiento real.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo language del repositorio; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion inherente a modelos de 3B de parametros, especialmente en tareas de conocimiento factual y matematicas complejas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del proceso de cuantizacion.
- Los benchmarks declarados en los tags (gpqa, math, code) no estan respaldados por resultados numericos publicados en la model card.
- El contexto de 131.072 tokens es el maximo declarado; el rendimiento efectivo en contextos muy largos no esta documentado y puede degradarse.
- Aunque la licencia MIT permite uso comercial, el modelo base hereda posiblemente restricciones de Qwen2.5-Coder-3B (Apache 2.0); conviene verificar la cadena de licencias antes de produccion.
- El modelo esta orientado a texto; no se declaran capacidades de vision, audio ni multimodalidad.
- No se documenta soporte de modo de pensamiento explicito con etiquetas think; el razonamiento es implicito.
- La cuantizacion Q4_K_M puede introducir perdida de precision en tareas de razonamiento matematico; se recomienda Q6_K o Q8_0 si la VRAM lo permite.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VibeThinker-3B-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-3B
- Variante iMatrix iQuant: https://huggingface.co/ggufvault/VibeThinker-3B-i1-GGUF
- Linea de ascendencia: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibracion OpenHermes-2.5: https://huggingface.co/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/openai/gsm8k
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/iamtarun/python_code_instructions_18k_alpaca

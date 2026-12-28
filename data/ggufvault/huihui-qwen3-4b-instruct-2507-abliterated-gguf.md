# ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF

## Resumen

Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF es la version cuantizada en formato GGUF del modelo huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated, un derivado "abliterated" (con las direcciones de rechazo suprimidas) del Qwen3-4B-Instruct-2507 de Alibaba Qwen. La cuantizacion la publica el usuario ggufvault el 22 de diciembre de 2026 y ofrece ficheros Q6_K, Q5_K_M y Q4_K_M generados con llama.cpp.

El modelo cuenta con 4.022.468.096 parametros (~4,02B), arquitectura Qwen3ForCausalLM y una ventana de contexto maxima anunciada de 262.144 tokens. Su proposito es ofrecer un asistente conversacional de 4B en local, sin censura de rechazo, compatible con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Su relevancia radica en combinar un tamano modesto (apto para GPU de consumo) con el rendimiento del Qwen3-4B-Instruct-2507 y la variante sin alineacion de seguridad, algo demandado en investigacion, generacion creativa sin filtros y despliegues privados. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | no disponibles en los metadatos |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien Transformers en el repo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3ForCausalLM, un transformer causal denso del linaje Qwen/Qwen3-4B-Instruct-2507, sobre el que huihui-ai aplica la tecnica de abliteracion para eliminar las direcciones de activacion asociadas al rechazo. La model card no detalla los datos de entrenamiento originales ni el proceso de alineacion del modelo base Qwen3, por lo que no hay informacion sobre el numero de tokens, composicion del dataset ni tecnicas de RLHF/DPO.

La cuantizacion la realiza ggufvault mediante conversion K-Quant estatica con llama.cpp. El corpus de calibracion es "GGUFVault v6 Hybrid", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el fin de cubrir chat multiturno, tool calling, razonamiento matematico y codigo. El modelo se distribuye con plantilla ChatML de Qwen (compatible con `--jinja`) y los valores de muestreo por defecto son `temperature=0.7`, `top_p=0.8`, `top_k=20`.

## Capacidades

- Generacion de texto conversacional multiturno con formato ChatML.
- Razonamiento y matematicas: el Qwen3-4B-Instruct-2507 base obtiene resultados notables en AIME25, HMMT25 y ZebraLogic (ver tabla de benchmarks).
- Generacion de codigo en multiples lenguajes (MultiPL-E, LiveCodeBench v6).
- Tool calling / function calling: plantilla Jinja con soporte de etiquetas `tools` y `<tool_call>`.
- Capacidades de agente y razonamiento en varios pasos (BFCL-v3, TAU1/TAU2).
- Modo "thinking-ready" segun la plantilla de chat (etiquetas think de Qwen), heredado del linaje Qwen3.
- Sin restricciones de rechazo (abliterated/uncensored), lo que reduce negativas a peticiones sensibles.

## Casos de uso

- Asistente conversacional local sin filtros: desplegable en Ollama o LM Studio con Q4_K_M, ideal para entornos de investigacion o escritura creativa donde se requiere baja tasa de rechazo.
- Generacion de codigo en entornos privados: soporta tool calling y plantilla Compatible con pipelines locales; el tamano 4B permite ejecutarlo en una RTX 3060 o superior.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumen y extraccion sobre textos extensos en una sola pasada (con cuantizacion Q4 y memoria disponible).
- Agentes y automatizacion de tareas: las capacidades de function calling y BFCL-v3 habilitan construccion de agentes sencillos que invocan APIs locales.
- Analisis de codigo y scripting de datos: util como asistente para generacion y refactorizacion de scripts Python, con la ventaja de ejecucion sin enviar datos a servidores externos.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin capa de rechazo como linea base comparativa.
- Prototipado rapido de chatbots: integrable con Open WebUI y Jan, con latencia baja en hardwares modestos.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base Qwen/Qwen3-4B-Instruct-2507 (pre-cuantizacion y pre-abliteracion) copiados en la model card; no se han publicado mediciones especificas de la variante abliterated.

| Benchmark | Qwen3-4B-Instruct-2507 | Qwen3-4B Non-Thinking | Qwen3-30B-A3B Non-Thinking | GPT-4.1-nano |
|---|---|---|---|---|
| MMLU-Pro | **69.6** | 58.0 | 69.1 | 62.8 |
| MMLU-Redux | **84.2** | 77.3 | 84.1 | 80.2 |
| GPQA | **62.0** | 41.7 | 54.8 | 50.3 |
| SuperGPQA | **42.8** | 32.0 | 42.2 | 32.2 |
| AIME25 | **47.4** | 19.1 | 21.6 | 22.7 |
| HMMT25 | **31.0** | 12.1 | 12.0 | 9.7 |
| ZebraLogic | **80.2** | 35.2 | 33.2 | 14.8 |
| LiveBench 20241125 | **63.0** | 48.4 | 59.4 | 41.5 |
| LiveCodeBench v6 | **35.1** | 26.4 | 29.0 | 31.5 |
| MultiPL-E | **76.8** | 66.6 | 74.6 | 76.3 |
| IFEval | 83.4 | 81.2 | **83.7** | 74.5 |
| Arena-Hard v2 | **43.4** | 9.5 | 24.8 | 15.9 |
| BFCL-v3 | **61.9** | 57.6 | 58.6 | 53.0 |
| TAU1-Retail | **48.7** | 24.3 | 38.3 | 23.5 |
| TAU1-Airline | **32.0** | 16.0 | 18.0 | 14.0 |

## Requisitos de hardware

- VRAM estimada (pesos): ~4 GB en Q4_K_M, ~4,7 GB en Q5_K_M y ~5,5 GB en Q6_K, mas overhead de contexto KV (que crece con la ventana; a 256K el KV cache puede requerir decenas de GB si no se usa atencion eficiente/offloading).
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB VRAM (RTX 3060, RTX 4060, RTX 4090, Apple Silicon M1/M2/M3 con 8-16 GB unificados).
- GPU recomendadas: RTX 3060/4060 para Q4_K_M; RTX 4070/4090 o A100/H100 si se requiere contexto muy largo o throughput alto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo tambien declara compatibilidad con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU-Pro / AIME25) | Licencia |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (upstream) | 4,02B | 256K | 69.6 / 47.4 | Apache 2.0 |
| Huihui-Qwen3-4B-Instruct-2507-abliterated (base) | 4,02B | 256K | no disponible (derivado) | Apache 2.0 |
| GPT-4.1-nano | no disponible | no disponible | 62.8 / 22.7 | propietaria |
| Qwen3-30B-A3B Non-Thinking | 30B (A3B MoE) | 256K | 69.1 / 21.6 | Apache 2.0 |

La variante abliterated comparte arquitectura y datos con Qwen3-4B-Instruct-2507; las diferencias se limitan a la supresion de rechazos, probablemente con un ligero impacto en benchmarks de alineacion, pero no se dispone de mediciones publicadas.

## Limitaciones y advertencias

- La abliteracion elimina el rechazo sistematico, lo que puede aumentar la generacion de contenido sensible, peligroso o inapropiado si no se aplica una capa externa de moderacion.
- Riesgo de alucinacion inherente a modelos de 4B; en tareas de conocimiento factual conviene contrastar respuestas.
- La cuantizacion K-Quant introduce perdida de precision (mayor en Q4_K_M), con posible degradacion leve en tareas de razonamiento complejo.
- Aunque la ventana anunciada es de 262.144 tokens, el uso efectivo de contextos tan largos suele degradarse en modelos de 4B y exige mucha memoria.
- Idiomas soportados no documentados en los metadatos; aunque Qwen3 es multilingue, el modelo cuantizado no declara lista oficial.
- La licencia Apache 2.0 permite uso comercial sin restricciones claras, pero la ausencia de alineacion de seguridad puede implicar responsabilidad legal/etica para el desplegador.
- No hay resultados de benchmarks medidos especificamente sobre la variante abliterated.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF
- Repo i1-GGUF (iQuants): https://huggingface.co/ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Modelo original Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- llama.cpp: https://github.com/ggml-org/llama.cpp

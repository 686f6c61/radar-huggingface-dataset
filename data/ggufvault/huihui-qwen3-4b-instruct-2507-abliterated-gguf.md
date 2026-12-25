# ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF

## Resumen

Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF es la version cuantizada en formato GGUF del modelo Huihui-Qwen3-4B-Instruct-2507-abliterated, un derivado "abliterated" (sin las capas de rechazo habituales) del Qwen3-4B-Instruct-2507 de Alibaba. La cuantizacion la publica el usuario ggufvault, que distribuye ficheros Q4_K_M, Q5_K_M y Q6_K generados con llama.cpp para su uso directo en Ollama, LM Studio, Jan, Open WebUI y llama.cpp.

El modelo base tiene 4.022.468.096 parametros (4,02B) con arquitectura Qwen3ForCausalLM y una ventana de contexto declarada de 262.144 tokens. La variante "abliterated" elimina los comportamientos de rechazo del modelo original, lo que la hace util para investigacion sobre alineacion, generacion creativa sin restricciones excesivas o entornos donde se necesita un asistente conversacional sin filtros. La licencia es Apache 2.0.

La relevancia actual radica en que combina un modelo pequeno (4B) con contexto muy largo, cuantizacion agresiva y soporte de tool calling, lo que permite ejecutarlo en hardware de consumo mientras se mantiene una calidad cercana a modelos mucho mayores en tareas de razonamiento y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer causal estandar con atencion por ventana deslizante y RoPE, disenado para contextos muy largos (hasta 262.144 tokens). El modelo base Qwen3-4B-Instruct-2507 fue entrenado por Alibaba con datos de instruccion y conversacion, incluyendo fases de post-entrenamiento con RLHF/DPO. La variante "abliterated" de huihui-ai aplica una tecnica de abliteration que modifica los pesos de las capas de atencion para eliminar la direccion de rechazo aprendida durante el alineamiento, manteniendo el resto de capacidades intactas.

La cuantizacion GGUF se realiza con llama.cpp mediante K-Quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) y un corpus de calibracion hibrido denominado `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool calling, codigo y chain-of-thought). El dataset de calibracion combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, lo que busca preservar el rendimiento en conversacion multi-turno, llamadas a funciones, matematicas y generacion de codigo tras la cuantizacion.

La plantilla de chat es ChatML (Qwen, thinking-ready) con tokens de parada `<|im_end|>` y `<|im_start|>`, compatible con `--jinja` en llama.cpp. Los parametros de muestreo por defecto del modelo base son `temperature=0.7`, `top_p=0.8`, `top_k=20`.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y matematicas: el modelo base obtiene 47,4 en AIME25 y 80,2 en ZebraLogic, lo que indica capacidad de chain-of-thought.
- Generacion de codigo: 35,1 en LiveCodeBench v6 y 76,8 en MultiPL-E.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` y la plantilla Jinja2 incluida en el GGUF.
- Soporte de agentes y razonamiento multi-paso: BFCL-v3 de 61,9 y TAU1-Retail de 48,7 en el modelo base.
- Capacidades multilingues: no se especifican idiomas en la informacion disponible.
- Modo "abliterated": sin capas de rechazo, lo que permite respuestas sin filtros de contenido en contextos de investigacion.
- Compatible con decodificacion especulativa y otras optimizaciones de llama.cpp.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como referencia para estudiar como la abliteration afecta a los comportamientos de rechazo y a la calidad general de las respuestas en comparacion con el Qwen3-4B-Instruct-2507 original.
- Asistente conversacional local sin filtros: para entornos de desarrollo o investigacion donde se necesita un chatbot que no rechace consultas por contenido sensible, ejecutandose en una GPU de consumo gracias a las cuantizaciones Q4_K_M y Q5_K_M.
- Generacion de codigo en pipelines de CI/CD: el modelo soporta tool calling y puede integrarse en flujos de revision de codigo o generacion de tests, con la ventaja de que el GGUF se ejecuta en llama.cpp sin dependencias de Python.
- Agentes autonomos con llamadas a funciones: la plantilla ChatML con `<tool_call>` permite construir agentes que invocan APIs externas, adecuado para prototipos de automatizacion de tareas.
- Razonamiento matematico y chain-of-thought: con 47,4 en AIME25 y 80,2 en ZebraLogic, el modelo es util para resolver problemas de logica y matematicas en entornos educativos o de investigacion.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite analizar contratos, articulos o codebases completos en una sola pasada, aunque con las limitaciones de un modelo de 4B.
- Despliegue en edge computing: al caber en GPUs de 8-16 GB con cuantizacion Q4_K_M, es viable en portatiles y mini-PCs para asistentes locales sin conexion.

## Benchmarks y rendimiento

Los datos corresponden al modelo base Qwen3-4B-Instruct-2507 (pre-cuantizacion), copiados de la model card del autor:

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2* | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |
| TAU1-Airline | 14,0 | 18,0 | 16,0 | 32,0 |
| TAU2-Retail | - | 31,6 | 28,1 | 40,4 |

No se han publicado resultados de benchmarks especificos para la version cuantizada GGUF ni para la variante abliterated en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (4,02B parametros):
  - Q8_0: ~4,5-5 GB
  - Q6_K: ~3,5-4 GB
  - Q5_K_M: ~3-3,5 GB
  - Q4_K_M: ~2,5-3 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100. Cualquier GPU con 6 GB o mas puede ejecutar Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores. En GPUs de 8 GB funciona con Q4_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, vLLM (via conversion a safetensors), TGI (no verificado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En una RTX 4090 con Q4_K_M se espera un throughput de decenas de tokens por segundo, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF | 4,02B | 262.144 | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | 262.144 | Apache 2.0 | safetensors en HF |
| Llama-3.2-3B-Instruct | 3,2B | 128.000 | Llama 3.2 Community | safetensors y GGUF |
| Gemma-2-2B-it | 2,6B | 8.192 | Gemma Terms | safetensors y GGUF |
| Phi-3.5-mini-instruct | 3,8B | 128.000 | MIT | safetensors y GGUF |

El modelo abliterated mantiene el contexto de 262.144 tokens, muy superior al de Gemma-2-2B (8.192) y comparable al de Llama-3.2-3B y Phi-3.5-mini. La licencia Apache 2.0 es mas permisiva que la de Llama 3.2 y Gemma. La principal diferencia frente al Qwen3-4B-Instruct-2507 original es la eliminacion de los filtros de rechazo, a costa de posibles degradaciones en tareas de alineacion y seguridad.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que puede producir respuestas inapropiadas o daninas en produccion; no se recomienda su uso en aplicaciones orientadas al publico sin una capa de moderacion adicional.
- Riesgo de alucinacion presente, como en cualquier modelo de 4B; el contexto largo no garantiza precision en la recuperacion de informacion.
- La cuantizacion Q4_K_M y Q5_K_M introduce perdida de precision respecto al modelo en safetensors; los benchmarks mostrados son del modelo base sin cuantizar.
- No se especifican los idiomas soportados en la informacion disponible; el modelo base Qwen3 tiene buen soporte multilingue, pero no hay datos confirmados para esta variante.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El repositorio tiene 730 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.
- No hay informacion sobre el proceso de abliteration especifico (que capas se modificaron, con que metodo) en la model card proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Modelo original Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio i1-GGUF (cuantizaciones IQ): https://huggingface.co/ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault

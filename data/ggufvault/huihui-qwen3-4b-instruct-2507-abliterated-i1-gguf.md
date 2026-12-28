# ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF

## Resumen

Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF es una version cuantizada en formato GGUF del modelo Huihui-Qwen3-4B-Instruct-2507-abliterated, publicado por ggufvault. El modelo base es una variante "abliterated" (sin censura) del Qwen3-4B-Instruct-2507 de Alibaba Qwen, que elimina las direcciones de rechazo del modelo original manteniendo buena parte de sus capacidades. Con 4.022 millones de parametros, arquitectura Qwen3ForCausalLM y una ventana de contexto de 262.144 tokens, es un modelo compacto pero de contexto muy amplio.

Este repositorio concreto ofrece cuantizaciones no lineales de tipo IQ (IQ4_XS) generadas con llama.cpp e imatrix, optimizadas mediante el corpus de calibracion bartowski_v6. El resultado es un paquete de aproximadamente 2,4 GB listo para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, pensado para despliegues locales en hardware modesto. Su relevancia actual radica en la combinacion de rasgos: modelo de 4B con 256K de contexto, orientado a conversacion, con soporte de tool calling y sin las restricciones de rechazo tipicas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_XS (esta edicion, con Q8_0 en tensores de salida y embeddings); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio hermano |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en transformers con pesos originales) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: un transformer decoder-only denso de 4.022 millones de parametros con plantilla de chat ChatML (compatible con "thinking-ready", es decir, admite etiquetas think del linaje Qwen3). Esta variante GGUF ha sido cuantizada con llama.cpp mediante el metodo imatrix/non-linear IQ, con proteccion Q8_0 en tensores de salida y embeddings para preservar calidad numerica. No se dispone de informacion detallada sobre los datos de entrenamiento del modelo base ni del proceso de abliteration mas alla de lo indicado en la model card.

El proceso de calibracion de la cuantizacion uso el corpus bartowski_v6, una mezcla hibrida de chat, tool calling, codigo y chain-of-thought, compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esto sugiere que la cuantizacion esta optimizada para conversacion multi-turno, uso de herramientas, razonamiento matematico y generacion de codigo.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento en matematicas y logica, con soporte de chain-of-thought (y etiquetas think del linaje Qwen3).
- Generacion de codigo en multiples lenguajes y comprension de codigo.
- Tool calling / function calling mediante formato XML con etiquetas tool_call segun plantilla ChatML de Qwen.
- Razonamiento de agentes en multiples pasos, con soporte de BFCL-v3 y TAU (modo non-thinking).
- Variante "abliterated": se elimina el sesgo de rechazo despues del entrenamiento de alineamiento, permitiendo contenido que el modelo original rechazaria.
- Compatible con flujo de plantilla Jinja2 nativa de llama.cpp (--jinja) y plantilla ChatML embebida en el GGUF.
- Sin capacidades de vision ni audio declaradas.

## Casos de uso

- Asistente conversacional local con prompts extensos: gracias a los 262.144 tokens de contexto, se pueden incluir documentos largos (informes, manuales tecnicos, toda una base de codigo) en una sola interaccion sin truncar.
- Automatizacion de tareas con tool calling: el formato ChatML con etiquetas tool_call permite conectar el modelo a funciones locales (APIs, busqueda, bases de datos) en flujos de agente.
- Generacion de codigo en pipelines de CI/CD: su tamano (4B, IQ4_XS ~2,4 GB) permite ejecutarlo en estaciones de trabajo modestas, y su calibracion incluyo instrucciones de codigo Python.
- Analisis de informes legales o tecnicos extensos: la ventana de 256K aplica cuando se usa con runtime llama.cpp actualizado, permitiendo resumir o extraer informacion de partes extensas sin fragmentar.
- Experimentacion con modelos sin filtro de rechazo: para investigacion sobre alineamiento, red-teaming o generacion creativa donde el modelo censurado resulta limitante, siempre en cumplimiento de la licencia y de las politicas aplicables.
- Despliegue en escritorio con LM Studio, Ollama o Jan: el repositorio incluye las etiquetas de integracion y plantillas utilizadas por estos clientes, permitiendo arrancar con un simple pull/import y sin servidor.
- Procesamiento de datos por lotes en local: al ser un modelo pequeno con 4B y cuantizacion IQ4_XS, se puede ejecutar en CPUs con AVX2 o GPUs consumer para clasificar, resumir o etiquetar datasets.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo upstream Qwen3-4B-Instruct-2507 (antes de abliteration y cuantizacion) y se reproducen a continuacion con fines comparativos. No hay benchmarks especificos del modelo abliterated ni de la cuantizacion IQ4_XS.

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
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |
| TAU1-Airline | 14,0 | 18,0 | 16,0 | 32,0 |
| TAU2-Retail | — | 31,6 | 28,1 | 40,4 |

Advertencia: la abliteration puede degradar ligeramente los resultados en benchmarks de alineamiento y conocimiento; no hay mediciones publicadas para esta variante concreta.

## Requisitos de hardware

- VRAM estimada para inferencia con IQ4_XS: aproximadamente 2,4 GB de pesos mas overhead (KV cache), por lo que ~3 GB en contexto corto y mas para contextos largos.
- Cabe sobradamente en GPUs consumer: RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070, RTX 4090 y similares; tambien en Mac con Apple Silicon a partir de 8 GB de RAM unificada.
- En CPU: funcional con AVX2/AVX-512, aunque la velocidad sera menor; apto para estaciones sin GPU para tareas no interactivas.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. La model card indica compatibilidad con todos ellos, con plantilla Jinja2 nativa (--jinja).
- Contexto: aunque el modelo admite hasta 262.144 tokens, el KV cache para contextos largos requiere GPU con VRAM adicional significativa; para uso local tipico, es recomendable limitar a 8K–32K salvo que se disponga de VRAM suficiente.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Si se requiere mayor calidad numerica que IQ4_XS, usar el repo hermano con Q5_K_M o Q6_K (~3,2–3,7 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF (este) | 4,02B | 262.144 | Apache 2.0 | GGUF en HF | Variante sin censura cuantizada en IQ4_XS; calibracion bartowski_v6 |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | 262.144 | Apache 2.0 | Pesos en HF (transformers) | Modelo original alineado; no acepta prompts rechazados |
| Qwen/Qwen3-4B-Instruct-2507 (GGUF) | 4,02B | 262.144 | Apache 2.0 | GGUF en HF | Cuantizaciones estandar Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Modelos 4B tipo Llama 3.2 3B o Phi-4-mini | ~3–4B | 128K o menor | licencias por modelo | HF | Capacidades comparables; ninguno incorpora abliteration |

## Limitaciones y advertencias

- Al ser una variante abliterated, es mas probable que genere contenido sensible o inapropiado que el modelo original; los sistemas en produccion deben incorporar moderacion y politicas de uso.
- Puede haber degradacion en benchmarks de alineamiento y conocimiento respecto al Qwen3-4B-Instruct-2507 original; los datos de la tabla de benchmarks pertenecen al upstream, no a esta variante.
- La cuantizacion IQ4_XS implica perdida adicional de precision respecto a los pesos originales; para tareas muy sensibles, usar Q6_K o Q8_0.
- Riesgo de alucinacion inherente a modelos de 4B; en especial con contextos muy largos (hasta 256K), la atencion efectiva puede degradarse lejos del inicio del contexto.
- Idiomas soportados no declarados en la informacion disponible; depende del modelo base Qwen3, que es multilingue, pero no hay confirmacion explicita.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir las normas aplicables al contenido generado; el propsito "uncensored" no exime de responsabilidad.
- El identificador "i1" y la calibracion con imatrix indican una cuantizacion no lineal; es menos compatible con runtimes antiguos, pero funciona con llama.cpp reciente, Ollama y LM Studio actuales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Modelo upstream Qwen: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio hermano con Q8_0/Q6_K/Q5_K_M/Q4_K_M: https://huggingface.co/ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF
- Organizacion ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

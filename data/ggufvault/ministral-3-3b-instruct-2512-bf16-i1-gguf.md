# ggufvault/Ministral-3-3B-Instruct-2512-BF16-i1-GGUF

## Resumen

Ministral-3-3B-Instruct-2512-BF16-i1-GGUF es un repositorio de cuantizaciones GGUF publicadas por ggufvault sobre el modelo instruct mistralai/Ministral-3-3B-Instruct-2512-BF16, un modelo de lenguaje de 3.429.006.336 parámetros (etiquetado como 3.85B en la model card) desarrollado por Mistral AI. El repositorio no contiene el modelo original, sino versiones cuantizadas en formatos no lineales IQ4_NL, IQ4_XS e IQ3_M generadas con llama.cpp mediante calibración imatrix, pensadas para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que permite ejecutar un modelo instruct de Mistral AI en hardware de consumo con requisitos de memoria muy reducidos, manteniendo la plantilla de chat Mistral (con soporte de tool calling y etiquetas think) y la licencia Apache 2.0. La arquitectura declarada es Mistral3ForConditionalGeneration, con soporte multilingüe para ocho idiomas (en, fr, es, de, it, pt, nl, zh).

Al tratarse de una cuantización derivada, las capacidades y el rendimiento dependen del modelo base; la model card de este repositorio no publica resultados de benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer denso, familia Mistral 3) |
| Parametros totales | 3.429.006.336 (3,43B; la model card indica 3.85B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con imatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo base en BF16; este repo contiene GGUF cuantizados) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Mistral3ForConditionalGeneration, un transformer denso de la familia Mistral 3. La model card del repositorio cuantizado no detalla la composición del dataset de preentrenamiento ni si hubo fases de RLHF o DPO; únicamente se indica que el modelo base es mistralai/Ministral-3-3B-Instruct-2512-BF16, derivado de mistralai/Ministral-3-3B-Base-2512.

La innovación técnica de este repositorio es el proceso de cuantización: se usan cuantizaciones no lineales IQ* con protección de tensores de salida y embeddings en Q8_0, bajo un perfil denominado sota_protect. La calibración se realizó con el corpus bartowski_v6 (GGUFVault v6 Hybrid, combinación de chat, herramientas, código y cadena de pensamiento), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El objetivo declarado es preservar calidad en conversación multi-turno, function calling, matemáticas y código.

## Capacidades

- Generación de texto conversacional en ocho idiomas (inglés, francés, español, alemán, italiano, portugués, neerlandés y chino).
- Soporte de tool calling y function calling mediante la plantilla de chat Mistral, con etiquetas AVAILABLE_TOOLS y TOOL_CALLS.
- Plantilla de chat Jinja2 embebida en el GGUF (tokenizer.chat_template) con mensaje de sistema por defecto que incluye fecha actual y directrices de uso de herramientas.
- Modo de razonamiento mediante etiquetas think, según la model card.
- Uso como asistente conversacional con system prompt configurable.
- Compatibilidad con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI) y con vLLM mediante mistral-common.
- Capacidad de visión: no confirmada en la información proporcionada (la arquitectura Mistral3ForConditionalGeneration sugiere soporte multimodal en el modelo base, pero la model card de esta cuantización no lo detalla).

## Casos de uso

- Asistente local en estación de trabajo: ejecutar el modelo cuantizado en IQ4_XS con llama.cpp u Ollama para tener un asistente conversacional privado sin conexión, aprovechando la plantilla Mistral y el system prompt con fecha dinámica.
- Atención al cliente automatizada en entornos con recursos limitados: desplegar en IQ4_NL sobre una GPU de consumo para gestionar conversaciones multi-turno en español, francés o inglés con tool calling para consultar APIs internas.
- Generación de código asistida en IDE: integrar el GGUF en LM Studio o Jan como backend local para autocompletado y explicación de código, aprovechando la calibración con python_code_instructions_18k_alpaca.
- Automatización de agentes con function calling: usar la plantilla con AVAILABLE_TOOLS y TOOL_CALLS para construir agentes que invoquen herramientas externas en flujos de múltiples pasos, con el modelo en IQ4_XS para minimizar VRAM.
- Razonamiento matemático en entornos educativos o de prototipado: emplear el modo think y la calibración con gsm8k para resolver problemas aritméticos paso a paso en local.
- Despliegue en dispositivos edge o portátiles sin GPU dedicada: la variante IQ3_M reduce el peso a un rango manejable por CPU con llama.cpp, adecuada para demos y pruebas de concepto.
- Evaluación comparativa de cuantizaciones: usar este repositorio junto al de K-quants estándar (ggufvault/Ministral-3-3B-Instruct-2512-BF16-GGUF) para medir el impacto de IQ4_NL, IQ4_XS e IQ3_M frente a Q4_K_M en tareas de chat y código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes; solo describe el corpus de calibración empleado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa basada en el tamaño de parámetros (3,43B), las cuantizaciones IQ4_NL e IQ4_XS suelen ocupar del orden de 2 a 2,5 GB de pesos, e IQ3_M alrededor de 1,5 a 2 GB; el repositorio completo ocupa 6,1 GB porque incluye varios ficheros.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo es apto para GPU de consumo con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) y para GPU de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM usando IQ4_XS o IQ3_M; también en CPU vía llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (con mistral-common). El repositorio incluye la plantilla Jinja2 lista para --jinja.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512-BF16-i1-GGUF (este) | 3,43B | No disponible | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantización imatrix de ggufvault; 8 idiomas; tool calling |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | 3,43B | No disponible | Apache 2.0 | BF16 (safetensors) | Modelo base oficial de Mistral AI; mayor precisión, mayor huella de memoria |
| ggufvault/Ministral-3-3B-Instruct-2512-BF16-GGUF | 3,43B | No disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizaciones K-quants estándar del mismo autor; alternativa a las IQ* |
| mistralai/Ministral-3-3B-Base-2512 | 3,43B | No disponible | Apache 2.0 | safetensors | Modelo base sin ajuste instruct; no apto para chat directo |

## Limitaciones y advertencias

- Al ser una cuantización IQ3_M o IQ4_XS, puede producirse degradación de calidad frente al modelo BF16 original, especialmente en tareas de razonamiento matemático y código; el autor no publica métricas de pérdida de calidad.
- Riesgo de alucinación inherente a modelos de 3B parámetros; el system prompt por defecto instruye a usar herramientas cuando falte información, pero no elimina el riesgo.
- La model card indica que la base de conocimiento del modelo se actualizó el 2023-10-01, por lo que la información factual reciente puede ser incorrecta.
- La longitud de contexto no está documentada en la información proporcionada; conviene verificarla en la model card del modelo base antes de usarlo en producción con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir también las condiciones del modelo base de Mistral AI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación de las cuantizaciones.
- El tamaño del repositorio (6,1 GB) incluye varios ficheros de cuantización; descargar solo el fichero deseado para evitar consumo innecesario de disco.
- La plantilla de chat incluye lógica de fechas y un system prompt por defecto extenso; si se usa con runtimes que no soportan Jinja2 (--jinja), el comportamiento puede diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-BF16-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Modelo base preentrenado: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repositorio de cuantizaciones K-quants del mismo autor: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-BF16-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

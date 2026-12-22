# ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-i1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF en formato i1 (iMatrix) del modelo DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning, un ajuste fino de Llama 3.3 8B Instruct orientado a razonamiento con modo thinking y sin filtros de censura (variante abliterated). Lo publica el usuario ggufvault, que distribuye los pesos ya convertidos a GGUF para su uso directo en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de conversión manual.

El modelo conserva la arquitectura LlamaForCausalLM de 8.030.261.312 parámetros (8,03B) con una ventana de contexto de 131.072 tokens y plantilla de chat de Llama 3. La cuantización emplea el método i1 con protección de tensores de salida y embeddings en Q8_0 (perfil sota_protect, corpus de calibración bartowski_v6 con mezcla de chat, tool calling, código y chain-of-thought). Se publica bajo licencia Apache 2.0 con soporte declarado para inglés, francés, alemán, español, italiano, portugués, chino y japonés.

Es relevante ahora porque permite ejecutar localmente un modelo de razonamiento de 8B con contexto de 128K en hardware de consumo, con cuantizaciones IQ4_NL e IQ4_XS que reducen el peso a aproximadamente 4-5 GB, y sin las restricciones de alineación del modelo original. La contrapartida es que se trata de un modelo derivado, no oficial de Meta, con riesgos de alucinación y sesgos propios de un ajuste fino sobre un dataset sintético de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | GGUF i1 (iMatrix): IQ4_NL, IQ4_XS; tensor protection Q8_0 en output/embeddings |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors en el repositorio DavidAU |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo Llama con 8,03B parámetros, derivado de la familia Llama 3.3 8B Instruct (lineage: allura-forge/Llama-3.3-8B-Instruct) y ajustado por DavidAU. La versión original incorpora modo thinking (etiquetas think) para razonamiento de cadena de pensamiento, y ha sido sometida a un proceso de abliteration que elimina parcialmente las direcciones de rechazo del modelo, de ahí las etiquetas heretic, uncensored y abliterated. El dataset de ajuste declarado es TeichAI/claude-4.5-opus-high-reasoning-250x, un conjunto sintético de razonamiento de alta calidad.

Esta versión concreta de ggufvault no reentrena el modelo: aplica cuantización i1 con iMatrix sobre el modelo base. El corpus de calibración (bartowski_v6, GGUFVault v6 Hybrid) combina Bartowski calibration_datav5.txt con OpenHermes-2.5, gsm8k y python_code_instructions_18k_alpaca, buscando una mezcla estratificada de chat multi-turno, tool calling, matemáticas con chain-of-thought y código. La cuantización protege tensores de salida y embeddings en Q8_0 para mitigar la degradación típica de las cuantizaciones no lineales IQ* en capas sensibles. La plantilla de chat es la de Llama 3 (4.713 caracteres, compatible con --jinja) y los valores por defecto de muestreo del modelo fuente son temperature=0.6 y top_p=0.9.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla Llama 3 y tokens de parada `<|eot_id|>` y `<|eom_id|>`.
- Modo thinking: razonamiento explícito mediante etiquetas think antes de la respuesta final.
- Razonamiento matemático y de cadena de pensamiento, reforzado por el dataset de ajuste y el corpus de calibración con gsm8k.
- Generación de código, con instrucciones de Python incluidas en la calibración.
- Tool calling / function calling mediante el formato de entorno ipython de Llama 3 (bloques JSON con name y parameters).
- Escritura creativa: el modelo está etiquetado como creative y creative writing, y la abliteration reduce los rechazos en prompts creativos o sensibles.
- Multilingüe declarado en 8 idiomas (en, fr, de, es, it, pt, zh, ja), aunque el entrenamiento principal es en inglés.
- Ventana de contexto de 128K tokens para documentos largos y conversaciones extensas.
- Sin filtros de censura (uncensored/abliterated): menor tasa de rechazos, con las implicaciones de seguridad que ello conlleva.

## Casos de uso

- Asistente local de razonamiento en estación de trabajo: desplegado con Ollama o llama.cpp en una GPU de consumo, el modelo resuelve problemas de lógica y matemáticas mostrando su cadena de pensamiento antes de la respuesta, útil para depuración de prompts y prototipado sin coste de API.
- Generación de código en pipelines internos: con tool calling en formato Llama 3 y contexto de 128K, puede recibir varios ficheros de un repositorio y proponer parches o tests, integrándose en scripts de CI mediante la API de llama.cpp.
- Escritura creativa sin restricciones: la variante abliterated reduce los rechazos en narrativa, guiones y contenido sensible, lo que la hace adecuada para proyectos editoriales que requieren libertad de tono, siempre con revisión humana.
- Procesamiento de documentos largos: la ventana de 128K permite resumir contratos, informes o transcripciones completas en una sola pasada en local, sin enviar datos a terceros.
- Atención al cliente interna o chatbots de dominio: conversaciones multi-turno con system prompt extenso y contexto largo, ejecutables en LM Studio o Open WebUI para equipos que no pueden usar servicios en la nube.
- Evaluación de técnicas de cuantización: el repositorio sirve como banco de pruebas para comparar IQ4_NL frente a IQ4_XS y frente a los K-quants estándar (Q4_K_M, Q5_K_M) en tareas de razonamiento y código.
- Investigación sobre abliteration y seguridad: útil para estudiar cómo afecta la eliminación de direcciones de rechazo a la calidad del razonamiento y a la tasa de alucinación en modelos de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio remite a las cifras del modelo base (DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning) mediante una imagen, sin tablas numéricas de MMLU, HumanEval o GSM8K en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB con IQ4_XS o IQ4_NL para los pesos, más overhead de contexto KV; con 128K de contexto el KV cache puede añadir varios GB según la GPU y la implementación (con Flash Attention y KV cache cuantizado se reduce notablemente).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para uso local cómodo; A100, H100 o L40S para serving con contexto largo y concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más usando IQ4_NL/IQ4_XS; con 6 GB es posible con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también es posible usar el modelo base en safetensors con transformers y vLLM o TGI si se dispone de más VRAM.
- Latencia y throughput estimados: no disponible en la información proporcionada. Como referencia general de un 8B en IQ4 en RTX 4090 se esperan decenas de tokens por segundo, pero no hay cifras publicadas para este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (ggufvault i1-GGUF) | 8,03B | 128K | Apache 2.0 | GGUF en HF | Variante uncensored con modo thinking, cuantización i1 |
| Llama 3.1 8B Instruct (Meta) | 8,03B | 128K | Llama 3.1 Community License | Pesos oficiales en HF | Modelo oficial alineado, sin modo thinking nativo |
| Qwen2.5 7B Instruct | 7,6B | 128K | Apache 2.0 | Pesos oficiales en HF | Buen rendimiento en código y matemáticas, multilingüe amplio |
| Mistral 7B Instruct v0.3 | 7,2B | 32K | Apache 2.0 | Pesos oficiales en HF | Contexto menor, sin modo thinking |

La comparativa se basa en características conocidas de los modelos; no hay datos de benchmarks del modelo evaluado en la información disponible para comparar rendimiento numérico.

## Limitaciones y advertencias

- Modelo derivado no oficial: no procede de Meta ni de Anthropic; las etiquetas Claude-4.5-Opus hacen referencia al dataset de ajuste, no a una destilación verificada del modelo de Anthropic.
- La abliteration reduce los rechazos, pero también puede degradar la coherencia en tareas sensibles y aumentar la probabilidad de contenido inapropiado; requiere filtros o moderación en producción.
- Riesgo de alucinación propio de un modelo de 8B ajustado sobre datos sintéticos de razonamiento; el modo thinking no garantiza corrección factual.
- El soporte multilingüe está declarado en 8 idiomas, pero el entrenamiento es predominantemente en inglés; la calidad en español, chino o japonés puede ser inferior.
- La cuantización IQ4_NL/IQ4_XS introduce pérdida de precisión frente al modelo en safetensors; para tareas de razonamiento exigente se recomienda Q5_K_M o Q6_K del repositorio estándar.
- El contexto de 128K es teórico: en hardware de consumo la ventana efectiva se reduce por memoria KV y la calidad puede degradarse en los extremos.
- Licencia Apache 2.0 declarada por el cuantizador, pero el modelo base hereda restricciones de la licencia de Llama 3.1/3.3 de Meta; conviene revisar la cadena de licencias antes de uso comercial.
- Repositorio con muy poca tracción (639 descargas, 0 likes) y sin benchmarks propios; la fiabilidad de la cuantización no está verificada por terceros.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-i1-GGUF
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning
- Repositorio con K-quants estándar: https://huggingface.co/ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-GGUF
- Lineage upstream: https://huggingface.co/allura-forge/Llama-3.3-8B-Instruct
- Dataset de ajuste: https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

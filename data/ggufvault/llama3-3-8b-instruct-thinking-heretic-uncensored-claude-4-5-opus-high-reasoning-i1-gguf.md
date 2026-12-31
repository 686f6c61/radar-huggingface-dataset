# ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-i1-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning, un modelo de 8.030 millones de parametros derivado de Llama 3.3 8B Instruct y ajustado con un dataset de razonamiento de alto nivel (TeichAI/claude-4.5-opus-high-reasoning-250x). El autor ggufvault publica variantes IQ4_NL e IQ4_XS generadas con llama.cpp usando calibracion iMatrix (perfil sota_protect sobre el corpus bartowski_v6), pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base combina dos modificaciones destacables: un modo de razonamiento (etiquetas think) orientado a tareas de chain-of-thought, y una tecnica de "abliteration" o "heretic" que elimina parcialmente las capas de rechazo del modelo original, dando lugar a una variante sin censura enfocada a escritura creativa y generacion libre. La ventana de contexto declarada es de 131.072 tokens, con plantilla de chat Llama 3 y soporte de tool calling segun el formato de la plantilla.

La relevancia de esta ficha radica en que permite ejecutar en hardware de consumo un modelo de 8B con contexto muy largo, cuantizado a ~4-5 bits y con soporte de razonamiento explicito, sin depender de APIs externas. La licencia declarada es Apache 2.0, aunque el modelo base tiene una genealogia poco documentada que conviene revisar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (esta repo); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo hermano |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estandar de la familia Llama 3, con 8,03B de parametros y ventana de contexto de 131.072 tokens. El modelo base fue construido por DavidAU a partir de allura-forge/Llama-3.3-8B-Instruct, con un ajuste fino sobre el dataset TeichAI/claude-4.5-opus-high-reasoning-250x (250 ejemplos de razonamiento de alto nivel) y una intervencion de tipo "abliteration" ("heretic") que modifica los pesos para reducir el comportamiento de rechazo.

Esta publicacion concreta es una cuantizacion de ese modelo base. La calibracion iMatrix de ggufvault usa el corpus bartowski_v6, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla estratificada de chat multi-turno, tool calling, matematicas con chain-of-thought y codigo. Las cuantizaciones IQ4_NL e IQ4_XS son no lineales y aplican proteccion de tensores de salida y embeddings a Q8_0. Los parametros de muestreo por defecto son temperature=0,6 y top_p=0,9.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Llama 3.
- Modo de razonamiento explicito mediante etiquetas think, orientado a chain-of-thought.
- Soporte de tool calling / function calling segun el formato de la plantilla Jinja embebida (entorno ipython y llamadas JSON con `<|eom_id|>` como terminador).
- Capacidades multilingues declaradas para ocho idiomas: ingles, frances, aleman, espanol, italiano, portugues, chino y japones.
- Escritura creativa y generacion sin censura como consecuencia del proceso de abliteration.
- Contexto largo de hasta 131.072 tokens, util para documentos extensos y conversaciones prolongadas.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Escritura creativa sin restricciones: el modelo esta orientado a narrativa, ficcion y generacion libre; la abliteration reduce los rechazos en temas sensibles, lo que resulta adecuado para autores que necesitan borradores sin filtros excesivos.
- Asistente local de razonamiento: con modo thinking y contexto de 131K tokens, puede analizar documentos largos (informes, contratos, articulos) en un portatil con GPU de gama media usando IQ4_XS.
- Generacion de codigo con tool calling: la plantilla incluye soporte de function calling, por lo que puede integrarse en pipelines locales que invoquen herramientas o ejecuten codigo en un entorno controlado.
- Chat multi-turno en Ollama/LM Studio: al estar disponible en GGUF con plantilla Jinja, se integra directamente en interfaces como Open WebUI para prototipos de asistente personal.
- Prototipado de agentes multi-paso: el modo thinking permite encadenar razonamiento antes de emitir la respuesta final, util en flujos de planificacion sencillos.
- Traduccion y generacion multilingue: con ocho idiomas declarados, sirve para tareas de traduccion informal o generacion de contenido en espanol, frances, aleman, etc., en entornos sin acceso a APIs.
- Experimentacion academica sobre abliteration: investigadores pueden comparar el comportamiento del modelo con y sin la modificacion heretic usando el mismo checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card copia del modelo base unicamente una figura grafica sin cifras numericas asociadas, por lo que no se presentan datos cuantitativos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB para IQ4_NL/IQ4_XS con overhead de contexto; el repo completo pesa 10,1 GB, pero cada archivo cuantizado individual es menor.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas de VRAM para cuantizaciones IQ4; con 8 GB se puede ampliar el contexto considerablemente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; no se menciona vLLM ni TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponible.
- Nota importante: el contexto maximo de 131.072 tokens requiere memoria KV adicional proporcional al contexto efectivo; en GPU de 8 GB conviene limitar el contexto a 8K-16K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (IQ4 GGUF) | 8,03B | 131.072 | apache-2.0 | Cuantizacion iMatrix, abliterated, thinking |
| Llama 3.1 8B Instruct | 8,03B | 131.072 | Llama 3.1 Community License | Modelo oficial de Meta, con filtros de seguridad |
| Qwen2.5 7B Instruct | 7,6B | 131.072 | Apache 2.0 | Buen rendimiento en codigo y matematicas, no abliterated |
| Mistral 7B Instruct v0.3 | 7,24B | 32.768 | Apache 2.0 | Contexto menor, sin modo thinking |
| DavidAU base (sin cuantizar) | 8,03B | 131.072 | apache-2.0 | Mismo modelo en safetensors, requiere mas VRAM |

La principal diferencia frente a Llama 3.1 oficial y Qwen2.5 es la modificacion heretic (sin censura) y el ajuste de razonamiento sobre datos de Claude 4.5 Opus. Frente a Mistral 7B, la ventaja es el contexto cuatro veces mayor y el modo thinking explicito.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Llama 3.3 y aplicar abliteration, el modelo puede reproducir sesgos del corpus original y ademas emitir contenido que el modelo oficial rechazaria; no es apto para entornos con requisitos de moderacion.
- Riesgo de alucinacion: como cualquier modelo de 8B, la tasa de alucinacion es apreciable, especialmente en tareas de razonamiento largo; el modo thinking no garantiza correccion factual.
- Limitaciones de contexto: aunque declara 131.072 tokens, el rendimiento en contextos muy largos no esta verificado con benchmarks publicos; en hardware de consumo el contexto efectivo suele limitarse por VRAM.
- Restricciones de licencia: la licencia declarada es apache-2.0, pero la genealogia (allura-forge/Llama-3.3-8B-Instruct, DavidAU) no esta completamente documentada; conviene verificar antes de uso comercial.
- Caveat de produccion: las cuantizaciones IQ4_NL/IQ4_XS introducen perdida de precision; para tareas sensibles a exactitud se recomienda Q8_0 o el modelo base en safetensors.
- El modelo no ha sido evaluado con benchmarks cuantitativos en esta publicacion; cualquier afirmacion de rendimiento debe validarse localmente.
- El proceso de abliteration puede degradar capacidades de instruccion y coherencia en tareas generales; es un compromiso deliberado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning
- Repo hermano con K-Quants: https://huggingface.co/ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-GGUF
- Lineage upstream: https://huggingface.co/allura-forge/Llama-3.3-8B-Instruct
- Dataset de ajuste: https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault

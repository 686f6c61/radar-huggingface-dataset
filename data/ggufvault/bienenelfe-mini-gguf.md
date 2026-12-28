# ggufvault/Bienenelfe-Mini-GGUF

## Resumen

Bienenelfe-Mini-GGUF es la version cuantizada en formato GGUF del modelo Aleph-Alpha/Bienenelfe-Mini, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de arquitectura `Bienenelfe1ForCausalLM` con 11,92 mil millones de parametros totales y una ventana de contexto maxima de 262.144 tokens, distribuido en cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para su uso en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo esta orientado a conversacion multi-turno, con plantilla ChatML y soporte explicito de llamadas a herramientas (*tool calling*) y razonamiento configurable mediante *reasoning effort* (niveles `none`, `low`, `medium`, `high`, `xhigh` y `max`). Los idiomas declarados son aleman e ingles. El repositorio ocupa 40,9 GB e incluye variantes de pesos para distintos equilibrios entre calidad y consumo de memoria.

Su relevancia radica en que permite desplegar un modelo conversacional de casi 12.000 millones de parametros en hardware local con llama.cpp u Ollama, manteniendo un contexto de 256K tokens y una licencia Apache 2.0 permisiva para uso comercial. El repo acumula 3.061 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bienenelfe1ForCausalLM (transformer causal) |
| Parametros totales | 11.924.513.024 (11,92B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iQuants en repo separado ggufvault/Bienenelfe-Mini-i1-GGUF |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es `Bienenelfe1ForCausalLM`, un transformer causal de 11,92B parametros. La model card del repositorio cuantizado no aporta detalles sobre la composicion del dataset original de Aleph-Alpha, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

Lo que si documenta el repositorio es el proceso de cuantizacion: conversion a GGUF con llama.cpp mediante K-Quants estaticos y un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid, con mezcla de chat, tool calling, codigo y chain-of-thought). La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, procesado con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). La plantilla de chat es ChatML con soporte de razonamiento configurable, copiada del modelo base, con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento configurable mediante el parametro `reasoning_effort` (none, low, medium, high, xhigh, max), que ajusta la profundidad del razonamiento previo a la respuesta.
- Soporte de tool calling / function calling con formato `<tool_call>{"name": ..., "arguments": {...}}</tool_call>`.
- Compatibilidad con entornos agente e integracion mediante plantillas Jinja2 (`--jinja` en llama.cpp).
- Capacidad multilingue limitada a aleman e ingles segun los metadatos del modelo.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`) y despliegue con vLLM.
- Configuracion de muestreo por defecto: `temperature=1.0`, `top_p=0.99`, `top_k=128`, `min_p=0.0`.

## Casos de uso

- Asistentes de chat locales en aleman e ingles: el modelo mantiene conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite cargar documentos extensos en el prompt sin truncamiento.
- Atencion al cliente automatizada: la ventana de 256K tokens y el soporte de ChatML con system prompt permiten gestionar historiales largos y politicas de empresa completas en unica conversacion.
- Integracion de agentes con herramientas: el formato de tool calling documentado (`<tool_call>`) permite conectar el modelo a APIs externas, bases de datos o busqueda web desde llama.cpp u Ollama.
- Generacion y revision de codigo asistida: la calibracion del cuantizado incluyo `python_code_instructions_18k_alpaca`, y el modo de razonamiento configurable facilita tareas de depuracion paso a paso.
- Razonamiento matematico y problemas de multiples pasos: el modo `reasoning_effort=high` activa un razonamiento previo extenso, adecuado para ejercicios de matematicas y logica.
- Despliegue en *edge* o estaciones de trabajo sin GPU de datacenter: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPU de consumo con llama.cpp o Ollama, manteniendo un contexto amplio.
- Resumen y analisis de documentos largos: con 262K tokens de contexto, el modelo puede procesar libros, informes tecnicos o expedientes completos en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, para ~11,92B parametros): Q8_0 en torno a 12-13 GB de pesos; Q6_K alrededor de 9,5-10 GB; Q5_K_M en torno a 8-9 GB; Q4_K_M alrededor de 7-8 GB. Estas cifras son estimaciones basadas en el tamano de los modelos y no estan confirmadas en la model card.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para cuantizaciones altas con contexto extendido; RTX 3090 y similares para Q4_K_M/Q5_K_M.
- Consumer GPU: cabe en RTX 4090, RTX 3090 y, con cuantizaciones bajas (Q4_K_M), potencialmente en GPUs de 12-16 GB, condicionado a la longitud de contexto efectiva.
- Opciones de despliegue documentadas: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (compatibilidad declarada en los tags).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Bienenelfe-Mini-GGUF (esta ficha) | 11,92B | 262.144 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Aleman e ingles, tool calling y razonamiento configurable |
| Aleph-Alpha/Bienenelfe-Mini (base) | 11,92B | 262.144 | apache-2.0 | safetensors (original) | Modelo fuente sin cuantizar; requiere Transformers/vLLM |
| ggufvault/Bienenelfe-Mini-i1-GGUF | 11,92B | 262.144 | apache-2.0 | GGUF iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) | Variantes con iMatrix para mayor compresion |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de otros modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- Idiomas soportados limitados a aleman e ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- No se han publicado benchmarks del modelo base ni del cuantizado en la informacion disponible, por lo que la calidad real en tareas concretas no puede verificarse a partir de los datos aportados.
- Riesgo de alucinacion inherente a modelos causales de esta escala; no hay documentacion sobre mitigaciones (por ejemplo, datos de alineacion o evaluaciones de factualidad).
- La cuantizacion introduce perdida de precision respecto al modelo base; las variantes Q4_K_M y Q5_K_M pueden degradar tareas de razonamiento sensibles.
- El corpus de calibracion de la cuantizacion (`bartowski_v6`) es una mezcla generica; no se ha validado especificamente para dominios como derecho, medicina o finanzas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Aleph-Alpha/Bienenelfe-Mini antes de desplegar en produccion.
- El contexto de 262.144 tokens declarado en la model card puede no ser completamente funcional en todas las cuantizaciones y runtimes; en llama.cpp la longitud efectiva depende de la configuracion de `n_ctx` y de la VRAM disponible.
- La model card citada se interrumpe durante la plantilla Jinja2; los detalles completos del formato de tool calling deben consultarse en el repositorio original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Bienenelfe-Mini-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Repositorio de variantes iQuants: https://huggingface.co/ggufvault/Bienenelfe-Mini-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python code instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca

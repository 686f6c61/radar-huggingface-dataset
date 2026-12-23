# hf-intelligence-index/tool-calling-sft-r31a0b8ed

## Resumen

`hf-intelligence-index/tool-calling-sft-r31a0b8ed` es un ajuste fino (SFT, supervisado) orientado a *tool calling* publicado por el usuario `hf-intelligence-index`, derivado del modelo base `Qwen/Qwen2.5-1.5B` de Alibaba Cloud (Qwen Team). El modelo se distribuye en formato `safetensors` dentro de un repositorio de 9,3 GB, con pipeline de `text-generation` y plantilla de chat conversacional, y está pensado para generar llamadas a funciones y respuestas estructuradas en inglés.

La relevancia de este checkpoint radica en su tamano reducido: con 1,54B de parametros (1,31B sin contar embeddings) y una ventana de contexto de 32.768 tokens, es un candidato para despliegues en GPU de consumo y para tareas de orquestacion de agentes donde el coste por token y la latencia importan mas que el conocimiento enciclopedico. La model card heredada de Qwen2.5 documenta mejoras en instrucciones, generacion de JSON, soporte multilingue (29+ idiomas) y contexto largo, aunque el ajuste especifico de tool calling no aporta datos propios de evaluacion.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026, por lo que debe tratarse como un artefacto experimental sin validacion comunitaria ni benchmarks publicados por el autor del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con RoPE, SwiGLU, RMSNorm, bias en QKV y *tied word embeddings* |
| Parametros totales | 1,54B (1,31B sin embeddings); el Hub reporta 3.085.938.688 en pesos completos |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (generacion hasta 8.192 tokens) |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors; tecnicamente compatible con GGUF/AWQ/GPTQ via conversiones de la comunidad) |
| Idiomas soportados | Ingles (etiqueta del repo); la model card base declara 29+ idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Capas: 28. Cabezas de atencion: GQA con 12 cabezas de query y 2 de key/value.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2: transformer causal denso con 28 capas, atencion con *grouped-query attention* (12 cabezas Q, 2 KV), RoPE para codificacion posicional, activacion SwiGLU, normalizacion RMSNorm y embeddings de palabra compartidos entre entrada y salida. El contexto maximo es de 32.768 tokens, con hasta 8.192 tokens de generacion.

El checkpoint es un ajuste supervisado (SFT) sobre `Qwen/Qwen2.5-1.5B` orientado a *tool calling*, segun el nombre del repositorio. No se dispone de informacion sobre el dataset de ajuste, el numero de tokens de entrenamiento, la composicion de las muestras ni si se aplicaron tecnicas de RLHF, DPO o preferencias. La model card incluida en el repo es la del modelo base Qwen2.5-1.5B-Instruct, no la del ajuste, por lo que las cifras de entrenamiento del checkpoint concreto no estan documentadas. El modelo base Qwen2.5 fue entrenado con datos propios de Alibaba Cloud y reporta mejoras en codigo, matematicas y generacion de JSON respecto a Qwen2.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- *Tool calling* y *function calling*: el ajuste SFT esta orientado a emitir llamadas a funciones en formato estructurado.
- Generacion de salidas estructuradas, en particular JSON, segun la model card base.
- Razonamiento multi-paso y soporte de agentes: heredado del modelo base, aunque no validado en el ajuste.
- Comprension de datos estructurados (tablas) y generacion de textos largos (hasta 8K tokens).
- Capacidad multilingue declarada en la model card base (29+ idiomas); el repo etiqueta solo `en`.
- Contexto largo de 32.768 tokens para conversaciones multi-turno y documentos extensos.
- No se documentan capacidades de vision, audio ni modo *thinking* explicito.

## Casos de uso

- Orquestacion de agentes con herramientas: el modelo puede recibir un esquema de funciones y emitir llamadas JSON, integrándose en un bucle de agente que ejecute APIs y devuelva resultados.
- Asistentes de atencion al cliente con contexto largo: la ventana de 32K tokens permite mantener historiales extensos y consultar documentacion adjunta en la misma conversacion.
- Generacion de codigo asistida con llamadas a herramientas: util en pipelines donde el modelo decide que herramienta invocar (busqueda, ejecucion, linter) en lugar de generar codigo a ciegas.
- Extraccion de datos estructurados: conversion de texto libre a JSON con esquemas definidos, aprovechando el ajuste a salidas estructuradas y la ventana amplia.
- Despliegue en GPU de consumo para prototipado: con 1,5B de parametros cabe en tarjetas de 8-16 GB en cuantizacion de 8 o 4 bits, lo que permite iterar localmente antes de escalar a modelos mayores.
- Enrutamiento de consultas en sistemas RAG: el modelo clasifica la intencion del usuario y decide que herramienta o indice consultar, con latencia baja por su tamano.
- Automatizacion de tareas de back-office: generacion de respuestas a tickets con llamadas a sistemas internos (CRM, ERP) mediante function calling.
- Evaluacion comparativa de tecnicas de SFT: al ser un checkpoint pequeno y etiquetado, sirve como referencia en experimentos de ajuste de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card base remite al blog de Qwen2.5 para evaluaciones del modelo original, pero no hay cifras especificas del ajuste `tool-calling-sft-r31a0b8ed` ni comparaciones con otros checkpoints de tool calling.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3 GB en FP16/BF16 para los pesos (1,54B parametros), mas KV cache; ~1,5-2 GB en cuantizacion de 8 bits y ~1 GB en 4 bits.
- GPU recomendadas: cualquier GPU con 8 GB o mas para FP16 (RTX 3060/4060, RTX 4090, A10, L4); en cuantizacion 4 bits cabe en GPUs de 4-6 GB.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares; en cuantizacion 4 bits incluso en GPUs de 6 GB.
- Opciones de despliegue: `transformers` (recomendado, version >= 4.37), vLLM, TGI (el repo incluye tag `text-generation-inference`), llama.cpp/Ollama mediante conversion a GGUF, y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles para este checkpoint; la documentacion de Qwen2.5 publica tablas de velocidad para el modelo base en `qwen.readthedocs.io`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `hf-intelligence-index/tool-calling-sft-r31a0b8ed` | 1,54B | 32.768 | Apache 2.0 | Ajuste SFT de tool calling, sin benchmarks publicados |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,54B | 32.768 | Apache 2.0 | Modelo base instruct; benchmarks publicados en el blog de Qwen2.5 |
| `Qwen/Qwen2.5-3B-Instruct` | 3B | 32.768 | Apache 2.0 | Misma familia, mayor capacidad, mayor coste de inferencia |
| `meta-llama/Llama-3.2-1B-Instruct` | 1,24B | 128K | Llama 3.2 Community | Alternativa de tamano similar con contexto mayor |

La comparativa se limita a modelos de la misma familia y tamano; no hay datos de rendimiento del ajuste que permitan afirmar superioridad frente al modelo base en tareas de tool calling.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados para este checkpoint; hereda los sesgos del modelo base Qwen2.5, entrenado principalmente con datos en ingles y chino.
- Riesgo de alucinacion: presente como en cualquier modelo de 1,5B; el ajuste a tool calling no garantiza que las llamadas a funciones sean correctas ni que los argumentos sean validos.
- Limitaciones de contexto e idioma: el repo etiqueta solo `en`; aunque la model card base declara 29+ idiomas, el ajuste SFT puede degradar el rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y de los datos de ajuste, no documentados.
- Caveats para produccion: el checkpoint tiene 0 descargas y 0 likes, no incluye model card propia ni evaluacion; se recomienda validar el comportamiento de tool calling con un conjunto de pruebas antes de desplegarlo.
- El repositorio ocupa 9,3 GB frente a los ~3 GB esperados para 1,54B parametros en BF16, lo que sugiere pesos duplicados o en precision superior; verificar el contenido antes de descargar.
- No se documenta el dataset de SFT ni si el formato de tool calling sigue un estandar concreto (OpenAI, Hermes, etc.), lo que puede complicar la integracion con frameworks de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/hf-intelligence-index/tool-calling-sft-r31a0b8ed
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Licencia: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE

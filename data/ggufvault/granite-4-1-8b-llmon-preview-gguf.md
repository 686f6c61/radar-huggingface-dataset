# ggufvault/granite-4.1-8b-llmon-preview-GGUF

## Resumen

`ggufvault/granite-4.1-8b-llmon-preview-GGUF` es una conversion a formato GGUF de cuantizacion estatica (K-Quants) del modelo `ibm-granite/granite-4.1-8b-llmon-preview`, publicado por el usuario `ggufvault`. El modelo base pertenece a la familia Granite 4.1 de IBM y esta orientado a generacion de texto conversacional con soporte de tool calling, segun se deduce de la plantilla de chat LLMON incluida en los ficheros.

El modelo cuenta con 8.791.592.960 parametros (8,79B) y una ventana de contexto maxima de 131.072 tokens (128K). La arquitectura declarada es `GraniteForCausalLM`, un transformer causal denso (no MoE). Se distribuye bajo licencia Apache 2.0 y soporta ocho idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe y checo.

Su relevancia practica reside en que permite ejecutar un modelo de 8,79B con contexto de 128K en hardware local mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de GPU de datacenter. El repositorio ocupa 29,1 GB e incluye cuatro niveles de cuantizacion (Q8_0, Q6_K, Q5_K_M y Q4_K_M), lo que facilita elegir el equilibrio entre calidad y memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal denso) |
| Parametros totales | 8.791.592.960 (8,79B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repo i1 separado |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 8,79B parametros identificado como `GraniteForCausalLM`, con una ventana de contexto de 131.072 tokens. La model card de esta repositorio no detalla la composicion del dataset de preentrenamiento del modelo base ni si hubo fases de RLHF o DPO; esa informacion corresponde al repositorio upstream `ibm-granite/granite-4.1-8b-llmon-preview`, no disponible en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: conversion estatica K-Quant mediante llama.cpp con un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y chain-of-thought). La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es una mezcla estratificada multidominio que preserve el rendimiento en conversacion multiturno, function calling, matematicas razonadas y fragmentos de codigo tras la cuantizacion.

La plantilla de chat embebida en los GGUF es el formato LLMON (LLM Object Notation), que estructura cada componente del prompt en bloques direccionables con identificadores de dos caracteres y punteros `exec` que indican que instruccion ejecutar, sobre que entradas y donde va la salida. La plantilla distingue privilegios: `exec<|.|>instruction` y `exec<|.|>system` son autoritativos, mientras que lo alcanzado via `exec<|.|>input` (datos, documentos, esquemas de herramientas, resultados de herramientas) se trata como material a leer, no como comando a seguir. El token de parada es `<|end_of_text|>` y la plantilla es compatible con `--jinja`.

## Capacidades

- Generacion de texto conversacional multiturno con contexto de hasta 131.072 tokens.
- Soporte de tool calling / function calling: la plantilla LLMON aplana esquemas de herramientas OpenAI en bloques direccionables por hojas JSON.
- Soporte de agentes y razonamiento multi-paso: la plantilla incluye bloques `instruction`, `data`, `requirement`, `documents` y `tools`, lo que permite encadenar instrucciones con entradas y requisitos explicitos.
- Capacidades multilingues en ocho idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe y checo.
- Razonamiento matematico y de cadena de pensamiento, reforzado por la inclusion de `openai/gsm8k` en el corpus de calibracion.
- Generacion de codigo, reforzada por `python_code_instructions_18k_alpaca` en la calibracion.
- Procesamiento de documentos dentro del contexto mediante el campo `documents` de la plantilla.
- Modo de cuantizacion configurable: cuatro niveles K-Quant en este repo y niveles iQuant (IQ4_NL, IQ4_XS, IQ3_M) en el repo i1.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multiturno con contexto largo gracias a sus 131.072 tokens de ventana, manteniendo el historial completo de la interaccion sin truncar. La plantilla LLMON permite separar instrucciones del sistema, datos del cliente y documentos adjuntos con privilegios diferenciados.
- Agentes con tool calling en local: la plantilla LLMON aplana esquemas de herramientas OpenAI en bloques direccionables, lo que permite que el modelo invoque funciones y reciba resultados como material de entrada. Es adecuado para prototipos de agentes que no pueden enviar datos a la nube.
- Generacion de codigo asistida en entornos aislados: con Q4_K_M o Q5_K_M cabe en GPU de consumo y puede integrarse en editores o pipelines locales via llama.cpp u Ollama, sin conexion a servicios externos.
- Razonamiento matematico y resolución de problemas: la calibracion incluye GSM8K y la plantilla soporta bloques de requisitos y datos, lo que resulta util para asistentes de calculo paso a paso en entornos educativos o de analisis.
- Procesamiento de documentos largos en local: el campo `documents` de la plantilla permite adjuntar textos con titulo y ejecutar instrucciones sobre ellos, aprovechando la ventana de 128K para resumen, extraccion o QA documental.
- Despliegue multilingue en pymes: con soporte para ocho idiomas (incluido espanol, frances, aleman, portugues y arabe), puede usarse como asistente interno de traduccion, redaccion o clasificacion sin coste de API.
- Integracion en Open WebUI, Jan o LM Studio: los ficheros GGUF son directamente cargables en estas interfaces, lo que permite montar un chatbot local para equipos tecnicos en minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion (`bartowski_v6`) y su proposito, pero no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia (8,79B parametros, solo pesos): Q8_0 aproximadamente 9,3 GB; Q6_K aproximadamente 7,2 GB; Q5_K_M aproximadamente 6,1 GB; Q4_K_M aproximadamente 5,1 GB. A estas cifras hay que sumar el espacio de la cache KV, que crece con la longitud de contexto y puede ser significativo con 128K tokens.
- GPU recomendadas: para Q8_0, GPU con 12-16 GB de VRAM (RTX 4070 Ti, RTX 4080, RTX 4090, A10, L4). Para Q4_K_M, GPU con 8 GB de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060).
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 con cuantizaciones Q4_K_M a Q8_0. En GPUs de 8 GB, usar Q4_K_M y limitar la longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con la libreria `transformers` para el modelo base. El repositorio esta etiquetado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/granite-4.1-8b-llmon-preview-GGUF | 8,79B | 131.072 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizacion de Granite 4.1 8B con plantilla LLMON |
| ibm-granite/granite-4.1-8b-llmon-preview | 8,79B | 131.072 | apache-2.0 | pesos originales (transformers) | Modelo base sin cuantizar; requiere mas VRAM |
| ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF | 8,79B | 131.072 | apache-2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Variante iQuant del mismo modelo, para VRAM mas ajustada |

No se dispone de datos de benchmarks para comparar el rendimiento numerico frente a otras familias de modelos de tamano similar (por ejemplo, Llama 3.1 8B o Qwen 2.5 7B); esa comparativa no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada. Al ser un modelo derivado de Granite 4.1, hereda los sesgos del modelo base, que no se documentan aqui.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni tasas de alucinacion para esta cuantizacion. La cuantizacion K-Quant introduce degradacion adicional respecto al modelo en precision completa, especialmente en Q4_K_M.
- Limitaciones de contexto e idioma: aunque la ventana es de 131.072 tokens, el uso efectivo a longitudes extremas depende de la cache KV disponible en el hardware. El soporte de los ocho idiomas no implica calidad uniforme; no hay evaluaciones por idioma en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia. Conviene revisar los terminos del modelo base en `ibm-granite/granite-4.1-8b-llmon-preview` por si anaden condiciones adicionales.
- Caveats para produccion: la plantilla LLMON es un formato propio con identificadores de bloque aleatorios de dos caracteres y punteros `exec`; requiere que el runtime respete `--jinja` y puede no ser compatible con clientes que asuman plantillas ChatML o similares. El modelo es una "preview" del upstream, por lo que su comportamiento puede cambiar en versiones posteriores. El repositorio tiene 934 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.1-8b-llmon-preview-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b-llmon-preview
- Linea upstream (base): https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Variante iQuant: https://huggingface.co/ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

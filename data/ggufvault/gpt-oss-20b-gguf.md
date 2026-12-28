# ggufvault/gpt-oss-20b-GGUF

## Resumen

`ggufvault/gpt-oss-20b-GGUF` es una coleccion de pesos en formato GGUF cuantizados a partir del modelo `openai/gpt-oss-20b`, publicado por el usuario ggufvault. El modelo original es un modelo de lenguaje de 20.914.757.184 parametros (~20,91 B) con arquitectura `GptOssForCausalLM` y uma ventana de contexto maxima de 131.072 tokens, distribuido bajo licencia Apache 2.0.

El repositorio resuelve un problema de despliegue practico: ofrecer conversiones estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) generadas con llama.cpp para ejecutar el modelo en entornos locales mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, sin necesidad de cargar los pesos originales en precisión completa. El repo incluye la plantilla de chat Harmony de OpenAI/GPT-OSS embebida en la metadata del GGUF, lista para usar con `--jinja`.

Su relevancia actual radica en que permite ejecutar un modelo de aproximadamente 21 B de parametros con 128K de contexto en hardware de consumo, empleando cuantizacion de 8 a 4 bits, y con una calibracion orientada a chat multi-turno, llamadas a herramientas, razonamiento matematico y generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GptOssForCausalLM (`gpt_oss`), transformer causal de decodificacion |
| Parametros totales | 20.914.757.184 (~20,91 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant via llama.cpp); la model card menciona tambien IQ4_NL, IQ4_XS, IQ3_M en el repo hermano `ggufvault/gpt-oss-20b-i1-GGUF` |
| Idiomas soportados | no disponible (la metadata del Hub no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien compatible con `transformers` segun la libreria declarada) |
| Tamano del repo | 67,4 GB |
| Plantilla de chat | Harmony (OpenAI / GPT-OSS), 16.714 caracteres, compatible con `--jinja` |
| Tokens de parada / EOS | `<|return|>`, `<|end|>` |
| Calibracion | `bartowski_v6` — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es `GptOssForCausalLM`, identificada en metadata como `gpt_oss`: un transformer causal de decodificacion con 20,91 B de parametros y una ventana de 131.072 tokens. La model card del repositorio cuantizado no detalla el numero de capas, dimensiones de atencion, tipo de normalizacion ni si el modelo emplea tecnicas hibridas de atencion; esa informacion no esta disponible en los datos proporcionados.

Sobre el entrenamiento del modelo base no se aporta informacion en este repositorio (numero de tokens, composicion del corpus, uso de RLHF, DPO o datos de instrucciones). Lo que si se documenta es el proceso de cuantizacion: conversion a GGUF con llama.cpp mediante K-Quant estaticos, calibrada con el corpus `bartowski_v6` (GGUFVault v6 Hybrid). Esta calibracion combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo Python.

La plantilla de chat Harmony gestiona de forma explicita los canales de salida del modelo (por ejemplo, el canal `final` para la respuesta visible), define la renderizacion de esquemas de herramientas en formato tipo TypeScript y admite parametros adicionales como `builtin_tools` (browser, python), `model_identity` y `reasoning_effort`, lo que indica soporte para un modo de razonamiento configurable con etiquetas think.

## Capacidades

- Generacion de texto conversacional en formato multi-turno mediante la plantilla Harmony.
- Soporte de function calling y tool calling con renderizacion de esquemas de parametros en la plantilla.
- Ejecucion de agentes y razonamiento multi-paso, con canal de respuesta final diferenciado del razonamiento.
- Modo de razonamiento configurable mediante el parametro `reasoning_effort` (valor por defecto `medium`).
- Soporte declarado de herramientas integradas `browser` y `python` en la plantilla de chat.
- Capacidades de razonamiento matematico y generacion de codigo, evidenciadas por la composicion del corpus de calibracion (gsm8k y Python code instructions).
- Capacidades multilingues: no disponible (no se declaran idiomas en la metadata).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno de larga duracion gracias a una ventana de 131.072 tokens, lo que permite incluir historiales extensos y politicas de empresa sin truncar el contexto.
- Asistentes de codigo en local: la calibracion incluye instrucciones de codigo Python y el modelo soporta tool calling, por lo que se puede integrar en editores con LM Studio u Open WebUI para generacion y explicacion de codigo sin salir de la maquina.
- Agentes con acceso a herramientas: la plantilla Harmony renderiza planes JSON de funciones y declara herramientas integradas `browser` y `python`, lo que facilita construir agentes que consulten la web o ejecuten calculos.
- Despliegue en estaciones de trabajo sin GPU de centro de datos: las variantes Q4_K_M y Q5_K_M reducen el peso a un rango que cabe en GPU de consumo y en memoria unificada de portatiles, lo que permite prototipar agentes en local.
- Procesamiento de documentos largos en lotes: con 128K de contexto el modelo puede resumir, extraer entidades o responder preguntas sobre contratos, informes o transcripciones extensas usando llama.cpp en servidor.
- Razonamiento matematico asistido: la presencia de `openai/gsm8k` en el corpus de calibracion y el parametro `reasoning_effort` lo hacen adecuado para tutoria o resolucion de problemas paso a paso con etiquetas think visibles o filtradas.
- Backend compatible con API de OpenAI: el repo esta marcado como `endpoints_compatible`, por lo que puede servir de sustituto local tras un proxy compatible con la API de OpenAI en entornos de desarrollo y evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero la model card proporcionada no contiene tablas de MMLU, HumanEval, GSM8K ni otras metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia a Q8_0: aproximadamente 22-24 GB (20,91 B parametros a ~8,5 bits por peso mas cache KV).
- VRAM estimada a Q6_K: aproximadamente 17-19 GB.
- VRAM estimada a Q5_K_M: aproximadamente 15-16 GB.
- VRAM estimada a Q4_K_M: aproximadamente 12-14 GB.
- GPU de centro de datos: A100 40 GB o H100 80 GB para Q8_0 con contexto largo; L40S 48 GB como alternativa.
- GPU de consumo: RTX 4090 (24 GB) puede ejecutar Q8_0 o Q6_K con contexto moderado; RTX 4080/4070 Ti Super (16 GB) son adecuadas para Q4_K_M o Q5_K_M; tarjetas de 12 GB pueden ejecutar Q4_K_M con offload parcial a CPU.
- Memoria unificada: Mac con 32 GB o mas (M2/M3/M4 Pro y Max) puede ejecutar las variantes Q5_K_M y Q4_K_M completas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (la etiqueta `vllm` aparece en el repo, aunque la compatibilidad de GGUF depende de la version del motor).
- Latencia y throughput: no disponible; no se aportan mediciones de tokens por segundo ni de tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion GGUF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gpt-oss-20b-GGUF | 20,91 B | 131.072 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | Hugging Face, repo de 67,4 GB |
| openai/gpt-oss-20b | 20,91 B | 131.072 | No es GGUF (pesos originales) | Apache 2.0 | Hugging Face, modelo base |
| ggufvault/gpt-oss-20b-i1-GGUF | 20,91 B | 131.072 | iQuants (IQ4_NL, IQ4_XS, IQ3_M, ...) | Apache 2.0 | Hugging Face, repo hermano |
| Otras alternativas de ~20 B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo hereda los sesgos del entrenamiento de `openai/gpt-oss-20b`, no documentados en este repo.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de este tamano; el corpus de calibracion incluye datos de codigo y matematicas, pero no garantiza fidelidad factual.
- El repositorio no declara idiomas soportados, por lo que el rendimiento multilingue (incluido el castellano) no esta verificado.
- La cuantizacion introduce perdida de precision frente a los pesos originales; las variantes Q4_K_M y Q5_K_M pueden degradar tareas sensibles a precision como matematicas o codigo.
- El contexto maximo declarado es de 131.072 tokens, pero no se documenta el rendimiento efectivo en ventanas muy largas ni la memoria KV necesaria.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; no hay clausulas adicionales en la informacion proporcionada.
- El tamano del repo (67,4 GB) se debe a la suma de todas las variantes; para un despliegue concreto debe descargarse solo el archivo de la cuantizacion elegida.
- La plantilla de chat depende de `--jinja` en llama.cpp; versiones antiguas pueden no interpretarla correctamente y romper el formato Harmony.
- Los parametros `builtin_tools` (`browser`, `python`) son parte de la plantilla de chat; su ejecucion real depende del entorno anfitrion y no esta garantizada por el modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gpt-oss-20b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repo de iQuants: https://huggingface.co/ggufvault/gpt-oss-20b-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion: https://huggingface.co/teknium/OpenHermes-2.5
- Dataset de calibracion: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibracion: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca

# ggufvault/Mistral-7B-v0.1-GGUF

## Resumen

Mistral-7B-v0.1-GGUF es la version cuantizada en formato GGUF del modelo base Mistral-7B-v0.1 de Mistral AI, publicada por el usuario ggufvault. Se trata de un transformer decoder-only de 7.241.732.096 parametros con arquitectura MistralForCausalLM, ventana de contexto de 32.768 tokens y licencia Apache 2.0. El repositorio ofrece cuatro cuantizaciones estaticas K-Quant generadas con llama.cpp: Q8_0, Q6_K, Q5_K_M y Q4_K_M, pensadas para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo original es un modelo preentrenado (no instruct) en ingles, por lo que su uso directo en produccion requiere ajuste o tecnicas de prompting especificas. La relevancia de esta ficha radica en que permite desplegar un modelo de 7B con contexto de 32K en hardware de consumo, con tamanos de fichero que van desde 4,47 GB (Q4_K_M) hasta 7,70 GB (Q8_0), manteniendo una calidad cercana a BF16 en las cuantizaciones altas.

La calibracion de las cuantizaciones se realizo con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), que combina chat multi-turno, tool calling, razonamiento matematico y codigo, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer decoder-only) |
| Parametros totales | 7.241.732.096 (7,24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el base en safetensors/PyTorch en mistralai/Mistral-7B-v0.1) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de Mistral AI con 7,24B parametros, cabeza de atencion agrupada (GQA) y ventana de contexto deslizante de 32.768 tokens. La arquitectura se identifica como MistralForCausalLM y el modelo es de tipo pretrained, es decir, no ha pasado por un proceso de instruction tuning ni de RLHF/DPO en esta version v0.1. Los detalles completos de datos de entrenamiento (numero de tokens, composicion del dataset) no estan disponibles en la informacion proporcionada para esta ficha; corresponden a la model card del modelo base original.

La innovacion destacable de este repositorio concreto es el proceso de cuantizacion: conversion estatica K-Quant mediante llama.cpp con calibracion sobre un corpus hibrido multi-dominio (`bartowski_v6`), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se emplearon 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion) con el objetivo de preservar calidad en chat multi-turno, tool calling, matematicas con cadena de pensamiento y codigo. Ademas, el autor indica que las cuantizaciones ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.) estan disponibles por separado en ggufvault/Mistral-7B-v0.1-i1-GGUF.

## Capacidades

- Generacion de texto en ingles con ventana de contexto de 32.768 tokens.
- Razonamiento y matematicas basicas (la calibracion incluye GSM8K, aunque el modelo base es pretrained y no tiene modo thinking explicito).
- Generacion de codigo (la calibracion incluye instrucciones de codigo Python).
- Soporte de tool calling / function calling a traves del formato de prompt Mistral (`[SYSTEM_PROMPT]`, `[INST]`, `[/INST]`), aunque al ser un modelo pretrained la fiabilidad depende del prompting.
- Capacidades multilingues limitadas: el modelo esta etiquetado solo para ingles (`en`).
- No dispone de vision, audio ni modo thinking nativo.
- Compatible con endpoints de inferencia tipo OpenAI mediante llama-server.

## Casos de uso

- Prototipado local de asistentes conversacionales: el modelo puede gestionar conversaciones multi-turno en ingles con hasta 32.768 tokens de contexto, adecuado para pruebas en estaciones de trabajo con GPU de consumo usando Q4_K_M (4,47 GB).
- Generacion de codigo asistida en IDE local: integrable en LM Studio, Jan o llama.cpp con el formato de prompt Mistral, util para autocompletado y explicacion de fragmentos de codigo Python gracias a la calibracion sobre instrucciones de codigo.
- Procesamiento de documentos largos en ingles: la ventana de 32K permite resumir o extraer informacion de articulos, contratos o informes sin trocear el texto, siempre que el contenido este en ingles.
- Investigacion academica sobre cuantizacion: el repositorio sirve como referencia para comparar el efecto de Q8_0, Q6_K, Q5_K_M y Q4_K_M sobre un mismo modelo base con calibracion hibrida documentada.
- Despliegue en entornos sin conexion: al ejecutarse con llama.cpp u Ollama, el modelo funciona completamente en local sin dependencia de APIs externas, util en entornos con requisitos de privacidad o air-gapped.
- Base para fine-tuning ligero: al ser un modelo pretrained con licencia Apache 2.0, puede servir como punto de partida para ajuste supervisado en tareas especificas antes de cuantizar de nuevo.
- Evaluacion comparativa de runtimes: permite medir throughput y latencia de llama.cpp, Ollama y LM Studio sobre un mismo artefacto GGUF con tamanos de fichero conocidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results` y describe el corpus de calibracion, pero no incluye tablas con metricas (MMLU, HumanEval, GSM8K, etc.) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM/RAM minima por cuantizacion (segun la model card): Q8_0 ~9,4 GB; Q6_K ~7,3 GB; Q5_K_M ~6,3 GB; Q4_K_M ~5,5 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4070); para Q8_0 se recomienda 12 GB o mas (RTX 4070 Ti, RTX 4080, RTX 4090, A10, L4). En entornos de servidor, A100 o H100 sobran para este tamano, aunque no son necesarias.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con offload completo (`-ngl 99`).
- Opciones de despliegue: llama.cpp (CLI y llama-server con API compatible OpenAI), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI. La model card incluye ejemplos con `llama serve -hf`, `ollama run hf.co/...` y `llama-server`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card recomienda activar Flash Attention (`-fa auto`) y offload completo de capas (`-ngl 99`) para maximizar rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Mistral-7B-v0.1-GGUF | 7,24B | 32.768 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizacion K-Quant estatica con calibracion hibrida |
| mistralai/Mistral-7B-v0.1 | 7,24B | 32.768 | Apache 2.0 | safetensors / PyTorch | Modelo base original en BF16/FP16 |
| ggufvault/Mistral-7B-v0.1-i1-GGUF | 7,24B | 32.768 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M, etc.) | Cuantizaciones ponderadas iMatrix del mismo autor |
| Mistral-7B-Instruct-v0.1/v0.2 | 7,24B | 32.768 | Apache 2.0 | safetensors / GGUF | Variantes con instruction tuning; no disponibles en este repo |

La comparativa con otros modelos de 7B de otros autores (Llama 2 7B, Zephyr 7B, etc.) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es pretrained, no instruct: no sigue instrucciones de forma fiable sin ajuste o prompting cuidadoso; para uso conversacional se recomienda partir de una variante instruct.
- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion propio de un modelo de 7B sin RLHF; no apto para tareas de alta precision sin verificacion humana.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir las condiciones de la licencia del modelo base original.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision respecto a BF16; para tareas sensibles se recomienda Q6_K o Q8_0.
- El formato de prompt Mistral (`[SYSTEM_PROMPT]`, `[INST]`, `[/INST]`) debe respetarse; los tokens de parada son `[/INST]` y `</s>`.
- El repositorio tiene muy pocas descargas (461) y 0 likes en el momento de la consulta; conviene verificar la integridad de los ficheros antes de usarlos en produccion.
- Los ficheros GGUF pueden estar divididos en shards (`00001-of-0000N.gguf`); hay que descargar todos y pasar solo el primer shard al runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero Q4_K_M: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF/resolve/main/Mistral-7B-v0.1-Q4_K_M.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF/resolve/main/Mistral-7B-v0.1-Q5_K_M.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF/resolve/main/Mistral-7B-v0.1-Q6_K.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF/resolve/main/Mistral-7B-v0.1-Q8_0.gguf

# ggufvault/SmolLM3-3B-Base-GGUF

## Resumen

SmolLM3-3B-Base-GGUF es una redistribucion cuantizada en formato GGUF del modelo base SmolLM3-3B-Base de HuggingFaceTB, publicada por el usuario ggufvault. Se trata de un modelo de lenguad causal de 3.075.098.624 parametros (3,08B) con una ventana de contexto maxima de 65.536 tokens, pensado para generacion de texto y desplegable en entornos locales mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI.

El modelo original es un transformer autoregresivo de la familia SmolLM3 (arquitectura SmolLM3ForCausalLM) entrenado sobre un corpus multilingue que cubre ingles, frances, espanol, italiano, portugues, chino, arabe y ruso. Al ser una version "Base" (no instruct), esta orientado a continuar texto y servir como punto de partida para fine-tuning, no a seguir instrucciones de forma nativa.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) calibradas con un corpus hibrido de chat, tool calling, codigo y chain-of-thought, lo que permite ejecutar un modelo de 3B con contexto de 64K en hardware de consumo. El repositorio ocupa 10,2 GB e incluye variantes para transformers.js y ONNX segun las etiquetas declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM (transformer autoregresivo) |
| Parametros totales | 3.075.098.624 (3,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant via llama.cpp); IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | en, fr, es, it, pt, zh, ar, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien etiquetado transformers.js y ONNX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolLM3ForCausalLM, un transformer decoder-only de 3,08B de parametros con ventana de contexto de 65.536 tokens. La model card de esta redistribucion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base; esos datos corresponden a la model card de HuggingFaceTB/SmolLM3-3B-Base y no estan incluidos en la informacion proporcionada.

La innovacion de esta publicacion es el proceso de cuantizacion: conversion estatica K-Quant mediante llama.cpp con un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y chain-of-thought). La composicion declarada del dataset de calibracion es `Bartowski calibration_datav5.txt` + `teknium/OpenHermes-2.5` + `openai/gsm8k` + `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de estratificar dominios (conversacion multi-turno, function/tool calling, matematicas con razonamiento y fragmentos de codigo) para reducir la perdida de calidad en las cuantizaciones agresivas.

## Capacidades

- Generacion de texto autoregresiva en ocho idiomas (ingles, frances, espanol, italiano, portugues, chino, arabe y ruso).
- Razonamiento y conocimiento general evaluados en benchmarks de commonsense, conocimiento y matematicas (ver seccion de benchmarks).
- Generacion de codigo y resolucion de problemas matematicos (HumanEval+, MBPP+, MATH, GSM8k).
- Manejo de contexto largo de hasta 65.536 tokens, con evaluacion en Ruler 32k, 64k y 128k.
- Capacidad multilingue medida en frances, espanol, aleman, italiano y portugues.
- Modelo **Base**: no dispone de plantilla de chat ni de entrenamiento instructivo, por lo que no se garantiza el seguimiento de instrucciones ni el tool calling nativo.
- Las etiquetas del repositorio mencionan compatibilidad con transformers.js y ONNX, y la cuantizacion se calibro con datos de tool calling, pero no se documenta soporte nativo de function calling en el modelo base.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Continuacion de texto y generacion de documentos largos: el modelo puede procesar hasta 65.536 tokens de contexto, adecuado para resumir o continuar documentos extensos en local sin depender de API externa.
- Fine-tuning como punto de partida: al ser una version Base, es adecuado para adaptar con LoRA o SFT a dominios concretos (legal, medico, soporte tecnico) en idiomas como espanol o frances.
- Generacion de codigo asistida en local: con resultados de 30,48 en HumanEval+ y 52,91 en MBPP+, puede integrarse en editores o pipelines de autocompletado en entornos sin conexion.
- Resolucion de problemas matematicos: con 67,63 en GSM8k (5-shot) y 46,10 en MATH (4-shot), sirve para prototipos de tutoria matematica o generacion de pasos intermedios.
- Procesamiento multilingue en el borde: despliegue en portatiles o dispositivos con GPU de consumo para traduccion, resumen o clasificacion en espanol, frances, italiano y portugues.
- Prototipado de agentes en local: aunque el modelo base no tiene tool calling nativo, puede combinarse con frameworks de agentes tras fine-tuning, y las cuantizaciones Q4_K_M/Q5_K_M permiten iterar rapidamente en una sola GPU.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de Q4_K_M frente a Q8_0 en tareas de contexto largo (Ruler 64k) o codigo.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base SmolLM3-3B-Base antes de la cuantizacion, copiados de su model card como referencia. No se han publicado resultados de benchmarks especificos para las versiones GGUF cuantizadas en la informacion disponible.

| Categoria | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3-3.2B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Razonamiento y sentido comun | HellaSwag | 76,15 | 74,19 | 75,52 | 60,52 | 74,37 |
| | ARC-CF (media) | 65,61 | 59,81 | 58,58 | 55,88 | 62,11 |
| | Winogrande | 58,88 | 61,41 | 58,72 | 57,06 | 59,59 |
| | CommonsenseQA | 55,28 | 49,14 | 60,60 | 48,98 | 52,99 |
| Conocimiento | MMLU-CF (media) | 44,13 | 42,93 | 41,32 | 39,11 | 47,65 |
| | MMLU Pro CF | 19,61 | 16,66 | 16,42 | 18,04 | 24,92 |
| | MMLU Pro MCF | 32,70 | 31,32 | 25,07 | 30,39 | 41,07 |
| | PIQA | 78,89 | 78,35 | 78,51 | 75,35 | 77,58 |
| | OpenBookQA | 40,60 | 40,20 | 42,00 | 36,40 | 42,40 |
| | BoolQ | 78,99 | 73,61 | 75,33 | 74,46 | 74,28 |
| Codigo y matematicas | HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | 54,87 |
| | MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | 63,75 |
| | MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | 51,20 |
| | GSM8k (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | 74,14 |
| Contexto largo | Ruler 32k | 76,35 | 75,93 | 77,58 | 70,63 | 83,98 |
| | Ruler 64k | 67,85 | 64,90 | 72,93 | 57,18 | 60,29 |
| | Ruler 128k | 61,03 | 62,23 | 71,30 | 43,03 | 47,23 |

Resultados multilingues del modelo base (referencia pre-cuantizacion):

| Idioma | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B | Qwen3-4B |
|---|---|---|---|---|---|---|
| Frances | MLMM Hellaswag | 63,94 | 57,47 | 57,66 | 51,26 | 61,00 |
| | Global MMLU (CF) | 38,37 | 34,22 | 33,71 | 34,94 | 41,80 |
| Espanol | MLMM Hellaswag | 65,85 | 58,25 | 59,39 | 52,40 | 61,85 |
| | Global MMLU (CF) | 38,51 | 35,84 | 35,60 | 34,79 | 41,22 |
| Aleman | MLMM Hellaswag | 59,56 | 49,99 | 53,19 | 46,10 | 56,43 |
| | Global MMLU (CF) | 35,10 | 33,19 | 32,60 | 32,73 | 38,70 |
| Italiano | MLMM Hellaswag | 62,49 | 53,21 | 54,96 | 48,72 | 58,76 |
| | Global MMLU (CF) | 36,99 | 33,91 | 32,79 | 35,37 | 39,26 |
| Portugues | MLMM Hellaswag | 63,22 | 57,38 | 56,84 | 50,73 | 59,89 |

## Requisitos de hardware

- VRAM estimada para inferencia (3,08B parametros): aproximadamente 4,5 GB en Q8_0, 3,5 GB en Q6_K, 3,0 GB en Q5_K_M y 2,5 GB en Q4_K_M, mas el overhead del contexto KV (que crece con los 65.536 tokens).
- GPU recomendadas: A100, H100 o GPUs de datacenter equivalentes para servir contexto completo de 64K con concurrencia; RTX 4090/3090 para uso individual con contexto largo; RTX 4060 Ti 16GB, RTX 4070 o incluso GPUs de 8 GB con Q4_K_M para contexto moderado.
- Cabe en GPU de consumo: si, en cualquier GPU con 6-8 GB de VRAM usando Q4_K_M o Q5_K_M; para el contexto completo de 64K se recomienda al menos 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, transformers.js y ONNX (segun etiquetas); tambien es compatible con endpoints de la infraestructura de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Puntos fuertes medidos |
|---|---|---|---|---|
| SmolLM3-3B-Base (este, GGUF) | 3,08B | 65.536 | apache-2.0 | HellaSwag 76,15; ARC-CF 65,61; Ruler 64k 67,85 |
| Qwen2.5-3B | ~3B | no disponible en la informacion | no disponible | Winogrande 61,41; GSM8k 70,13 |
| Llama 3.2 3B | ~3B | no disponible en la informacion | no disponible | CommonsenseQA 60,60; Ruler 128k 71,30 |
| Qwen3-4B-Base | ~4B | no disponible en la informacion | no disponible | MMLU-CF 47,65; HumanEval+ 54,87; GSM8k 74,14 |

En comparacion con Qwen3-4B-Base, SmolLM3-3B-Base es mas fuerte en sentido comun y algunos benchmarks de razonamiento (HellaSwag, ARC-CF, PIQA, BoolQ), pero queda por detras en conocimiento, codigo, matematicas y ventanas largas de 128k. Frente a Llama 3.2 3B, destaca en razonamiento multilingue y en varios benchmarks de codigo y matematicas, mientras que Llama mantiene ventaja en Ruler a 64k y 128k.

## Limitaciones y advertencias

- Es un modelo **Base**, no instruct: no sigue instrucciones ni tiene plantilla de chat; requiere fine-tuning o un prompt de continuacion adecuado.
- Riesgo de alucinacion inherente a un modelo de 3B con conocimiento limitado (MMLU-CF medio de 44,13).
- Limitaciones de contexto: aunque declara 65.536 tokens, el rendimiento en Ruler cae de 76,35 a 32k hasta 67,85 a 64k y 61,03 a 128k, por lo que el contexto maximo debe usarse con cautela.
- Rendimiento en codigo y matematicas inferior a competidores de 4B (HumanEval+ 30,48 frente a 54,87 en Qwen3-4B); no apto para tareas de programacion complejas sin ajuste.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base original y citar correctamente la autoria.
- La calibracion de las cuantizaciones se realizo con un corpus hibrido; el impacto exacto de la cuantizacion sobre las metricas no esta publicado.
- El repositorio ocupa 10,2 GB, aunque cada archivo GGUF individual es mucho menor; verificar el fichero concreto antes de descargar.
- Si se despliega con contexto largo, el consumo de memoria KV cache puede exceder el de los pesos, especialmente en Q8_0.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/SmolLM3-3B-Base-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Repositorio i1-GGUF (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/SmolLM3-3B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibracion citados: https://huggingface.co/datasets/teknium/OpenHermes-2.5, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Assets de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png

# ggufvault/Bilge-9B-Sohbet-v1-GGUF

## Resumen
Bilge-9B-Sohbet-v1-GGUF es la distribucion cuantizada en formato GGUF del modelo Bilge-9B-Sohbet-v1, un modelo conversacional de 9.031 millones de parametros en idioma turco desarrollado originalmente por el usuario samet1192 y derivado de la base Bilge-9B-base de BILGEM-AI. La cuantizacion la realiza ggufvault empleando el metodo estatico K-Quant de llama.cpp, con cuatro variantes disponibles (Q8_0, Q6_K, Q5_K_M y Q4_K_M) orientadas a despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo esta basado en la arquitectura Qwen3ForCausalLM y ofrece una ventana de contexto maxima de 40.960 tokens, con plantilla de chat ChatML y soporte declarado de tool calling a traves de la etiqueta `tool_call`. Su proposito principal es la generacion de texto conversacional y asistentes de chat en turco, tras un proceso de ajuste supervisado (SFT) sobre datasets especificos de conversacion en ese idioma.

La relevancia actual radica en que publica pesos cuantizados listos para ejecucion en hardware de consumo, con licencia Apache 2.0, y con 2.071 descargas en el repositorio del Hub, lo que lo convierte en una opcion practica para desarrolladores que necesiten desplegar un asistente en turco sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 9.031.693.312 (~9,03B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico via llama.cpp) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible BF16 en el modelo base) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura Qwen3ForCausalLM, un transformer causal denso de 9.031 millones de parametros con una longitud de contexto maxima de 40.960 tokens. Los pesos originales se distribuyen en precision bfloat16 en el modelo base samet1192/Bilge-9B-Sohbet-v1, y esta version aplica cuantizacion estatica K-Quant mediante llama.cpp con cuatro niveles de precision (Q8_0, Q6_K, Q5_K_M y Q4_K_M).

El ajuste del modelo original se realizo mediante SFT sobre los datasets serhatkagans/turkish-chat-sft-v4 y MarulAI/Marul-SFT-TR, orientados a conversacion en turco. La calibracion de las cuantizaciones emplea un corpus hibrido denominado GGUFVault v6 Hybrid (chat, tool calling, codigo y cadena de pensamiento) compuesto por `Bartowski calibration_datav5.txt`, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con una pasada de 40 chunks de 512 tokens (~20.480 tokens de calibracion). No se dispone de datos sobre numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional y mantenimiento de dialogo multi-turno en turco.
- Razonamiento y resolucion de problemas de matematicas basicas, segun el corpus de calibracion (gsm8k presente en la mezcla).
- Generacion y asistencia de codigo, respaldado por la inclusion de instrucciones de codigo Python en la calibracion.
- Soporte de tool calling y function calling mediante la etiqueta `tool_call` y el formato ChatML extendido con bloque `# Tools`.
- Capacidad de encadenamiento de razonamiento (chain-of-thought) y flujos de agentes multi-paso.
- Plantilla de chat ChatML embebida en el archivo GGUF (`tokenizer.chat_template`), lista para `--jinja`.
- Compatibilidad con endpoints compatibles (tag `endpoints_compatible`).
- Ventana de contexto extensa de 40.960 tokens que permite conversaciones largas y documentos extensos.

## Casos de uso
- Atencion al cliente automatizada en turco: el modelo puede gestionar conversaciones multi-turno gracias a su ventana de 40.960 tokens, manteniendo el historial completo de la interaccion sin truncar.
- Asistente virtual embebido en aplicaciones de escritorio o moviles: al distribuirse en GGUF Q4_K_M (~5,97 GB) puede ejecutarse en ordenadores de consumo con Ollama o LM Studio, sin necesidad de conexion a la nube.
- Integracion en agentes con uso de herramientas: la plantilla ChatML con bloque `# Tools` y etiqueta `tool_call` permite invocar APIs y funciones externas en flujos automatizados.
- Generacion asistida de codigo en turcanes de desarrollo internos: el modelo ha sido calibrado con instrucciones de codigo Python, lo que le permite asistir en tareas de programacion basicas en el idioma del usuario.
- Resolucion de problemas matematicos paso a paso: el dataset gsm8k en la mezcla de calibracion le proporciona capacidad de razonamiento aritmetico con cadena de pensamiento.
- Chat de proposito general en turco en entornos sin GPU dedicada: las variantes Q4_K_M y Q5_K_M caben en GPU de consumo con 8-12 GB de VRAM.
- Prototipado rapido de asistentes locales via Ollama: el repositorio esta preparado para ejecucion inmediata con un unico comando, facilitando pruebas sin infraestructura adicional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K o similares) en la informacion disponible. La model card unicamente documenta la composicion del corpus de calibracion y afirma que las cuantizaciones Q8_0 y Q6_K retienen calidad practicamente indistinguible del BF16, sin cifras de evaluacion cuantitativas.

## Requisitos de hardware
- VRAM/RAM estimada segun cuantizacion:
  - Q8_0: tamano 9,60 GB, ~11,7 GB minimos.
  - Q6_K: tamano 7,70 GB, ~9,4 GB minimos.
  - Q5_K_M: tamano 6,81 GB, ~8,3 GB minimos.
  - Q4_K_M: tamano 5,97 GB, ~7,3 GB minimos.
- Cabe en GPU de consumo: si, en las variantes Q4_K_M y Q5_K_M en tarjetas con 8-12 GB de VRAM (por ejemplo RTX 4070, RTX 4080, RTX 4090). Q8_0 requiere ~12 GB, apropiado para RTX 4080/4090. GPUs de datacenter recomendadas para mayor concurrencia: A100, H100.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos soportados explicitamente en la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|---|
| Bilge-9B-Sohbet-v1-GGUF | 9,03B | 40.960 | Turco | Apache 2.0 | GGUF (Q8_0/Q6_K/Q5_K_M/Q4_K_M) | Cuantizado por ggufvault; base de samet1192 |
| samet1192/Bilge-9B-Sohbet-v1 | 9,03B | 40.960 | Turco | Apache 2.0 | BF16 / Transformers | Modelo base sin cuantizar; mayor tamaño en disco |
| BILGEM-AI/Bilge-9B-base | 9B (aproximado) | no disponible | no disponible | no disponible | no disponible | Modelo base pre-SFT de la linea origen |
| Otros modelos turbo-especificos comparables | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de alternativas equivalentes |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; los datasets de SFT (turkish-chat-sft-v4 y Marul-SFT-TR) no han sido analizados en la informacion proporcionada.
- Riesgo de alucinacion: presente como en cualquier modelo causal de 9B; el tamaño es insuficiente para garantizar fiabilidad factual en dominios especializados.
- Limitacion de idioma: el modelo solo declara soporte de turco (tr); el rendimiento en castellano u otros idiomas puede degradarse sustancialmente.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero se recomienda revisar la licencia del modelo base (BILGEM-AI/Bilge-9B-base) para confirmar compatibilidad heredada.
- Caveats de cuantizacion: la cuantizacion reduce precision; la model card solo afirma calidad "practicamente indistinguible del BF16" para Q8_0 sin datos de evaluacion que lo respalden.
- Datasets de calibracion en ingles (OpenHermes, gsm8k, python_code_instructions) mezclados con chat en turco pueden afectar a la distribucion linguistica esperada en produccion.
- El tamano del repo es de 30,1 GB, lo que exige espacio en disco considerable si se descargan todas las variantes.
- Es necesario descargar todos los shards (`00001-of-0000N.gguf`) cuando el archivo este dividido y pasar solo el primero al runtime.
- La configuracion de muestreo por defecto (temperature=0.6, top_p=0.9, top_k=40, repetition_penalty=1.0) debe respetarse para comportamiento esperado.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-GGUF
- Modelo base: https://huggingface.co/samet1192/Bilge-9B-Sohbet-v1
- Lineage upstream: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Archivo Q4_K_M recomendado: https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-GGUF/resolve/main/Bilge-9B-Sohbet-v1-Q4_K_M.gguf
- Dataset turco: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset Marul: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- llama.cpp: https://github.com/ggml-org/llama.cpp

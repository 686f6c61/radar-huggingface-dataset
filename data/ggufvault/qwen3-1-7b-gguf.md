# ggufvault/Qwen3-1.7B-GGUF

## Resumen

Qwen3-1.7B-GGUF es una version cuantizada en formato GGUF del modelo Qwen3-1.7B de Alibaba Qwen, preparada por el usuario ggufvault para su ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo original cuenta con 2.031.739.904 parametros y una ventana de contexto maxima de 40.960 tokens, lo que lo situa en la categoria de modelos pequenos capaces de mantener conversaciones largas en hardware de consumo.

La relevancia de esta ficha radica en que ofrece cuantizaciones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp a partir del modelo base Qwen/Qwen3-1.7B, con plantilla de chat ChatML "thinking-ready" y soporte de tool calling. El repositorio ocupa 5,0 GB e incluye plantilla Jinja2 embebida en los metadatos del tokenizer, lo que facilita el despliegue sin configuracion adicional en entornos de inferencia local.

La arquitectura subyacente es Qwen3ForCausalLM, un transformer causal con licencia Apache 2.0. El modelo esta pensado para generacion de texto conversacional, razonamiento con etiquetas think y llamadas a funciones, y su tamano permite ejecutarlo en GPU consumer con cuantizaciones de 4 a 6 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 2.031.739.904 (2,03 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien transformers) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-1.7B, derivado de Qwen/Qwen3-1.7B-Base, con arquitectura Qwen3ForCausalLM (transformer causal denso de 2,03 B de parametros). La model card de esta ficha no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO sobre el modelo original; esos datos corresponden al modelo base y no aparecen en la informacion disponible.

Lo que si documenta el repositorio es el proceso de cuantizacion: conversion estatica K-Quant mediante llama.cpp con corpus de calibracion "bartowski_v6", descrito como "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)". La composicion del dataset de calibracion combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla estratificada de chat multi-turno, llamadas a funciones, matematicas con cadena de pensamiento y codigo Python. La plantilla de chat ChatML se copia del modelo Qwen/Qwen3-1.7B (4.168 caracteres) y queda embebida en los metadatos del GGUF como tokenizer.chat_template, lista para su uso con --jinja. Los parametros de muestreo por defecto del generation_config.json son temperature=0.6, top_p=0.95 y top_k=20.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con etiquetas think (modo thinking) integrado en la plantilla de chat.
- Soporte de tool calling / function calling mediante bloques XML tool_call con argumentos en JSON.
- Capacidad de multi-step tool use, gestionada por la plantilla Jinja2 con logica de ultima consulta y respuestas de herramienta.
- Generacion de codigo y resolucion de problemas matematicos (segun la composicion del corpus de calibracion).
- Ejecucion local en runtime llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo gestiona dialogos multi-turno con hasta 40.960 tokens de contexto, lo que permite mantener historiales largos en aplicaciones de escritorio sin depender de la nube.
- Agente con llamadas a funciones: la plantilla ChatML incluye soporte nativo de tool_call en XML, adecuado para agentes que consultan APIs o bases de datos locales mediante integracion con llama.cpp u Ollama.
- Generacion de codigo asistida en IDE: con 2,03 B de parametros y cuantizacion Q4_K_M el modelo cabe en GPU consumer, permitiendo autocompletado y explicacion de codigo en entornos como LM Studio o Jan.
- Razonamiento matematico con cadena de pensamiento: el modo thinking y el corpus de calibracion con gsm8k lo hacen util para resolver problemas paso a paso en aplicaciones educativas.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones Q5_K_M y Q4_K_M reducen el peso del modelo para ejecutarlo en portatiles o mini-PC con 8-16 GB de RAM.
- Prototipado rapido de pipelines de IA: al ser compatible con endpoints y con la libreria transformers, sirve para validar flujos de generacion de texto antes de pasar a modelos mayores.
- Automatizacion de tareas de texto en local: clasificacion, resumen y reescritura en entornos con requisitos de privacidad, sin envio de datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 5,0 GB en total, por lo que cada cuantizacion individual es menor que ese tamano (Q4_K_M es la mas ligera y Q6_K la mas pesada).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU consumer: no disponible; el tamano del modelo (2,03 B) y las cuantizaciones de 4 a 6 bits son compatibles con GPU consumer, pero no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y transformers (segun la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; al ser un modelo de 2,03 B de parametros, cabe esperar mayor propension a errores que en modelos mayores, aunque no se aportan datos.
- Limitaciones de contexto o idioma: el contexto maximo es de 40.960 tokens; los idiomas soportados no estan documentados en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se detallan restricciones adicionales.
- Caveats para produccion: los pesos GGUF son cuantizaciones estaticas K-Quant generadas con un corpus de calibracion concreto ("bartowski_v6"); la calidad puede variar respecto al modelo en precision completa. Las cuantizaciones ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M) no estan en este repositorio, sino en ggufvault/Qwen3-1.7B-i1-GGUF. La fecha de actualizacion del repositorio es 2026-12-28 y no se documentan pruebas de calidad de las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-1.7B-GGUF
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/Qwen3-1.7B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp

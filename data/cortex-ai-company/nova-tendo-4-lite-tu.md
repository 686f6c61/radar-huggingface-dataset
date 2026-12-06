# Cortex-AI-Company/NOVA-Tendo-4-Lite-TU

## Resumen

NOVA-Tendo-4-Lite-TU es un ajuste fino (fine-tune) de Qwen2.5-14B-Instruct desarrollado por Cortex-AI-Company, orientado a dos tareas concretas: el llamamiento de funciones (tool calling) y la generacion de respuestas en JSON que respetan un esquema proporcionado por el usuario. El modelo no introduce una arquitectura nueva, sino que reutiliza el transformer decoder-only de Qwen2.5 con 14.770.033.664 parametros y lo especializa mediante QLoRA sobre el conjunto de datos sinteticos hermes-function-calling-v1.

La relevancia del modelo esta en su enfoque acotado: en lugar de competir en capacidades generales, se posiciona como un componente para pipelines de agentes que necesitan salidas estructuradas y decisiones de invocacion de herramientas. El entrenamiento se realizo con Unsloth y TRL sobre una unica GPU T4 gratuita de Colab, con secuencias de hasta 2048 tokens, batch efectivo de 8 y learning rate de 2e-4 en fp16, aplicando la perdida unicamente sobre las respuestas del asistente.

Se distribuye como pesos completos fusionados en safetensors bajo licencia Apache-2.0, con un tamano de repositorio de 29,6 GB. El modelo esta etiquetado unicamente para ingles, no publica resultados de benchmarks (BFCL, validez de JSON) y su model card advierte explicitamente de que el entrenamiento fue corto y de que debe medirse frente al modelo base antes de asumir mejoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino QLoRA fusionado |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de hasta 2048 tokens; contexto nativo de Qwen2.5-14B-Instruct no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el base se entreno desde una version bnb-4bit) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | unsloth/Qwen2.5-14B-Instruct-bnb-4bit |
| Dataset de entrenamiento | NousResearch/hermes-function-calling-v1 (5 configuraciones) |
| Hardware de entrenamiento | Colab T4 (gratuita) |
| Tamano del repositorio | 29,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-14B-Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y RoPE, sin componentes MoE ni mecanismos hibridos. Sobre esta base se aplico un ajuste fino con QLoRA usando Unsloth y TRL, partiendo de la version cuantizada a 4 bits del modelo base, y se publicaron los pesos completos fusionados en safetensors, de modo que el usuario final no necesita cargar adaptadores LoRA.

El corpus de entrenamiento es NousResearch/hermes-function-calling-v1 (Apache-2.0), empleando sus cinco configuraciones: llamamiento de funciones de un solo turno, de multiples turnos, el subconjunto Glaive 5k y dos conjuntos de modo JSON. Los datos son sinteticos y estan integramente en ingles. La configuracion de entrenamiento fue de secuencias de hasta 2048 tokens, batch efectivo de 8, learning rate de 2e-4, precision fp16 y calculo de la perdida solo sobre los turnos del asistente. No se documentan fases de RLHF ni DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Llamamiento de funciones (tool calling): recibe firmas de funciones y decide si es necesario invocar alguna, devolviendo la llamada en el formato `<tool_call>{"name": ..., "arguments": {...}}</tool_call>`.
- Llamadas multiples en un mismo turno: puede emitir varias invocaciones de herramientas en una sola respuesta.
- Modo JSON: acepta un JSON Schema en el system prompt y responde con un objeto JSON que sigue dicho esquema.
- Respuesta en texto plano cuando no se requiere ninguna herramienta.
- Soporte de conversaciones multi-turno con contexto de herramientas.
- Capacidad de extraccion de datos de texto hacia un esquema definido.
- Clasificacion y enrutamiento con salida legible por maquina.
- Capacidades multilingues: limitadas al ingles segun la model card; el comportamiento en ruso y kazajo se declara no probado.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Agentes con herramientas en produccion: el modelo puede recibir el catalogo de funciones de un backend y decidir que llamada ejecutar, devolviendo argumentos estructurados que un orquestador valide antes de invocar la API real. Es adecuado por su formato de salida explicito y su soporte de multiples llamadas por turno.
- Extraccion de datos estructurados: a partir de correos, tickets o transcripciones, se le pasa un JSON Schema con los campos objetivo y devuelve un objeto JSON relleno, util para poblar bases de datos o CRM con validacion posterior.
- Enrutamiento y clasificacion: en un sistema de triaje de solicitudes, el modelo puede clasificar la peticion y emitir la etiqueta o la accion en formato maquina-legible, integrandose en un pipeline de mensajeria.
- Chatbots con acceso a funciones internas: atencion al cliente o asistentes corporativos que necesitan consultar estado de pedidos, disponibilidad o datos de cuenta mediante llamadas a funciones, con fallback a respuesta en texto cuando no procede ninguna herramienta.
- Generacion de payloads para automatizacion: en flujos de CI/CD o RPA, el modelo puede transformar una instruccion en lenguaje natural en una llamada de funcion con argumentos concretos, siempre que un validador de esquema revise la salida antes de ejecutarla.
- Prototipado rapido de agentes en entornos con recursos limitados: al haberse entrenado en una T4 y publicarse en safetensors, sirve para experimentar con pipelines de tool calling en infraestructura modesta antes de escalar a modelos mayores.
- Normalizacion de datos heterogeneos: conversion de respuestas no estructuradas de APIs de terceros a un esquema comun interno mediante el modo JSON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas de BFCL y de validez de JSON no se han medido todavia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano, un modelo denso de 14,8B parametros requiere del orden de 28-30 GB en fp16, 14-16 GB en cuantizacion de 8 bits y 8-10 GB en cuantizacion de 4 bits, sin contar la cache KV.
- GPU recomendadas: para fp16, A100 40 GB, H100 o L40S; para cuantizacion de 4 bits, RTX 4090 (24 GB) o RTX 3090 (24 GB) resultan suficientes en la mayoria de configuraciones.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizaciones agresivas y contextos cortos, en GPUs de 12-16 GB.
- Opciones de despliegue: transformers, text-generation-inference (el modelo esta etiquetado como compatible con endpoints), vLLM, llama.cpp y Ollama previa conversion a GGUF, ya que el repositorio solo publica safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOVA-Tendo-4-Lite-TU | 14,77B | no disponible | Tool calling y JSON | Apache-2.0 | Hugging Face |
| Qwen2.5-14B-Instruct (base) | 14,7B | 32.768 tokens (segun documentacion de Qwen) | Instrucciones generales, con soporte nativo de tool calling | Apache-2.0 | Hugging Face |
| Hermes-2-Pro / Hermes-3 (NousResearch) | 8B-14B segun variante | no disponible | Tool calling y JSON | Apache-2.0 | Hugging Face |

La comparacion directa mas relevante es con su propio modelo base: NOVA-Tendo-4-Lite-TU parte de Qwen2.5-14B-Instruct, por lo que cualquier ventaja en tool calling debe demostrarse frente a el, algo que la model card reconoce que no se ha medido. Frente a la familia Hermes de NousResearch, que emplea el mismo corpus de entrenamiento, la diferencia principal es el modelo base y el regimen de entrenamiento, mas corto en el caso de NOVA-Tendo-4-Lite-TU.

## Limitaciones y advertencias

- No garantiza JSON valido: toda llamada y todos sus argumentos deben validarse antes de ejecutarse.
- Puede inventar valores de argumentos que el usuario no ha proporcionado.
- Entrenado unicamente en ingles; el comportamiento en otros idiomas, incluidos ruso y kazajo, no esta probado.
- El entrenamiento fue corto (una T4, batch efectivo 8), por lo que las mejoras frente al modelo base deben medirse empiricamente y no darse por supuestas.
- Riesgo de prompt injection: los resultados de herramientas provenientes de web o correo pueden contener instrucciones maliciosas; no debe permitirse ejecutar pagos, borrados u otras acciones irreversibles sin aprobacion humana.
- Datos de entrenamiento sinteticos: pueden no cubrir la distribucion real de las herramientas y esquemas del usuario.
- Licencia Apache-2.0 para el modelo y los datos, pero debe verificarse la licencia del modelo base antes de un uso comercial.
- Sin benchmarks publicados (BFCL, validez de JSON), lo que impide una evaluacion cuantitativa previa al despliegue.
- El repositorio solo ofrece safetensors; para usarlo con llama.cpp u Ollama es necesaria una conversion propia a GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cortex-AI-Company/NOVA-Tendo-4-Lite-TU
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-14B-Instruct-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- Qwen2.5-14B-Instruct: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct

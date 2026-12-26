# mangaba-ai/Mangaba-Zero-Ferramentas-32B

## Resumen

Mangaba-Zero-Ferramentas-32B es un adaptador LoRA de tipo PEFT, publicado por Mangaba AI, que se aplica sobre el modelo base Qwen/Qwen3-32B para especializarlo en llamada a herramientas (tool calling y function calling) y en el comportamiento de agentes. El adaptador pesa aproximadamente 0,1 GB, lo que confirma que no redistribuye los pesos completos del modelo base, sino unicamente las matrices delta del ajuste. El problema que resuelve es la fiabilidad en la seleccion de funcion, el rellenado de argumentos y la decision de no invocar ninguna herramienta cuando el peticion no la requiere.

El ajuste se realizo con SFT y LoRA (rango 16, alpha 32, tasa de aprendizaje 1e-4) durante una epoca, sobre dos GPU NVIDIA L40S en Brasil. Los datos de entrenamiento provienen de conjuntos abiertos: Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0), sin datos de clientes. El modelo maneja portugues (variante de Brasil) e ingles, y la licencia declarada es Apache-2.0, heredada en la practica del modelo base Qwen3-32B.

Su relevancia actual es acotada pero concreta: se trata de un adaptador ligero (0,1 GB) que se puede cargar sobre Qwen3-32B para pipelines de agentes con soporte nativo de portugues. El repositorio registra 49 descargas y 0 likes en el momento de la consulta, y fue creado el 6 de noviembre de 2026 y actualizado el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-32B; arquitectura del base no disponible en detalle |
| Parametros totales | 32B en el modelo base; adaptador LoRA de rango 16 (alpha 32), tamano de repo 0,1 GB |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-32B) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones GGUF/AWQ/GPTQ del adaptador) |
| Idiomas soportados | pt (portugues de Brasil), en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango (LoRA) con rango 16 y alpha 32, entrenado mediante SFT sobre el modelo base Qwen/Qwen3-32B. El entrenamiento se llevo a cabo durante una epoca con tasa de aprendizaje 1e-4 en dos GPU NVIDIA L40S, en infraestructura en Brasil. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas posteriores de RLHF o DPO.

Los datos de entrenamiento son conjuntos abiertos de llamada a funciones: Hermes function-calling v1 (licencia Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (licencia CC-BY-4.0). El dataset asociado al modelo es mangaba-ai/mangaba-ferramentas-sft. Destaca la inclusion explicita de un conjunto de "irrelevancia" (xLAM irrelevance) orientado a que el modelo no emita llamadas a herramientas en peticiones que no las necesitan, que es uno de los tres comportamientos que la model card evalua.

## Capacidades

- Llamada a herramientas y llamada a funciones: seleccion de la funcion correcta, rellenado de argumentos y emision de llamadas en formato estructurado.
- Deteccion de irrelevancia: capacidad de no invocar ninguna herramienta cuando el peticion no la requiere (evaluado con 15 casos sin herramienta adecuada).
- Agentes: el modelo esta etiquetado explicitamente como orientado a agentes y razonamiento multi-paso, aunque no se documenta un protocolo de agente concreto.
- Generacion de texto conversacional, heredada del modelo base Qwen3-32B.
- Multilingue limitado: portugues (Brasil) e ingles como idiomas declarados.
- Sin capacidades documentadas de vision, audio ni modo de razonamiento (thinking) mas alla de las del modelo base, que no se detallan en la informacion disponible.

## Casos de uso

- Agentes de atencion al cliente en portugues: el adaptador permite que Qwen3-32B invoque funciones de consulta de pedidos, estado de cuenta o apertura de tickets con argumentos correctamente rellenados, y que responda sin herramienta cuando la consulta es puramente informativa, gracias al entrenamiento con casos negativos de xLAM irrelevance.
- Orquestacion de herramientas en backends brasileños: integracion en pipelines realmente desplegados en datacenter o on-premises en Brasil, coherente con la propuesta de Mangaba AI, cargando el adaptador de 0,1 GB sobre una instancia de Qwen3-32B ya existente.
- Automatizacion de tareas administrativas: conversion de solicitudes en portugues en llamadas a funciones internas (creacion de registros, consultas de calendario, notificaciones) sin necesidad de reentrenar el modelo base.
- Enrutado de peticiones en un pipeline multi-agente: usar el adaptador como capa de decision que distingue entre solicitudes que requieren una herramienta concreta y solicitudes que deben resolverse por generacion de texto libre.
- Prototipado rapido de agentes en entornos de desarrollo: al tratarse de un LoRA de 0,1 GB, es ligero de distribuir y versionar, lo que facilita iterar sobre la capa de funciones sin mover los pesos completos del base.
- Evaluacion comparativa de tool calling en portugues: util como linea base ajustada frente al Qwen3-32B original en tareas de seleccion de funcion y precision de argumentos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto fuera de entrenamiento de 30 casos de llamada y 15 casos sin herramienta adecuada:

| Metrica | Qwen3-32B original | Ajustado (Mangaba-Zero-Ferramentas-32B) |
|---|---|---|
| Seleccion de la herramienta correcta | 90% | 100% |
| Llamada exacta (argumentos correctos) | 80% | 90% |
| No invoca cuando no debe | 100% | 100% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BFCL y similares) en la informacion disponible. El tamano reducido de la evaluacion (30 + 15 casos) limita la significancia estadistica de las cifras.

## Requisitos de hardware

- VRAM estimada para el modelo base Qwen3-32B: del orden de 64 GB en precision bf16; el adaptador LoRA anade un consumo despreciable (0,1 GB en disco) sobre esa cifra.
- GPU recomendadas: NVIDIA A100 80 GB, H100 80 GB o multi-GPU (2x L40S de 48 GB como en el entrenamiento). No cabe en una GPU consumer individual en bf16.
- Opciones de despliegue: inferencia PEFT sobre el base con vLLM o TGI; la informacion no documenta soporte verificado en llama.cpp ni Ollama para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling especializado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Zero-Ferramentas-32B | LoRA sobre 32B | No disponible | Si (LoRA dedicado, pt+en) | Apache-2.0 | Hugging Face (mangaba-ai) |
| Qwen3-32B (base) | 32B | Heredada, no detallada aqui | Parcial (funcion original) | Apache-2.0 | Hugging Face (Qwen) |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Evaluacion muy pequena: 30 casos con herramienta y 15 sin herrambienta, lo que hace que las mejoras del 90% al 100% y del 80% al 90% puedan no generalizar.
- Alcance de idioma adaptado: el adaptador esta afinado para portugues de Brasil e ingles; el rendimiento en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion de argumentos: aunque reduce llamadas incorrectas, un 90% de precision en argumentos implica un 10% de riesgo de argumentos erroneos en el conjunto de evaluacion.
- Dependencia del modelo base: el adaptador no es autonomo, requiere cargar Qwen/Qwen3-32B, con los requisitos de licencia y hardware del base.
- Estado empresarial del autor y titularidad en transicion puede cambiar sin aviso.
- Sin cuantizaciones documentadas ni datos de latencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Zero-Ferramentas-32B
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Coleccion "Agentes e chamada de ferramentas": https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc
- Dataset de entrenamiento: https://huggingface.co/datasets/mangaba-ai/mangaba-ferramentas-sft
- Organizacion en Hugging Face: https://huggingface.co/mangaba-ai
- Sitio del autor: https://www.mangaba.ia.br

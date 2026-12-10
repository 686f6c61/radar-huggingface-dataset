# mradermacher/NLE-1.0-i1-GGUF

## Resumen

NLE-1.0 es un modelo de lenguaje de aproximadamente 8.950 millones de parametros, afinado mediante LoRA sobre una base no especificada y especializado en ingenieria de redes y administracion de dispositivos Cisco IOS-XE. El modelo original lo desarrolla el autor a290, mientras que esta ficha corresponde a la cuantizacion GGUF publicada por mradermacher, que genera versiones con imatrix (importance matrix) para reducir el peso de los pesos manteniendo la calidad de inferencia.

El modelo se entrena sobre el dataset allenai/tulu-3-sft-mixture, un corpus de instrucciones de proposito general, y se especializa mediante el tag de dominio "networking" e "ios-xe". Su relevancia practica reside en que ofrece un asistente conversacional orientado a tareas de configuracion, diagnostico y automatizacion de redes, empaquetado en formato GGUF para su ejecucion local con llama.cpp y derivados.

Esta publicacion concreta es una cuantizacion de terceros (no el modelo original) con licencia Apache 2.0, lo que facilita su despliegue en entornos de produccion y laboratorio sin restricciones comerciales adicionales. El repositorio ocupa 37,4 GB e incluye un fichero imatrix util para generar cuantizaciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_M, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, i1-Q2_K_S, i1-IQ2_M, i1-IQ2_S, i1-IQ2_XS, i1-IQ2_XXS, i1-IQ1_S, i1-IQ1_M, i1-Q4_0, i1-Q4_1 (lista segun metadatos del autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del transformer (numero de capas, dimensiones, atencion, etc.). Se sabe que el modelo base es a290/NLE-1.0, afinado mediante LoRA (Low-Rank Adaptation) sobre el dataset allenai/tulu-3-sft-mixture, un corpus de instrucciones de proposito general de AllenAI. El ajuste fino se orienta a dominios de redes e IOS-XE, segun los tags del repositorio.

Esta publicacion es una cuantizacion de mradermacher, que aplica cuantizacion con imatrix (importance matrix) para preservar la calidad en niveles bajos de bits. El proceso de cuantizacion sigue el flujo habitual de llama.cpp: conversion desde safetensors a GGUF y generacion de multiples variantes de cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Asistencia especializada en ingenieria de redes y administracion de dispositivos Cisco IOS-XE.
- Soporte de instrucciones y dialogo multi-turno (formato conversacional).
- Capacidad de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponibles. La model card menciona "vision model" en una nota generica de plantilla, pero no hay evidencia de que este modelo concreto tenga capacidades de vision; el dato no debe considerarse confirmado.

## Casos de uso

- Asistencia a administradores de red: el modelo puede responder consultas sobre configuracion de dispositivos Cisco IOS-XE, explicar comandos y ayudar a diagnosticar problemas, gracias a su ajuste fino en el dominio de redes.
- Generacion de plantillas de configuracion: util para redactar borradores de configuracion de interfaces, VLAN, ACL o routing, que el ingeniero revisa antes de aplicar.
- Documentacion tecnica: redaccion y resumen de procedimientos de red, guias de troubleshooting y notas de cambios en ingles.
- Chat de soporte interno: atencion a tecnicos de red en un entorno controlado, con el modelo desplegado localmente para evitar enviar datos sensibles a la nube.
- Formacion y laboratorio: entorno de practicas para ingenieros junior que necesitan explicaciones paso a paso sobre IOS-XE.
- Automatizacion de scripts: apoyo en la generacion de scripts de automatizacion (por ejemplo, Python con Netmiko o Ansible) aunque la calidad debe validarse manualmente.
- Despliegue en entornos con recursos limitados: las cuantizaciones i1-Q4_K_M o i1-IQ4_XS permiten ejecutar el modelo en GPU de consumo o incluso CPU, facilitando pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion):
  - i1-Q2_K (~4,0 GB): apto para GPU de 6-8 GB o CPU con RAM suficiente.
  - i1-IQ3_M (~4,6 GB): GPU de 6-8 GB.
  - i1-Q4_K_M / i1-IQ4_XS (~5-6 GB estimados): GPU de 8 GB.
  - i1-Q5_K_M / i1-Q6_K (~6-8 GB estimados): GPU de 12 GB o superior.
  - i1-Q8_0 (si existiera): ~9-10 GB, GPU de 12-16 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100 para mayor throughput.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF limitado), TGI (requiere conversion a safetensors).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NLE-1.0-i1-GGUF (este) | ~8,95 B | no disponible | Apache 2.0 | GGUF | Especializado en redes/IOS-XE, solo ingles |
| Llama 3.1 8B Instruct | 8 B | 128K | Llama 3.1 Community | safetensors, GGUF | Proposito general, multilingue, benchmarks publicos |
| Mistral 7B Instruct | 7,3 B | 32K | Apache 2.0 | safetensors, GGUF | Proposito general, amplia comunidad |
| Qwen2.5 7B Instruct | 7,6 B | 128K | Apache 2.0 | safetensors, GGUF | Proposito general, multilingue, tool calling |

La comparacion con Llama 3.1 8B, Mistral 7B y Qwen2.5 7B es orientativa por tamano; no se dispone de datos de rendimiento de NLE-1.0 que permitan una comparacion cuantitativa. Su ventaja diferencial es la especializacion en redes e IOS-XE, a costa de un alcance limitado al ingles y a un dominio concreto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre tulu-3-sft-mixture puede heredar sesgos de ese corpus.
- Riesgo de alucinacion: alto en un modelo de ~9 B especializado; las respuestas sobre comandos IOS-XE deben verificarse antes de aplicarlas en produccion.
- Limitaciones de contexto: la longitud de contexto no esta documentada; no se debe asumir una ventana larga.
- Idioma: solo ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base a290/NLE-1.0 y del dataset de entrenamiento.
- Caveat de produccion: es una cuantizacion de terceros; la calidad puede diferir del modelo original en safetensors. Validar en el caso de uso concreto antes de desplegar.
- La mencion "vision model" de la model card parece una nota generica de plantilla; no se debe asumir capacidad de vision sin confirmacion.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/NLE-1.0-i1-GGUF
- Modelo base: https://huggingface.co/a290/NLE-1.0
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/NLE-1.0-GGUF
- Pagina de resumen del autor de cuantizaciones: https://hf.tst.eu/model#NLE-1.0-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

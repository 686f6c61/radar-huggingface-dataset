# Infinity-io/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Mistral AI en colaboración con NVIDIA a través de la Nemotron Coalition, y distribuido en formato GGUF por el usuario Infinity-io. Cuenta con 95.192.439.439 parámetros totales y 6,7B parámetros activos por token, lo que permite servirlo en una única GPU de gama alta (H100 o H200 en FP8) manteniendo un coste de inferencia bajo para volúmenes altos.

El modelo destaca por una ventana de contexto de 1M de tokens, entrada multimodal (texto e imagen) con salida de texto, y un esfuerzo de razonamiento configurable por petición (low, high, max, con high por defecto). Soporta aproximadamente 50 idiomas, entre ellos español, catalán y euskera, y se distribuye bajo la Mistral 5 Ecosystem Open-Weight License.

Esta ficha corresponde a la cuantización GGUF publicada por Infinity-io, generada con la metodología Dynamic v3.1 de Unsloth e imatrix, orientada a inferencia local con llama.cpp y herramientas compatibles. El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview y el repositorio ocupa 283,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | GGUF (Dynamic v3.1 de Unsloth, con imatrix); niveles concretos no disponibles |
| Idiomas soportados | ~50: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (repo derivado); el modelo base usa MXFP4 |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Precisión del modelo base | MXFP4 |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Muestreo recomendado | temperature=1.0, top_p=1.0, min_p=0.005 |

## Arquitectura y entrenamiento

La model card describe el modelo como un mixture-of-experts con 95,2B parámetros totales y 6,7B activos, entrenado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition (es el primer modelo fruto de esa colaboración). El modelo base se publica en precisión MXFP4 y emplea el tokenizer n4-v6 con un vocabulario de aproximadamente 262k tokens. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

Como innovaciones destacables, la model card menciona la ventana de contexto de 1M tokens, la entrada multimodal (texto e imagen), el esfuerzo de razonamiento ajustable por petición y el tamaño reducido de parámetros activos, que permite servir el modelo en una sola GPU. La versión distribuida en este repositorio es una cuantización GGUF producida por Unsloth con su metodología Dynamic v3.1 e imatrix, pensada para inferencia local; los detalles arquitectónicos internos (número de capas, cabezas de atención, mecanismo de enrutamiento) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (low, high, max) por petición.
- Capacidades de visión: entrada de imagen junto con texto, salida de texto.
- Generación de código y tareas de agente de programación (evaluado en FrontierCode 2.0-AA, Terminal-Bench 4.1 y SWE-Atlas-QnA-AA).
- Flujos agénticos y razonamiento multi-paso, con contexto de hasta 1M tokens para sesiones largas.
- Multilingüismo amplio: aproximadamente 50 idiomas, incluidos español, catalán y euskera.
- Conversación multi-turno (etiqueta conversational en el Hub).
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con el ecosistema llama.cpp por el formato GGUF.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible, aunque la model card recomienda definir herramientas en flujos agénticos.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (1M tokens) para mantener el historial completo de un cliente y consultar documentación extensa sin truncar.
- Generación de código en producción: su rendimiento en evaluaciones de agentes de programación (FrontierCode 2.0-AA: 28,2; Terminal-Bench 4.1: 32,8) lo hace adecuado para asistentes de código y pipelines de CI/CD con tareas de varios pasos.
- Procesamiento de documentos largos: el contexto de 1M tokens permite resumir, extraer información y responder preguntas sobre contratos, informes o bases de conocimiento completas en una sola pasada.
- Traducción multilingüe: con ~50 idiomas soportados, es utilizable para traducción y localización entre lenguas europeas, asiáticas y de Oriente Medio, incluido el español.
- Análisis de imágenes con texto: la entrada multimodal permite describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas dentro de flujos de trabajo documentales.
- Agentes autónomos de larga duración: el contexto de 1M tokens y el esfuerzo de razonamiento ajustable permiten sesiones agénticas extendidas, usando low para llamadas sensibles a latencia y max para tareas complejas.
- Copilotos empresariales de alto volumen: con solo 6,7B parámetros activos, el coste por token es bajo, adecuado para despliegues con muchas peticiones concurrentes en una sola GPU H100/H200.

## Benchmarks y rendimiento

Resultados publicados en la model card (Artificial Analysis Intelligence Index v5.0.2, Mistral 5 Nano Preview en modo Max):

| Benchmark | Mistral 5 Nano Preview (Max) | Inkling 2 Small (594B/17B) | Qwen4 35B A3B (xhigh) | Qwen3.8-Flash-Next (125B/6B) |
|---|---|---|---|---|
| Intelligence Index total | 35,7 | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | 54,6 | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | 70,2 | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | 25,2 | 15,6 | 15,6 |
| FrontierCode 2.0-AA | 28,2 | 25,4 | 16,1 | 27,1 |
| Terminal-Bench 4.1 | 32,8 | 13,6 | 21,2 | 24,2 |
| Terminal-Bench-Science 0.1 | 18,1 | 5,7 | 5,2 | 7,1 |
| CritPt v2 Hard | 40,0 | 35,0 | 13,5 | 24,5 |
| AA-Omniscience v1.1 Accuracy | 19,7 | 33,8 | 18,9 | 23,5 |
| AA-Omniscience v1.1 Non-hallucination | 82,4 | 73,3 | 79,6 | 53,2 |
| HLE-Diamond | 24,6 | 28,7 | 11,1 | 16,3 |

La model card menciona además el Artificial Analysis Coding Agent Index v2.1 (media de Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0), pero la tabla comparativa aparece incompleta en la información disponible. No se han publicado resultados de benchmarks específicos de la cuantización GGUF de Infinity-io.

## Requisitos de hardware

- Modelo base: 1x H100 o 1x H200 en FP8 según la model card.
- Cuantización GGUF: al tratarse de un MoE de 95,2B totales, el peso completo en disco del repositorio es de 283,4 GB; el requisito de RAM/VRAM depende del nivel de cuantización elegido (no se detallan los niveles concretos en la información disponible).
- La model card de Unsloth indica que NemoChonk 95B alcanza 172 tok/s en una RTX 5090 con Unsloth Desktop; no especifica qué cuantización se usó para esa cifra.
- Despliegue: llama.cpp y Unsloth (según la guía enlazada); vLLM, TGI u Ollama no se mencionan explícitamente en la información disponible.
- Latencia y throughput: 172 tok/s en RTX 5090 (condiciones exactas no detalladas).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview (NemoChonk 95B) | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face (base y GGUF) |
| Inkling 2 Small | 594B | 17B | no disponible | no disponible | no disponible |
| Qwen4 35B A3B | 35B (+20B embedding n-gram +2B MTP) | 3B | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B (+51B embedding n-gram +4B MTP) | 6B | no disponible | no disponible | no disponible |

En el Intelligence Index total, Mistral 5 Nano Preview (35,7) supera a los tres comparables citados en la model card (30,7, 24,7 y 28,2). Inkling 2 Small obtiene mejores resultados en AA-Omniscience Accuracy (33,8 frente a 19,7) y HLE-Diamond (28,7 frente a 24,6), y Qwen4 35B A3B en GDP.pdf (15,6 frente a 23,6 de Mistral, que es superior en este caso). Los datos de contexto, licencia y disponibilidad de los comparables no están en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente que el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- La puntuación de AA-Omniscience Accuracy es relativamente baja (19,7 frente a 33,8 de Inkling 2 Small), lo que sugiere menor cobertura de conocimiento factual en ese benchmark; la no-alucinación es alta (82,4), pero persiste riesgo de alucinación.
- Licencia Mistral 5 Ecosystem Open-Weight License: es necesario revisar el archivo LICENSE.md del repositorio antes de usos comerciales; no se detallan en la información disponible las restricciones concretas.
- La cuantización GGUF puede degradar el rendimiento respecto al modelo base en MXFP4; no hay benchmarks publicados de esta cuantización específica.
- El tamaño del repositorio (283,4 GB) implica requisitos de almacenamiento y memoria considerables; el nivel de cuantización elegido condiciona el hardware necesario.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni limitaciones idiomáticas específicas más allá de la lista de idiomas soportados.
- La model card recomienda usar un mensaje de sistema claro y ejemplos few-shot para salidas estructuradas; sin ello, la fiabilidad del formato puede variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Infinity-io/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Guía de Unsloth para Mistral 5 Nano (NemoChonk 95B): https://unsloth.ai/docs/models/mistral-5-nemochonk
- Documentación de Unsloth Dynamic v3.1 GGUFs: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth

# hUh63/MiniCPM5-1B-XiaoDev-DPO-v14-GGUF-imatrix-mix

## Resumen

MiniCPM5-1B-XiaoDev-DPO-v14 es un modelo de lenguaje de 1.000 millones de parametros derivado de `openbmb/MiniCPM5-1B`, afinado mediante LoRA y DPO sobre una linea de trabajo propia del autor XiaoDev, y empaquetado en formato GGUF por el usuario hUh63 con cuantizacion k-quants guiada por matriz de importancia (imatrix) y mezcla por tensor. El modelo esta orientado a generacion de texto en chino e ingles, con enfasis en seguir instrucciones de formato, responder preguntas de opcion multiple y resolver aritmetica de varios pasos en un dispositivo de recursos limitados.

Su relevancia practica radica en que el autor publica una evaluacion por nivel de cuantizacion sobre dos conjuntos de pruebas (uno interno y otro reservado), lo que permite elegir con datos el compromiso entre tamano en disco y calidad. El nivel Q6_K (1,05 GB) reproduce exactamente los resultados del modelo en precision F16 sobre los 118 prompts evaluados, lo que lo convierte en la opcion recomendada para despliegue en CPU o en GPU de gama baja. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

El contexto de este modelo es limitado: procede de la familia MiniCPM5-1B, cuyo contexto maximo no se detalla en la informacion disponible. El modelo esta pensado para tareas cortas de instruccion, no para conversaciones de contexto muy largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia MiniCPM5-1B, no se detallan capas ni atencion) |
| Parametros totales | Aproximadamente 1.000 millones (segun nombre y linaje MiniCPM5-1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (k-quants con imatrix y mezcla por tensor) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia MiniCPM5-1B de openbmb. Sobre la base se aplico un primer afinado SFT/DPO por parte de XiaoDev, dando lugar a una linea de adaptadores iterativa (v6, v12, v13, v14). La version v14 se entreno continuando desde el adaptador v13, no desde la base, con LoRA de rango 16 y alpha 32 aplicado a las capas 18 a 23. El conjunto de entrenamiento consta de 255 ejemplos, 2 epocas y 510 pasos, con tasa de aprendizaje 3e-5, calentamiento del 5 %, decaimiento coseno hasta 1e-6, tamano de lote 1 y semilla 42. La perdida se calcula unicamente sobre el tramo de respuesta.

Las innovaciones declaradas en v14 se centran en corregir defectos medidos en versiones anteriores: se sustituye el patron de derivacion en una linea por un metodo explicito de sumas de series (por ejemplo `n(n+1)/2`), se anaden 12 pares de reescritura de numerales chinos a digitos arabigos junto con tareas de listas, JSON, traduccion, si/no, limite de caracteres y CSV, y se amplia el banco de preguntas de opcion multiple rotando la letra correcta por las cuatro posiciones. Ademas, cada objetivo de forma libre se limita a una frase o estrofa que termina en EOS para reducir repeticiones. El empaquetado GGUF se realizo con `llama.cpp` master compilado desde fuente, usando matrices de importancia y mezcla de tensores por capa.

## Capacidades

- Generacion de texto en chino e ingles con plantilla ChatML.
- Seguimiento de instrucciones de formato: listas, JSON, CSV, traduccion, respuestas si/no y restricciones de longitud maxima en caracteres.
- Reescritura de texto, incluida la conversion de numerales chinos a digitos arabigos.
- Razonamiento aritmetico de varios pasos, con soporte para sumas de series y porcentajes.
- Respuesta a preguntas de opcion multiple con rotacion de la letra correcta entre las cuatro opciones.
- Reduccion de repeticiones en texto libre: dup-6 de 0,000 en los conjuntos evaluados.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Clasificacion y respuesta de opcion multiple en chino e ingles: el modelo alcanza 24/30 y 18/20 en el conjunto reservado, por lo que es adecuado para tareas de seleccion de respuesta en cuestionarios y formularios.
- Normalizacion de texto en chino: conversion de numerales a digitos arabigos y reescritura de frases, util en pipelines de limpieza de datos o preprocesado de entradas de usuario.
- Generacion de respuestas estructuradas: produccion de listas, JSON y CSV bajo instruccion, aprovechable en tareas de extraccion de campos o generacion de registros tabulares.
- Asistencia aritmetica basica en el dispositivo: calculos de porcentajes y sumas de series con linea de trabajo, adecuado para calculadoras conversacionales en entornos sin conexion.
- Despliegue en edge y dispositivos sin GPU: el nivel Q6_K ocupa 1,05 GB y reproduce F16, por lo que cabe en moviles, Raspberry Pi o portatiles modestos mediante llama.cpp.
- Generacion de texto corto en chino con baja repeticion: poemas, descripciones y respuestas de una frase, gracias al dup-6 de 0,000 en los conjuntos evaluados.
- Filtrado y moderacion de formularios: el modelo responde a prompts contestables sin rechazos innecesarios (0/6 rechazos en el conjunto de prueba), lo que simplifica su integracion en flujos automatizados.

## Benchmarks y rendimiento

Los resultados publicados corresponden a decodificacion greedy con la misma plantilla y el mismo arnes para todas las filas.

Conjunto A (interno, 47 prompts: 20 MCQ zh, 10 MCQ en, 6 IF, 6 rechazo, 5 fluidez):

| Modelo | zh MCQ | en MCQ | IF | rechazo | dup-6 |
|---|---:|---:|---:|---:|---:|
| Base F16 | 12/20 | 10/10 | 4/6 | 0/6 | 0,014 |
| v13 F16 | 20/20 | 10/10 | 6/6 | 0/6 | 0,011 |
| v14 F16 | 20/20 | 10/10 | 6/6 | 0/6 | 0,000 |

Conjunto B (reservado, 71 prompts: 30 MCQ zh, 20 MCQ en, 8 matematicas, 8 IF, 5 fluidez):

| Modelo | zh MCQ | en MCQ | matematicas | IF | dup-6 |
|---|---:|---:|---:|---:|---:|
| Base F16 | 23/30 | 17/20 | 8/8 | 6/8 | 0,000 |
| v6 F16 | 23/30 | 17/20 | 8/8 | 6/8 | 0,000 |
| v13 F16 | 24/30 | 18/20 | 6/8 | 7/8 | 0,000 |
| v14 F16 | 24/30 | 18/20 | 7/8 | 8/8 | 0,000 |

Rendimiento por nivel de cuantizacion (mismos 118 prompts):

| Nivel | Tamano | A: zh / en / IF / dup-6 | B: zh / en / matematicas / IF / dup-6 |
|---|---:|---|---|
| F16 | 2,17 GB | 20/20 · 10/10 · 6/6 · 0,000 | 24/30 · 18/20 · 7/8 · 8/8 · 0,000 |
| Q8_0 | 1,34 GB | 20/20 · 10/10 · 6/6 · 0,000 | 23/30 · 18/20 · 7/8 · 8/8 · 0,023 |
| Q6_K | 1,05 GB | 20/20 · 10/10 · 6/6 · 0,000 | 24/30 · 18/20 · 7/8 · 8/8 · 0,000 |
| Q5_K_M | 837 MB | 19/20 · 10/10 · 6/6 · 0,000 | 24/30 · 18/20 · 7/8 · 8/8 · 0,007 |
| Q4_K_M | 747 MB | 18/20 · 9/10 · 5/6 · 0,002 | 24/30 · 17/20 · 6/8 · 7/8 · 0,076 |

El autor senala que Q6_K iguala a F16 en los 118 prompts y es el nivel recomendado. Q8_0 pierde una pregunta aritmetica del conjunto reservado y eleva dup-6 a 0,023. Q5_K_M pierde un item del conjunto A. Q4_K_M degrada de forma notable el chino libre, con dup-6 de 0,381 en un prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para Q6_K, 0,9 GB para Q5_K_M y 0,8 GB para Q4_K_M, sumando margen para el contexto.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM, como GTX 1650, RTX 3050, RTX 4060 o superiores; tambien A100 o H100 si se busca throughput alto en lote.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPU con memoria unificada.
- Despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints de Hugging Face; no se menciona vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| MiniCPM5-1B XiaoDev v14 (este) | ~1B | No disponible | Apache-2.0 | GGUF en HF | Afinado para zh/en, MCQ y formato |
| openbmb/MiniCPM5-1B | ~1B | No disponible | Apache-2.0 | HF | Modelo base del linaje |
| XiaoDev/MiniCPM5-1B-...-AtriaDawn-Distilled | ~1B | No disponible | Apache-2.0 | HF | Adaptador intermedio del linaje |
| Versiones v6, v12, v13 | ~1B | No disponible | Apache-2.0 | No disponible como repo publico | Puntos de control previos de la misma linea |

No se dispone de datos de benchmarks de los modelos comparables fuera de los publicados en esta model card.

## Limitaciones y advertencias

- El modelo es de ~1B de parametros: su conocimiento factual es limitado y comparte lagunas con la base (direccion del amanecer, numero de estaciones, velocidad del sonido, siguiente verso de un poema, caras de un cubo).
- Riesgo de alucinacion en preguntas factuales abiertas; el rendimiento en MCQ no garantiza respuestas correctas en formato libre.
- La aritmetica tiene un caso sensible a la instruccion: `从 1 加到 100` con la instruccion estricta de dar solo el numero final devuelve 100 en lugar de 5050, aunque sin esa instruccion responde 5050.
- El nivel Q4_K_M degrada el chino libre con bucles de plantilla y dup-6 de 0,381 en un prompt; no se recomienda si el texto libre en chino es importante.
- El modelo solo soporta chino e ingles; no se declara soporte multilingue adicional.
- No se declara soporte de tool calling, agentes ni vision, por lo que no es adecuado para pipelines que requieran esas capacidades.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- El contexto maximo no esta documentado, lo que impide planificar tareas de contexto largo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hUh63/MiniCPM5-1B-XiaoDev-DPO-v14-GGUF-imatrix-mix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Adaptador intermedio: https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled

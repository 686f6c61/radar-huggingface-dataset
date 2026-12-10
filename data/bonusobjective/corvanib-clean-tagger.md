# bonusobjective/corvanib-clean-tagger

## Resumen

corvanib-clean-tagger es un conjunto de dos modelos de etiquetado de secuencias (token classification) desarrollados por Bonus Objective para Corvanib, una aplicación privada de dictado para macOS. No son modelos generativos: son encoders bidireccionales ModernBERT/Ettin de 68M y 32M parámetros con cabezas de etiquetado de edición (CRF de acciones, puntuación por pares, capitalización e ITN tipado en BIO) que limpian transcripciones crudas de voz a texto en una sola pasada hacia delante.

Su relevancia radica en que resuelven la limpieza de dictado sin generación de texto, lo que elimina por diseño la alucinación, los bucles y la respuesta a preguntas dictadas. Al no tener cabeza generativa, se ejecutan en CPU en pocos milisegundos y se distribuyen como Core ML INT8 (`.mlpackage`) para inferencia en el dispositivo, con tamaños de 63,6 MB (68M) y 30,5 MB (32M).

Ambos modelos derivan de jhu-clsp/ettin-encoder-68m y jhu-clsp/ettin-encoder-32m (arquitectura ModernBERT, Apache 2.0), afinados por Bonus Objective para limpieza de dictado y exportados a Core ML con cuantización INT8 de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT / Ettin (encoder bidireccional) con cabezas de etiquetado y CRF |
| Parametros totales | 68M (variante grande) y 32M (variante pequena) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | secuencia dinamica de 3 a 512 tokens |
| Tipos de cuantizacion | INT8 (pesos) para Core ML |
| Idiomas soportados | en (ingles; el renderizador ITN es de ingles britanico) |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML `.mlpackage` (INT8) empaquetado en `.zip`, mas `runtime.json` y tokenizer GPT-2 byte-level BPE |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT/Ettin afinado para etiquetado de secuencias. Una sola pasada Core ML sobre `[CLS] atomos... [SEP]` produce cinco tensores alineados a tokens, leidos en el primer sub-token de cada atomo de palabra: `action_logits` `[1, T, 5]` (CRF SBIEO de 5 estados: `KEEP`, `S_DEL`, `B_DEL`, `I_DEL`, `E_DEL` para eliminar muletillas, tartamudeos, palabras de puntuacion hablada y autocorrecciones), `left_punct_proj` y `right_punct_proj` `[1, T, 64]` cada uno (clasificador lineal `131 -> 17` sobre pares de atomos adyacentes para puntuacion, saltos de linea/parrafo y guiones de union), `case_logits` `[1, T, 4]` (`KEEP_RAW`, `LOWER`, `CAP_FIRST`, `ALL_CAPS`) y `span_logits` `[1, T, 15]` (spans BIO `NUM`, `PRICE`, `TIME`, `PCT`, `ORD`, `SMALL`, `EMAIL` formateados por un renderizador ITN de gramatica cerrada en ingles britanico).

El pipeline combina la salida del modelo con vetos de seguridad deterministas y coincidencia de vocabulario pre/post en CorvanibCore (Swift puro, sin Python). El tokenizador es GPT-2 byte-level BPE con normalizacion `NFC`. El modelo se ejecuta con `.cpuOnly` y longitud de secuencia dinamica. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO (no aplicable en un modelo de etiquetado sin generacion).

## Capacidades

- Etiquetado de limpieza de dictado: eliminacion de muletillas, tartamudeos, palabras de puntuacion hablada y autocorrecciones mediante CRF de acciones de 5 estados.
- Puntuacion y formato: insercion de puntuacion, saltos de linea y parrafos, y guiones de union mediante clasificador por pares.
- Capitalizacion: cuatro clases (`KEEP_RAW`, `LOWER`, `CAP_FIRST`, `ALL_CAPS`).
- Normalizacion ITN: formateo de numeros, precios, horas, porcentajes, ordinales, cantidades pequenas y correos electronicos mediante spans BIO y renderizador de gramatica cerrada.
- Ejecucion en el dispositivo: inferencia en una sola pasada sobre CPU, sin generacion de texto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni vision/audio (no es un modelo generativo).
- Multilingue: solo ingles (en); el ITN esta orientado a ingles britanico.

## Casos de uso

- Limpieza de dictado en aplicaciones macOS: integracion del `.mlpackage` en una app nativa para transformar transcripciones crudas de voz a texto en texto limpio y puntuado en pocos milisegundos, sin salir del dispositivo.
- Procesamiento por lotes de transcripciones: aplicar el etiquetador a ficheros de transcripcion existentes para eliminar muletillas y corregir puntuacion y mayusculas, aprovechando la latencia de 5,7-11,1 ms por caso en Apple M5.
- Normalizacion de entidades en notas de voz: conversion de numeros, horas, precios y correos electronicos dictados a formato escrito mediante los spans BIO y el renderizador ITN.
- Edicion de texto asistida en editores: uso de las etiquetas de accion para sugerir eliminaciones de fragmentos redundantes o autocorrecciones sin reescribir el texto completo.
- Preprocesado para pipelines de NLP: limpieza determinista de transcripciones antes de alimentar otros sistemas (buscadores, resumidores) sin riesgo de alucinacion.
- Herramientas de accesibilidad: limpieza en tiempo real de entrada por voz en entornos con recursos limitados, al caber en 31-64 MB y ejecutarse en CPU.
- Prototipado de interfaces de voz: su naturaleza de etiquetado cerrado permite integrarlo en flujos de dictado donde se requiere passthrough fiable de texto limpio (86,3-88,4% en el conjunto de prueba).

## Benchmarks y rendimiento

Resultados publicados en la model card (Apple M5, Core ML `.cpuOnly`), comparando con LLMs GGUF del mismo autor:

| Benchmark | Metrica | 350M v2 LLM (Q8, 379 MB) | Tagger 32M (INT8, 31 MB) | Tagger 68M (INT8, 64 MB) | 1.7B LLM (Q8, 1.85 GB) |
|---|---|---:|---:|---:|---:|
| Test retenido de 500 casos | Exact Match | 71,2% | 72,4% | 75,0% | 87,4% |
| | CER / WER | 2,13% / 1,78% | 1,17% / 0,76% | 1,07% / 0,74% | 0,62% / 0,41% |
| | Palabras eliminadas / nuevas | 0,93% / 0,22% | 0,15% / 0,02% | 0,14% / 0,01% | 0,32% / 0,00% |
| | Backtracking | 63,5% | 70,6% | 74,4% | 86,7% |
| | Passthrough limpio conservado | 85,3% | 88,4% | 86,3% | 93,7% |
| | Fugas de muletillas | 0 | 0 | 0 | 0 |
| | Latencia media / p95 (M5) | 125 ms / 220 ms | 5,7 ms / 10,0 ms | 11,1 ms / 18,1 ms | 571 ms / 1001 ms |
| Suite de estres de 80 casos | Exact Match | 90,0% | 92,5% | 90,0% | 90,0% |
| | CER / WER | 1,24% / 1,06% | 0,69% / 1,06% | 0,92% / 1,06% | 0,61% / 0,91% |
| | Palabras eliminadas / nuevas | 0,15% / 0,00% | 0,00% / 0,00% | 0,00% / 0,00% | 0,00% / 0,00% |
| | Passthrough limpio conservado | 100,0% | 100,0% | 92,3% | 92,3% |
| | Terminos de diccionario / fugas de muletillas | 100,0% / 0 | 100,0% / 0 | 100,0% / 0 | 100,0% / 0 |
| | Latencia media / p95 (M5) | 81 ms / 114 ms | 3,6 ms / 4,8 ms | 7,6 ms / 9,7 ms | 340 ms / 447 ms |

## Requisitos de hardware

- Inferencia en CPU: los modelos se ejecutan con `.cpuOnly` en Core ML, sin necesidad de GPU.
- VRAM estimada: no aplica; el consumo es de memoria unificada/CPU. Los pesos ocupan 63,6 MB (68M) y 30,5 MB (32M) en INT8.
- GPU recomendadas: no aplica; disenados para CPU. Los benchmarks se midieron en Apple M5.
- Cabe en cualquier equipo consumer: el modelo de 32M ocupa 30,5 MB y el de 68M 63,6 MB, por lo que cabe en cualquier Mac o dispositivo con Core ML.
- Opciones de despliegue: Core ML (`.mlpackage`) con runtime propio en Swift (CorvanibCore); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un encoder de etiquetado).
- Latencia y throughput: 5,7 ms de media (p95 10,0 ms) para el 32M y 11,1 ms (p95 18,1 ms) para el 68M en el test de 500 casos; 3,6 ms y 7,6 ms de media en la suite de estres, en Apple M5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact Match (test 500) | Latencia media (M5) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| corvanib-clean-tagger 32M | 32M | 3-512 tokens | 72,4% | 5,7 ms | apache-2.0 | Hugging Face (Core ML INT8) |
| corvanib-clean-tagger 68M | 68M | 3-512 tokens | 75,0% | 11,1 ms | apache-2.0 | Hugging Face (Core ML INT8) |
| 350M v2 LLM (Q8) | 350M | no disponible | 71,2% | 125 ms | no disponible | referencia interna del autor |
| 1.7B LLM (Q8) | 1,7B | no disponible | 87,4% | 571 ms | no disponible | referencia interna del autor |

## Limitaciones y advertencias

- Solo ingles: el modelo esta entrenado y evaluado en `en`, y el renderizador ITN usa ingles britanico; no se ha validado para otros idiomas.
- No es generativo: no responde preguntas ni genera texto libre; su funcion es exclusivamente de edicion y formateo sobre la transcripcion.
- Dependencia de Core ML: los pesos se distribuyen como `.mlpackage` para Core ML, lo que limita su uso fuera del ecosistema Apple sin conversion adicional.
- Ventana limitada: secuencia dinamica de 3 a 512 tokens, insuficiente para textos largos sin troceado.
- Riesgo de alucinacion bajo por diseno, pero puede introducir errores de etiquetado (CER de 1,07-1,17% en el test retenido) y eliminar palabras legitimas en casos limite.
- El modelo de 68M conserva el 86,3% del passthrough limpio frente al 88,4% del 32M en el test retenido, por lo que la variante grande no es mejor en todas las metricas.
- Uso comercial permitido por Apache 2.0, con obligacion de conservar avisos de licencia y atribucion a los modelos base.
- No se detallan sesgos especificos ni composicion del dataset de entrenamiento en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bonusobjective/corvanib-clean-tagger
- Modelo base 68M: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Modelo base 32M: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Aplicacion Corvanib: https://corvanib.com

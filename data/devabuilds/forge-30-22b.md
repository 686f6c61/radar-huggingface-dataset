# devabuilds/forge-30.22B

## Resumen

Forge 30.22B es un fine-tune con LoRA y poda estructural del modelo Torchcast Decision 31B v1.0, desarrollado por el usuario devabuilds sobre el trabajo previo de Torchcast AI. El modelo resuelve un problema muy concreto: dada una entrada de texto y una pregunta con opciones, niveles ordenados o respuesta si/no, devuelve una distribucion de probabilidad sobre las opciones suministradas en lugar de generar texto libre. Se distribuye como un adaptador delta de 33,4 MB que requiere el checkpoint padre fijado a una revision concreta (65,4 GB en shards).

La relevancia de este lanzamiento es metodologica: demuestra una pipeline de compresion (eliminacion de un bloque decoder completo, 478.959.104 parametros menos) combinada con un fine-tune LoRA de rango 16 entrenado en dos ramas y promediado en espacio de actualizaciones efectivas. El resultado son 30.218.525.952 parametros, incluidas las filas de respuesta. La arquitectura hereda la atencion hibrida y la lectura por letra de opcion del modelo padre, con una ventana de contexto de 16.384 tokens.

El modelo esta orientado exclusivamente a clasificacion y decision tipada en ingles, con licencia Apache 2.0. No genera razonamiento ni texto libre: no hay profesor de inferencia, router, calculadora externa ni cadena de pensamiento generada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (heredada del padre); 60 bloques decoder en el padre, 59 tras la poda |
| Parametros totales | 30.218.525.952 (incluidas las filas de respuesta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | No disponible (el release usa BF16 en el decoder y FP32 en la lectura de opciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador delta de 33,4 MB con factores A y B; requiere checkpoint padre en safetensors) |

## Arquitectura y entrenamiento

Forge 30.22B parte de Torchcast Decision 31B v1.0, a su vez un fine-tune de Gemma 4 31B IT de Google para decisiones tipadas. Sobre esa base se aplico una poda estructural: se midio el cambio medio en direccion de token en cada uno de los 60 bloques decoder sobre 32 peticiones de entrenamiento, protegiendo los dos primeros y los dos ultimos, y se elimino el bloque original 14 (indexado desde cero), lo que retira 478.959.104 parametros de la ruta de texto. Despues se fine-tunearon 15 proyecciones en los cuatro bloques retenidos finales.

El entrenamiento LoRA se hizo con dos ramas desde la misma inicializacion, cada una con 4.173.824 parametros entrenables a rango 16. Una rama vio 2.048 ejemplos con probabilidad de muestreo sintetico de 0,25; la otra vio 2.560 ejemplos naturales. Las actualizaciones efectivas de ambas matrices se promediaron: en `adapter.safetensors` los factores A se apilan verticalmente y los B horizontalmente con B dividido entre dos, de modo que cada peso de salida resulta `BF16(float32(W) + 2 * (B @ A))`. Hay 8.347.648 valores de factores en FP32. Tras la fusion, el decoder BF16 no contiene modulos adaptadores. El dataset de entrenamiento es `jgeuter/DecisionBank`. La lectura de opciones opera en FP32 y el modelo no emplea decodificacion especulativa ni modo thinking generativo.

## Capacidades

- Clasificacion de texto con opciones cerradas: devuelve una distribucion de probabilidad sobre las opciones suministradas.
- Preguntas de tipo choice (menu de alternativas), ordinal (niveles ordenados) y binarias (si/no).
- Lectura por letra de opcion heredada del padre, con menus de hasta 26 opciones por pasada.
- Salida estructurada en JSON Lines: cada registro contiene `id` y `probs`.
- Temperaturas por defecto de 0,8 para choice y 0,6 para binarias y ordinales, con el suelo de confianza si/no desactivado.
- Ruta de grafo optimizada en dos GPU para longitudes de hasta 1.024 tokens en incrementos de 64; entradas mas largas usan ejecucion eager.
- Ejecucion offline tras la carga, con verificacion de manifiesto y sumas SHA256 del padre al arranque.
- Sin generacion de texto libre, sin tool calling, sin capacidad de agentes, sin vision ni audio, y sin razonamiento multi-paso generado.

## Casos de uso

- Enrutado de tickets de soporte: dado un mensaje de cliente y un menu de equipos (por ejemplo, devoluciones frente a envios), el modelo devuelve la probabilidad de cada equipo y permite umbralizar o escalar a revision humana cuando la confianza es baja. El ejemplo de la model card ilustra exactamente este flujo.
- Moderacion y etiquetado de contenido: clasificacion binaria o por niveles de riesgo sobre textos de usuario, aprovechando la calibracion por ECE que reporta el autor en el panel JevBench.
- Encuestas y evaluacion ordinal: conversion de respuestas abiertas en escalas ordenadas (por ejemplo, satisfaccion de 1 a 5) con distribucion de probabilidad en lugar de una etiqueta dura, lo que permite analisis de incertidumbre.
- Triage clinico o legal asistido: seleccion de categoria entre opciones definidas por un experto, con la ventana de 16.384 tokens para incluir historial o expediente completo en la misma peticion.
- Clasificacion de documentos largos con menu amplio: el limite de 16.384 tokens permite procesar informes o contratos; los menus de mas de 26 opciones requieren varias pasadas.
- Investigacion en calibracion y decision: el modelo sirve como banco de pruebas para estudiar Brier score, ECE y sensibilidad al orden de opciones, dado que el autor publica resultados en orden original e invertido.
- Despliegue en pipelines de decision tipada: la salida JSON Lines con `id` y `probs` se integra directamente en sistemas de enrutado o scoring sin postprocesado de texto generado.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos sobre la ruta de grafo BF16 en dos GPU. El panel publico de JevBench es in-sample (mas de 273 configuraciones exploradas sobre las mismas 231 decisiones) y los 331 items de OpenDecisions son de transferencia; no se reclama ningun resultado de leaderboard sellado.

| Ruta de grafo BF16 en dos GPU | JevBench in-sample | Brier (menor mejor) | ECE10 (menor mejor) | Latencia media en caliente (ms) | OpenDecisions | Brier transfer | ECE15 transfer |
|---|---:|---:|---:|---:|---:|---:|---:|
| Torchcast 31B, orden original | 217/231 | 0,07786 | 0,01664 | 342,3 | 308/331 | 0,10546 | 0,03529 |
| Forge 30.22B, orden original | 224/231 | 0,05953 | 0,02567 | 340,8 | 308/331 | 0,11128 | 0,04428 |
| Torchcast 31B, orden invertido | 220/231 | 0,07302 | 0,02420 | 348,7 | 306/331 | 0,11155 | 0,03523 |
| Forge 30.22B, orden invertido | 221/231 | 0,06810 | 0,04341 | 341,1 | 307/331 | 0,12005 | 0,04522 |

El Brier promedia la suma de errores cuadraticos sobre las opciones; el ECE agrupa por confianza de la etiqueta top. Los tiempos incluyen tokenizacion. El autor senala que la mejora en desarrollo con orden original no se tradujo en mejora de precision y calibracion en transferencia: el ECE empeoro en el conjunto de transferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint padre ocupa 65,4 GB en shards; en BF16 el modelo de 30.218.525.952 parametros requiere del orden de 60 GB de pesos mas activaciones, por lo que no cabe en una GPU consumer.
- Ruta verificada: dos dispositivos CUDA, con las primeras 27 capas originales en el dispositivo 0 y las restantes en el dispositivo 1. La ruta nativa puede apuntar a un solo dispositivo suficientemente grande, pero la memoria y latencia en un solo dispositivo no se han evaluado en este release.
- GPU recomendadas: no se especifican modelos concretos; por memoria, encajan A100 80 GB, H100 80 GB o configuraciones multi-GPU equivalentes. No cabe en RTX 4090 (24 GB) ni en consumer GPU.
- Opciones de despliegue: el release incluye un loader y un script `forge.py` propios para el formato de factores y la edicion estructural; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI. La inferencia se ejecuta offline tras la carga.
- Latencia y throughput: latencia media en caliente de 340,8 ms (orden original) y 341,1 ms (orden invertido) en la ruta de grafo BF16 con dos GPU, incluyendo tokenizacion. No se reporta throughput.
- Entorno probado: Python 3.12.15, accelerate 1.15.0, huggingface_hub 2.5.0, numpy 2.5.5, safetensors 0.8.0, tokenizers 0.23.3, torch 2.5.1+cu121, transformers 5.18.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench in-sample | OpenDecisions | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Torchcast Decision 31B v1.0 (padre) | 31B (aprox.) | 16.384 | 217/231 (original) | 308/331 | No disponible en la informacion | Hugging Face, revision fijada |
| Forge 30.22B | 30.218.525.952 | 16.384 | 224/231 (original) | 308/331 | Apache 2.0 | Hugging Face, adaptador delta de 33,4 MB |
| Gemma 4 31B IT (base del padre) | 31B (aprox.) | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |

La comparativa directa solo es posible frente al padre y a la base de este, porque el release no incluye resultados de otros clasificadores de decision tipada. Frente al padre, Forge reduce 478.959.104 parametros, mejora el conteo in-sample en JevBench (224 frente a 217 en orden original) y el Brier (0,05953 frente a 0,07786), pero empeora la calibracion ECE y el Brier de transferencia en OpenDecisions (0,11128 frente a 0,10546).

## Limitaciones y advertencias

- El panel publico de JevBench es in-sample: se exploraron mas de 273 configuraciones sobre las mismas 231 decisiones y se inspeccionaron los 331 items de OpenDecisions. No hay resultado de leaderboard sellado.
- La mejora en desarrollo con orden original no se traslado a transferencia; la calibracion por ECE fue peor en transferencia (0,04428 frente a 0,03529 del padre en orden original).
- Sensibilidad al orden de opciones: el rendimiento y la calibracion cambian entre orden original e invertido; el comportamiento por defecto mantiene el orden del menu suministrado.
- Perdida de evidencia en el centro del contexto: los prompts pueden perder informacion de la parte media del estado en el limite de 16.384 tokens.
- Menus de mas de 26 opciones pueden requerir varias pasadas.
- Solo ingles; no hay soporte multilingue declarado.
- Sin generacion de razonamiento: no hay profesor de inferencia, router, calculadora externa ni cadena de pensamiento generada, lo que limita tareas que requieran explicar la decision.
- Requiere el checkpoint padre fijado a la revision 9f59dd971a096d7082690a5cda5aa63561473fc9 y el codigo incluido para el formato de factores y la edicion estructural; la verificacion de manifiesto y SHA256 anade lecturas de disco al arranque.
- Memoria y latencia en un solo dispositivo no evaluadas; el despliegue verificado exige dos GPU CUDA.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse las condiciones del modelo padre y de Gemma 4 31B IT, cuyos terminos no se detallan en la informacion disponible.
- Riesgo de alucinacion en el sentido de asignar probabilidad alta a una opcion incorrecta cuando la evidencia esta en la parte media del contexto o el menu es ambiguo; el suelo de confianza si/no esta desactivado por defecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devabuilds/forge-30.22B
- Modelo padre (Torchcast Decision 31B v1.0): https://huggingface.co/torchcast-ai/torchcast-decision-31b/tree/9f59dd971a096d7082690a5cda5aa63561473fc9
- Base del padre (Gemma 4 31B IT): https://huggingface.co/google/gemma-4-31B-it/tree/842da3794eaa0b77d5f08bae87a17459d91ff475
- Dataset de entrenamiento: https://huggingface.co/datasets/jgeuter/DecisionBank
- Panel publico de JevBench: https://github.com/fstandhartinger/jevbench/tree/609a664e81f46e03731600bd7bd9f1b7a61257c5/datasets/public

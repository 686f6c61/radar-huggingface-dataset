# Hassan-touayouch/QUANT-FR-Qwen3-4B

## Resumen

QUANT-FR-Qwen3-4B es una cuantizacion GPTQ de 4 bits (W4A16) del modelo Qwen/Qwen3-4B, desarrollada por Hassan-touayouch. Su particularidad frente a otras versiones de 4 bits publicas es que la calibracion se ha realizado sobre un corpus mixto de 512 dialogos en frances e ingles (256 por idioma), en lugar de usar exclusivamente texto en ingles. El objetivo es reducir la degradacion que la cuantizacion provoca en el rendimiento en frances sin penalizar el ingles.

El modelo mantiene la arquitectura del Qwen3-4B original: un transformer denso de aproximadamente 4.000 millones de parametros con ventana de contexto nativa amplia, del que aqui se documenta un uso verificado con 8.192 tokens en una GPU T4. Los pesos ocupan 2,7 GB frente a los 8,0 GB de la version en 16 bits, lo que permite servirlo en GPUs de consumo con 8 GB de VRAM.

Es relevante para desarrolladores que necesitan desplegar un modelo conversacional bilingue frances-ingles en hardware modesto y que quieren una cuantizacion con evidencia empirica de su impacto en calidad, medida mediante tasa de divergencia de tokens, perplejidad y pruebas de tareas concretas (extraccion JSON, llamada de herramientas, QA sobre documentos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado con GPTQ |
| Parametros totales | no disponible (alcance del recuento sin verificar; modelo base Qwen3-4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens verificados en T4; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ W4A16, simetrica, grupos de 128; `lm_head` sin cuantizar |
| Idiomas soportados | Frances (fr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-4B, un transformer denso de la familia Qwen3. La cuantizacion se realizo con llm-compressor 0.12.0 aplicando GPTQ W4A16: pesos en 4 bits con grupos de 128 y activaciones en 16 bits, dejando `lm_head` sin cuantizar. El proceso completo tardo 54 minutos en una GPU T4 y produjo un repositorio de 2,7 GB.

El conjunto de calibracion consta de 512 dialogos (256 en frances y 256 en ingles), con un maximo de 512 tokens por muestra y 232.000 tokens en total. Los dialogos son preguntas de chat reales con respuestas regeneradas por el propio Qwen3-4B, sin mensaje de sistema. El autor comparo ademas calibracion solo en ingles frente a calibracion mixta frances+ingles con tres muestreos: la mezcla reduce la perdida (nll) en frances en 0,046 y mejora el acuerdo en 1,25 puntos sin coste en ingles. No se especifica el proceso de alineacion del modelo base (RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en frances e ingles.
- Razonamiento y respuesta a preguntas sobre documentos largos: en las pruebas del autor, la tasa de acierto en QA sobre documento y en localizacion de informacion en textos largos fue del 100 %.
- Extraccion de informacion estructurada en JSON: 65,0 % de exactitud en 60 casos generados en frances.
- Llamada de herramientas (tool calling): soportada via parser `hermes` en vLLM, con 87,5 % de exactitud en 40 casos de prueba.
- Modo thinking de Qwen3: funcional pero no evaluado en calidad; el servidor de referencia lo desactiva por defecto mediante `enable_thinking: false`.
- Decodificacion especulativa compatible con un drafter EAGLE-FR externo (no incluido en el repositorio).
- Capacidades multilingues limitadas a frances e ingles segun las mediciones del autor.

## Casos de uso

- Atencion al cliente en frances: el modelo gestiona conversaciones multi-turno con 8.192 tokens de contexto, suficiente para hilos de soporte con historial e informacion de producto, y cabe en una T4 de 7,2 GB.
- Extraccion de datos estructurados de textos en frances: conversion de correos o formularios a JSON, con una exactitud medida del 65 % que exige validacion posterior en produccion.
- Asistente documental: preguntas sobre documentos largos con resultados del 100 % en las pruebas del autor, adecuado para busqueda aumentada sobre manuales o contratos en frances.
- Integracion en pipelines con function calling: clasificacion y enrutado de peticiones mediante herramientas, teniendo en cuenta la caida de 10 puntos en exactitud frente a la version de 16 bits.
- Despliegue en edge o hardware de gama media: servicio de generacion de texto en GPUs de 8 GB con vLLM, con 64 usuarios concurrentes servidos en una T4 y 819 tokens/s agregados.
- Prototipado bilingue frances-ingles: evaluacion rapida de aplicaciones conversacionales en ambos idiomas antes de escalar a modelos mayores.
- Generacion asistida con decodificacion especulativa: aceleracion de la inferencia en frances combinando el modelo con el drafter EAGLE-FR, con incrementos del 60 % en regimen de un usuario.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparados con la version de 16 bits y con cuantizaciones publicas de GPTQ y AWQ:

| Metrica (frances) | 16 bits | GPTQ publico | AWQ publico | QUANT-FR |
|---|---|---|---|---|
| Tokens distintos del 16 bits (MT-Bench, respuesta impuesta) | referencia | 7,1 % | 7,4 % | 5,5 % |
| Perdida (nll) en articulos de prensa | referencia | no disponible | no disponible | +0,035 |
| Belebele (comprension) | referencia | no disponible | no disponible | −0,7 pt (no significativo) |
| Extraccion JSON exacta (60 casos) | 68,3 % | no disponible | 70,0 % | 65,0 % |
| Llamada de herramienta exacta (40 casos) | 97,5 % | no disponible | 92,5 % | 87,5 % |
| QA sobre documento (60 casos) | 100 % | no disponible | 100 % | 100 % |
| Informacion en texto largo (72 casos) | 100 % | no disponible | 100 % | 100 % |

Comparaciones aparcadas con intervalo de confianza al 95 % por bootstrap: frente al GPTQ publico, +1,6 pt de acuerdo en frances y −0,005 de nll; frente al AWQ publico, +1,9 pt de acuerdo y −0,074 de nll.

Rendimiento en T4 (fp16, vLLM 0.34.0): 64 usuarios simultaneos servidos (maximo probado), 819 tokens/s agregados frente a 608 en 16 bits; 66 tokens/s con un unico usuario. Con el drafter EAGLE-FR, el caudal en frances sube aproximadamente un 60 % con una sola peticion y un 12 % con 32.

## Requisitos de hardware

- VRAM estimada: 2,7 GB de pesos en 4 bits; el autor verifica funcionamiento en una T4 limitada a 7,2 GB con contexto de 8.192 tokens.
- GPU recomendadas: T4 (unica GPU validada por el autor); por tamano de pesos, cabria en GPUs de consumo con 8 GB o mas, aunque no se han publicado pruebas en otras tarjetas.
- GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM; el autor solo confirma T4.
- Opciones de despliegue: vLLM (version 0.34 o superior) con `--dtype float16`, `--reasoning-parser qwen3`, `--enable-auto-tool-choice` y `--tool-call-parser hermes`; servidor QUANT-FR en Docker con API compatible con OpenAI.
- Latencia: en T4, aproximadamente 4 s hasta el primer token (p95) para 2.000 tokens de entrada con un solo usuario.
- Throughput: 66 tokens/s por usuario y 819 tokens/s agregados con 64 usuarios en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto verificado | Calibracion | Licencia |
|---|---|---|---|---|---|
| QUANT-FR-Qwen3-4B | ~4B (sin verificar) | GPTQ W4A16, grupos 128 | 8.192 | 512 dialogos FR+EN | Apache 2.0 |
| GPTQ publico de Qwen3-4B | ~4B | GPTQ 4 bits | no disponible | texto en ingles | Apache 2.0 |
| AWQ publico de Qwen3-4B | ~4B | AWQ 4 bits | no disponible | texto en ingles | Apache 2.0 |
| Qwen3-4B (16 bits) | ~4B | ninguna | no disponible | no aplica | Apache 2.0 |

Las cuantizaciones publicas no detallan su conjunto de calibracion en la informacion disponible; el autor las describe como calibradas sobre texto en ingles. En las metricas aparcadas, QUANT-FR supera a ambas en acuerdo y perplejidad en frances, y queda por debajo de la version de 16 bits en extraccion JSON y llamada de herramientas.

## Limitaciones y advertencias

- Divergencia respecto al modelo de 16 bits: aproximadamente el 5,5 % de tokens distintos en respuesta impuesta, inevitable en cualquier cuantizacion de 4 bits.
- Llamada de herramientas menos fiable: 87,5 % frente al 97,5 % en 16 bits (−10 puntos); el autor recomienda QUANT-FR Qwen3-8B para ese uso.
- Extraccion JSON degradada: 65,0 % frente a 68,3 % en 16 bits, con intervalo de confianza que roza el cero; requiere validacion en produccion.
- Latencia alta en lectura de documentos largos en T4: unos 4 s hasta el primer token para 2.000 tokens de entrada.
- Mediciones limitadas a T4 con fp16 y vLLM 0.34.0; otros motores y GPUs no han sido probados.
- Solo se han evaluado frances e ingles; no hay datos de otros idiomas.
- El modo thinking funciona pero su calidad no ha sido evaluada; el servidor de referencia lo desactiva.
- El drafter EAGLE-FR para decodificacion especulativa no se distribuye con el modelo.
- Los datos de calibracion tienen licencia comercial, aunque el modelo se publica bajo Apache 2.0.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hassan-touayouch/QUANT-FR-Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio del proyecto: https://github.com/Touayouch/quant-fr
- Resumen de resultados: https://github.com/Touayouch/quant-fr/blob/main/results/final/summary_qwen3_4b.md
- Resultados del experimento de calibracion mixta: https://github.com/Touayouch/quant-fr/tree/main/results/qe2/
- Resultados de decodificacion especulativa: https://github.com/Touayouch/quant-fr/tree/main/results/qe5/
- Guia de despliegue: https://github.com/Touayouch/quant-fr/blob/main/docs/deploiement.md

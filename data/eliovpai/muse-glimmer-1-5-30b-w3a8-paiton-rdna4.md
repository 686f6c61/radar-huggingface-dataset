# EliovpAI/Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4

## Resumen

Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4 es una cuantizacion de 3 bits (W3A8) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por EliovpAI. El modelo base es un transformer de 30.000 millones de parametros con ventana de contexto de hasta 262.144 tokens y una torre de vision incluida en el repositorio. La cuantizacion se ha realizado con un proceso GPTQ propio que mantiene algunas matrices en 4 bits y otras en 3 bits, con escalas afinadas despues contra las salidas del modelo de 16 bits.

El resultado ocupa 16,6 GB y esta disenado para ejecutarse en una unica GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM) mediante el contenedor Paiton y el plugin paiton-vllm-plugin. Segun el autor, la perdida de calidad frente al modelo original es moderada: la divergencia KL es de 0,055 en textos de prueba y de 0,034 en textos de razonamiento, con caidas pequenas en GSM8K (97,0 % frente a 97,1 %) y HumanEval (99,1 % frente a 97,9 %).

Su relevancia radica en que permite desplegar un modelo de 30B con contexto muy largo y modo de razonamiento configurable en hardware AMD consumer/profesional de gama alta, un nicho tradicionalmente desatendido frente al ecosistema CUDA. No obstante, el formato es propietario de Paiton: otras herramientas como llama.cpp o vLLM estandar no pueden cargar estos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles en la model card) |
| Parametros totales | 30B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantizacion | W3A8: pesos a 3 bits (con 1 bit adicional por cada 8 pesos, 3,125 bits efectivos) y activaciones a 8 bits (E4M3); algunas matrices a 4 bits y 5 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato propietario Paiton (manifest en `trunk/w3rot-manifest.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30B con torre de vision en BF16 (3,8 GB, archivo `vision.safetensors`) que todavia no esta activada en el lanzador; el modelo procesa solo texto por ahora. La cuantizacion cuantiza a 3 bits las proyecciones de atencion (q, k, v y gate) y las proyecciones MLP de gate y up de los 52 bloques, con una escala de 16 bits por fila mas un bit adicional por cada 8 pesos vecinos que los desplaza medio nivel. Las matrices de salida de atencion (`o_proj`) y MLP (`down_proj`) se reparten entre 3 y 4 bits (16 y 19 bloques a 3 bits; 36 y 33 a 4 bits respectivamente), con una escala de 16 bits por cada 128 pesos. La matriz de salida usa 5 bits y el embedding de tokens usa int8 por filas.

Las entradas de las matrices del primer grupo se transforman a una base Hadamard-128 en bloques y se cuantizan a 8 bits (E4M3) por token antes de multiplicar. Tras el proceso GPTQ, las escalas se afinaron solas contra las salidas del modelo de 16 bits sin cambiar los niveles almacenados. La calibracion utilizo 2 millones de tokens de FineWeb-Edu, OASST2, CodeFeedback, NuminaMath-CoT, Hermes function calling, Aya y Cosmopedia, ademas de trayectorias SWE-Gym (MIT) y 1 millon de tokens generados por el propio modelo para problemas matematicos y de codigo. Las escalas se entrenaron con 4 millones de tokens de las mismas fuentes.

La decodificacion especulativa se apoya en un drafter separado, `EliovpAI/Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4`, que ve solo los ultimos 2.048 tokens, por lo que el rendimiento decae en respuestas que repiten texto mas alla de esa ventana.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento configurable (`reasoning_effort`: `low`, `medium`, `high`, `xhigh`) y etiquetas think.
- Razonamiento matemático y resolucion de problemas, con rendimiento en GSM8K de 97,1 %.
- Generacion de codigo, con HumanEval de 97,9 % y capacidad de resolver tareas de SWE-Gym en calibracion.
- Ventana de contexto muy larga: hasta 262.144 tokens, con lectura de prompts de 47.000 tokens a 3.036 tok/s.
- Decodificacion especulativa con drafter dedicado, que eleva el throughput por encima del modelo base.
- Vision: la torre de vision esta presente en el repositorio en BF16 pero el lanzador no la usa todavia; no es una capacidad activa.
- Tool calling / function calling: los datos de calibracion incluyen Hermes function calling, pero la model card no detalla el soporte como capacidad de inferencia.
- Idiomas adicionales aun no confirmados en la informacion disponible.

## Casos de uso

- Despliegue en servidor AMD: el formato esta disenado para una unica Radeon AI PRO R9700 de 32 GB con el contenedor Paiton, lo que permite servir un modelo de 30B sin depender de NVIDIA ni CUDA.
- Asistentes conversacionales de contexto largo: con 262.144 tokens de ventana, el modelo puede mantener conversaciones multicanal o revisar documentos extensos, aunque el throughput decrece con prompts muy largos.
- Analisis de codigo a nivel de repositorio: el modo de razonamiento y la calibracion con trayectorias SWE-Gym lo hacen adecuado para tareas de depuracion y generacion de parches; su HumanEval de 97,9 % lo respalda para autocompletado y generacion de tests.
- Generacion de problemas matematicos y resolucion asistida: con GSM8K al 97,1 % y calibracion con NuminaMath-CoT, sirve como tutoria o generador de ejercicios; el modo `reasoning_effort` permite ajustar coste entre rapidez y precision.
- Inferencia con razonamiento en produccion: el modo `low` no presenta diferencias significativas frente al modelo de 16 bits en QualityBench, por lo que es la opcion recomendada cuando se prioriza latencia y calidad cercana al original.
- Experimentacion en investigacion sobre cuantizacion: el repositorio documenta el procedimiento GPTQ, el formato de cada matriz y las metricas KL, lo que lo convierte en una referencia replicable para estudios de compresion a 3 bits con activaciones int8.
- Servicio con alto throughput: con 8 peticiones simultaneas y prompts cortos alcanza 707,8 tok/s totales en una sola GPU, apto para entornos de evaluacion o prototipado de agentes.

## Benchmarks y rendimiento

Resultados publicados en la model card para este conjunto de pesos cuantizado frente al modelo de 16 bits (Radeon AI PRO R9700 a 300 W, imagen `muse-glimmer-1.5-30b-rocm10-vllm033-20261223-r1`, salvo indicacion):

| Prueba | Modelo 16 bits | W3A8 | Notas |
|---|---|---|---|
| GSM8K | 97,0 % | 97,1 % | Perdio 8 y gano 9 de 2.638 respuestas |
| HumanEval | 99,1 % | 97,9 % | Perdio 4 y gano 0 de 328 respuestas |
| LiveCodeBench | 83,4 % | 79,4 % | Medido con pesos en kernels estandar sobre MI355X |
| MMLU-Pro | 83,8 % | 81,8 % | Medido con pesos en kernels estandar sobre MI355X |
| KL en textos de prueba (127 textos) | — | 0,055 | Mismo token mas probable en 91,6 % |
| KL en textos de razonamiento (359 textos) | — | 0,034 | — |
| QualityBench (7 pruebas, 3.977 preguntas) | — | Perdida de 0,7 puntos con `xhigh`; sin diferencia significativa con `low` | Medido sobre MI355X |

Rendimiento de inferencia en la Radeon AI PRO R9700 (prompts cortos de 180 a 320 tokens, salvo indicacion):

| Metrica | Valor |
|---|---|
| Decodificacion con / sin razonamiento (1 peticion) | 208,6 / 231,0 tok/s |
| Throughput total con 1 / 2 / 4 / 8 peticiones simultaneas | 185,3 / 332,9 / 501,0 / 707,8 tok/s |
| Lectura de prompt (47.000 tokens) | 3.036 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 16,6 GB; la model card indica una Radeon AI PRO R9700 de 32 GB como configuracion de referencia, con margen para conversaciones largas.
- GPU recomendada: AMD Radeon AI PRO R9700 (gfx1201, RDNA4) con 32 GB. Otras GPU AMD no han sido validadas en la informacion disponible.
- GPU NVIDIA: incompatible con el formato actual; no se documenta soporte CUDA.
- Opciones de despliegue: exclusivamente el contenedor Paiton con el plugin `paiton-vllm-plugin` y el script `models/Muse-Glimmer-1.5-30B/run-muse-glimmer.sh`. La model card advierte que otros programas no pueden cargar este formato.
- Latencia y throughput: 208,6 a 231,0 tok/s de decodificacion por peticion y hasta 707,8 tok/s totales con 8 peticiones concurrentes en una R9700 a 300 W. El throughput decae con prompts largos por el mayor coste por paso; el drafter solo ve los ultimos 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4 (este) | 30B | 262.144 tokens | W3A8 (3,125 bits efectivos) | Apache 2.0 | Solo en Paiton/RDNA4; 16,6 GB |
| Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4 | 30B | 262.144 tokens | W4A8 | Apache 2.0 | Mismo autor; KL 0,032 frente a 0,055; mas preciso pero mas lento y con mas consumo de memoria |
| Muse-Glimmer-1.5-30B (original) | 30B | 262.144 tokens | BF16 | Apache 2.0 | Referencia de calidad; requiere mucho mas hardware |
| Otros modelos de 30B cuantizados a 3-4 bits (llama.cpp, exl2) | variable | variable | GGUF/EXL2 | variable | No compatibles con el formato Paiton; no disponibles para comparacion directa en la informacion |

## Limitaciones y advertencias

- El autor declara que no se han realizado pruebas de seguridad sobre los pesos modificados; los resultados de seguridad y benchmarks de Meta corresponden al modelo original y no son transferibles.
- El formato es propietario de Paiton: no puede cargarse con llama.cpp, Ollama, TGI ni vLLM estandar. Requiere el repositorio `paiton-vllm-plugin` y una GPU RDNA4 compatible.
- La torre de vision esta en el repositorio en BF16 pero el lanzador no la activa; el modelo solo procesa texto en la version actual.
- La calidad se degrada respecto al original en LiveCodeBench (79,4 frente a 83,4 %) y MMLU-Pro (81,8 frente a 83,8 %), especialmente con `reasoning_effort` en `xhigh`; el modo `low` reduce la perdida a niveles no significativos.
- El rendimiento cae con prompts largos y en respuestas que repiten texto mas alla de los ultimos 2.048 tokens, por la ventana del drafter.
- No se dispone de informacion sobre sesgos conocidos ni sobre idiomas soportados; la model card no los documenta.
- La licencia Apache 2.0 permite uso comercial, pero el autor no esta afiliado a Meta ni avalado por ella; los pesos derivan de un checkpoint de Meta.
- Los datos de calibracion incluyen FineWeb-Edu bajo ODC-BY 1.0, con obligaciones de atribucion.
- El recuento de parametros de 30B no esta verificado y la model card no documenta la arquitectura interna (tipo de atencion, capas, dimensiones).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version 4 bits del mismo autor: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4
- Drafter para decodificacion especulativa: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4
- Plugin Paiton para vLLM: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia del modelo: https://github.com/Eliovp-BV/paiton-vllm-plugin/tree/main/models/Muse-Glimmer-1.5-30B
- Dataset FineWeb-Edu (calibracion): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Licencia ODC-BY 1.0: https://opendatacommons.org/licenses/by/1-0/

# Ayoxb/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Ayoxb/Qwen2.5-0.5B-Instruct-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo oficial Qwen/Qwen2.5-0.5B-Instruct, generadas con llama.cpp por Ayoub Atidi Belbaz (autor del repositorio, trabajo de modulo de Fundamentos de la IA Generativa, 2º DAM). El modelo base es un transformer decoder-only de 0,5B parametros (~494 millones de pesos) afinado para instrucciones y conversacion, desarrollado originalmente por el equipo Qwen de Alibaba.

El interes practico del repositorio reside en ofrecer versiones cuantizadas listas para inferencia local en CPU con muy bajo consumo de memoria: Q8_0 (506 MiB en disco, 660 MiB de RAM) y Q4_K_M (379 MiB en disco, 564 MiB de RAM), con velocidades medidas de 69,1 y 84,6 tokens/s respectivamente en un Ryzen AI 7 350 con 8 hilos. Es una opcion adecuada para entornos sin GPU, VPS de bajo coste, portatiles y prototipos de chatbots en espanol e ingles.

La licencia Apache 2.0 permite redistribucion y uso comercial. La ventana de contexto del modelo base Qwen2.5-0.5B-Instruct es de 32.768 tokens (segun la documentacion oficial del modelo base; la model card de esta cuantizacion no la explicita).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), modelo base Qwen/Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (no explicitado en la model card del repositorio GGUF) |
| Tipos de cuantizacion | Q8_0 (8,60 bits/peso reales), Q4_K_M (6,44 bits/peso reales, con fallback a Q5_0 y Q8_0 en 144 de 290 tensores) |
| Idiomas soportados | Espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16 de referencia no publicado; Q8_0 y Q4_K_M publicados) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only denso de 0,5B parametros. La model card del repositorio no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO; esos datos corresponden a la documentacion oficial de Qwen y no estan disponibles en la informacion proporcionada.

El proceso de cuantizacion si esta documentado: conversion de los pesos Hugging Face a GGUF F16 con `convert_hf_to_gguf.py` (llama.cpp b12864, commit 2924a0e26), incrustando automaticamente la plantilla de chat oficial ChatML (`tokenizer.chat_template`), y posterior cuantizacion con `llama-quantize` a Q8_0 y Q4_K_M. Durante Q4_K_M, 144 de los 290 tensores requirieron fallback quantization a Q5_0 y Q8_0 porque sus dimensiones no eran multiplos del super-bloque estandar de 256 pesos. La cuantizacion es reproducible: al repetirla con la misma version de llama.cpp se obtienen ficheros con SHA-256 identico (Q8_0 `a25f28ed…`, Q4_K_M `a4b692a8…`).

## Capacidades

- Generacion de texto conversacional en espanol e ingles con plantilla ChatML.
- Clasificacion sencilla, resumenes breves y asistencia puntual.
- Generacion basica de codigo (el autor valida codigo generado ejecutandolo contra casos de prueba, con resultados mixtos).
- Calculo y conocimiento general de nivel basico.
- Inferencia local en CPU sin GPU mediante llama.cpp, llama-server o LM Studio.
- Compatibilidad con el SDK de OpenAI apuntando a un servidor local (LM Studio en `http://localhost:1234/v1`).
- No se documentan tool calling, function calling, modo agente, vision ni audio en la informacion disponible.

## Casos de uso

- Chatbot de atencion al cliente en espanol para VPS de bajo coste: con 564 MiB de RAM en Q4_K_M y 84,6 tokens/s en CPU, puede servir conversaciones multi-turno sencillas mediante `llama-server` sin GPU.
- Prototipado de asistentes conversacionales en portatiles sin GPU: el fichero Q4_K_M ocupa 379 MiB en disco y permite ejecutar el modelo con `llama-cli` o LM Studio en equipos modestos.
- Clasificacion y etiquetado de textos breves: tareas de asignacion de categoria o sentimiento en lotes pequenos, donde 0,5B parametros es suficiente y el coste de inferencia es minimo.
- Resumenes breves de correos o mensajes: el modelo puede condensar textos cortos en espanol, con revision humana por el riesgo de alucinacion.
- Generacion de borradores de correos profesionales: la model card incluye un ejemplo de redaccion de correo de bienvenida con temperatura 0; util como asistente de redaccion con validacion posterior.
- Asistencia puntual en entornos educativos o demos: el repositorio nace como trabajo de modulo, y su bajo consumo lo hace adecuado para demostraciones en aula o entornos con recursos limitados.
- Integracion via API compatible con OpenAI: cualquier aplicacion que use el SDK de OpenAI puede apuntar a un servidor LM Studio local con este modelo para tareas de generacion sencilla.

## Benchmarks y rendimiento

La model card publica una validacion propia con una bateria de 6 preguntas (calculo, conocimiento, codigo y tres de soporte para una empresa de software), con temperatura 0, contexto 4096 y `max_tokens` 512, en un AMD Ryzen AI 7 350 (8 nucleos/16 hilos), 13,8 GB de RAM, Windows 11, solo CPU y 8 hilos:

| Version | Disco | RAM (tras la bateria) | Tokens/s | Aciertos |
|---|---|---|---|---|
| F16 (no publicado, referencia) | 948 MiB | 1102 MiB | 42,8 | 3/6 |
| Q8_0 | 506 MiB | 660 MiB | 69,1 | 2/6 |
| Q4_K_M | 379 MiB | 564 MiB | 84,6 | 4/6 |

El autor advierte que con seis preguntas las diferencias de aciertos entre versiones son ruido estadistico y que la tabla sirve para detectar fallos graves, no para ordenar la calidad de las cuantizaciones. Fallaron en las tres versiones, incluida F16, la pregunta sobre fundadores de Microsoft (inventa personas) y la diferencia entre HTTP 401 y 403, atribuido al tamano del modelo y no a la cuantizacion. Recomendacion del autor: Q4_K_M.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU consume 660 MiB de RAM (Q8_0) y 564 MiB (Q4_K_M) segun mediciones del autor. En GPU, el peso en disco (506 MiB / 379 MiB) mas el overhead de contexto seria el requisito aproximado, pero no hay mediciones publicadas.
- GPU recomendadas: no disponibles; el repositorio esta orientado a CPU. Cualquier GPU consumer con 1-2 GB de VRAM libre podria cargarlo, pero no se han publicado datos.
- Cabe en cualquier consumer GPU y en equipos sin GPU: si, con menos de 1 GB de RAM en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio CLI (`lms`), y servidor compatible con la API de OpenAI via LM Studio. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: 69,1 tokens/s (Q8_0) y 84,6 tokens/s (Q4_K_M) en Ryzen AI 7 350 con 8 hilos y contexto 4096, media de 3 pasadas. La model card incluye ademas una tabla previa con 23,22 t/s (Q8_0) y 25,75 t/s (Q4_K_M) en un i5-12400, sin contexto de medicion detallado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ayoxb/Qwen2.5-0.5B-Instruct-GGUF | 494M | 32.768 (base) | Apache 2.0 | GGUF | Cuantizaciones Q8_0 y Q4_K_M validadas en CPU |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 | Apache 2.0 | safetensors | Modelo base oficial; requiere conversion a GGUF para CPU |
| Qwen2.5-1.5B-Instruct (GGUF) | 1,5B | 32.768 | Apache 2.0 | GGUF | Mayor calidad de razonamiento a cambio de ~3x mas memoria y menor velocidad |

No se dispone de datos de benchmarks comparativos entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Capacidad de razonamiento limitada: con 0,5B parametros, el autor desaconseja su uso para razonamiento matematico avanzado o generacion de bases de codigo complejas sin validacion humana.
- Alucinaciones: responde con fluidez en espanol pero puede inventar datos especificos o bibliografia; en la bateria de validacion invento fundadores de Microsoft en las tres versiones.
- Idioma: rendimiento optimo solo en espanol e ingles.
- La cuantizacion Q4_K_M aplica fallback quantization a 144 de 290 tensores (Q5_0 y Q8_0), lo que puede introducir diferencias respecto al F16 original.
- La model card no documenta la longitud de contexto efectiva de las cuantizaciones; la validacion se hizo con contexto 4096.
- Licencia Apache 2.0: permite uso comercial y redistribucion, pero conviene conservar los avisos de licencia del modelo base.
- El repositorio tiene 829 descargas y 1 like; es un trabajo academico con validacion limitada (6 preguntas), no un artefacto con soporte de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ayoxb/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- llama.cpp (repositorio del proyecto): no disponible en la informacion proporcionada
- LM Studio: no disponible en la informacion proporcionada

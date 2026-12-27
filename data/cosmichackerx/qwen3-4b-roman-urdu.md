# cosmichackerx/qwen3-4b-roman-urdu

## Resumen

`cosmichackerx/qwen3-4b-roman-urdu` es un ajuste fino del modelo Qwen3-4B-Instruct-2507 (publicado por Unsloth en version cuantizada a 4 bits) realizado por el usuario cosmichackerx mediante QLoRA con Unsloth y el `SFTTrainer` de TRL. Su objetivo es conversar de forma natural en roman urdu (urdu escrito con alfabeto latino) e hinglish, manteniendo al mismo tiempo las capacidades originales de Qwen3-4B en ingles, programacion y traduccion entre escritura urdu y roman urdu.

El modelo tiene 4.000 millones de parametros, se distribuye con licencia Apache 2.0 y esta orientado a generacion de texto conversacional. Se publico el 26 de diciembre de 2026 y, en el momento de redactar esta ficha, cuenta con 0 descargas y 0 me gusta, por lo que se trata de un artefacto recien subido y sin validacion externa.

Su relevancia radica en cubrir un nicho poco atendido por los modelos generalistas: el roman urdu y el hinglish, variedades de uso muy extendido en redes sociales, mensajeria y atencion al cliente en Pakistan y la India, pero con escasa representacion en corpus de instruccion de alta calidad. El ajuste se realizo sobre un conjunto de datos propio de 5.000 ejemplos filtrados por toxicidad y deduplicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M publicado; base de entrenamiento en 4 bits (bnb-4bit); otras cuantizaciones no disponibles |
| Idiomas soportados | Urdu (ur), hindi (hi), ingles (en); con enfasis en roman urdu e hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (fusionados) y GGUF Q4_K_M |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-4B-Instruct-2507-bnb-4bit`, una version cuantizada a 4 bits del Qwen3-4B-Instruct-2507. Sobre esa base se aplico QLoRA con rango `r=16`, `lora_alpha=32`, `lora_dropout=0` y el optimizador `adamw_8bit`, usando la implementacion de Unsloth junto con el `SFTTrainer` de TRL. El entrenamiento se ejecuto en GPU gratuita en la nube (Kaggle con dos T4 o Google Colab con una T4), lo que indica un presupuesto de computo modesto y una duracion de entrenamiento limitada en comparacion con un ajuste fino completo.

El conjunto de datos es `cosmichackerx/roman-urdu-instruct-5k`, descrito por el autor como limpio, deduplicado y filtrado con la condicion `Toxic == 0`. No se informa del numero total de tokens procesados, de la composicion detallada del dataset ni de si se aplicaron fases de RLHF, DPO o preferencias. Tampoco se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal: el autor solo describe la receta de ajuste y la exportacion a safetensors fusionados y a GGUF Q4_K_M para su uso con Ollama.

## Capacidades

- Generacion de texto conversacional multi-turno en roman urdu, hinglish e ingles.
- Preservacion de capacidades de codigo y matematicas heredadas de Qwen3-4B, aunque no se aportan evaluaciones que las cuantifiquen.
- Traduccion y transliteracion entre escritura urdu (alfabeto arabe-persa) y roman urdu.
- Soporte de plantilla de chat con roles `system`, `user` y `assistant` mediante `apply_chat_template`.
- Uso de etiquetas think heredadas de la familia Qwen3, no verificadas en la model card.
- Compatibilidad con Ollama mediante el identificador `hf.co/cosmichackerx/qwen3-4b-roman-urdu`.
- Soporte de tool calling y function calling: no documentado por el autor; previsiblemente heredado de la base, pero no confirmado.
- Capacidades de vision o audio: no disponibles (el modelo es exclusivamente de texto).

## Casos de uso

- Atencion al cliente en Pakistan y la India: el modelo puede gestionar conversaciones multi-turno en roman urdu e hinglish, el registro que usan habitualmente los usuarios en aplicaciones de mensajeria, sin obligarles a escribir en escritura urdu.
- Asistentes conversacionales para comercio electronico local: generacion de respuestas sobre pedidos, envios y devoluciones en hinglish, con la posibilidad de alternar al ingles cuando el usuario lo solicite.
- Traduccion y transliteracion de contenidos: conversion de publicaciones o mensajes escritos en roman urdu a escritura urdu canonica y viceversa, util en redaccion periodistica, subtitulado o moderacion de contenido.
- Educacion y tutoria en programacion: el modelo puede explicar conceptos de Python y otros lenguajes en roman urdu, como muestra el ejemplo de la model card sobre la diferencia entre diccionario y lista.
- Prototipado rapido en local con Ollama: al publicarse un GGUF Q4_K_M, es posible ejecutar un asistente afinado en un portatil con GPU de consumo o incluso en CPU para pruebas de concepto.
- Generacion de datos sinteticos en roman urdu: usar el modelo para ampliar corpus de instrucciones en esta variedad, con revision humana posterior, dado su ajuste especifico en el registro coloquial.
- Integracion en aplicaciones moviles o de bajo recursos: con 4B de parametros y cuantizacion Q4_K_M, el modelo es viable en entornos con memoria limitada donde un modelo de 70B no es desplegable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones especificas en roman urdu, y el repositorio no registra descargas ni validacion de la comunidad en el momento de la consulta.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8-10 GB para los 4B de parametros mas cache de atencion y overhead de ejecucion.
- VRAM estimada con GGUF Q4_K_M: alrededor de 2,5-3,5 GB de pesos, con un margen adicional para el contexto.
- GPU recomendadas para produccion: A10G, L4, A100 40 GB o H100 si se necesita alto throughput; tambien RTX 4090 o RTX 3090 para cargas medias.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4070, RTX 4070 Ti y similares con cuantizacion Q4_K_M; en GPU con 8 GB es posible con contextos cortos.
- Opciones de despliegue: Ollama (soporte explicito mediante GGUF Q4_K_M), llama.cpp, vLLM y Hugging Face TGI con los pesos safetensors, y la libreria `transformers` con `device_map="auto"`.
- Latencia y throughput: no disponibles. El autor no publica mediciones; en una T4 o una RTX 4090 cabe esperar decenas de tokens por segundo con Q4_K_M, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque multilingue | Disponibilidad |
|---|---|---|---|---|---|
| `cosmichackerx/qwen3-4b-roman-urdu` | 4B | No disponible | Apache 2.0 | Roman urdu e hinglish especificos | HF, GGUF Q4_K_M, Ollama |
| `Qwen/Qwen3-4B-Instruct-2507` | 4B | No disponible en esta ficha | Apache 2.0 | Multilingue general, sin enfasis en roman urdu | HF, ampliamente soportado |
| `unsloth/Qwen3-4B-Instruct-2507-bnb-4bit` | 4B | No disponible en esta ficha | Apache 2.0 | Multilingue general, cuantizado a 4 bits | HF |
| Ajustes especializados en hinglish o urdu romanizado de otros autores | No disponible | No disponible | Variable | Especificos de la variedad | No disponible |

La comparacion directa en rendimiento no es posible porque ninguno de los modelos citados publica cifras en el repositorio consultado. Frente a la base Qwen3-4B-Instruct-2507, la diferencia principal es el ajuste especifico en roman urdu e hinglish, a costa de un posible deterioro en tareas generales no cubiertas por el dataset de 5.000 ejemplos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un dataset propio de 5.000 ejemplos, los sesgos del corpus y del modelo base persisten sin analisis.
- Riesgo de alucinacion: inherente a un modelo de 4B, y probablemente mayor en dominios tecnicos o factuales fuera del registro conversacional del dataset.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada en la informacion disponible; el ajuste se centra en roman urdu e hinglish, por lo que el rendimiento en escritura urdu formal o en otros idiomas puede degradarse respecto a la base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia; no obstante, conviene verificar las condiciones del modelo base y del dataset.
- Caveat de produccion: el modelo tiene 0 descargas y 0 me gusta, no hay evaluaciones publicadas y el entrenamiento se hizo en GPU T4 gratuitas con un dataset de 5.000 ejemplos, lo que sugiere una validacion limitada. Se recomienda evaluar en el dominio concreto antes de desplegarlo.
- No se documenta el soporte de tool calling, agentes ni modo de razonamiento; aunque la base Qwen3 lo ofrece, el ajuste podria haber degradado esas capacidades.
- El autor no publica la longitud de contexto ni detalles del dataset; cualquier uso que dependa de ventanas largas debe validarse empiricamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cosmichackerx/qwen3-4b-roman-urdu
- Dataset de entrenamiento: https://huggingface.co/datasets/cosmichackerx/roman-urdu-instruct-5k
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-bnb-4bit
- Modelo original de la familia: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Ejecucion con Ollama: `ollama run hf.co/cosmichackerx/qwen3-4b-roman-urdu`
- Artículo, paper o demo adicionales: no disponibles en la informacion proporcionada.

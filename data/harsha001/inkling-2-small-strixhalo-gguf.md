# Harsha001/Inkling-2-Small-StrixHalo-GGUF

## Resumen
Inkling-2-Small-StrixHalo-GGUF es una cuantizacion agresiva en formato GGUF del modelo Inkling 2 Small de Thinking Machines, publicada por el usuario Harsha001. El modelo base es un mixture-of-experts de 594.000 millones de parametros con 384 expertos por capa (8 activos por token), cuyo peso original ocupa 366 GiB. Esta build lo comprime hasta 92 GiB (98,5 GB) para que quepa en una maquina AMD Strix Halo con 128 GB de memoria unificada, mediante dos tecnicas combinadas: poda de expertos (se conservan 307 de 384 por capa, un 20 % menos) y cuantizacion de los expertos restantes a 1 bit (IQ1_S).

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica practica de compresion extrema de modelos MoE para hardware de consumo con memoria unificada. Por otro, y de forma importante, el repositorio esta archivado: los archivos se eliminaron el 20 de diciembre de 2026 y ya no se pueden descargar. La pagina se mantiene solo como documentacion, con 3.232 descargas acumuladas en el momento de la retirada.

Se trata de una release de prueba no oficial, ejecutada unicamente en CPU por el autor y sin validacion en hardware AMD real. Requiere un fork especifico de llama.cpp (ROCmFPX) que reconozca la arquitectura `inkling2`. Es texto unicamente: no incluye el encoder de vision ni el drafter de prediccion multi-token del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con convoluciones cortas; arquitectura `inkling2` en llama.cpp |
| Parametros totales | 594.000 millones (modelo base) |
| Parametros activos | 8 expertos de 384 por capa (el numero exacto de parametros activos no esta disponible) |
| Longitud de contexto | No disponible de forma explicita; la configuracion del modelo base usa `log_scaling_n_floor` de 8192 tokens tras la actualizacion del 20 de noviembre de 2026 |
| Tipos de cuantizacion | Expertos enrutados en IQ1_S; atencion, router y convoluciones en Q8_0 o F32; embeddings y capa de salida en Q6_K |
| Idiomas soportados | No disponible (la evaluacion de perplejidad se hizo con texto en ingles de Wikipedia) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, dividido en 3 partes (46,0 GB + 45,8 GB + 6,7 GB) |

## Arquitectura y entrenamiento
El modelo base es un transformer de tipo mixture-of-experts con 384 expertos por capa y 8 activos por token, lo que da un ratio de activacion muy bajo respecto a los 594.000 millones de parametros totales. La build cuantizada conserva la atencion, el router y las convoluciones cortas en Q8_0 o F32, los embeddings y la capa de salida en Q6_K, y degrada unicamente los expertos enrutados a IQ1_S. Los expertos originales en NVFP4 llevan una escala por experto que se mantiene como tensor `.scale` separado y se aplica en tiempo de ejecucion.

La seleccion de expertos se hizo por frecuencia de enrutamiento sobre 71.000 tokens de texto de calibracion (`calibration_datav3`): con 307 expertos se conserva el 97 % de los tokens enrutados. El autor probo cuatro configuraciones alternativas de ~92 GiB y la elegida fue la mejor en KL y en coincidencia de token top. La matriz de importancia se genero sobre el GGUF de referencia con el mismo texto de calibracion. No hay datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades
- Generacion de texto en ingles (capacidades multilingues no documentadas).
- Razonamiento con modo de pensamiento (etiquetas think): en la prueba de chat resolvio 17 x 23 = 391 verificando 23 x 10 + 23 x 7.
- Generacion de codigo: en la prueba de una funcion Fibonacci planifico una version iterativa, aunque no termino dentro del limite de 300 tokens del test.
- Conocimiento general: completo correctamente la continuacion sobre las tres mayores ciudades de Alemania con descripciones breves.
- Sin soporte de vision (encoder eliminado) ni de prediccion multi-token (drafter eliminado).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.

## Casos de uso
- Despliegue local en Strix Halo de 128 GB: el proposito declarado de la build es ejecutar un MoE de 594.000 millones de parametros en memoria unificada mediante `llama-server -ngl 99 -c 8192 --jinja`, algo imposible con los 366 GiB originales.
- Experimentacion con poda de expertos: el archivo `keep-experts-E307.json` permite auditar que expertos se conservaron por capa y reproducir o variar el criterio de poda (frecuencia frente a score REAP).
- Investigacion sobre cuantizacion a 1 bit en MoE: la tabla de perplejidad y KL frente a la referencia NVFP4 sirve como punto de partida para comparar tecnicas de compresion extrema.
- Pruebas de razonamiento aritmetico en local: el modelo resuelve multiplicaciones de dos cifras con verificacion intermedia, util para validar el modo de pensamiento en hardware de consumo.
- Generacion de codigo asistida en entornos sin GPU dedicada: con la salvedad de que el presupuesto de tokens debe ampliarse mas alla de 300 para que termine funciones sencillas.
- Evaluacion de forks de llama.cpp: el modelo solo funciona con ROCmFPX `main` desde el 15 de noviembre de 2026, por lo que sirve como banco de pruebas para esa implementacion en Vulkan y ROCm.
- Referencia documental: al estar archivado, la pagina conserva la metodologia completa de una build de 92 GiB para quien quiera replicarla sobre otro modelo MoE.

## Benchmarks y rendimiento

| Build | Tamano | Perplejidad | KL a la referencia | Mismo token top |
|---|---:|---:|---:|---:|
| Pesos originales (expertos NVFP4, referencia no publicada) | 366 GiB | 3,52 | - | - |
| Este repo: IQ1_S, 307 expertos por capa | 92 GiB | 5,08 | 0,36 | 79,7 % |
| IQ1_M gate/up + IQ2_XXS down | ~92 GiB | no disponible | 0,37 | 79,2 % |
| IQ1_M, 275 expertos | ~92 GiB | no disponible | 0,37 | 78,7 % |
| IQ2_XXS, 233 expertos | ~92 GiB | no disponible | 0,39 | 79,0 % |
| IQ1_M, expertos por score REAP (275) | ~92 GiB | no disponible | 0,51 | 75,7 % |
| IQ1_M con los 384 expertos (no cabe en 128 GB) | 126 GiB | no disponible | 0,23 | no disponible |

Medicion: `llama-perplexity --kl-divergence` frente a un GGUF con los expertos NVFP4 originales (capas 40 a 47 en MXFP8 se almacenaron como Q8_0), 40 fragmentos de 512 tokens de Wikipedia en ingles (wikitext-2), en CPU. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria: 98,5 GB de pesos en tres partes; el destino es una maquina AMD Strix Halo con 128 GB de memoria unificada.
- GPU recomendadas: AMD Strix Halo con 128 GB. No se ha validado en GPU dedicadas (A100, H100, RTX 4090) ni en ninguna GPU AMD real; el autor solo lo ejecuto en CPU.
- GPU de consumo: no cabe en ninguna consumer GPU con 24 GB o menos; requiere memoria unificada de 128 GB o mas.
- Despliegue: `llama-server` de ROCmFPX `main` compilado con Vulkan, con `-ngl 99 -c 8192 --jinja`. Ningun otro build de llama.cpp soporta la arquitectura `inkling2`. vLLM, Ollama y TGI no estan soportados en la informacion disponible.
- Latencia y throughput: no disponibles para este modelo. Como referencia del propio autor, otro modelo para el mismo hardware (DeepSeek-V4.1-Flash-1214) rinde unos 21 tokens por segundo segun mediciones de la comunidad.
- Ajuste de contexto: si se descargo la parte 1 antes del 1 de diciembre de 2026, hay que anadir `--override-kv inkling2.attention.log_scaling_n_floor=float:8192` para prompts de mas de 8.192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-StrixHalo-GGUF (esta build) | 594.000 M totales, 307/384 expertos por capa | 8192 tokens (`log_scaling_n_floor`) | Perplejidad 5,08; KL 0,36 | Apache 2.0 | Archivado, archivos eliminados el 20-12-2026 |
| Inkling-2-Small (original) | 594.000 M totales, 384 expertos por capa | No disponible | Perplejidad 3,52 (referencia NVFP4) | Apache 2.0 | Disponible en thinkingmachines/Inkling-2-Small; 366 GiB |
| DeepSeek-V4.1-Flash-1214 (build Strix Halo del mismo autor) | No disponible | No disponible | ~21 tokens/s en Strix Halo | No disponible | Disponible; recomendado por el autor como sustituto |

## Limitaciones y advertencias
- Repositorio archivado: los archivos se eliminaron el 20 de diciembre de 2026 y no se pueden descargar. Solo queda la documentacion.
- Perdida de calidad grande: unos 1,3 bits por peso y un 20 % de expertos eliminados; la perplejidad sube de 3,52 a 5,08 y solo el 79,7 % de los tokens top coinciden con la referencia.
- La evaluacion se hizo con texto general en ingles de Wikipedia, por lo que no dice nada directo sobre codigo, tool use ni otros idiomas.
- Release de prueba no oficial: solo se ejecuto en CPU, nunca en hardware AMD; el autor pide reportes en la pestana Community sobre Vulkan y ROCm.
- Dependencia de un fork: requiere ROCmFPX `main` desde el 15 de noviembre de 2026; ningun otro build de llama.cpp reconoce la arquitectura `inkling2`.
- Solo texto: sin encoder de vision ni drafter de prediccion multi-token.
- En la prueba de codigo no completo una funcion Fibonacci dentro de 300 tokens y el borrador de pensamiento contenia una linea erronea que seguia revisando.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero esperables en un modelo cuantizado a 1 bit con poda de expertos.
- Licencia Apache 2.0: permite uso comercial, aunque el autor declara que no es una release oficial y que todo el credito del modelo es de Thinking Machines.
- La longitud de contexto efectiva no esta documentada; el parametro `log_scaling_n_floor` solo afecta a prompts de mas de 8.192 tokens.

## Enlaces
- Repositorio GGUF (archivado): https://huggingface.co/Harsha001/Inkling-2-Small-StrixHalo-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Fork de llama.cpp requerido: https://github.com/HV3002/ROCmFPX
- Modelo alternativo recomendado para Strix Halo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF

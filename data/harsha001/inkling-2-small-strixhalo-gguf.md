# Harsha001/Inkling-2-Small-StrixHalo-GGUF

## Resumen

Inkling-2-Small-StrixHalo-GGUF es una cuantizacion GGUF de Inkling 2 Small, un modelo de mezcla de expertos (MoE) desarrollado por Thinking Machines. El modelo original es un MoE de aproximadamente 594.000 millones de parametros con 384 expertos por capa y 8 activos por token, y este repositorio lo comprime hasta 92 GiB (98,5 GB) para que quepa en equipos AMD Strix Halo con 128 GB de memoria unificada.

La compresion es agresiva: se eliminan 77 de los 384 expertos por capa (un 20%), seleccionados por baja frecuencia de enrutamiento, y los expertos restantes se cuantizan a `IQ1_S` (clase 1 bit), mientras que el resto de componentes (atencion, router, convoluciones cortas) se mantienen en `Q8_0` o F32. El resultado es un modelo de ~1,3 bits por peso que sacrifica calidad de forma notable (perplejidad de 5,08 frente a 3,52 en los pesos de referencia), pero que permite ejecutar un MoE de gran escala en hardware de consumo con memoria unificada.

Es relevante porque representa un caso extremo de cuantizacion y poda de expertos orientado a hardware especifico (Strix Halo), con metodos y metricas documentados de forma transparente. Es una release de prueba inicial, solo texto (sin encoder de vision ni drafter de prediccion multi-token), no oficial, y requiere una build concreta de llama.cpp (ROCmFPX) que soporte la arquitectura `inkling2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) tipo transformer, 384 expertos por capa, 8 activos por token (modelo original) |
| Parametros totales | 475.977.614.712 (metadatos del Hub); el modelo base se describe como 594B |
| Parametros activos | 8 expertos activos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | No disponible en la ficha; la configuracion menciona `log_scaling_n_floor` con valores 128000 y 8192; el ejemplo de ejecucion usa `-c 8192` |
| Tipos de cuantizacion | Expertos enrutados: `IQ1_S`; atencion, router y convoluciones: `Q8_0` o F32; embeddings y capa de salida: `Q6_K`; escalas por experto en tensor `.scale` separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 partes: 46,0 GB + 45,8 GB + 6,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Thinking Machines con 384 expertos por capa y 8 activos por token, con atencion, router y convoluciones cortas como componentes no expertos. La model card menciona que el original incluye un encoder de vision y un drafter de prediccion multi-token, ambos ausentes en esta build (solo texto). Tambien se refiere a un parametro de configuracion `log_scaling_n_floor` que afecta a prompts largos y que cambio de 128000 a 8192 el 20 de noviembre de 2026.

El proceso de cuantizacion de este repositorio combina poda de expertos y cuantizacion extrema. Los expertos se ordenaron por frecuencia de enrutamiento sobre 71.000 tokens de texto de calibracion (`calibration_datav3`), conservando 307 de 384 por capa (el 97% de los tokens enrutados). La matriz de importancia (imatrix) se genero sobre el GGUF de referencia con el mismo texto de calibracion. Los expertos NVFP4 originales llevan una escala por experto que se conserva como tensor `.scale` separado y se aplica en tiempo de ejecucion. No se usan tipos de peso especificos de ROCmFPX: todos son tipos estandar de llama.cpp.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo de pensamiento: la model card describe que el modelo "penso brevemente" antes de responder a una multiplicacion, con etiquetas think en la salida.
- Aritmetica basica: en una prueba con decodificacion greedy resolvio 17 x 23 = 391 comprobando 23 x 10 + 23 x 7.
- Generacion de codigo: en la prueba de una funcion Fibonacci planifico una version iterativa, aunque no termino dentro del limite de 300 tokens del test.
- Continuacion de texto en ingles con conocimiento factual (ciudades de Alemania).
- Compatible con endpoints (tag `endpoints_compatible`).
- No incluye vision ni prediccion multi-token (drafter) en esta build.
- Soporte multilingue: no disponible.

## Casos de uso

- Experimentacion en hardware Strix Halo: ejecutar un MoE de gran escala en un equipo con 128 GB de memoria unificada usando llama-server con Vulkan y ROCmFPX, para validar que la arquitectura `inkling2` funciona en GPU AMD.
- Investigacion sobre cuantizacion extrema: el repositorio documenta perplejidad, KL y coincidencia de token top para varias configuraciones (IQ1_S, IQ1_M, IQ2_XXS, poda por frecuencia frente a REAP), lo que lo convierte en un caso de estudio reproducible.
- Pruebas de tolerancia a la perdida de calidad: util para medir cuanto degrada la perplejidad (de 3,52 a 5,08) y la coincidencia de token top (79,7%) en tareas de generacion de texto general.
- Prototipado de asistentes conversacionales en local: con 8.192 tokens de contexto en el ejemplo de ejecucion, puede gestionar conversaciones multi-turno sencillas en ingles.
- Evaluacion de pipelines de inferencia alternativa: sirve para comparar rendimiento de Vulkan frente a ROCm en Strix Halo y reportar resultados en la pestana Community del repositorio.
- Generacion de codigo exploratoria: aunque el test de Fibonacci no completo en 300 tokens, el modelo planifica soluciones iterativas y puede usarse en entornos de prueba con presupuestos de tokens amplios.
- Validacion de configuracion de BIOS y memoria: el repositorio documenta la necesidad de un reparto de memoria que permita a la GPU acceder a unos 110 GiB, util como referencia para configurar equipos Strix Halo.

## Benchmarks y rendimiento

| Build | Tamano | Perplejidad | KL a referencia | Mismo token top |
|---|---:|---:|---:|---:|
| Pesos originales (expertos NVFP4, referencia, no publicado) | 366 GiB | 3,52 | - | - |
| Este repo: IQ1_S, 307 expertos por capa | 92 GiB | 5,08 | 0,36 | 79,7% |
| IQ1_M gate/up + IQ2_XXS down | ~92 GiB | no disponible | 0,37 | 79,2% |
| IQ1_M | ~92 GiB | no disponible | 0,37 | 78,7% |
| IQ2_XXS | ~92 GiB | no disponible | 0,39 | 79,0% |
| IQ1_M, expertos por puntuacion REAP | ~92 GiB | no disponible | 0,51 | 75,7% |
| IQ1_M con los 384 expertos (126 GiB) | 126 GiB | no disponible | 0,23 | no disponible |

Metodologia: `llama-perplexity --kl-divergence` contra un GGUF con los expertos NVFP4 originales (capas 40 a 47 en MXFP8 almacenadas como Q8_0), 40 fragmentos de 512 tokens de wikitext-2 en ingles, en CPU. La model card advierte que el texto es ingles general y no dice nada directo sobre codigo, tool use u otros idiomas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 92 GiB (98,5 GB) de pesos; el repositorio pide configurar la BIOS para que la GPU pueda acceder a unos 110 GiB.
- GPU objetivo: AMD Strix Halo con 128 GB de memoria unificada. No se ha ejecutado todavia en hardware AMD; solo en CPU.
- Consumer GPU: no cabe en GPUs de consumo con 24 GB o 48 GB; requiere memoria unificada de 128 GB.
- Despliegue: llama-server de la build ROCmFPX (`main` desde el 15 de noviembre de 2026) con Vulkan; el ejemplo es `llama-server -m IQ1_S-E307/Inkling-2-Small-StrixHalo-IQ1_S-E307-00001-of-00003.gguf -ngl 99 -c 8192 --jinja`.
- Notas de memoria: HIP/ROCm solo asigna desde la parte dedicada, por lo que un reparto 64/64 es insuficiente. Empezar con contexto pequeno y subirlo con cuidado.
- Latencia y throughput: no disponibles (solo se ha probado en CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-StrixHalo-GGUF (este repo) | 475,98B (metadatos Hub); 307 expertos por capa | no disponible (ejemplo con 8.192) | Perplejidad 5,08; KL 0,36; top token 79,7% | Apache 2.0 | Hugging Face, GGUF, requiere ROCmFPX |
| Inkling 2 Small original (Thinking Machines) | 594B MoE, 384 expertos, 8 activos | no disponible | Referencia: perplejidad 3,52 (NVFP4) | no disponible en la ficha | Hugging Face (base_model) |
| IQ1_M con 384 expertos (misma familia) | 384 expertos | no disponible | KL 0,23; 126 GiB | Apache 2.0 | No publicado como repo independiente en la ficha |
| DeepSeek-V4.1-Flash-1214 para Strix Halo | no disponible | no disponible | no disponible | no disponible | Repositorio de Harsha001, no probado en GPU Strix Halo |

## Limitaciones y advertencias

- Perdida de calidad grande: ~1,3 bits por peso y un 20% de expertos eliminados; la perplejidad sube de 3,52 a 5,08 y solo el 79,7% de los tokens top coinciden con la referencia.
- Release de prueba inicial: solo se ha ejecutado en CPU, no en hardware AMD; requiere la build ROCmFPX `main` desde el 15 de noviembre de 2026, ninguna otra build de llama.cpp conoce la arquitectura `inkling2`.
- Solo texto: no incluye el encoder de vision ni el drafter de prediccion multi-token del original.
- No es una release oficial: todo el credito del modelo es de Thinking Machines.
- Evaluacion limitada a ingles general (wikitext-2); no hay datos sobre codigo, tool use u otros idiomas.
- El test de codigo (Fibonacci) no completo dentro del limite de 300 tokens y el borrador de pensamiento contenia una linea erronea en revision.
- La primera version usa atencion "plain (non-fl..." (texto truncado en la model card); se recomienda empezar con contexto pequeno.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales conocidas, pero al ser una cuantizacion no oficial conviene verificar la licencia del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la degradacion de perplejidad sugiere mayor probabilidad de errores factuales.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Inkling-2-Small-StrixHalo-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Build ROCmFPX: https://github.com/HV3002/ROCmFPX
- Repositorio relacionado (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF

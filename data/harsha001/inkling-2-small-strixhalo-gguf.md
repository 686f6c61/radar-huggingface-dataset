# Harsha001/Inkling-2-Small-StrixHalo-GGUF

## Resumen

Inkling 2 Small es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Thinking Machines, con 594 mil millones de parametros totales y 384 expertos por capa, de los cuales 8 se activan por token. Este repositorio concreto, publicado por el usuario Harsha001, no es el modelo original sino una cuantizacion extrema en formato GGUF disenada para caber en una maquina AMD Strix Halo con 128 GB de memoria unificada. El peso original ocupa 366 GiB, por lo que fue necesario comprimirlo hasta 92 GiB mediante una combinacion de poda de expertos y cuantizacion de 1 bit.

La estrategia de compresion elimina 77 de los 384 expertos por capa (el 20%), seleccionando los que el router utilizaba con menos frecuencia sobre un corpus de calibracion de 71.000 tokens, y cuantiza los expertos restantes a IQ1_S. El resto de componentes (atencion, router, convoluciones cortas) se mantiene en Q8_0 o F32, y los embeddings y la capa de salida en Q6_K. El resultado es un modelo de aproximadamente 1,3 bits por peso que conserva el 97% de los tokens enrutados.

Es relevante porque demuestra que es posible ejecutar un MoE de casi 600.000 millones de parametros en hardware de consumo de gama alta con memoria unificada, a costa de una perdida de calidad medible pero acotada (perplejidad de 5,08 frente a 3,52 del original). Se trata de una primera version de prueba, solo verificada en CPU, que requiere un fork especifico de llama.cpp llamado ROCmFPX para reconocer la arquitectura `inkling2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con sesgo de posicion relativa; 384 expertos por capa, 8 activos por token |
| Parametros totales | 475.977.614.712 (segun safetensors del modelo base); la model card del original cita 594B |
| Parametros activos | 8 de 384 expertos por token (no se especifica el numero exacto de parametros activos) |
| Longitud de contexto | Configurado a 8.192 tokens en el ejemplo de ejecucion; `log_scaling_n_floor` actualizado a 8.192 |
| Tipos de cuantizacion | IQ1_S para expertos enrutados; Q8_0 o F32 para atencion, router y convoluciones; Q6_K para embeddings y capa de salida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres partes, divididas en 46,0 GB + 45,8 GB + 6,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 384 expertos por capa y 8 activos por token, lo que supone una relacion de activacion de aproximadamente el 2%. Incorpora sesgo de posicion relativa en la atencion y, en su version original, un codificador de vision y un drafter de prediccion multi-token que no estan incluidos en esta cuantizacion (es solo texto). La model card menciona tambien "convoluciones cortas" entre los componentes que se mantienen en Q8_0 o F32, lo que sugiere un diseno hibrido con capas convolucionales ligeras junto a la atencion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La cuantizacion de este repositorio se genero con una importance matrix calculada sobre el GGUF de referencia con el texto de calibracion `calibration_datav3`, y la seleccion de expertos se hizo por frecuencia de enrutamiento (no por puntuacion REAP, que dio peores resultados: KL de 0,51 frente a 0,37 con 275 expertos). Los expertos NVFP4 del original conservan su escala por experto como tensor `.scale` separado, aplicada en tiempo de ejecucion.

## Capacidades

- Generacion de texto conversacional y continuacion de texto en ingles.
- Razonamiento aritmetico basico: en la prueba con decodificacion greedy resolvio correctamente 17 x 23 = 391 verificando 23 x 10 + 23 x 7.
- Generacion de codigo: planifico una version iterativa de Fibonacci, aunque no la completo dentro del limite de 300 tokens de la prueba.
- Modo de razonamiento con etiquetas think (mencionado en la model card como "thought briefly").
- Soporte de plantilla de chat mediante `--jinja` en llama-server.
- Capacidades multilingues: no disponible.
- Vision: no incluida en esta cuantizacion (el codificador de vision del original no esta presente).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo AMD Strix Halo: el modelo esta disenado especificamente para caber en los 128 GB de memoria unificada de estas maquinas, permitiendo ejecutar un MoE de gran escala sin GPU dedicada de datacenter.
- Experimentacion con modelos de gran escala en hardware de consumo: util para investigadores que quieran estudiar el comportamiento de un MoE de 384 expertos sin acceso a clusters con multiples A100/H100.
- Pruebas de cuantizacion extrema: el repositorio documenta con detalle el proceso de poda de expertos y cuantizacion a 1 bit, sirviendo como referencia metodologica para quien quiera replicar o mejorar la tecnica.
- Generacion de texto y chat general en ingles: las pruebas de continuacion de texto y conversacion muestran resultados correctos en tareas cotidianas, adecuado para prototipos de asistentes conversacionales.
- Razonamiento aritmetico simple: util para validar cadenas de razonamiento cortas en entornos educativos o de demostracion.
- Evaluacion de rendimiento en Vulkan y ROCm: el autor solicita explicitamente a la comunidad que reporte velocidad y calidad en estas plataformas, por lo que el modelo sirve como banco de pruebas para el stack grafico de AMD.

## Benchmarks y rendimiento

| Build | Tamano | Perplejidad | KL a referencia | Mismo token top |
|---|---:|---:|---:|---:|
| Pesos originales (expertos NVFP4, referencia no publicada) | 366 GiB | 3,52 | - | - |
| Este repo: IQ1_S, 307 expertos por capa | 92 GiB | 5,08 | 0,36 | 79,7% |
| IQ1_M gate/up + IQ2_XXS down | ~92 GiB | no disponible | 0,37 | 79,2% |
| IQ1_M | ~92 GiB | no disponible | 0,37 | 78,7% |
| IQ2_XXS | ~92 GiB | no disponible | 0,39 | 79,0% |
| IQ1_M con expertos elegidos por REAP | ~92 GiB | no disponible | 0,51 | 75,7% |
| IQ1_M con los 384 expertos (126 GiB) | 126 GiB | no disponible | 0,23 | no disponible |

Medicion realizada con `llama-perplexity --kl-divergence` sobre 40 fragmentos de 512 tokens de wikitext-2 en CPU. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 92 GiB para los pesos, mas overhead de contexto; el autor recomienda configurar el split de BIOS para que la GPU alcance unos 110 GiB.
- GPU recomendada: AMD Strix Halo con 128 GB de memoria unificada. No se ha verificado en otras plataformas.
- Consumer GPU: no cabe en GPUs de consumo con VRAM dedicada (RTX 4090 con 24 GB, por ejemplo); requiere memoria unificada de gran capacidad.
- Despliegue: llama-server del fork ROCmFPX (rama `main`, a partir del 15 de noviembre de 2026) compilado con Vulkan. Otros builds de llama.cpp no reconocen la arquitectura `inkling2`.
- Comando de ejemplo: `llama-server -m IQ1_S-E307/Inkling-2-Small-StrixHalo-IQ1_S-E307-00001-of-00003.gguf -ngl 99 -c 8192 --jinja`.
- Limitacion de memoria: HIP/ROCm solo asigna desde la parte dedicada, por lo que un split 64/64 es insuficiente.
- Latencia y throughput: no disponibles; solo se ha probado en CPU y no se han publicado cifras en AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Small (original, Thinking Machines) | 594B (MoE, 8/384 activos) | no disponible | Apache 2.0 | Hugging Face, pesos completos (366 GiB) |
| Inkling 2 Small StrixHalo GGUF (este repo) | 476B (tras poda de expertos) | 8.192 tokens configurados | Apache 2.0 | Hugging Face, GGUF en 3 partes (92 GiB) |
| IQ1_M con 384 expertos (misma familia) | 476B | no disponible | Apache 2.0 | Referencia interna del autor, 126 GiB |

No se dispone de informacion sobre modelos de otros desarrolladores con los que comparar directamente en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad significativa: perplejidad de 5,08 frente a 3,52 del original, con un 20% de expertos eliminados y cuantizacion efectiva de ~1,3 bits por peso.
- Solo texto: no incluye el codificador de vision ni el drafter de prediccion multi-token del modelo original.
- Primera version de prueba: solo verificada en CPU (coincide con el modelo PyTorch a ~1e-5 en una prueba pequena); no se ha ejecutado en hardware AMD real.
- Dependencia de un fork no oficial: requiere ROCmFPX, no compatible con llama.cpp estandar.
- Atencion sin flash: la primera version usa atencion plana con sesgo de posicion relativa, lo que consume mas memoria y tiempo en prompts largos.
- Contexto limitado en la practica: el ejemplo usa 8.192 tokens y el autor recomienda empezar con contexto pequeno e incrementarlo con cuidado.
- Evaluacion limitada a ingles general: la perplejidad se midio sobre wikitext-2, por lo que no dice nada sobre codigo, tool use u otros idiomas.
- Idiomas soportados no documentados.
- No es una release oficial de Thinking Machines; el credito del modelo corresponde a dicho equipo.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a un modelo de este tipo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Inkling-2-Small-StrixHalo-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX

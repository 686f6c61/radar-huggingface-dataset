# cdiamond/Qwen4-35B-A3B-1M-Operator-iMatrix-NVFP4-MTP-GGUF

## Resumen

Qwen4-35B-A3B-1M-Operator-iMatrix-NVFP4-MTP-GGUF es una cuantizacion GGUF de precision mixta (3,72 bits por peso) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario cdiamond (Michał Piszczek). No es un fine-tune: los pesos se derivan del checkpoint oficial en BF16, salvo diez tensores de atencion cuyo dato Q8_0 proviene del archivo Q8_0 oficial. El objetivo declarado es ejecutar tareas de agente de larga duracion con un millon de tokens de contexto reales en una unica GPU de 24 GB, sin que la velocidad se desplome a medida que la cache se llena.

El modelo base es un MoE de 35.000 millones de parametros totales y unos 3.000 millones activos (segun la nomenclatura A3B), con arquitectura transformer y ventana de contexto de 1.040.384 tokens. La cuantizacion combina NVFP4, iMatrix como calibracion, MTP (multi-token prediction) con un token especulado y una tabla n-gram residente en RAM. El autor reporta 142,0 tok/s de decodificacion con 1.040.384 tokens en cache sobre una RTX PRO 4000 Blackwell SFF de 24 GB a 106 W.

Su relevancia radica en que demuestra un perfil de despliegue poco habitual: contexto de un millon de tokens con velocidad estable en hardware de gama profesional pequena, a cambio de requerir un fork de llama.cpp compilado a mano y 64 GB de RAM de sistema. El repositorio acumula 22.859 descargas y el archivo principal ocupa 29,5 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según modelo base Qwen4-35B-A3B) |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 1.040.384 tokens (medido con cache llena) |
| Tipos de cuantizacion | GGUF de precision mixta, 3,72 bits por peso; NVFP4, Q4_0 en cache K/V, Q5_0 en tabla n-gram, Q8_0 en diez tensores de atencion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 29,5 GiB con vistas `::mtp` y `::dflash`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos. La cuantizacion parte del checkpoint oficial en BF16 y aplica un presupuesto de bits de 3,72 bits por peso, con calibracion iMatrix y precision mixta que combina NVFP4 con capas en Q8_0 (diez tensores de atencion tomados del archivo Q8_0 oficial). El archivo GGUF incluye ademas una cabeza MTP (multi-token prediction) como vista `::mtp`, una cabeza DFlash2 como vista `::dflash` y una tabla n-gram de 13,11 GiB en Q5_0 que reside en RAM del host.

La innovacion tecnica principal es el uso de MTP con un token especulado: segun el autor, anade entre un 41 % y un 48 % de velocidad de decodificacion y reduce aproximadamente un tercio la energia por token. La cache K/V se cuantiza a Q4_0. El perfil de ejecucion esta ajustado para un unico operador con sesiones largas, no para servir a muchos usuarios concurrentes. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con prompts de prosa (los benchmarks del autor usan prompts en ingles).
- Razonamiento de largo alcance con hasta 1.040.384 tokens en cache, medido con la cache realmente llena.
- Tareas de agente de varias horas: el perfil esta disenado para sesiones que acumulan repositorio, historial, salida de herramientas y conversacion en un mismo contexto.
- Decodificacion especulativa mediante cabeza MTP con un token borrador.
- Salida JSON: el autor reporta 81 de 100 respuestas JSON bien formadas en una variante anterior sin gramatica, frente a 92 del Q4_K_M oficial; con gramatica JSON, la prueba de recall a 1M obtuvo 15 de 15.
- Multiples slots: cuatro slots con 24K de historial cada uno alcanzan 334 tok/s agregados (84,7 tok/s por flujo).
- Tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Agentes de codigo de larga duracion: el modelo mantiene en contexto un repositorio completo, su historial de commits, la salida de herramientas y la conversacion, con 1M de tokens y decodificacion estable (142 tok/s al final de la ventana), lo que permite sesiones de varias horas sin reiniciar el contexto.
- Revision de repositorios grandes: analisis de codebases que no caben en ventanas de 32K o 128K, con la cache llena y tiempos de primer token de 0,53 s al final de la ventana.
- Procesamiento de documentos extensos: contratos, informes o transcripciones de cientos de miles de tokens en una sola pasada, con recall verificado a 1M (15 de 15 con gramatica JSON).
- Operacion en una sola GPU de 24 GB: despliegue en estaciones de trabajo con RTX PRO 4000 Blackwell SFF, con 5.555 MiB de VRAM libre a 260K tokens y 18,7 MiB a 1M, lo que permite ejecutar el modelo junto a otras tareas en la misma tarjeta.
- Automatizacion con salida estructurada: generacion de JSON para pipelines internos usando gramatica JSON, dado que sin gramatica la tasa de JSON bien formado cae al 81 %.
- Entornos con restriccion energetica: a 70 W (potencia nominal de la tarjeta) el modelo decodifica a 114,4 tok/s a 1M con 0,61 J por token, adecuado para despliegues con limite de consumo.
- Servicio a pocos usuarios concurrentes: cuatro slots con 24K de historial cada uno a 334 tok/s agregados, util para equipos pequenos que no requieren un servidor de inferencia completo.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion con 260.096 tokens en cache | 155,5 tok/s | RTX PRO 4000 Blackwell SFF, 106 W, MTP con un token, cache K/V Q4_0 |
| Decodificacion con 522.240 tokens en cache | 151,3 tok/s | mismas condiciones |
| Decodificacion con 1.040.384 tokens en cache | 142,0 tok/s | mismas condiciones |
| Primer token, siguiente turno a 1M | 0,53 s | misma sesion |
| VRAM libre minima a 1M | 18,7 MiB | misma sesion |
| Decodificacion a 1M, 70 W | 114,4 tok/s | 0,61 J por token |
| Decodificacion a 1M, 106 W | 141,8 tok/s | 0,74 J por token |
| Decodificacion a 1M, 120 W | 144,9 tok/s | 0,80 J por token |
| Sin drafter, 24K a 120 W | 111,1 tok/s | 1,05 J por token |
| Sin drafter, 1M a 120 W | 102,5 tok/s | 1,16 J por token |
| Perplejidad WikiText-2 | 7,89 | frente a 7,56 del Q4_K_M oficial, que ocupa 4,7 GiB mas |
| JSON bien formado sin gramatica | 81 de 100 | variante anterior; el Q4_K_M oficial obtiene 92 |
| Recall a 1M con gramatica JSON | 15 de 15 | prueba de recall |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 15,18 GiB de pesos en GPU, mas la cabeza MTP en GPU y la cache K/V en Q4_0; la tabla n-gram de 13,11 GiB reside en RAM del host. El autor indica que se necesita una tarjeta de 24 GB; no midio tarjetas mas pequenas.
- RAM de sistema: 64 GB recomendados por el autor.
- GPU medida: NVIDIA RTX PRO 4000 Blackwell SFF, 24 GB GDDR7 a 432 GB/s, 70 W nominales.
- GPU recomendadas: el autor senala que tarjetas con mas ancho de banda (RTX 3090 a 936 GB/s, RTX 5090 a 1.792 GB/s) deberian ser mas rapidas con el mismo archivo, pero no publica mediciones en ellas.
- Cabe en GPU consumer: si, en tarjetas de 24 GB con arquitectura Blackwell; el autor no verifico otras.
- Despliegue: requiere el fork de llama.cpp del autor (rama `qwen4-1m-24gb`), compilado manualmente; no hay variante cargable en llama.cpp estandar, LM Studio ni Ollama. El script `run-qwen4-1m.sh` arranca `llama-server` con los perfiles `1m`, `512k` o `1m-nodraft`. Para servicio multiusuario recomienda vLLM o SGLang.
- Latencia y throughput: primer token de 0,24 s a 260K, 0,34 s a 522K y 0,53 s a 1M; decodificacion de 155,5 a 142,0 tok/s segun longitud de cache; 334 tok/s agregados con cuatro slots de 24K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-1M-Operator (esta cuantizacion) | 35B totales, 3B activos | 1.040.384 tokens | 142,0 tok/s a 1M; perplejidad WikiText-2 7,89 | Apache 2.0 | GGUF, requiere fork de llama.cpp |
| Qwen/Qwen4-35B-A3B (checkpoint oficial BF16) | 35B totales, 3B activos | 1M (segun modelo base) | no disponible | Apache 2.0 | safetensors en Hugging Face |
| Q4_K_M oficial de Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | perplejidad WikiText-2 7,56; JSON bien formado 92/100 | Apache 2.0 | GGUF estandar, 4,7 GiB mas grande |

No se dispone de datos de comparativas frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un fork de llama.cpp compilado manualmente; no existe variante cargable en llama.cpp estandar, LM Studio ni Ollama.
- El perfil esta ajustado para un unico operador; para servir a muchos usuarios concurrentes el autor recomienda vLLM o SGLang.
- Sin gramatica JSON, la tasa de JSON bien formado es del 81 % (variante anterior), inferior al 92 % del Q4_K_M oficial.
- La perplejidad en WikiText-2 es peor que la del Q4_K_M oficial (7,89 frente a 7,56), a cambio de 4,7 GiB menos de tamano.
- Solo se midio en una tarjeta de 24 GB; el comportamiento en tarjetas de menos VRAM no esta verificado.
- Los benchmarks del autor usan prompts en ingles; el soporte multilingue no esta documentado.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la cuantizacion deben cumplir las condiciones de atribucion de la licencia.
- El archivo principal ocupa 29,5 GiB y requiere 64 GB de RAM de sistema para la tabla n-gram residente.

## Enlaces

- Hugging Face: https://huggingface.co/cdiamond/Qwen4-35B-A3B-1M-Operator-iMatrix-NVFP4-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork de llama.cpp: https://github.com/pich/llama.cpp/tree/qwen4-1m-24gb
- Blog del autor: https://piszczek.pl/blog/qwen4-35b-a3b-1m-context-24gb-gpu
- Perfil del autor: https://piszczek.pl/michal-piszczek

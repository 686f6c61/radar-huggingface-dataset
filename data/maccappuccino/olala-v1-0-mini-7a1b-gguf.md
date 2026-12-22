# Maccappuccino/Olala-v1.0-mini-7A1B-GGUF

## Resumen

Olala-v1.0-mini-7A1B-GGUF es una cuantizacion GGUF de precision mixta del modelo base OVHaiLLM/Olala-v1.0-mini-7A1B, publicada por el usuario Maccappuccino bajo el proyecto Olala-XDNA2. El objetivo es ofrecer una version optimizada para inferencia en CPU, con un equilibrio entre tamano de fichero (4,77 GB, unos 4,44 GiB) y calidad de la distribucion de tokens respecto al modelo BF16 de referencia.

El modelo base tiene 6.775.272.608 parametros y una nomenclatura "7A1B" que sugiere una arquitectura de tipo mezcla de expertos (MoE) con aproximadamente 7.000 millones de parametros totales y 1.000 millones activos, aunque la model card no detalla la arquitectura interna. La cuantizacion emplea una mezcla de tipos Q4_1, Q5_K, Q6_K, BF16 y F32 sobre 989 tensores, calibrada con estadisticas imatrix.

Su relevancia radica en que permite ejecutar un modelo conversacional de este tamano en equipos sin GPU dedicada, con una perdida de calidad medida (KLD de 0,029159 y 92,059 % de acuerdo Top-1 con BF16) inferior a la de una cuantizacion Q4 convencional. Requiere, eso si, un fork especifico de llama.cpp (OVHai-LLM) que anade soporte para la arquitectura Olala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (nomenclatura 7A1B sugiere MoE; no confirmado en la model card) |
| Parametros totales | 6.775.272.608 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (evaluado con 512 tokens en el protocolo de calidad) |
| Tipos de cuantizacion | Mixta: Q4_1 (36 tensores), Q5_K (267), Q6_K (36), BF16 (36), F32 (614) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero de 4.770.471.264 bytes, ~4,44 GiB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base Olala v1.0 mini 7A1B ni sus datos de entrenamiento. La unica informacion disponible es la nomenclatura "7A1B" y el hecho de que el tokenizer deriva del proyecto Qwen (Copyright 2024 Alibaba Cloud, Apache 2.0), lo que apunta a una arquitectura transformer con vocabulario Qwen y posiblemente a un diseno MoE con unos 7.000 millones de parametros totales y 1.000 millones activos.

En cuanto al proceso de cuantizacion, se aplico una estrategia de precision mixta sobre el modelo base verificado en BF16: 813 tensores se conservaron bit a bit desde una referencia BF16 (denominada H3B-Train) y 176 tensores se recodificaron desde BF16 mediante `llama-quantize` con calibracion imatrix, partiendo de un mapa derivado de una referencia local Q5_K. No se aplico optimizacion adicional GPTQ ni AutoRound durante el ensamblado final. La herramienta de conversion fue gguf-py del fork OVHai-LLM/llama.cpp (commit de build `7c8d1e7`).

## Capacidades

- Generacion de texto de tipo conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Inferencia en CPU sin GPU, con `-ngl 0` en llama-cli.
- Soporte de cuantizacion mixta con calibracion imatrix para preservar calidad frente a Q4 estandar.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).

## Casos de uso

- Inferencia local en CPU para prototipado: el modelo cabe en ~4,44 GiB de disco y se ejecuta con el fork OVHai-LLM de llama.cpp usando `llama-cli -ngl 0 -t 6`, lo que permite probar un modelo conversacional de ~6.800 millones de parametros en portatiles o equipos sin GPU dedicada.
- Servicio de chat de bajo coste en servidores sin acelerador: con un throughput de decodificacion de ~51 tokens/s en un AMD Ryzen AI 5 340, es viable para cargas ligeras de atencion al cliente o asistentes internos donde no se justifica el coste de una GPU.
- Evaluacion de tecnicas de cuantizacion: el paquete incluye metricas reproducibles (KLD, Top-1 frente a BF16, PPL sobre WikiText-2) y checksum SHA-256, por lo que sirve como referencia para comparar estrategias de cuantizacion mixta frente a Q4 y Q5 convencionales.
- Integracion en pipelines de generacion de texto por lotes en CPU: el prefill de ~370 tokens/s permite procesar prompts de forma razonablemente rapida en entornos con solo CPU, por ejemplo para clasificacion o resumen de documentos cortos.
- Despliegue en entornos con requisitos de trazabilidad y licencia permisiva: al estar bajo Apache 2.0, puede incorporarse a productos comerciales con atribucion a OVHai LLM SAS, siempre que se use el runtime compatible.
- Experimentacion con arquitecturas no estandar: al requerir un fork especifico de llama.cpp, es util en proyectos de investigacion que exploran arquitecturas Olala o su ejecucion en hardware AMD Ryzen AI (aunque la aceleracion NPU queda fuera del alcance de esta release).

## Benchmarks y rendimiento

Metricas de calidad y throughput publicadas en la model card, medidas sobre WikiText-2 validation (contexto de 512 tokens, 16 chunks), con BF16 como referencia y hardware AMD Ryzen AI 5 340 con Radeon 840M, 6 hilos:

| Metrica | Q4 | Mixed-CPU | Q5 |
|---|---:|---:|---:|
| Tamano (GB) | 5,693 | 4,770 | 5,991 |
| KLD | 0,048288 | 0,029159 | 0,019253 |
| Top-1 (%) | 89,118 | 92,059 | 93,897 |
| PPL | 11,553 | 11,274 | 11,256 |
| pp512 (t/s) | 381,865 | 370,350 | 380,746 |
| tg128 (t/s) | 54,471 | 51,859 | 49,375 |

Evaluacion adicional con build limpio de OVHai-LLM/llama.cpp (`7c8d1e7`):

| Metrica | Valor |
|---|---|
| Prefill | 366,80 ± 3,43 tokens/s |
| Decode | 51,27 ± 0,02 tokens/s |
| Perplexity | 11,273825 |
| KLD | 0,029159 |
| Acuerdo Top-1 con BF16 | 92,059 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el caso principal, ya que la cuantizacion esta disenada para inferencia en CPU. El fichero ocupa 4,44 GiB en disco.
- GPU recomendadas: no disponibles; la model card indica explicitamente que no se ha realizado cualificacion en GPU ni en NPU.
- Cabe en consumer GPU: no confirmado. Por tamano (~4,44 GiB) cabria teoricamente en GPUs con 6-8 GB de VRAM, pero el runtime requerido (fork OVHai-LLM de llama.cpp) no ha sido validado en GPU.
- Opciones de despliegue: exclusivamente el fork OVHai-LLM/llama.cpp (commit `7c8d1e7`). Upstream llama.cpp, Ollama y LM Studio no estan soportados actualmente.
- Latencia y throughput estimados: ~367 tokens/s de prefill y ~51 tokens/s de decode en AMD Ryzen AI 5 340 con 6 hilos (`taskset -c 0-5`). El rendimiento puede variar en otro hardware.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparativa disponible es interna, entre las variantes de cuantizacion Q4, Mixed-CPU y Q5 del mismo modelo (ver seccion de benchmarks). No se conocen alternativas publicas de la misma categoria con datos verificables en esta ficha.

## Limitaciones y advertencias

- No se ha realizado cualificacion en GPU ni en NPU; el rendimiento fuera de CPU no esta garantizado.
- No hay benchmarks de consumo energetico ni de dominios especificos o empresariales.
- El throughput se midio en una unica plataforma (AMD Ryzen AI 5 340); los resultados pueden variar en otro hardware.
- Las metricas de calidad se midieron solo sobre WikiText-2 validation; la generalizacion a otros dominios no esta garantizada.
- Requiere un fork especifico de llama.cpp (OVHai-LLM); no funciona con upstream llama.cpp, Ollama ni LM Studio, lo que limita su portabilidad.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion a OVHai LLM SAS; el tokenizer deriva de Qwen (Apache 2.0, Copyright 2024 Alibaba Cloud).
- Los tensores heredados de H3B-Train conservan su historial de cuantizacion previo, por lo que la precision efectiva no es uniforme en todo el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Maccappuccino/Olala-v1.0-mini-7A1B-GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Fork de llama.cpp: https://github.com/OVHai-LLM/llama.cpp

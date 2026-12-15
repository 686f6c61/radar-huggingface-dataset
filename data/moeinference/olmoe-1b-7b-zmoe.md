# moeinference/OLMoE-1B-7B-zmoe

## Resumen

OLMoE-1B-7B-zmoe es un checkpoint cuantizado del modelo MoE allenai/OLMoE-1B-7B-0125-Instruct, publicado por el usuario moeinference bajo el formato propietario `.zmoe v2` de su runtime ZeroMoE v1.0.0. El modelo conserva la arquitectura del original: 16 capas con 64 expertos por capa y enrutamiento top-8, lo que da 6.9 mil millones de parametros totales de los que aproximadamente 1.3 mil millones se activan por token.

La innovacion principal es el almacenamiento por planos de bits (bit-plane slab) con alineacion de 4 KB: cada experto enrutado se reparte entre tres ficheros (`experts_hi.bin` a 2.50 bits/peso, `experts_mid.bin` a 1.00 bit/peso y `experts_lo1.bin` a 1.00 bit/peso), mientras que las columnas outlier top-8 se guardan en FP16 (`outliers.safetensors`) y los pesos densos sensibles a KLD en INT8. Ademas, los expertos se ordenan fisicamente en disco por frecuencia de enrutamiento calibrada offline, de modo que el indice 0 es siempre el experto mas caliente de cada capa. Esto permite ejecutar un unico checkpoint descargado con distintos perfiles de precision (de 4.50 a 2.50 bits/peso) sin recuantizar.

Es relevante porque demuestra una via practica para servir modelos MoE en hardware de consumo (Apple M5 de 24 GB, RTX 3090) con velocidades superiores a las de `llama.cpp` Q4_K_M y `mlx-lm` 4-bit, manteniendo paridad greedy verificada en 5 de 5 prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (16 capas, 64 expertos por capa, enrutamiento top-8) |
| Parametros totales | 6.9 mil millones (modelo base OLMoE-1B-7B) |
| Parametros activos | Aproximadamente 1.3 mil millones por token (8 de 64 expertos) |
| Longitud de contexto | No disponible en la informacion proporcionada (benchmarks a ctx=512) |
| Tipos de cuantizacion | Bit-plane `.zmoe v2`: perfiles L (4.50 bits/peso), M3 (3.75), M (3.00), S (2.50); outliers FP16; densos sensibles a KLD en INT8 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zmoe v2` (ficheros binarios por planos de bits + `outliers.safetensors`); tamano del repo 7.8 GB |

## Arquitectura y entrenamiento

El checkpoint parte de `allenai/OLMoE-1B-7B-0125-Instruct`, un transformer de mezcla de expertos con 16 capas, 64 expertos por capa y enrutamiento top-8. ZeroMoE no modifica la arquitectura ni reentrena los pesos: actua sobre el almacenamiento y el runtime. Cada experto enrutado se descompone en tres planos de bits alineados a 4 KB (`experts_hi.bin` a 2.50 bits/peso, `experts_mid.bin` a 1.00 bit/peso, `experts_lo1.bin` a 1.00 bit/peso), con columnas outlier top-8 en FP16 y pesos densos sensibles a KLD en INT8.

La calibracion offline de frecuencias de enrutamiento permite ordenar fisicamente los expertos en disco (indice 0 = experto mas caliente de cada capa) y definir perfiles de precision sin recuantizar: `L` (100% 4-bit, 4.50 bits/peso), `M3` (top 25% Zipf en 4-bit y 75% cola en 3-bit, 3.75 bits/peso), `M` (top 25% en 4-bit y 75% plano `Hi-2.5b` con LUT gaussiana, 3.00 bits/peso) y `S` (solo plano `Hi-2.5b`, 2.50 bits/peso). El runtime incluye kernels Triton de alta ocupacion para MoE, `CUDAGraph` y decodificacion especulativa. El trabajo se apoya en Any-Precision LLM (Park et al., ICML 2024), D2MoE (Wang et al., MobiCom 2025), BitNest (arXiv:2610.02800), Eliseev & Mazur (arXiv:2312.17238), GSQ-RCO (ISTA-DASLab) y MonoMoE (arXiv:2609.04244).

## Capacidades

- Generacion de texto conversacional: el modelo base es la variante Instruct de OLMoE-1B-7B.
- Razonamiento y codigo: heredados del modelo base (no se detallan capacidades especificas en la informacion disponible).
- Tool calling / function calling: no se documenta explicitamente en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no se documenta explicitamente.
- Capacidades multilingues: los idiomas soportados figuran como "no disponibles".
- Servido compatible con APIs: `zmoe run olmoe --serve --port 8000` expone endpoints OpenAI `/v1` y Anthropic `/v1/messages`.
- Decodificacion especulativa integrada en el runtime.
- Perfiles de precision intercambiables sin recuantizar (`L`, `N`, `N-FAST`, `M3`, `M`, `S`).
- Paridad greedy verificada: coincidencia 1-token en 5 de 5 prompts frente a la referencia.

## Casos de uso

- Servicio de chat en estacion de trabajo con GPU de consumo: con `zmoe run olmoe --serve --port 8000` se levanta un endpoint compatible con OpenAI y Anthropic sobre una RTX 3090 de 24 GB, con 591.653 tok/s en Profile L a ctx=512.
- Despliegue en portatil Apple Silicon: en un M5 de 24 GB el Profile L alcanza 249.14 tok/s con 4595.49 MiB de pico en Metal, lo que permite asistencia conversacional local sin GPU dedicada.
- Entornos con VRAM limitada: el Profile S (solo `experts_hi.bin`, 2.50 bits/peso) reduce el footprint para streaming en equipos con menos de 8 GB disponibles.
- Ajuste de calidad frente a memoria: el Profile M3 mantiene el top 25% de expertos Zipf en 4-bit y la cola en 3-bit, con KLD de 0.162464 nats/token respecto a L, adecuado cuando se necesita un equilibrio entre huella y fidelidad.
- Evaluacion comparativa de tecnicas de cuantizacion MoE: el checkpoint sirve como referencia reproducible para medir PPL en WikiText-2 (102K tokens) y KLD frente a baselines como `llama.cpp` Q4_K_M o `mlx-lm` 4-bit.
- Investigacion en decodificacion especulativa y kernels MoE: los resultados de `zmoe bench run` (JSON en `benchmarks/v100/`) permiten reproducir comparativas de throughput en M5 y RTX 3090.
- Integracion en pipelines que ya hablan la API de Anthropic: el endpoint `/v1/messages` facilita sustituir proveedores externos por inferencia local en prototipos.

## Benchmarks y rendimiento

| Entorno | Perfil / baseline | Throughput (tok/s) | Memoria pico | Notas |
|---|---|---:|---:|---|
| Apple M5 24 GB (ctx=512) | Profile L | 249.14 | 4595.49 MiB (Metal) | 5/5 paridad greedy |
| Apple M5 24 GB (ctx=512) | Profile M | 255.97 | 3475.2 MiB | — |
| Apple M5 24 GB (ctx=512) | `mlx-lm` 4-bit | 96.73 | no disponible | baseline |
| Apple M5 24 GB (ctx=512) | `llama.cpp` Metal Q4_K_M | 85.97 | no disponible | baseline |
| NVIDIA RTX 3090 24 GB (ctx=512) | Profile L | 591.653 | no disponible | Triton MoE + CUDAGraph, 5/5 paridad en M3/M |
| NVIDIA RTX 3090 24 GB (ctx=512) | Profile M3 | 473.56 | no disponible | — |
| NVIDIA RTX 3090 24 GB (ctx=512) | `llama-bench` CUDA Q4_K_M (`-ngl 99 -fa 1`) | 584.52 | no disponible | baseline |

Calidad de referencia: WikiText-2 PPL de 11.7901 (102K tokens) en Profile L; KLD de 0.162464 nats/token de Profile M3 frente a L. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 7.8 GB; el pico medido en Metal es de 4595.49 MiB (Profile L) y 3475.2 MiB (Profile M) a ctx=512. Para Profile M3 y S el consumo es menor, aunque no se publican cifras exactas.
- GPU recomendadas: NVIDIA RTX 3090 24 GB (591.653 tok/s en Profile L); Apple M5 con 24 GB unificados (249.14 tok/s en Profile L).
- Cabe en GPU de consumo: si, en RTX 3090 y en Apple Silicon de 24 GB; para GPUs con menos VRAM se recomienda Profile M3 o S.
- Opciones de despliegue: runtime ZeroMoE (`pip install zeromoe`, `zmoe run olmoe`, `zmoe run olmoe --serve --port 8000`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: ver tabla de benchmarks; mediciones con `temperature=0` y 3 ejecuciones por longitud de contexto tras warmup de grafo y shaders.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMoE-1B-7B-zmoe (este) | 6.9B totales / ~1.3B activos | no disponible | PPL WikiText-2 11.7901 (Profile L); 591.653 tok/s en RTX 3090 | Apache-2.0 | Hugging Face + runtime ZeroMoE |
| allenai/OLMoE-1B-7B-0125-Instruct | 6.9B totales / ~1.3B activos | no disponible | referencia del modelo base | Apache-2.0 | Hugging Face |
| `llama.cpp` Q4_K_M sobre OLMoE | misma arquitectura | no disponible | 584.52 tok/s en RTX 3090 (baseline) | Apache-2.0 (base) | llama.cpp |
| `mlx-lm` 4-bit sobre OLMoE | misma arquitectura | no disponible | 96.73 tok/s en M5 (baseline) | Apache-2.0 (base) | mlx-lm |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; hereda los del modelo base OLMoE-1B-7B-0125-Instruct.
- Riesgo de alucinacion: no se cuantifica; al ser un modelo de ~1.3B parametros activos, la fiabilidad factual es limitada frente a modelos densos de mayor tamano.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y los benchmarks solo cubren ctx=512; los idiomas soportados figuran como "no disponibles".
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero el formato `.zmoe v2` y el runtime ZeroMoE son propietarios y su soporte depende del proyecto `moeinference/zeromoe`.
- Dependencia de runtime: el checkpoint no es directamente consumible por vLLM, llama.cpp ni TGI; requiere `zeromoe` v1.0.0.
- Perfiles de menor precision (M, S) degradan la calidad; solo se publica KLD para M3 frente a L, no para M ni S.
- El modelo tiene 59 descargas y 0 likes en Hugging Face, lo que indica una validacion comunitaria muy limitada.
- Los pesos densos sensibles a KLD se almacenan en INT8, por lo que la fidelidad numerica no es identica a la del modelo base en FP16/BF16.

## Enlaces

- Hugging Face: https://huggingface.co/moeinference/OLMoE-1B-7B-zmoe
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct
- Repositorio ZeroMoE: https://github.com/moeinference/zeromoe
- Benchmarks v100: https://github.com/moeinference/zeromoe/tree/main/benchmarks/v100
- BitNest: arXiv:2610.02800
- Eliseev & Mazur: arXiv:2312.17238
- MonoMoE: arXiv:2609.04244
- Any-Precision LLM (Park et al., ICML 2024): no disponible como enlace directo en la informacion proporcionada
- D2MoE (Wang et al., MobiCom 2025): no disponible como enlace directo en la informacion proporcionada
- GSQ-RCO (ISTA-DASLab): no disponible como enlace directo en la informacion proporcionada

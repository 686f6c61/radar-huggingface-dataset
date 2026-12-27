# hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-Tensix-BFP4-MLP es una version cuantizada en formato block floating point (BFP) de Qwen/Qwen2.5-7B-Instruct, empaquetada en tiles nativos para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). La publica el usuario hletrd, mientras que la toolchain y los kernels proceden del proyecto comunitario Xylolabs (tensix-runner, tensix-kernels y tensix-bfp-gptq). El objetivo es ejecutar un modelo instructivo de 7.000 millones de parametros directamente sobre NPUs Tensix con pesos preempaquetados, evitando la conversion en tiempo de carga.

El repositorio ofrece dos variantes empaquetadas: `bfp4-packed/`, con las capas MLP en `bfloat4_b`, la atencion en `bfloat8_b` y el resto en `bf16` (6,269 GB), y `bfp8-packed/`, con atencion y MLP en `bfloat8_b` y el resto en `bf16` (9,121 GB). La variante BFP4 reporta una KL media frente a BF16 de 0,0470 sobre 16.104 posiciones (WikiText-2 test y Wikipedia en coreano), mientras que BFP8 baja a 0,00158.

Es relevante porque documenta, con mediciones reproducibles en TT-QuietBox 2 con chips Blackhole p300c, el coste en calidad y el rendimiento real de la cuantizacion BFP de bajo bit sobre hardware Tensix: hasta 102,11 tok/s de decodificacion sostenida con 4 chips en BFP4 y 9.213,78 tok/s de prefill pp512. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen2.5-7B-Instruct); pesos empaquetados en tiles Tensix |
| Parametros totales | 7B nominales (modelo base Qwen2.5-7B-Instruct); el recuento del repo no esta verificado |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP en BFP4), `bfloat8_b` (atencion en BFP4; atencion y MLP en BFP8), resto en `bf16` |
| Idiomas soportados | en (segun la model card; las evaluaciones KL incluyen tambien texto en coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.000 millones de parametros con atencion por grupos y RoPE. Sobre ese checkpoint no se ha reentrenado: se ha aplicado una cuantizacion post-entrenamiento de tipo block floating point con GPTQ (proyecto tensix-bfp-gptq) y se han empaquetado los pesos en el layout de tiles que consumen los NPUs Tensix via TT-NN / tt-metal y la toolchain tt-forge.

La precision se reparte por tipo de capa: en `bfp4-packed/` las proyecciones MLP usan `bfloat4_b`, la atencion `bfloat8_b` y el resto (embeddings, normalizaciones, cabezales) permanece en `bf16`; en `bfp8-packed/` tanto atencion como MLP usan `bfloat8_b`. Todo el proceso es una modificacion respecto al checkpoint original, documentada en `NOTICE`. Los datos de entrenamiento del modelo base (composicion del dataset, tokens, fases de RLHF/DPO) no se detallan en la informacion disponible para esta ficha.

## Capacidades

- Generacion de texto y seguimiento de instrucciones, heredados de Qwen2.5-7B-Instruct.
- Razonamiento de varios pasos y conversacion multi-turno (capacidades del modelo base; no se documentan detalles adicionales en la model card).
- Generacion de codigo y resolucion de problemas matematicos propios del checkpoint instructivo; no hay datos especificos del cuantizado.
- Ejecucion en NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante tensix-runner con kernels tensix-kernels.
- Desempaquetado a BF16 para verificacion o uso en otras runtimes mediante `tensix_bfp.packed unpack`.
- Prefill y decodificacion trazada (plain traced decode, MTP desactivado) con coincidencia de decodificacion greedy frente a transformers: 31+1/32 en BFP4 (1, 2 y 4 chips) y 32/32 en BFP8.
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia local sobre NPUs Tensix: desplegar el modelo en TT-QuietBox 2 (1, 2 o 4 chips Blackhole) con tensix-runner y obtener 44-102 tok/s de decodificacion sostenida segun precision y numero de chips, sin GPU.
- Evaluacion de calidad de cuantizacion BFP: comparar `bfp4-packed` (KL 0,0470) y `bfp8-packed` (KL 0,00158) frente a BF16 sobre WikiText-2 y Wikipedia coreana, usando `BENCHMARKS.md` como metodologia reproducible.
- Servicio de chat de baja potencia: la configuracion de 1 chip en BFP4 consume 75,6 W y 1,305 J por token en decodificacion, adecuada para entornos con presupuesto energetico ajustado.
- Prefill de prompts largos con throughput alto: pp512 alcanza 9.213,78 tok/s con 4 chips en BFP4, util para procesar lotes de documentos antes de la generacion.
- Flujos de investigacion sobre formatos block floating point: unpack a BF16 con tensix-bfp-gptq para medir divergencia por capa (PCC minimo >= 0,999813 documentado).
- Integracion en pipelines de agentes de codigo sobre Tenstorrent: la model card incluye una secuencia de comandos `hf download` + `tensix-runner run` pensada para ser ejecutada por un agente.
- Demostraciones de inferencia en ingles: la tarjeta declara `en` como idioma; util para prototipos controlados con prompts verificados greedy.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c 180 W TDP, batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0):

| Variante | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| `bfp4-packed/` | 2 | 6.781,93 | 77,46 | 71,05 | 79,50 | 122,5 | 1,540 |
| `bfp4-packed/` | 4 | 9.213,78 | 99,10 | 88,21 | 102,11 | 214,9 | 2,104 |
| `bfp8-packed/` | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |
| `bfp8-packed/` | 2 | 6.129,51 | 62,56 | 58,91 | 65,72 | 132,7 | 2,019 |
| `bfp8-packed/` | 4 | 7.534,28 | 86,60 | 76,21 | 87,88 | 225,2 | 2,562 |

Calidad frente a BF16:

| Variante | Precision por capa | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16` | 6,269 | 0,0470 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`, resto `bf16` | 9,121 | 0,00158 |

La KL se calcula sobre 16.104 posiciones de ingles (WikiText-2 test) y Wikipedia en coreano. No hay resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix de las generaciones Wormhole y Blackhole; los datos de rendimiento son de Blackhole p300c (180 W TDP) en TT-QuietBox 2.
- Un chip es suficiente para ejecutar ambas variantes; 2 y 4 chips mejoran el throughput (BFP4 sostenido pasa de 57,98 a 102,11 tok/s).
- Tamano empaquetado en disco: 6,269 GB (`bfp4-packed/`) y 9,121 GB (`bfp8-packed/`); el repo completo ocupa 13,2 GB.
- Consumo medido: 75,6 W con 1 chip en BFP4 y 214,9 W con 4 chips; 68,0 W y 225,2 W respectivamente en BFP8.
- Eficiencia energetica: 1,305 J/tok con 1 chip en BFP4, el mejor valor de la tabla; empeora al escalar a 2 chips (1,540 J/tok) y 4 chips (2,104 J/tok).
- Despliegue: tensix-runner con tensix-kernels sobre TT-NN 0.83.0; descarga con `hf download --include "bfp4-packed/*"`; unpack a BF16 con tensix-bfp-gptq.
- No se indica compatibilidad con GPU consumer, vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia: no disponible; solo se publican tasas en tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-Tensix-BFP4-MLP (este) | 7B | no disponible | BFP4/BFP8/bf16 | Hasta 102,11 tok/s sostenido (4 chips Blackhole); KL 0,0470 a BF16 | apache-2.0 | Hugging Face (hletrd), 21 descargas, 0 likes |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | no disponible | BF16 | no disponible en esta informacion | apache-2.0 | Hugging Face, muy amplia |
| Xylolabs BFP8 (misma serie, `bfp8-packed/`) | 7B | no disponible | BFP8/bf16 | 87,88 tok/s sostenido (4 chips); KL 0,00158 | apache-2.0 | Incluida en el mismo repo |
| Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix | 7B | no disponible | BFP | Referenciada por el autor como origen del flujo de ejecucion | apache-2.0 | Hugging Face | 

Nota: el autor referencia `Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix` como origen y `BENCHMARKS.md` con competidores, pero sus resultados no figuran en la informacion proporcionada.

## Limitaciones y advertencias

- La model card declara solo ingles (`en`) como idioma; el uso en espanol u otras lenguas no esta validado aunque el modelo base sea multilingue.
- La cuantizacion BFP4 introduce una divergencia medible (KL 0,0470 frente a BF16), mas de 30 veces superior a la de BFP8 (0,00158); puede degradar tareas sensibles a precision como matematicas o codigo.
- La decodificacion greedy coincide con transformers en 31 de 32 tokens en BFP4 (frente a 32/32 en BFP8), por lo que la generacion puede divergir tras pasos largos.
- Solo funciona con la toolchain Tensix (tensix-runner, tensix-kernels, TT-NN 0.83.0); el soporte en transformers, vLLM, llama.cpp u Ollama no esta documentado.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent.
- Riesgo de alucinacion y sesgos del modelo base: no disponible informacion especifica en la model card.
- Adopcion muy baja (21 descargas, 0 likes) y ultima actualizacion 2026-12-24; conviene verificar commit y kernels reproducibles antes de produccion.
- Restricciones comerciales: Apache 2.0 no impone restricciones adicionales, pero las modificaciones deben respetar `NOTICE` y `LICENSE` del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio referenciado por el autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion y unpack: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- Detalles de benchmarks (referenciado en la model card): BENCHMARKS.md dentro del repositorio

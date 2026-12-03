# Honkware/Meta-Llama-3.1-8B-Instruct-MATE-2b

## Resumen

Meta-Llama-3.1-8B-Instruct-MATE-2b es una cuantizacion extrema de 2 bits del modelo NousResearch/Meta-Llama-3.1-8B-Instruct, publicada por Honkware bajo el formato propietario MATE (CPTC-TQIR, trellis de 2 bits). El objetivo es reducir un transformer denso de 8.000 millones de parametros a un peso de 3,70 GB (2,00 bits por peso) manteniendo un KV cache comprimido a 4 bits (R4KV), de modo que el modelo completo con 32.000 tokens de contexto quepa en 6 GB de VRAM. Esto lo situa en el rango de GPUs de consumo modestas y de portatiles con GPU discreta de gama media.

La relevancia del modelo es fundamentalmente de ingenieria: demuestra que la cuantizacion por debajo de 3 bits, historicamente degradante, puede hacerse operable mediante trellis estructurados, mezcla selectiva de precision (embeddings, `lm_head` y normas en BF16/FP16) y tecnicas de calibracion como GPTAQ, YAQA, JARQ y AWQ. No obstante, el coste en calidad es notable: la perplejidad en wikitext-2 sube de 7,217 a 11,002 y el Top-1 de coincidencia cae al 73,34 %.

El modelo hereda la arquitectura y el entrenamiento del Llama 3.1 8B Instruct original (transformer denso, contexto nativo de 128K en el base), pero la model card solo documenta y valida el checkpoint a 32K de contexto. Esta pensado para generacion de texto y conversacion en ingles, con licencia Llama 3.1 y despliegue mediante la libreria `mate-llm` o el runtime C++ `mate-serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), pesos cuantizados con trellis CPTC-TQIR de 2 bits |
| Parametros totales | 8.000 millones (8,0B dense) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens documentados y validados en la model card (el base soporta 128K) |
| Tipos de cuantizacion | 2 bits (2,00 bpw) en bloques lineales; embeddings, `lm_head` y normas en BF16/FP16; KV cache en 4 bits (R4KV) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.1 (llama3.1) |
| Formato de pesos | MATE (formato propietario de Honkware); tamano del repo 7,2 GB, checkpoint cuantizado 3,70 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer denso con atencion por cabezas, RoPE y el esquema de chat de Llama 3.1. Sobre esa base, Honkware aplica una cuantizacion post-entrenamiento (PTQ) con trellis CPTC-TQIR de profundidad 10 y bloques de 64 elementos, precedida de una transformacion 2D-FWHT (Fast Walsh-Hadamard Transform). Las capas lineales usan 2 bits, mientras que `lm_head`, embeddings y normas se mantienen en BF16/FP16 (precision mixta selectiva). El pipeline de calidad combina GPTAQ asimetrico secuencial con LDLQ, YAQA con `H_G` de Kronecker 2D, refinamiento JARQ, plegado Hadamard V-O por cabeza (R2), suavizado AWQ en las MLP sin perdida y destilacion pura de escala KL.

El entrenamiento original del modelo base (Llama 3.1 8B Instruct) no se detalla en la informacion proporcionada: no se dispone del numero de tokens, la composicion del dataset ni los detalles de RLHF/DPO. La innovacion tecnica de esta ficha es el pipeline de cuantizacion y el runtime: kernels `trellis_gemv_v3` con `dp4a`, epilogo `svh` y Stream-K, KV cache rotado de 4 bits (R4KV) con merge de 128 vias en Blackwell, y decodificacion con grafos CUDA. El runtime esta disponible en CUDA nativo para Blackwell (`sm_120a`), Ada/Hopper (`sm_89`/`sm_90`) y Ampere (`sm_80`/`sm_86`), ademas de CPU x86-64/ARM64 via Mojo 1.2/MAX 26.7 y un runtime C++20 (`mate-serve`).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con la plantilla de chat de Llama 3.1 Instruct.
- Razonamiento general y respuesta a instrucciones heredadas del modelo base.
- Generacion de codigo (la model card incluye ejemplos de C++20 y recomienda temperatura 0,2 para codigo y salida estructurada).
- Salida estructurada y determinista con ajustes de muestreo bajos (temperatura 0,2, top-p 0,90).
- Servidor compatible con las APIs de OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`).
- Despliegue en CPU x86-64/ARM64 (AVX-512 VNNI, AVX2, NEON) ademas de CUDA.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia en GPUs de 6 GB: el checkpoint completo con 32K de contexto cabe en 6 GB de VRAM gracias a los 3,70 GB de pesos y al KV cache R4KV (1,12 GB a 32K), lo que permite ejecutar un 8B en tarjetas de gama de entrada.
- Asistente conversacional local en ingles: con la plantilla de chat de Llama 3.1 y temperatura 0,6, el modelo mantiene conversaciones multi-turno en entornos sin conectividad ni GPU de datacenter.
- Generacion de codigo en pipelines ligeros: con temperatura 0,2 y salida estructurada, puede integrarse en scripts de autocompletado o generacion de tests donde el coste por token es critico.
- Servicio compatible con OpenAI/Anthropic: `mate run --serve --port 8000` expone endpoints estandar, lo que permite sustituir un backend remoto por uno local sin reescribir clientes.
- Prototipado e investigacion en cuantizacion: sirve como referencia reproducible del pipeline CPTC-TQIR y de las tecnicas GPTAQ/YAQA/JARQ/AWQ, con metricas publicadas de PPL, KLD y Top-1.
- Despliegue en CPU: mediante el runtime Mojo/MAX o `mate-serve`, puede ejecutarse en servidores x86-64 o ARM64 sin GPU, util para entornos air-gapped o de bajo consumo.
- Evaluacion comparativa de variantes 2b/3b/4b: la model card ofrece metricas de calidad y requisitos de VRAM por variante, lo que facilita elegir el equilibrio calidad/memoria en funcion del hardware.

## Benchmarks y rendimiento

La model card publica metricas de calidad de cuantizacion sobre `wikitext-2-raw-v1:test` (`seq_len=2048`, referencia BF16 con PPL 7,217), no benchmarks de tareas (MMLU, HumanEval, GSM8K).

| Variante | bpw | Tamano | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| 4b | 4,00 | 5,33 GB | 7,378 (+0,161) | 0,0277 | 93,13 % |
| 3b | 3,00 | 4,51 GB | 7,894 (+0,677) | 0,1035 | 86,87 % |
| 2b (esta ficha) | 2,00 | 3,70 GB | 11,002 (+3,784) | 0,4850 | 73,34 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM minima: 6 GB para 32K de contexto con KV cache R4KV (5,50 GB totales: 4,38 GB de pesos en runtime + 1,12 GB de KV).
- Con KV cache FP16 a 32K el total sube a 8,38 GB, por lo que se recomienda R4KV para GPUs de 6-8 GB.
- GPUs soportadas de forma nativa: Blackwell (`sm_120a`), Ada/Hopper (`sm_89`/`sm_90`) y Ampere (`sm_80`/`sm_86`).
- Cabe en GPUs de consumo con 6-8 GB (gama RTX xx60/xx70); en A100/H100 el modelo desaprovecha memoria y ancho de banda, aunque puede usarse para servir muchas peticiones en paralelo (`--max-batch 64`).
- Despliegue: `mate-llm` (Python, `pip install mate-llm[hf]`), `mate run` con servidor OpenAI/Anthropic, runtime C++20 `mate-serve`, y backend CPU Mojo/MAX para x86-64/ARM64.
- No se documentan latencia ni throughput medidos en la informacion disponible; la model card solo afirma que la variante 2b ofrece la decodificacion single-stream mas rapida de la familia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meta-Llama-3.1-8B-Instruct-MATE-2b | 8,0B denso | 32K validado | 2 bits (2,00 bpw), 3,70 GB | Llama 3.1 | Hugging Face (Honkware) |
| Meta-Llama-3.1-8B-Instruct-MATE-3b | 8,0B denso | 32K validado | 3 bits (3,00 bpw), 4,51 GB | Llama 3.1 | Hugging Face (Honkware) |
| Meta-Llama-3.1-8B-Instruct-MATE-4b | 8,0B denso | 32K validado | 4 bits (4,00 bpw), 5,33 GB | Llama 3.1 | Hugging Face (Honkware) |
| NousResearch/Meta-Llama-3.1-8B-Instruct (base) | 8,0B denso | 128K | BF16/FP16 | Llama 3.1 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar con otras familias (Qwen, Mistral, Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad significativa: PPL 11,002 frente a 7,217 en BF16 (+3,784) y Top-1 del 73,34 %, con KLD de 0,4850. No es equivalente al modelo base en fidelidad.
- Riesgo elevado de alucinacion y de tokens de cola extranos: la model card recomienda mantener temperatura igual o inferior a 0,6 o anadir un filtro `min_p` para suprimir tokens raros.
- Solo ingles: el campo `language` declara unicamente `en`; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto validado de 32K, no los 128K del base; no se documenta el comportamiento mas alla de 32K.
- Licencia Llama 3.1: uso comercial permitido bajo los terminos de la licencia de Meta, con obligaciones de atribucion y restricciones de uso (por ejemplo, prohibicion de usos ilegales o daninos y clausulas de escala). Requiere revision legal antes de produccion.
- Formato propietario MATE: no es compatible con llama.cpp, vLLM, TGI ni Ollama; requiere `mate-llm` o `mate-serve`, lo que limita la portabilidad y la comunidad de soporte.
- Dependencia de hardware especifico: los kernels nativos estan optimizados para arquitecturas NVIDIA concretas (Blackwell, Ada/Hopper, Ampere); el rendimiento en otras GPUs o en CPU puede diferir.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible; se heredan los sesgos del modelo base sin mitigacion adicional.
- Modelo con muy poca traccion (290 descargas, 0 likes) y sin validacion independiente conocida; tratar las metricas del autor con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Meta-Llama-3.1-8B-Instruct-MATE-2b
- Modelo base: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Repositorio MATE: https://github.com/Honkware/mate-llm
- Coleccion MATE Quants: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
- Variante 4b: https://huggingface.co/Honkware/Meta-Llama-3.1-8B-Instruct-MATE-4b
- Variante 3b: https://huggingface.co/Honkware/Meta-Llama-3.1-8B-Instruct-MATE-3b

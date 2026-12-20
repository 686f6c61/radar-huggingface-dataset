# botdevhq/DeepSeek-V4.1-Flash-1214-MLX-256GB-v3

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-256GB-v3 es una cuantización de tercera generación del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario botdevhq y optimizada para ejecutarse en Apple Silicon con memoria unificada de 256 GB (concretamente Mac Studio con Apple M5 Ultra). El modelo usa la librería MLX de Apple y el formato de pesos safetensors, con un payload GPU residente de 212,83 GiB y una tabla Engram de 189 GiB separada en SSD, lo que permite ejecutar el modelo completo —incluidos los 384 expertos por capa— en hardware de consumo profesional sin recortar arquitectura.

La relevancia de esta versión radica en su codec propietario BG4v3 (trellis de dos niveles con 256 estados, descompresión algebraica 5/3 bits y capas asimétricas frías 25/35 y 20/30), que reduce la distorsión de cuantización frente a v1 (KL_LB 0,0270 frente a 0,1022) y v2 (0,0293), manteniendo 0 flips de tokens confiables sobre 633 posiciones evaluadas. El modelo base es de arquitectura Mixture-of-Experts con 384 expertos por capa, contexto configurado de 256K y capacidades multimodales (torre de visión de 259 claves intacta), además de cabezas especulativas DSpark nativas.

La ficha se centra en la versión cuantizada MLX-256GB-v3, que requiere el runtime botdevhq/mlx-serve (v26.12.4-botdev.5) y está pensada para despliegue local en Apple Silicon, no para servidores GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (384 expertos por capa, segun model card); torre de vision incluida; cabezas especulativas DSpark nativas |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K configurados (verificado con NIAH PASS a 129K) |
| Tipos de cuantizacion | BG4v3 (codec trellis de dos niveles, 256 estados, split 5/3 bits, capas frias asimetricas 25/35 y 20/30); MXFP4 nativo en expertos calientes L1-L39 y L0 nativo; 212,83 GiB de payload GPU |
| Idiomas soportados | no disponibles en metadatos; la evaluacion cubre ingles, DE/FR/ES/IT y CJK (ZH/JA/KO) |
| Licencia | no disponible |
| Formato de pesos | safetensors (88 shards verificados) + tabla Engram separada en SSD (189 GiB) |
| Libreria | mlx |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Tamano del repo | 431,6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Mixture-of-Experts de DeepSeek con 384 expertos por capa, del que esta publicacion no reentrena pesos sino que aplica una cuantizacion agresiva con el codec BG4v3. El codec usa un trellis de 256 estados con orden MSB-first, multiplicadores impares generados con PCG64(20261216), descompresion algebraica con split de bytes 5/3 bits y buffers contiguos `[coarse | lane-strided fine]`. La capa L0 se mantiene completamente nativa con 384 expertos MXFP4, y las capas L1-L39 conservan 88 expertos MXFP4 calientes por capa junto a niveles frios asimetricos 25/35 y 20/30. Todos los 384 expertos de cada capa se conservan sin poda.

La tabla Engram modular de DeepSeek se mantiene sin modificar y separada en SSD (189 GiB), con cero asignacion de pesos en GPU, lo que permite enlazarla si ya se dispone del modelo base en disco. El modelo conserva la torre de vision (259 claves intactas) y las cabezas especulativas DSpark nativas para decodificacion especulativa. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO, ya que esta publicacion es una cuantizacion del modelo base y no documenta el entrenamiento original.

## Capacidades

- Generacion de texto conversacional y de codigo, con soporte de modo de razonamiento mediante etiquetas think.
- Capacidades multilingues: la evaluacion cubre ingles, aleman, frances, espanol, italiano y CJK (chino, japones, coreano).
- Capacidades de vision gracias a la torre de vision intacta (259 claves).
- Soporte de codigo y herramientas (Code & Tools) segun los buckets de evaluacion del autor.
- Razonamiento matematico (bucket EN & EU Prose/Math).
- Decodificacion especulativa mediante cabezas DSpark nativas.
- Contexto largo de hasta 256K configurados, con verificacion NIAH a 129K.
- Ejecucion concurrente: 8 streams simultaneos en un unico Mac Studio de 256 GB.
- No se documenta explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de codigo local en Apple Silicon: el modelo alcanza 120,84 tok/s en generacion greedy de Python a 4K, con 107,32 tok/s en chat con etiquetas think, lo que permite usarlo como asistente interactivo en un Mac Studio M5 Ultra sin depender de la nube.
- Analisis de repositorios y documentos extensos: con 256K de contexto configurado y 6.407,4 tok/s de prefill a 129K (TTFT de 20,12 s), es adecuado para ingerir bases de codigo o contratos largos y hacer preguntas sobre ellos.
- Servicio multi-usuario local: con 8 streams concurrentes y 139,16 tok/s de throughput agregado, puede atender a un pequeno equipo de desarrollo con peticiones simultaneas desde un unico equipo.
- Procesamiento multilingue europeo y CJK: la evaluacion muestra 94,04% de Top-1 en prosa y matematicas EN/EU y 95,49% en CJK, por lo que sirve para tareas de traduccion, resumen o extraccion en esos idiomas.
- Extraccion estructurada y tareas de herramientas: el bucket Code & Tools (1.052 posiciones evaluadas) obtiene 91,25% de Top-1, adecuado para pipelines de extraccion de datos y generacion de JSON.
- Investigacion sobre cuantizacion: el modelo es un caso de estudio reproducible de cuantizacion trellis BG4v3 con metricas KL_LB, TV_LB y flips de tokens confiables, util para quienes investigan compresion de MoE.
- Despliegue con memoria modular: la separacion entre payload GPU (212,83 GiB) y tabla Engram en SSD (189 GiB) permite ejecutar el modelo en equipos de 256 GB con buffer pool estandar de 8 GiB.

## Benchmarks y rendimiento

| Metrica | Bot.dev v3 (BG4v3) | Bot.dev v2 | Bot.dev v1 |
|---|---:|---:|---:|
| KL_LB (vs Original 512 GB) | 0,0270 | 0,0293 | 0,1022 |
| TV_LB | 0,0550 | 0,0582 | 0,1109 |
| Top-1 | 92,18% | 92,11% | 86,26% |
| Top-5 | 99,46% | 99,32% | 98,30% |
| Flips confiables (p>=0,90, n=633) | 0/633 (0,00%) | 0/633 (0,00%) | 4/633 (0,63%) |
| Code & Tools (n=1.052) | 91,25% | 91,16% | 84,89% |
| EN & EU Prose/Math (n=285) | 94,04% | 93,68% | 89,12% |
| CJK (n=133) | 95,49% | 96,24% | 90,98% |

Rendimiento de inferencia en Apple M5 Ultra de 256 GB (mismo binario v26.12.4-botdev.4, prefijo sin cache):

| Escenario | v3 | v2 |
|---|---:|---:|
| Prefill a 129K | 6.407,4 tok/s (TTFT 20,12 s) | 2.912,2 tok/s (TTFT 44,26 s) |
| Decode a 129K | 104,98 tok/s | 86,81 tok/s |
| Decode solo (c=1, mediana) | 100,76 tok/s | 84,51 tok/s |
| Python greedy 4K | 120,84 tok/s | 109,00 tok/s |
| Chat + think 4K | 107,32 tok/s | 82,64 tok/s |
| Wall throughput c=4 | 119,77 tok/s | 113,58 tok/s |
| Wall throughput c=8 | 139,16 tok/s | 140,30 tok/s |

Precision en contexto largo (M >= 900): 29/29 (100%) Top-1 y 0/14 flips confiables frente a la linea base BF16 de v3, con KL medio de 0,0119 y mediana de 0,0049. La evaluacion de calidad se hizo sobre 64 documentos y 1.470 posiciones validas comunes con una sonda de 64 documentos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 212,83 GiB de payload GPU residente en RAM, mas 189 GiB de tabla Engram en SSD; tras NIAH a 129K el total cableado es de 217,08 GiB con buffer pool de 8 GiB.
- GPU recomendada: Apple M5 Ultra con 256 GB de memoria unificada (Mac Studio). Es el unico hardware verificado en la model card.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por el tamano del payload.
- Opciones de despliegue: runtime botdevhq/mlx-serve (v26.12.4-botdev.5), con instalador de una linea en bot.dev/local. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 20,12 s a 129K, decode de 100,76 tok/s en modo solo y 139,16 tok/s agregados con 8 streams.
- Almacenamiento: repo de 431,6 GB; se recomienda SSD para la tabla Engram y enlace simbolico si ya se dispone del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bot.dev DeepSeek-V4.1-Flash-1214 MLX-256GB-v3 | no disponible (MoE, 384 expertos/capa) | 256K | Top-1 92,18% vs Original 512 GB; 100,76 tok/s solo en M5 Ultra | no disponible | Hugging Face, libreria mlx |
| Bot.dev v2 (misma familia) | no disponible | 256K | Top-1 92,11%; 84,51 tok/s solo | no disponible | Hugging Face |
| Bot.dev v1 (misma familia) | no disponible | 256K | Top-1 86,26%; 4/633 flips | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | Referencia de calidad (512 GB) | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada; la comparativa se limita a las versiones de la misma familia y al modelo base.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de usarlo en produccion.
- Requiere hardware Apple Silicon especifico (M5 Ultra con 256 GB) y el runtime propietario botdevhq/mlx-serve; no es portable a GPU NVIDIA/AMD con los formatos documentados.
- La cuantizacion introduce distorsion medible: KL_LB de 0,0270 y TV_LB de 0,0550 frente al original; aunque los flips confiables son cero en la sonda, el Top-1 baja al 92,18% y en CJK v3 (95,49%) es ligeramente inferior a v2 (96,24%).
- Las metricas de calidad se basan en una sonda de 64 documentos y 1.470 posiciones, no en benchmarks estandar; no hay resultados publicados de MMLU, HumanEval ni GSM8K.
- Riesgo de alucinacion no evaluado en la informacion disponible; como cualquier modelo generativo, requiere validacion en produccion.
- La tabla Engram de 189 GiB debe residir en SSD y enlazarse correctamente; una configuracion incorrecta puede degradar el rendimiento o impedir la carga.
- El contexto maximo verificado es de 129K en NIAH, aunque se configuren 256K; el rendimiento a contextos superiores no esta documentado.
- Idiomas soportados no declarados en metadatos; la cobertura multilingue se infiere de la evaluacion (EN, DE, FR, ES, IT, ZH, JA, KO).

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/DeepSeek-V4.1-Flash-1214-MLX-256GB-v3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime mlx-serve: https://github.com/botdevhq/mlx-serve
- Guia de instalacion: https://bot.dev/local

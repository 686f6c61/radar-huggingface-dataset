# Honkware/Meta-Llama-3.1-8B-Instruct-MATE-3b

## Resumen

Meta-Llama-3.1-8B-Instruct-MATE-3b es una cuantizacion de 3 bits del modelo NousResearch/Meta-Llama-3.1-8B-Instruct, publicada por Honkware bajo el esquema propietario MATE (CPTC-TQIR con trellis). El objetivo es reducir los 16 GB en BF16 del modelo original a un checkpoint de 4,51 GB (3,00 bits por peso) que pueda ejecutarse en GPUs consumer de 6-8 GB de VRAM manteniendo una ventana de contexto de 32K tokens.

El modelo conserva la arquitectura transformer densa de Llama 3.1 con 8.000 millones de parametros, pero sustituye las capas lineales por una representacion en trellis de 3 bits (profundidad 10) y aplica una cache KV rotada de 4 bits (R4KV) que reduce el coste de contexto largo de 4,00 GB a 1,12 GB. La decodificacion se acelera con kernels GEMV especificos (`trellis_gemv_v3`) sobre CUDA y con un runtime C++20 sin dependencia de Python.

Es relevante ahora porque demuestra que la cuantizacion extrema (3 bits) puede ser practica para despliegue en hardware modesto, a costa de una degradacion medible de calidad: la perplejidad en wikitext-2 sube de 7,217 a 7,894 (+0,677) y el top-1 de coincidencia cae al 86,87%. La ficha se basa exclusivamente en la informacion publicada en la model card; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), capas lineales cuantizadas en trellis CPTC-TQIR |
| Parametros totales | 8.000 millones (8.0B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | 3 bits por peso (3,00 bpw) en bloques B=64 con 2D-FWHT; cache KV en 4 bits (R4KV); `lm_head`, embeddings y normas en BF16/FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | Formato propietario MATE (libreria `mate`); tamano del repo 8,9 GB, checkpoint cuantizado 4,51 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Llama 3.1 con 8.000 millones de parametros, adaptado a instrucciones por NousResearch. La cuantizacion MATE aplica precision mixta selectiva: `lm_head`, embeddings y capas de normalizacion permanecen en BF16/FP16, mientras que los bloques lineales se representan como trellis CPTC-TQIR de 3 bits con `trellis_depth=10` y transformada 2D-FWHT de bloque B=64. El pipeline de calibracion combina GPTAQ asimetrico secuencial (LDLQ), YAQA con Kronecker 2D `H_G`, refinamiento JARQ, plegado Hadamard por cabeza V-O (`R2`), suavizado AWQ en MLP sin perdida y destilacion pura de escala KL.

No se especifica en la informacion disponible el numero de tokens de calibracion, la composicion del dataset de cuantizacion ni si hubo etapas adicionales de RLHF o DPO sobre el modelo base. Las innovaciones tecnicas destacables son los kernels `trellis_gemv_v3` (GEMV puro en ALU con `dp4a`, epilogo `svh` y Stream-K, sin uso de SMEM), la cache KV rotada de 4 bits (R4KV) y la decodificacion especulativa configurada automaticamente por `mate run`. El runtime ofrece backends CUDA nativos para Blackwell (`sm_120a`), Ada/Hopper (`sm_89`/`sm_90`) y Ampere (`sm_80`/`sm_86`), ademas de CPU x86-64/ARM64 (AVX-512 VNNI, AVX2, NEON) y un servidor bare-metal en C++20 (`mate-serve`).

## Capacidades

- Generacion de texto conversacional y de instrucciones, heredada del modelo Llama 3.1 Instruct.
- Razonamiento general y respuesta a preguntas en ingles.
- Generacion de codigo (el ejemplo de la model card es un ring buffer lock-free en C++20) y salida estructurada con temperatura baja (0,2).
- Plantilla de chat de Llama 3.1 Instruct (se debe usar la plantilla del tokenizer).
- Servido compatible con APIs OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`).
- Contexto largo de hasta 32K tokens con cache KV comprimida.
- Capacidades multilingues: limitadas al ingles segun la metadata.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Despliegue en GPUs consumer de 8 GB: el checkpoint de 4,51 GB con R4KV cabe en 6-8 GB de VRAM a 32K de contexto, lo que permite ejecutar un modelo de 8B en tarjetas como la RTX 3060 Ti o la RTX 4060 sin offload agresivo.
- Asistente de codigo en local: con temperatura 0,2 y la plantilla de chat de Llama 3.1, puede generar fragmentos de codigo y salida estructurada sin enviar datos a la nube, util para entornos con requisitos de privacidad.
- Servicio de chat autoalojado: `mate run --serve` expone endpoints compatibles con OpenAI y Anthropic, de modo que aplicaciones existentes pueden apuntar a `http://127.0.0.1:8000` sin cambios de codigo.
- Procesamiento de documentos largos en ingles: la ventana de 32K con cache KV de 1,12 GB permite resumir o extraer informacion de contratos, informes o transcripciones sin truncar.
- Prototipado e investigacion de cuantizacion: sirve como referencia practica para evaluar el compromiso calidad/memoria de esquemas de 3 bits frente a las variantes 4b y 2b del mismo autor.
- Despliegue en CPU o entornos sin GPU: el backend Mojo/MAX y el runtime C++20 permiten inferencia en x86-64 y ARM64 con AVX-512 VNNI, AVX2 o NEON, util para edge o servidores sin acelerador.
- Evaluacion de latencia en pipelines de CI: el servidor bare-metal con batching (`--max-batch 64`) y paginacion de KV (`--max-kv-pages 1024`) facilita pruebas de carga reproducibles.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de calidad de cuantizacion sobre `wikitext-2-raw-v1:test` (`seq_len=2048`, referencia BF16 con PPL 7,217). No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante | bpw | Tamano | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| 4b | 4,00 | 5,33 GB | 7,378 (+0,161) | 0,0277 | 93,13% |
| 3b (esta) | 3,00 | 4,51 GB | 7,894 (+0,677) | 0,1035 | 86,87% |
| 2b | 2,00 | 3,70 GB | 11,002 (+3,784) | 0,4850 | 73,34% |

## Requisitos de hardware

- VRAM minima: 6-8 GB para 32K de contexto con R4KV; el desglose publicado indica 5,07 GB de pesos cuantizados y 1,12 GB de cache KV a 32K, total 6,19 GB.
- Con cache KV en FP16 el total a 32K seria de 9,07 GB (5,07 GB de pesos + 4,00 GB de KV).
- GPUs recomendadas: NVIDIA Blackwell (`sm_120a`), Ada/Hopper (`sm_89`/`sm_90`) y Ampere (`sm_80`/`sm_86`) con soporte CUDA nativo completo (DP4A, PDL, Stream-K).
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4060 Ti) a 32K de contexto.
- CPU: x86-64 y ARM64 con AVX-512 VNNI, AVX2 o NEON mediante Mojo 1.2 / MAX 26.7.
- Opciones de despliegue: `mate run` (CLI con autoconfiguracion), API Python (`FastDecodeRunner`), servidor bare-metal `mate-serve` (C++20, mmap sin Python, HTTP/SSE con epoll), endpoints compatibles con OpenAI y Anthropic.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona decodificacion especulativa y batching (`--max-batch 64`) sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Calidad publicada |
|---|---|---|---|---|---|---|
| Meta-Llama-3.1-8B-Instruct-MATE-3b | 8,0B denso | 32K | 3 bits MATE + R4KV | 4,51 GB | llama3.1 | WT-2 PPL 7,894; KLD 0,1035 |
| Meta-Llama-3.1-8B-Instruct-MATE-4b | 8,0B denso | 32K | 4 bits MATE + R4KV | 5,33 GB | llama3.1 | WT-2 PPL 7,378; KLD 0,0277 |
| Meta-Llama-3.1-8B-Instruct-MATE-2b | 8,0B denso | 32K | 2 bits MATE + R4KV | 3,70 GB | llama3.1 | WT-2 PPL 11,002; KLD 0,4850 |
| NousResearch/Meta-Llama-3.1-8B-Instruct (BF16) | 8,0B denso | 128K (nominal) | ninguna | ~16 GB | llama3.1 | WT-2 PPL 7,217 (referencia) |

Las tres variantes MATE comparten base, contexto y licencia; la eleccion depende del presupuesto de VRAM y de la tolerancia a la deriva de perplejidad. No se dispone de comparaciones con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad medible: +0,677 de perplejidad en wikitext-2 y top-1 del 86,87% frente a la referencia BF16, con KLD de 0,1035. Es la variante de compromiso, no la de maxima fidelidad.
- Mayor riesgo de alucinacion y de errores en tareas de razonamiento o codigo que la variante 4b o el modelo base, por la cuantizacion a 3 bits.
- Idioma: la metadata solo declara ingles; el rendimiento en castellano no esta validado.
- Contexto: la ventana util es de 32K segun la model card, inferior a los 128K nominales de Llama 3.1.
- Licencia: Llama 3.1 Community License, con restricciones de uso comercial (clausula de 700 millones de usuarios mensuales), requisitos de atribucion y politica de uso aceptable; revisar antes de produccion.
- Dependencia de un runtime propietario: requiere la libreria `mate` (o el servidor C++20) y no es compatible directamente con vLLM, llama.cpp, Ollama o TGI; el formato de pesos no es safetensors ni GGUF.
- Backends CUDA limitados a arquitecturas NVIDIA soportadas; el rendimiento en otras GPUs puede degradarse o no estar soportado.
- No se han publicado evaluaciones de sesgos, seguridad ni robustez para esta cuantizacion concreta.
- Modelo con pocas descargas (297) y sin likes: ecosistema y validacion comunitaria reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Meta-Llama-3.1-8B-Instruct-MATE-3b
- Modelo base: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Repositorio MATE: https://github.com/Honkware/mate-llm
- Coleccion MATE Quants: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
- Variante 4b: https://huggingface.co/Honkware/Meta-Llama-3.1-8B-Instruct-MATE-4b
- Variante 2b: https://huggingface.co/Honkware/Meta-Llama-3.1-8B-Instruct-MATE-2b

# mikan-919/LFM3-1.7B-MES-KV

## Resumen

LFM3-1.7B-MES-KV es un fine-tune del modelo LiquidAI/LFM3-1.7B de Liquid AI, publicado por el usuario mikan-919, que sustituye las seis capas de atencion global completa (capas 2, 6, 10, 14, 18 y 22) por un mecanismo de memoria constante denominado MES-KV. El resultado es un modelo de 1.729.588.352 parametros que mantiene un coste de memoria O(1) durante la inferencia, sin crecimiento del KV-cache, algo relevante para despliegues de contexto largo en hardware limitado.

La modificacion se apoya en la arquitectura hibrida original de LFM3, que combina 13 capas Gated ShortConv y 5 capas SWA-256 con las 6 capas globales ahora convertidas. El autor reporta paridad o mejoria frente al modelo base BF16 en perplejidad (2K y 8K), GSM8K, IFEval y tool calling agentico, con un consumo de VRAM estable de unos 4,6 GB en GPU.

Es relevante ahora porque demuestra que es posible eliminar el crecimiento lineal del KV-cache en un modelo de ~1,7B sin degradar de forma apreciable las capacidades de razonamiento y uso de herramientas, aunque con limitaciones en recuperacion multi-clave densa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 13 capas Gated ShortConv, 5 capas SWA-256 y 6 capas globales convertidas a MES-KV (W_loc=256, chunk_sz=256, bank_cap=256, tau=0.85) |
| Parametros totales | 1.729.588.352 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; se evalua hasta 32K con memoria constante |
| Tipos de cuantizacion | No disponible (el autor reporta evaluaciones en BF16) |
| Idiomas soportados | Ingles y japones (en, ja) |
| Licencia | LFM Open License v1.0 (uso comercial gratuito por debajo de 10.000.000 USD de ingresos anuales brutos) |
| Formato de pesos | safetensors (requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, una arquitectura hibrida de Liquid AI que mezcla capas convolucionales cortas con puerta (Gated ShortConv), atencion de ventana deslizante de 256 tokens (SWA-256) y capas de atencion global completa. mikan-919 reemplaza las 6 capas globales por un mecanismo MES-KV con ventana local de 256, chunk de 256, capacidad de banco de 256 y umbral tau=0,85, de modo que toda la pila opera con memoria constante y sin crecimiento del KV-cache.

No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset) ni si hubo RLHF o DPO. La model card si menciona que el modelo conserva capacidades de razonamiento con etiquetas think y de tool calling, y que se evalua en japones, ingles, codigo y matematicas. La innovacion tecnica principal es la conversion a memoria estrictamente O(1) manteniendo (segun el autor) la calidad del modelo base, con una implementacion nativa en CUDA a traves de Project Galois que incluye un servidor compatible con la API de OpenAI y reutilizacion de estado multi-turno (SessionPrefixCache).

## Capacidades

- Generacion de texto en ingles y japones.
- Razonamiento con modo thinking (etiquetas think) activable mediante enable_thinking.
- Tool calling y function calling, con evaluacion reportada de paridad exacta frente al base en tareas agenticas (EN/JA).
- Razonamiento multi-paso y uso en agentes.
- Resolucion de problemas matematicos (evaluado en GSM8K).
- Seguimiento de instrucciones (evaluado en IFEval).
- Recuperacion de informacion tipo passkey en contexto largo con memoria constante.
- Inferencia con coste de memoria O(1) sin crecimiento del KV-cache.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo sin que el KV-cache crezca, gracias a la memoria constante MES-KV, lo que reduce el coste de servir sesiones extensas en GPU.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de codigo que invocan herramientas externas, con paridad reportada frente al modelo base en tareas agenticas.
- Agentes autonomos con muchas llamadas a herramientas: la evaluacion agentica (95% overall en EN/JA) y el soporte de tool_calls en el servidor compatible con OpenAI lo hacen adecuado para flujos de varios pasos.
- Procesamiento de documentos largos en japones e ingles: la ventana de contexto evaluada hasta 32K con VRAM plana permite tareas de resumen o extraccion sobre documentos extensos en hardware modesto.
- Asistente de razonamiento matematico: el modo thinking y el rendimiento en GSM8K (57,5% exact match) lo hacen util para tutoria o resolucion de problemas paso a paso.
- Despliegue en entornos con VRAM limitada: al mantener ~4,6 GB de VRAM plana en BF16 hasta 32K, es viable en GPUs de consumo alto o en servidores compartidos donde el KV-cache tradicional seria prohibitivo.
- Recuperacion de passkey o claves en contexto largo: util para tareas de recuperacion de un dato concreto en documentos extensos, donde reporta 100% de acierto a 2K y 4K.

## Benchmarks y rendimiento

| Eje | Metrica | LiquidAI/LFM3-1.7B (BF16, O(T) KV) | LFM3-1.7B-MES-KV (BF16, O(1)) | Delta |
|---|---|---|---|---|
| Perplejidad held-out (JA+EN+Code+Math) | 2K NLL / PPL | 2,52694 / 12,5152 | 2,51197 / 12,3291 | -0,01497 nats (-0,1860 PPL) |
| Perplejidad contexto largo | 8K NLL / PPL | 2,51439 / 12,3591 | 2,50450 / 12,2375 | -0,00989 nats (-0,1216 PPL) |
| openai/gsm8k (n=40, thinking) | Exact Match / think cerrado | 57,50% / 57,50% | 57,50% / 62,50% | 0,00 pt (+5,00 pt cerrado) |
| google/IFEval (n=50) | Prompt Strict / Inst Strict | 64,00% / 67,11% | 64,00% / 69,74% | 0,00 pt / +2,63 pt |
| Agentic tool-calling (n=20, EN/JA) | Overall / Call / Abstention | 95,00% / 93,75% / 100,00% | 95,00% / 93,75% / 100,00% | 0,00 pt (paridad exacta) |
| Single-needle passkey (2K y 4K, 8 profundidades) | Exact Passkey Accuracy | 100,0% (8/8, 8/8) | 100,0% (8/8, 8/8) | 0,00 pt |
| Estado y VRAM en GPU (1K -> 32K) | Cache / VRAM viva | 12,44 -> 151,89 MiB (crecimiento O(T)) | 75,43 MiB (HF) / 90,13 MiB (Galois), 4.626,6 MiB plana | +0,0 MiB (34,11x menor a 256K) |

Nota del autor: en recuperacion multi-clave densa (NIAH de chat con multiples atributos, enable_thinking=false, bank_cap=256, tau=0,85) el modelo puntua 40%-60% entre 1K y 16K y 20% a 32K, frente a la retencion exacta del KV O(T). Para busqueda numerica multi-registro exacta en documentos largos recomienda aumentar mes_kv_bank_cap o combinar con tool-use/RAG.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 4.626,6 MiB plana segun el autor, independiente de la longitud de contexto (1K a 32K).
- Cache de estado: 75,43 MiB en implementacion HF y 90,13 MiB en implementacion Galois, sin crecimiento con el contexto.
- GPU recomendadas: no se especifican modelos concretos; por el consumo (~4,6 GB en BF16) cabe en GPUs de consumo como RTX 3090/4090 (24 GB) y en GPUs de servidor como A100/H100 con margen amplio.
- Cabe en GPU de consumo: si, en tarjetas con al menos ~6 GB disponibles en BF16.
- Opciones de despliegue: transformers con trust_remote_code; servidor nativo CUDA y servidor compatible con OpenAI (HTTP/1.1 + SSE, /v1/chat/completions, reasoning_content, tool_calls) mediante Project Galois (galois lfm info | run | chat | serve | bench). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-MES-KV | 1,73B | Evaluado hasta 32K | O(1), ~75-90 MiB | LFM Open License v1.0 | Hugging Face (mikan-919) |
| LiquidAI/LFM3-1.7B | 1,73B | No disponible en la informacion | O(T), 12,44 -> 151,89 MiB (1K->32K) | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| Otras alternativas de ~1,7B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa disponible es frente al modelo base LiquidAI/LFM3-1.7B, del que este es un fine-tune: misma arquitectura hibrida y mismos parametros, pero con KV-cache constante y rendimiento equivalente o ligeramente superior en los benchmarks reportados.

## Limitaciones y advertencias

- Recuperacion multi-clave densa degradada: 40%-60% entre 1K y 16K y 20% a 32K en NIAH de multiples atributos, frente a retencion exacta del KV O(T). Para busqueda numerica exacta en documentos largos conviene aumentar mes_kv_bank_cap o usar RAG/tool-use.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo de 1,7B, cabe esperar riesgo en tareas factuales abiertas.
- Idiomas: solo ingles y japones; no se garantiza rendimiento en castellano.
- Licencia: LFM Open License v1.0 permite uso comercial gratuito por debajo de 10.000.000 USD de ingresos anuales brutos; por encima requiere licencia comercial separada de Liquid AI, Inc.
- Requiere trust_remote_code en transformers, lo que implica ejecutar codigo del autor.
- El modelo es un fine-tune de terceros (mikan-919), no oficial de Liquid AI; la validez de los benchmarks reportados depende de las evaluaciones del propio autor.
- La implementacion nativa optimizada depende de Project Galois; en transformers puro el rendimiento puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-919/LFM3-1.7B-MES-KV
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Project Galois (repositorio): https://github.com/mikan-919/galois
- Licencia LFM Open License v1.0: https://www.liquid.ai/lfm-license

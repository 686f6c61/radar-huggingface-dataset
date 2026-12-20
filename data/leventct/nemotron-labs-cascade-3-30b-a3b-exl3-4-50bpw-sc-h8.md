# leventct/Nemotron-Labs-Cascade-3-30B-A3B-EXL3-4.50bpw-SC-H8

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-EXL3-4.50bpw-SC-H8 es una cuantizacion de 4,50 bits por peso (bpw) del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, realizada por el usuario leventct con ExLlamaV3 y un metodo de calibracion por sensibilidad (sensitivity-calibrated, "SC"). El modelo base es un hibrido Mamba-2 + MoE de NVIDIA con 30B parametros totales y 3B activos, disenado para razonamiento, uso de herramientas y programacion agentica. La cuantizacion reduce los pesos a 17,9 GiB para que el modelo completo, con una cache KV Q8 de 1.048.576 tokens (1M) y concurrencia de 1 a 4, quepa en una unica GPU de 24 GB.

La relevancia de esta ficha es practica: demuestra que un modelo de 30B con contexto de 1M puede ejecutarse en hardware de consumo (RTX 4090, 3090, etc.) sin degradacion apreciable de calidad. El autor publica metricas de divergencia KL frente al BF16 original (KL medio exacto de 0,01189 en 11 dominios, acuerdo top-1 del 96,58%, desviacion de perplejidad de +0,69%) y una prueba Needle-in-a-Haystack de 25/25 aciertos entre 32K y 1M tokens.

Es importante senalar que se trata de una cuantizacion comunitaria, no oficial de NVIDIA, y que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion independiente es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + MoE (tag `nemotron_h`) |
| Parametros totales | 30B (metadatos del Hub: 9.528.518.720 parametros en pesos completos del checkpoint cuantizado) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M) con cache KV Q8 |
| Tipos de cuantizacion | EXL3 4,50 bpw (tronco 4,515 bpw, `lm_head` 8,01 bpw, embeddings en BF16) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiqueta `license: other`) |
| Formato de pesos | safetensors (ExLlamaV3, libreria `exllamav3`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas Mamba-2 (modelo de espacio de estados) con capas de mezcla de expertos (MoE), bajo la familia `nemotron_h` de NVIDIA. El checkpoint cuantizado mantiene los estados Mamba-2 en FP32 y cuantiza 6.005 de 6.005 tensores con el formato `.mul1` de ExLlamaV3, sin fallbacks. El `lm_head` se mantiene a 8,01 bpw y los embeddings en BF16 original.

La cuantizacion se realizo con un proceso de calibracion por sensibilidad en tres pasos documentados por el autor: (1) muestreo de trazas autogeneradas por el modelo BF16 (217 x 2.048 filas, 553.483 tokens, con modo de razonamiento activado); (2) medicion de sensibilidad KL por tensor con forma LDLQ, que identifico `lm_head` como el tensor mas sensible (0,0290 KLD) y las capas L00-L22 como 3-6 veces mas sensibles que L35-L51; y (3) optimizacion de la receta con presupuesto de 4,50 bpw, que segun el autor reduce el error KL predicho un 58% frente a un 4,50 bpw uniforme (0,0508 frente a 0,1206). No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento (tags `reasoning`, `text-generation`, `conversational`).
- Programacion agentica (`agentic-coding`) y edicion de codigo.
- Uso de herramientas y function calling (`tool-use`), incluyendo llamadas paralelas y multi-paso (dominios `tools`, `tools_parallel`, `tools_multistep`, `tools_nocall` evaluados en la model card).
- Razonamiento matematico (dominio `math` evaluado).
- Contexto largo de hasta 1M tokens con recuperacion verificada en Needle-in-a-Haystack (25/25).
- Modo de razonamiento configurable (`enable_thinking` en la evaluacion del autor).
- Capacidades multilingues: no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Asistente de programacion en IDE: el modelo soporta edicion de codigo y modo agentico, y su ventana de 1M tokens permite cargar repositorios completos o grandes diffs sin trocear, manteniendo coherencia entre archivos.
- Agente autonomo con uso de herramientas: los dominios `tools_parallel` y `tools_multistep` evaluados en la model card indican soporte para encadenar llamadas a funciones; puede integrarse en pipelines de agentes que consulten APIs, bases de datos o ejecuten comandos.
- Analisis de documentos extensos: con 1M de contexto y recall del 100% en NIAH, es adecuado para resumir contratos, informes tecnicos o expedientes largos en una sola pasada.
- Despliegue en estacion de trabajo con GPU de 24 GB: el perfil medido (20,85 GiB asignados al arranque, 21,36 GiB pico) permite ejecutar el modelo con contexto completo en una RTX 4090 o RTX 3090, habilitando asistentes locales sin coste de API.
- Atencion al cliente multi-turno: el dominio `chat_multi` muestra una desviacion de perplejidad de solo +0,81% frente a BF16, lo que respalda su uso en conversaciones largas con historial extenso.
- Generacion y revision de codigo en CI/CD: puede integrarse via ExLlamaV3 o TabbyAPI como servidor compatible con OpenAI para revisiones automaticas de pull requests o generacion de tests.
- Razonamiento matematico asistido: el dominio `math` presenta un acuerdo top-1 del 98,98% frente a BF16, adecuado para tutoria o resolucion de problemas paso a paso.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Publica metricas de fidelidad de la cuantizacion frente al BF16 original:

| Metrica | Code & Tools (7 dominios) | WikiText-2 (test) | Global (11 dominios) |
|---|---|---|---|
| KL medio exacto (vocab completo, stride=4) | 0,00851 | 0,02187 | 0,01189 |
| KL mediana | 0,00006 | 0,00953 | 0,00076 |
| Acuerdo top-1 (100.554 tokens, stride=1) | 97,66% | 93,46% | 96,58% |
| Desviacion de perplejidad (BF16 -> Quant) | +0,82% (1,221 -> 1,231) | +0,17% (8,555 -> 8,570) | +0,69% (1,867 -> 1,880) |
| Needle-in-a-Haystack (32K -> 1M, KV Q8) | — | — | 25/25 (100,0%) |

Desglose por dominio (extracto):

| Dominio | KL medio | Top-1 | Delta PPL |
|---|---|---|---|
| `tools` | 0,00150 | 99,00% | +0,15% |
| `tools_parallel` | 0,00250 | 98,85% | +0,30% |
| `tools_multistep` | 0,00326 | 97,85% | +0,44% |
| `code` | 0,00779 | 98,05% | +0,61% |
| `code_agentic` | 0,00957 | 97,05% | +1,18% |
| `math` | 0,00373 | 98,98% | +0,34% |
| `chat` | 0,01752 | 95,95% | +1,40% |
| `chat_multi` | 0,01086 | 95,66% | +0,81% |

Estabilidad por posicion de token: KL medio de 0,01127 en posiciones 1-512 y 0,01218 en 513-2.048, con Delta PPL de +0,60% y +0,74% respectivamente. El protocolo de evaluacion usa 110 filas held-out (136.352 tokens totales, 100.554 tokens puntuados) sin solapamiento con los prompts de calibracion.

## Requisitos de hardware

- VRAM estimada: 20,85 GiB asignados al arranque, pico de 21,07-21,36 GiB, incluyendo 1M de cache KV Q8 paginada (3,19 GiB) y 1-4 slots Mamba-2 en FP32 (0,18 GiB).
- GPU recomendadas: cualquier GPU NVIDIA con `sm_80+` (A100, H100, RTX 3090, RTX 4090, L40S) o GPUs ROCm soportadas por ExLlamaV3.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con el perfil medido; en GPUs de 16 GB no cabe con contexto completo.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (unica libreria declarada); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-EXL3-4.50bpw-SC-H8 | 30B (3B activos) | 1M | openmdw-1.1 | Hugging Face (ExLlamaV3) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (BF16) | 30B (3B activos) | 1M (segun base) | openmdw-1.1 | Hugging Face |
| Alternativas de 30B MoE con contexto largo | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa. La diferencia principal frente al modelo base es el formato: BF16 ocupa aproximadamente el doble de VRAM y no cabe en 24 GB con contexto de 1M.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria (autor leventct), no oficial de NVIDIA; el repositorio registra 0 descargas y 0 likes, sin validacion independiente.
- La cuantizacion introduce una desviacion de perplejidad de +0,69% global y de hasta +1,40% en el dominio `chat`; en tareas sensibles a la precision numerica conviene validar frente al BF16.
- El dominio `chat` es el mas afectado (KL medio 0,01752, top-1 95,95%), por lo que la fidelidad conversacional es menor que en codigo o herramientas.
- Requiere ExLlamaV3 (version 1.7.5) y GPUs `sm_80+` o ROCm soportado; no hay soporte documentado para llama.cpp, Ollama, vLLM ni TGI.
- La licencia openmdw-1.1 se etiqueta como `license: other`; deben revisarse los terminos en el enlace oficial antes de uso comercial.
- No se especifican idiomas soportados ni datos de sesgo o alucinacion del modelo base.
- El contexto de 1M depende de la cache KV Q8 y de los estados Mamba-2 en FP32; reducir la precision de estos componentes no esta validado en la model card.
- La fecha de creacion del repositorio (2026-12-20) y los identificadores de semilla (`seed=20261220`) deben verificarse, ya que no se ha podido contrastar con fuentes externas.

## Enlaces

- Hugging Face: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-EXL3-4.50bpw-SC-H8
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/wikitext (split `wikitext-2-raw-v1`, test)

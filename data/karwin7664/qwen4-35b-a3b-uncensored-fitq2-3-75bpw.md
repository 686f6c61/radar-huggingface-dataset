# karwin7664/Qwen4-35B-A3B-Uncensored-FITQ2-3.75bpw

## Resumen

`karwin7664/Qwen4-35B-A3B-Uncensored-FITQ2-3.75bpw` es un checkpoint cuantizado en formato FITQ 2.0 (cuantizacion trellis, 3.75 bits por peso) de `OpenUncensored/Qwen4-35B-A3B-Uncensored`, un fine-tune sin censura del modelo MoE Qwen4-35B-A3B. Lo publica el usuario karwin7664 el 27 de diciembre de 2026 y esta orientado a GPUs de 24 GB de VRAM emparejadas con 48-64 GB o mas de RAM de sistema.

La cuantizacion se realizo con la herramienta Morrowmake/fitq v2.0.1 (rounding trellis de dos lados sobre `H_out` con comprobacion de curacion de escalas de fila `+0 B`), y se evalua directamente contra el modelo BF16 original. Los pesos en GPU suman 16,78 GiB (15,86 GiB de texto + 0,32 GiB de vision fq6 + 0,61 GiB de MTP fq6), mas una tabla Engram BF16 sin perdida de 38,15 GiB en RAM de host y 54,96 GiB en disco.

Su relevancia es doble: por un lado, demuestra un pipeline de cuantizacion MoE de muy baja precision con metricas de fidelidad medidas (KL media de 0,02861 en 94.347 tokens held-out, 95,03% de acuerdo top-1); por otro, su inferencia nativa requiere el ecosistema CUDAXceed, cuya compatibilidad con FITQ 2.0 esta anunciada para la version `v1.1`, todavia no publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo Qwen4, con modulo de vision y cabezal MTP; familia `qwen4_moe` |
| Parametros totales | 25.750.568.328 segun metadatos del Hub; el nombre del modelo indica 35B-A3B (35.000 millones totales, 3.000 millones activos) |
| Parametros activos | 3B segun el nombre del modelo (no confirmado en metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 trellis a 3.75 bpw (pesos de texto en GPU); vision y MTP en fq6; tabla Engram en BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (18 shards, formato FITQ 2.0); repo de 59,0 GB, 54,96 GiB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura 35B-A3B. Incluye tres componentes diferenciados en el checkpoint: pesos de texto (15,86 GiB a 3.75 bpw), un modulo de vision cuantizado en fq6 (0,32 GiB) y un cabezal MTP (multi-token prediction) tambien en fq6 (0,61 GiB), ademas de una tabla Engram de 38,15 GiB que permanece en BF16 sin perdida en RAM de host y se carga con `--table exact`.

El fine-tune sin censura proviene de `OpenUncensored/Qwen4-35B-A3B-Uncensored`; no se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La cuantizacion se realizo con Morrowmake/fitq v2.0.1 mediante rounding trellis de dos lados sobre `H_out` y una puerta de no-regresion de curacion de escalas de fila `+0 B`, que confirmo el checkpoint base como optimo (KL de validacion 0,03878, alpha=0,0). La evaluacion held-out sobre 94.347 tokens midio una KL media de 0,02861 (KL macro de dominio 0,02750), 95,03% de acuerdo top-1 y 99,87% top-5, con un delta relativo de perplejidad de +0,02%.

## Capacidades

- Generacion de texto multimodal: el pipeline declarado es `image-text-to-text`, con modulo de vision cuantizado en fq6.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Prediccion multi-token (MTP) mediante cabezal dedicado, util para decodificacion acelerada.
- Fine-tune "uncensored": el ajuste elimina o reduce los filtros de rechazo del modelo original.
- Soporte de tool calling, agentes, modo thinking y capacidades multilingues: no disponible en la informacion proporcionada.
- Memoria externa tipo Engram: el checkpoint incluye una tabla Engram de 38,15 GiB que se carga en RAM de host, lo que sugiere un mecanismo de memoria de largo plazo o de conocimiento externo integrado en la arquitectura.

## Casos de uso

- Analisis de imagenes y documentos en local: el modulo de vision en fq6 (0,32 GiB) permite procesar imagenes junto con texto en una GPU de 24 GB, lo que encaja con escenarios de extraccion de informacion de capturas o PDFs escaneados.
- Despliegue en estaciones de trabajo con GPU consumer de 24 GB: los 16,78 GiB de pesos en GPU dejan margen para cache KV y batch pequeno en tarjetas como RTX 3090/4090, siempre que el host tenga 48-64 GB de RAM para la tabla Engram.
- Generacion de texto sin filtros para investigacion en seguridad: el fine-tune sin censura permite estudiar comportamientos de modelos sin rechazo, util para evaluacion de alineamiento y red teaming controlado.
- Prototipado de agentes con decodificacion acelerada: el cabezal MTP puede aprovecharse para prediccion especulativa de tokens en el motor CUDAXceed, reduciendo la latencia en tareas interactivas.
- Investigacion en cuantizacion de MoE: el checkpoint sirve como referencia reproducible de un esquema trellis a 3.75 bpw con metricas KL publicadas y herramienta de verificacion (`Morrowmake/fitq`) para comparar tecnicas.
- Evaluacion de arquitecturas con memoria externa: la tabla Engram en host RAM permite experimentar con recuperacion de conocimiento fuera de la GPU, interesante para comparar frente a RAG clasico.
- Inferencia en servidores con RAM abundante y GPU modesta: el reparto GPU/RAM (16,78 GiB frente a 38,15 GiB) encaja en nodos con ECC y memoria sobrada donde la VRAM es el cuello de botella.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media held-out (94.347 tokens) | 0,02861 |
| KL macro de dominio | 0,02750 |
| Acuerdo top-1 con BF16 | 95,03% |
| Acuerdo top-5 con BF16 | 99,87% |
| Delta relativo de perplejidad | +0,02% |
| KL de validacion (puerta de curacion) | 0,03878 (alpha=0,0) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores miden fidelidad de la cuantizacion respecto al modelo BF16, no calidad absoluta.

## Requisitos de hardware

- VRAM: 16,78 GiB de pesos en GPU (15,86 GiB texto + 0,32 GiB vision + 0,61 GiB MTP) mas cache KV y activaciones; disenado para GPU de 24 GB.
- RAM de host: 38,15 GiB para la tabla Engram BF16 sin perdida (opcion `--table exact`); se recomiendan 48-64 GB o mas de RAM total.
- Disco: 54,96 GiB (repo de 59,0 GB).
- GPU recomendadas: RTX 3090/4090 y tarjetas de 24 GB; el ecosistema CUDAXceed cubre `sm_61..sm_121a` (Volta, Turing, Ampere, Ada, Blackwell) con forks especificos (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed).
- Cabe en GPU consumer de 24 GB si se cumple el requisito de RAM de host; en GPU consumer de 16 GB o menos, no sin evaluar la tabla Engram en memoria.
- Motores de inferencia: CUDAXceed (soporte nativo FITQ 2.0 objetivo `v1.1`, no publicada aun); verificacion y herramientas con Morrowmake/fitq v2.0.1. No consta soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible; el cabezal MTP esta pensado para decodificacion especulativa, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `karwin7664/Qwen4-35B-A3B-Uncensored-FITQ2-3.75bpw` | 25,75B (metadatos Hub) / 35B-A3B (nombre) | no disponible | KL 0,02861 vs BF16; 95,03% top-1 | Apache-2.0 | Hub; inferencia nativa pendiente de CUDAXceed v1.1 |
| `OpenUncensored/Qwen4-35B-A3B-Uncensored` (BF16) | 35B-A3B | no disponible | Referencia original del checkpoint | Apache-2.0 | Hub |
| Otros modelos Qwen4-35B-A3B (base o cuantizaciones GGUF) | 35B-A3B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo "uncensored": reduce los filtros de rechazo, lo que implica riesgo de generar contenido inapropiado y responsabilidad adicional si se usa en produccion.
- Riesgo de alucinacion inherente al fine-tune y al modelo base; no se han publicado evaluaciones de factibilidad o veracidad.
- La inferencia nativa requiere CUDAXceed v1.1, aun no publicada; sin el motor adecuado el checkpoint no es directamente utilizable.
- El formato FITQ 2.0 es propietario del ecosistema CUDAXceed y no es compatible con vLLM, llama.cpp u otros runtimes habituales segun la informacion disponible.
- Consumo de RAM de host elevado (38,15 GiB para la tabla Engram), lo que descarta maquinas de gama baja.
- No se informa de idiomas soportados ni de longitud de contexto; no es posible verificar su idoneidad multilingue.
- La discrepancia entre los parametros de metadatos (25,75B) y el nombre (35B-A3B) debe considerarse al estimar recursos; conviene validar en tiempo de ejecucion.
- Licencia Apache-2.0 permitida para uso comercial, aunque la ausencia de filtros puede contravenir politicas de uso aceptable en despliegues publicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-Uncensored-FITQ2-3.75bpw
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- CUDAXceed (repo): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Morrowmake/fitq (herramienta de cuantizacion y verificacion): https://github.com/Morrowmake/fitq
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664

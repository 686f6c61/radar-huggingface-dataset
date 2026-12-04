# Dankpaws/Qwen4-35B-A3B-DankAttn-w8

## Resumen

Qwen4-35B-A3B-DankAttn-w8 es un paquete de pesos cuantizados a 8 bits del modelo Qwen4-35B-A3B de Alibaba Qwen Team, empaquetado por el desarrollador independiente Dankpaws para el motor de inferencia DankAttn sobre Apple Silicon. No se trata de un modelo nuevo ni de un fine-tuning, sino de una distribucion de pesos optimizada para Metal 4 en Macs con memoria unificada de 64 GB y 96 GB, que sustituye la cuantizacion W4 del paquete hermano por W8-g64 en los 256 expertos MoE enrutados y la cabeza MTP nativa.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token segun la nomenclatura A3B, organizado en 40 capas con 256 expertos y top-8, e incluye una cabeza de prediccion multi-token (MTP) y capas QSA con cache KV de 8 bits en tiempo de ejecucion. El empaquetado anade un drafter especulativo DFlash2 de RadixArk y una tabla de embeddings n-gram de aproximadamente 20.500 millones de parametros en la capa 2, almacenada en SSD y mapeada en memoria.

La relevancia de este paquete es que permite ejecutar un MoE de 35B con contexto nativo de hasta 1 millon de tokens en hardware de consumo de Apple, con una divergencia KL frente a BF16 de 0,0254 y una tasa de acuerdo top-1 del 93,4%, manteniendo la velocidad de prefill del paquete W4 (7.484 tok/s en ventana de 8K). La licencia Apache 2.0 del modelo base se conserva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con 40 capas, 256 expertos enrutados top-8, cabeza MTP y capas QSA; empaquetado para motor DankAttn |
| Parametros totales | 35B (modelo base); la tabla de embeddings n-gram PLE anade ~20,5B parametros en la capa 2 |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | Nativo 1M tokens (96 GB Mac con ~24,7 GiB de buffers de estado); 128K-256K en Macs de 64 GB |
| Tipos de cuantizacion | W8-g64 simetrico int8 en expertos MoE enrutados y MTP; W8-g128 en proyecciones densas (hc.up en g64); W4-g64 en drafter DFlash2; 4-bit g32 affine en tabla PLE; BF16/f32 en embeddings y normas; KV cache kv8 en capas QSA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (motor DankAttn bajo MIT) |
| Formato de pesos | Paquete propietario DankAttn (`pack-*.bin`), no safetensors ni GGUF; requiere DankAttn v2026.12.04+ |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 40 capas, 256 expertos enrutados con activacion top-8 e intermedio de experto de 512 (`moe_inter=512`). Incorpora una cabeza de prediccion multi-token (MTP) nativa para decodificacion especulativa, capas QSA con cache KV de 8 bits (10,75 KB por token en las 10 capas QSA) y una tabla de embeddings n-gram PLE de aproximadamente 20.500 millones de parametros en la capa 2 que actua como memoria asociativa externa. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

El empaquetado de Dankpaws no reentrena el modelo: cuantiza los pesos y los reorganiza para el motor DankAttn sobre Metal 4. Los expertos enrutados pasan a int8 simetrico con grupo de 64 (error relativo ~4e-5), las proyecciones densas a W8-g128, y se anaden dos mecanismos de decodificacion especulativa: el drafter DFlash2 de RadixArk en W4-g64 con overlay selector y la cabeza MTP nativa en W8, ambos emparejados con una subcabeza draft de 64K en W8 de 66 MB. La tabla PLE se mantiene en 4 bits g32 affine (11,9 GiB en SSD) con cache de filas en RAM de 128 MB sin bloqueo, de modo que no consume VRAM cableada. La torre de vision se omite por completo: el motor es solo texto.

## Capacidades

- Generacion de texto y conversacion multi-turno, con pipeline declarado text-generation y conversational.
- Razonamiento de varios pasos y agentes, apoyado en la cabeza MTP y el drafter DFlash2 para decodificacion especulativa exacta (greedy y muestreada).
- Contexto largo nativo de hasta 1M tokens en Macs de 96 GB, con cache KV de 8 bits en las capas QSA.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponibles en la informacion proporcionada.
- Capacidades de vision: no disponibles; la torre de vision se omite explicitamente en este paquete.
- Modo thinking y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos en local: con contexto nativo de hasta 1M tokens, el modelo puede ingerir arboles de codigo enteros, historiales de commits y documentacion en una sola ventana para tareas de revision y refactorizacion sobre un Mac Studio de 96 GB.
- Asistentes de investigacion sobre corpus largos: procesamiento de papers, actas o expedientes de cientos de miles de tokens sin truncado, aprovechando la tabla PLE como memoria asociativa de apoyo.
- Generacion de codigo en un flujo de desarrollo individual: integracion mediante el servidor compatible con OpenAI que expone DankAttn, con latencias de decodificacion de ~112,5 tok/s en M5 Ultra que resultan suficientes para autocompletado interactivo.
- Prototipado de agentes multi-paso en estaciones de trabajo Apple: la decodificacion especulativa exacta (bit-exacta segun el autor) permite cadenas de razonamiento largas sin degradar la fidelidad frente a BF16.
- Despliegue de privacidad estricta: al ejecutarse integramente en un Mac local con pesos mapeados desde SSD, los datos no salen del dispositivo, lo que encaja en entornos con requisitos de confidencialidad.
- Evaluacion comparativa de cuantizaciones: el paquete W8 y su hermano W4 permiten medir el impacto de la precision en la divergencia KL (0,0254 frente a 0,0650) sobre el mismo hardware antes de fijar una configuracion de produccion.
- Servicio de chat de baja concurrencia en equipo pequeno: el motor soporta lotes de M=1 a M=8 con latencias de 7,835 a 12,96 ms por paso en GPU, adecuado para un puñado de usuarios simultaneos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en M5 Ultra de 96 GB con DankAttn v2026.12.04:

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 (5 x 512 docs + codigo) | 0,0254 |
| Acuerdo top-1 frente a BF16 | 93,4% |
| KL por secuencia (e1/e2/e3/e4) | 0,0311 / 0,0325 / 0,0185 / 0,0255 |
| Top-1 por secuencia (e1/e2/e3/e4) | 90,2% / 91,2% / 96,3% / 94,1% |
| Prefill 8K (wall, incluye PLE en frio desde SSD) | 7.484 tok/s (7.671 tok/s con OPUS_HCT=256) |
| Decodificacion M=1 | 7,835 ms GPU, 112,5 tok/s wall |
| Decodificacion M=4 | 10,82 ms GPU |
| Decodificacion M=8 | 12,96 ms GPU |
| Exactitud bit a bit (vtest) | 64/64, max abs diff = 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: ~37,8 GB de pesos mapeados; ~64 GiB cableados con contexto completo de 1M y 4 carriles de 32K. Recomendado 96 GB; los Macs de 64 GB funcionan comodamente con 128K-256K de contexto.
- Almacenamiento: ~48 GB en SSD local (~35,8 GB de tronco, MTP W8, subcabeza draft de 64K, DFlash2 y 11,9 GiB de ngram.bin).
- GPU: Apple Silicon con Metal 4 y MetalPerformancePrimitives; ideal en Mac Studio M5 Ultra de 96 GB, tambien valido en M5 Max. No compatible con GPU NVIDIA ni AMD.
- GPU de consumo: no aplica; el paquete esta disenado exclusivamente para memoria unificada de Apple. Para MacBook Pro de 32 GB existe el paquete hermano W4-g64 (21,7 GB mapeados).
- Despliegue: exclusivamente mediante el motor DankAttn (instalacion via script, `dankattn pull qwen4-35b-w8` y `dankattn run qwen4-35b-w8`, que expone un servidor compatible con OpenAI). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 7.484 tok/s en 8K y decodificacion de 112,5 tok/s wall en M=1 segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Huella | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DankAttn-w8 (este) | 35B totales, ~3B activos | 1M nativo | W8-g64 / W8-g128 | 37,8 GB mapeados, ~48 GB SSD | Apache 2.0 | Hugging Face, motor DankAttn |
| Qwen4-35B-A3B-DankAttn-w4g64 | 35B totales, ~3B activos | 1M nativo (limitado por RAM) | W4-g64 | 21,7 GB mapeados | Apache 2.0 | Hugging Face, motor DankAttn; cabe en 32 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | BF16 | no disponible | Apache 2.0 | Hugging Face |

La comparativa con alternativas de otros fabricantes o de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete ligado a un motor propietario: solo funciona con DankAttn v2026.12.04 o superior sobre Apple Silicon con Metal 4; no es portable a ecosistemas CUDA ni a otros runners.
- Solo texto: la torre de vision se omite, por lo que no admite entradas de imagen.
- Idiomas soportados no declarados; el rendimiento fuera del ingles y el chino del modelo base no esta verificado en esta ficha.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar del modelo base de Qwen, hereda los sesgos de sus datos de entrenamiento, no documentados aqui.
- Riesgo de alucinacion: no cuantificado en la model card; la divergencia KL de 0,0254 frente a BF16 implica una degradacion medible aunque baja respecto al modelo de referencia.
- Dependencia de SSD: la tabla PLE de 11,9 GiB se mapea desde disco, por lo que el rendimiento en prefill en frio depende de la velocidad del almacenamiento local.
- Contexto completo de 1M solo garantizado en Macs de 96 GB; en 64 GB hay que reducir a 128K-256K para evitar presion de memoria.
- Licencia Apache 2.0 permite uso comercial, pero el motor DankAttn se distribuye bajo MIT y conviene revisar sus terminos por separado.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validacion independiente de los benchmarks publicados por el autor.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Dankpaws/Qwen4-35B-A3B-DankAttn-w8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete hermano W4-g64: https://huggingface.co/Dankpaws/Qwen4-35B-A3B-DankAttn-w4g64
- Drafter especulativo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor DankAttn: https://github.com/Dankpaws/DankAttn

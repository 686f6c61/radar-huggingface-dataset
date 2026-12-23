# FermionResearch/Neutrino-2

## Resumen

Neutrino-2 es un modelo de razonamiento de 26.400 millones de parametros desarrollado por Fermion Research, construido sobre una arquitectura "looped" (con reutilizacion iterativa de capas) y distribuido en un formato comprimido de 4,80 GB, lo que supone una reduccion de 10,87x respecto a los pesos en 16 bits (52,14 GB) y de 4,07x frente a la release oficial (19,53 GB). El modelo conserva segun su autor el 98,8% de la precision de la release oficial en nueve benchmarks (86,97% frente a 88,01%) y la iguala o supera en 4 de los 9.

Su propuesta diferencial es el despliegue en hardware de consumo: con la cabeza de decodificacion especulativa (131 MB) alcanza 102,1 tok/s sostenidos en un MacBook Air M5 de 16 GB sin ventilador, y con Fermion-KV mantiene una ventana de 131.072 tokens en 6,3 GB de RAM. En una H100 rinde 1.640 tok/s con batch 128. La distribucion se realiza mediante el paquete `fermion-research` y una licencia propia, Fermion Community License 1.1, con soporte para 11 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped (reutilizacion iterativa de capas), orientada a razonamiento |
| Parametros totales | 26.400 millones (26.4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (con Fermion-KV) |
| Tipos de cuantizacion | Pesos propietarios ya comprimidos (4,80 GB server / 4,84 GB Apple silicon); no se documentan variantes GGUF/AWQ/GPTQ |
| Idiomas soportados | en, zh, de, es, fr, ja, ru, sw, te, th, bn (11 idiomas) |
| Licencia | Fermion Community License 1.1 (license: other) |
| Formato de pesos | `.weights` propietario (dos variantes: Apple silicon y NVIDIA serving runtime), mas `chat_template.jinja`, `tokenizer.json`, `config.json` y `WEIGHTS_MANIFEST.json` |

## Arquitectura y entrenamiento

Neutrino-2 emplea una arquitectura denominada "looped", en la que un conjunto reducido de capas se ejecuta repetidamente para efectuar el razonamiento, en lugar de apilar un numero elevado de capas unicas. Esta combinacion explica que un modelo de 26.400 millones de parametros pueda comprimirse a 4,80 GB manteniendo buena parte de su capacidad. La model card no detalla el numero de capas fisicas, el numero de iteraciones del bucle ni la configuracion interna exacta, por lo que esos datos figuran como no disponibles.

La informacion publicada tampoco especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o refuerzo con verificacion. Si se documenta el uso de etiquetas think con un presupuesto de razonamiento de 30.000 tokens durante la evaluacion, y la existencia de una cabeza de decodificacion especulativa separada (Neutrino-2-Draft, 131 MB) que acelera la generacion. El componente Fermion-KV es una innovacion propia del runtime que comprime la cache KV hasta 0,85 GB para 131.072 tokens, frente a los 4,48 GB de una cache FP16 convencional.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo de pensamiento (etiquetas think) y presupuesto de tokens configurable.
- Matematicas avanzadas: 98,40% en MATH-500 y 96,36% en GSM8K.
- Generacion de codigo con ejecucion sandbox: 93,29% en HumanEval+ y 76,19% en MBPP+.
- Tool calling / function calling: 78,06% en BFCL single-turn (superior a la release oficial).
- Seguimiento de instrucciones estricto: 89,65% en IFEval prompt-strict.
- Multilingue: evaluado en MGSM con 11 idiomas (89,78%), con soporte declarado de en, zh, de, es, fr, ja, ru, sw, te, th y bn.
- Agentes locales: el modelo es la base del agente de programacion Fermion Collider, orientado a ejecucion local en Apple silicon.
- Contexto largo real de 131.072 tokens con recuperacion verificada (6/6 needles encontrados en modo Compact y Balanced).
- Decodificacion especulativa integrada mediante cabeza draft dedicada.

## Casos de uso

- Agentes de programacion locales: el modelo sirve de motor para el agente Fermion Collider y puede ejecutar tareas de edicion de codigo en un portatil de 16 GB sin GPU dedicada, gracias a sus 102 tok/s con cabeza especulativa y su soporte de tool calling (78,06% en BFCL).
- Asistente de razonamiento matematico en el dispositivo: con 98,40% en MATH-500 y 96,36% en GSM8K, es adecuado para tutoria o resolucion de problemas paso a paso en entornos sin conexion, usando el presupuesto de razonamiento para controlar coste y latencia.
- Analisis de documentos extensos en local: la ventana de 131.072 tokens con Fermion-KV Compact (0,85 GB de cache, 6,3 GB totales) permite resumir o consultar contratos, informes o bases de codigo completas en un MacBook Air de 16 GB.
- Atencion al cliente multilingue: el soporte de 11 idiomas y el 89,78% en MGSM lo hacen viable para conversaciones multi-turno en espanol, aleman, frances, japones, tailandes, bengali, etc., desplegado en servidor con el runtime NVIDIA.
- Servicio de inferencia de alto rendimiento: en una H100 alcanza 1.640 tok/s con batch 128, suficiente para servir peticiones concurrentes de generacion o clasificacion en produccion con un unico acelerador.
- Automatizacion de tareas con function calling: su puntuacion en BFCL (78,06%, por encima de la release oficial) permite construir pipelines que invocan APIs, consultan bases de datos o encadenan herramientas en flujos de varios pasos.
- Prototipado en CPU: con 17,3 tok/s solo en CPU, es util para pruebas en entornos CI o servidores sin GPU donde no se requiere interactividad alta.

## Benchmarks y rendimiento

Evaluacion sobre 11.690 prompts, presupuesto de pensamiento de 30.000 tokens, ejecucion sandbox para HumanEval+ y MBPP+ e IFEval prompt-strict:

| Benchmark | Neutrino-2 (4,80 GB) | Release oficial (19,53 GB) | Retencion |
|---|---:|---:|---:|
| MATH-500 (500) | 98,40% | 98,40% | 100,0% |
| GSM8K (1.319) | 96,36% | 96,44% | 99,9% |
| HumanEval+ (164) | 93,29% | 92,68% | 100,7% |
| MGSM (11 idiomas, 2.750) | 89,78% | 89,38% | 100,4% |
| IFEval (prompt-strict, 541) | 89,65% | 92,98% | 96,4% |
| MMLU-Pro (2.000) | 82,20% | 84,05% | 97,8% |
| GPQA-Diamond (396) | 78,79% | 85,61% | 92,0% |
| BFCL (single-turn, 3.641) | 78,06% | 76,13% | 102,5% |
| MBPP+ (378) | 76,19% | 76,46% | 99,6% |
| Media | 86,97% | 88,01% | 98,8% |

Retencion frente a otras releases sub-2-bit (datos del autor; las filas ajenas provienen de las cards o papers oficiales):

| Modelo | Tamano | Retencion | Base |
|---|---:|---:|---|
| Neutrino-2 | 4,8 GB | 98,8% | sus nueve benchmarks |
| Majorana-1 | 5,6 GB | 98,3% | sus nueve benchmarks |
| Bonsai 2.5 27B | 6,0 GB | 97,4% | reportado, suite de 16 benchmarks |
| Majorana-1S | 4,9 GB | 96,9% | reportado, suite de 14 benchmarks |
| LookAtMyQuant v4 | 4,7 GB | 93,6% | sus nueve benchmarks |
| Loyal Pack-of-Pups | 16,1 GB | 92,0% | reportado, suite de 7 benchmarks |
| Loyal-Puli 30B | 7,0 GB | 85,0% | reportado, suite de 8 benchmarks |

Rendimiento en MacBook Air M5 de 16 GB sin ventilador (cada modelo en su runtime Metal):

| Modelo y runtime | Tamano | Decode (tok/s) |
|---|---:|---:|
| Neutrino-2 + cabeza especulativa | 4,8 GB + 131 MB | 102,1 (80,5 en matematicas, picos de 150) |
| Neutrino-2 + Fermion-KV a 32K | 4,8 GB + 131 MB | 98,9 |
| Neutrino-2 sin cabeza | 4,8 GB | 44,4 |
| Neutrino-2 solo CPU | 4,8 GB | 17,3 |
| AtomicChat 26B (llama.cpp Metal) | 6,9 GB | 26,3 |
| Ministral-3 8B (Metal) | 5,2 GB | 20,9 |
| Unsloth 26B (llama.cpp Metal) | 7,8 GB | 20,7 |
| LookAtMyQuant v4 (MLX) | 4,7 GB | 19,0 |
| Bonsai 2.5 27B (PrismML Metal) | 6,0 GB | 16,2 |
| Gemma 4 12B (Metal) | 7,0 GB | 14,0 |
| Loyal-Puli 30B (MLX) | 7,0 GB | 8,6 |

En NVIDIA H100: 1.640 tok/s con batch 128 en una sola GPU.

## Requisitos de hardware

- VRAM/RAM de inferencia: 4,80 GB de pesos (variante server) o 4,84 GB (variante Apple silicon). Con contexto de 131.072 tokens y Fermion-KV Compact, el total en RAM es de 6,3 GB; con Balanced, 6,5 GB.
- GPU recomendadas: NVIDIA H100 para serving de alto rendimiento (1.640 tok/s a batch 128). La release menciona runtime de serving NVIDIA, pero no detalla soporte para A100, L40S u otras.
- GPU de consumo: no se documenta soporte CUDA en tarjetas RTX; el foco de la release es Apple silicon (Metal). Cabe en cualquier Mac con 16 GB unificados o mas.
- MacBook Air M5 de 16 GB sin ventilador: 102,1 tok/s con cabeza especulativa, 98,9 tok/s con Fermion-KV a 32K, 44,4 tok/s sin cabeza y 17,3 tok/s solo en CPU.
- Opciones de despliegue: paquete `fermion-research` (`pip install -U fermion-research`, `fermion chat neutrino-2`) y runtime de serving NVIDIA. No se mencionan vLLM, llama.cpp, Ollama ni TGI; los formatos de pesos son propietarios (`.weights`), no GGUF ni safetensors.
- Cache KV: Fermion-KV Compact 0,85 GB y Balanced 1,01 GB para 131K; FP16 convencional 4,48 GB, que en el MacBook Air de 16 GB provoca presion de memoria alta.
- Latencia y throughput: 102,1 tok/s sostenidos en MacBook Air M5 (picos de 150, 80,5 en matematicas) y 1.640 tok/s en H100 a batch 128.

## Comparativa con modelos similares

| Modelo | Tamano | MMLU-Pro | GPQA-Diamond | Media | Puntos por GB | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Neutrino-2 | 4,8 GB | 82,2% | 78,8% | 80,5% | 16,8 | Fermion Community 1.1 |
| LookAtMyQuant v4 | 4,7 GB | 79,2% | 75,0% | 77,1% | 16,4 | no disponible |
| Majorana-1 | 5,6 GB | 82,0% | 77,8% | 79,9% | 14,3 | no disponible |
| Gemma 4 12B QAT | 7,0 GB | 77,2% | 78,8% | 78,0% | 11,2 | no disponible |
| Qwen3.5-4B | 9,3 GB | 79,1% | 76,2% | 77,7% | 8,3 | no disponible |
| Release oficial | 19,5 GB | 84,1% | 85,6% | 84,8% | 4,3 | no disponible |
| Nemotron-3.5 30B NVFP4 | 21,6 GB | 81,9% | 75,4% | 78,7% | 3,6 | no disponible |
| Mistral-Small-4 119B FP8 | 120,9 GB | 78,0% | 71,2% | 74,6% | 0,6 | no disponible |

En velocidad de decodificacion en MacBook Air M5 de 16 GB, Neutrino-2 (102,1 tok/s con cabeza especulativa) supera a Bonsai 2.5 27B (16,2 tok/s), LookAtMyQuant v4 (19,0 tok/s), Gemma 4 12B (14,0 tok/s) y Ministral-3 8B (20,9 tok/s). La comparativa de parametros totales de los modelos alternativos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La compresion a 4,80 GB implica perdidas medibles: GPQA-Diamond cae del 85,61% al 78,79% (retencion del 92,0%) e IFEval del 92,98% al 89,65% (96,4%). En tareas de razonamiento cientifico avanzado la brecha frente a la release oficial es la mayor de la suite.
- Los benchmarks son autoinformados por el autor y en parte comparan contra modelos con suites distintas (7, 8, 14 o 16 benchmarks), lo que limita la comparabilidad directa.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo de razonamiento con presupuesto de 30.000 tokens puede incrementar la latencia y el coste en produccion si no se acota.
- Licencia Fermion Community License 1.1: no es una licencia open source estandar (OSI). Las condiciones de uso comercial, redistribucion y despliegue en servidor no se detallan en la informacion proporcionada y deben revisarse en `LICENSE.md` antes de uso en produccion.
- Formatos de pesos propietarios (`.weights`): no hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni GGUF, lo que ata el despliegue al runtime `fermion-research` y al serving runtime NVIDIA.
- Soporte de hardware limitado segun la documentacion: Apple silicon (Metal) y NVIDIA para serving; no se documenta CUDA en GPU de consumo ni ROCm.
- La cache KV FP16 convencional a 131K (4,48 GB) provoca presion de memoria alta en equipos de 16 GB; es necesario usar Fermion-KV.
- Cobertura idiomatica desigual: los 11 idiomas declarados se evaluan conjuntamente en MGSM (89,78%), sin desglose por idioma; el rendimiento en idiomas de bajos recursos (sw, te, th, bn) no esta disponible individualmente.
- Sesgos conocidos no documentados en la informacion disponible.
- El modelo se publico el 23 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FermionResearch/Neutrino-2
- Cabeza de decodificacion especulativa: https://huggingface.co/FermionResearch/Neutrino-2-Draft
- Post de lanzamiento: https://www.fermionresearch.com/research/neutrino-2/
- Pagina de despliegue: https://www.fermionresearch.com/deploy
- Licencia: https://huggingface.co/FermionResearch/Neutrino-2/blob/main/LICENSE.md

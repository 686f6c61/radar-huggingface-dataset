# desert-ant-labs/ministral3-3b

## Resumen

Ministral 3 3B es un paquete de pesos cuantizados en formato `.antk` para el SDK Desert Ant, derivados del modelo base `mistralai/Ministral-3-3B-Instruct-2512-BF16` de Mistral AI. No es un modelo entrenado por Desert Ant Labs, sino una conversion del checkpoint oficial de Mistral a un formato propietario optimizado para ejecucion nativa en dispositivos Apple (iPhone, macOS, tvOS, visionOS), NVIDIA CUDA, Vulkan y CPU. El modelo resuelve el problema de desplegar un LLM de 3.000 millones de parametros en local con baja latencia y huella de memoria reducida.

La relevancia de esta publicacion radica en que ofrece dos ediciones cuantizadas (NL4 de 4 bits y "Silver" sub-4-bit con capas mixtas 3/4 bits), mas una cabeza especulativa EAGLE-3 para decodificacion especulativa, todo empaquetado para un SDK multiplataforma. El tamano de los pesos oscila entre 1,63 GB (Silver) y 1,95 GB (NL4), lo que permite ejecutar el modelo en telefonos con 4 GB o mas de memoria. La licencia es Apache-2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Ministral 3 3B Instruct); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 3B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NL4 (capas 0-25); sub-4-bit Silver (3-bit NL3 AWQ+GPTQ en capas 3-24, 4-bit NL4 en capas 0-2 y 25); EAGLE-3 draft head en 4-bit NL4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (formato propietario del SDK Desert Ant); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es una conversion de pesos, no un entrenamiento nuevo. La arquitectura subyacente corresponde a `mistralai/Ministral-3-3B-Instruct-2512-BF16`, un transformer decoder-only de 3.000 millones de parametros afinado para instrucciones por Mistral AI. Desert Ant Labs no aporta datos de entrenamiento propios; los detalles sobre tokens de entrenamiento, composicion del dataset y tecnicas de alineacion (RLHF, DPO) del modelo base no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable reside en el pipeline de cuantizacion y el runtime. La edicion Silver emplea cuantizacion mixta: capas interiores (3-24) en 3 bits con AWQ+GPTQ, y capas de entrada/salida (0-2 y 25) en 4 bits, reduciendo el peso a 1,63 GB. Ademas se distribuye una cabeza especulativa EAGLE-3 (117 MB) que habilita decodificacion especulativa con `K=4`, con paridad greedy 100% frente a decodificacion no especulativa (1024/1024 tokens en escritorio, 512/512 en iPhone).

## Capacidades

- Generacion de texto en modo chat y completado, orientada a tareas de baja latencia.
- Razonamiento, matematicas y codigo heredados del modelo base Ministral 3 3B Instruct (ver benchmarks de MMLU, GSM8K y HumanEval).
- Soporte de conversaciones multi-turno mediante plantillas de chat del SDK (se menciona la guia LLM para sesiones multi-turno y seleccion explicita de backend).
- Decodificacion especulativa con EAGLE-3 para acelerar la generacion en CUDA, Metal y Vulkan.
- Ejecucion nativa multiplataforma: iOS, macOS, tvOS, visionOS, Linux, Windows.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes locales en movil: el modelo corre en iPhone 18 Pro a 59,3 tok/s en rafaga (28,9 tok/s sostenido) con 1,63 GB mapeados en memoria, lo que permite integrar un asistente conversacional offline en aplicaciones iOS sin depender de la nube.
- Chat de baja latencia en portatiles: en Apple M6 alcanza 85 tok/s en modo plano y 118,4 tok/s con EAGLE-3, adecuado para autocompletado y respuestas interactivas en editores o herramientas de escritorio.
- Extraccion de informacion estructurada: tareas de extraccion de campos, resumenes y clasificacion en documentos locales, aprovechando la ventana de contexto del modelo base y su ejecucion sin conexion.
- Borradores y redaccion asistida: generacion de borradores de correos, notas o documentacion en aplicaciones de productividad con requisitos de privacidad, ya que los datos no salen del dispositivo.
- Generacion de codigo asistida en IDE: HumanEval pass@1 de 76,22% en la edicion NL4 (125/164) la hace viable para sugerencias de codigo y completado en entornos de desarrollo locales.
- Razonamiento matematico en pipelines educativos: GSM8K del 87,5% en NL4 permite resolver problemas aritmeticos de varios pasos en aplicaciones de tutoria offline.
- Despliegue en hardware de gama media: en AMD Radeon 780M (Vulkan) alcanza 42,5 tok/s en plano y 66,7 tok/s con especulacion, habilitando inferencia local en mini-PCs y portatiles sin GPU dedicada de alta gama.
- Procesamiento por lotes en servidor con CUDA: en RTX 5090 logra 683,4 tok/s en plano y 882,2 tok/s con EAGLE-3 usando 2,51 GB de VRAM, util para tareas de extraccion o generacion masiva de bajo coste.

## Benchmarks y rendimiento

Evaluacion de calidad medida en NVIDIA CUDA con tokenizador upstream, decodificacion greedy (`temperature=0.0`) y el mismo arnes de evaluacion para los cuatro motores. MMLU: primeras 10 preguntas de los 57 temas (5-shot, 570 preguntas). GSM8K: primeros 200 problemas. HumanEval: 164 problemas con timeout de 5 s por problema.

| Motor | Precision / Tamano | MMLU (570, 5-shot) | GSM8K (200, greedy) | HumanEval (164, pass@1) |
|---|---|---:|---:|---:|
| Upstream BF16 | BF16 | 72,63% (414/570) | 89,50% (179/200) | 72,56% (119/164) |
| `llama.cpp` Q4_K_M | 4-bit Q4_K_M (2,15 GB) | 71,23% (406/570) | 90,50% (181/200) | 73,78% (121/164) |
| Desert Ant Standard (NL4) | 4-bit NL4 (1,95 GB) | 71,40% (407/570) | 87,50% (175/200) | 76,22% (125/164) |
| Desert Ant Silver | Sub-4-bit (1,63 GB) | 69,30% (395/570) | 87,00% (174/200) | 70,12% (115/164) |

Rendimiento de decodificacion (single-stream, `B=1`, Desert Ant Silver salvo indicacion):

| Dispositivo (backend) | Plano (tok/s) | Especulativo (tok/s) | Cabeza especulativa | Huella de memoria |
|---|---:|---:|---|---|
| NVIDIA RTX 5090 (CUDA) | 683,4 | 882,2 | EAGLE-3 | 2,51 GB VRAM (Standard NL4: 651,3 tok/s plano) |
| Apple M6 (Metal) | 85,0 | 118,4 | EAGLE-3 | 1,63 GB mmap, 374 MB RAM sucia |
| Apple M3 Ultra (Metal) | 247,1 | 247,1 | Plano (auto off) | 1,63 GB mmap, 760 MB RAM sucia |
| iPhone 18 Pro (Metal) | 59,3 rafaga (28,9 sostenido) | 50,5 rafaga (35,7 sostenido) | EAGLE-3 | 1,63 GB mmap, 361 MB RAM sucia |
| AMD Radeon 780M (Vulkan) | 42,5 | 66,7 | EAGLE-3 | 1,63 GB mmap |

Paridad greedy 100% entre decodificacion especulativa y no especulativa sobre el mismo archivo `.antk` (1024/1024 tokens en escritorio, 512/512 en iPhone).

## Requisitos de hardware

- VRAM/RAM estimada: 1,63 GB para Silver y 1,95 GB para NL4; 2,51 GB de VRAM en CUDA con Standard NL4 segun la tabla de rendimiento. La model card indica que el modelo esta pensado para dispositivos con 4 GB o mas de memoria.
- GPU recomendadas: NVIDIA RTX 5090 (CUDA) para maximo rendimiento; Apple Silicon (M6, M3 Ultra) en Metal; AMD Radeon 780M en Vulkan; iPhone 18 Pro en Metal.
- Cabida en GPU de consumo: si, en RTX 5090 y en GPUs Apple Silicon; tambien en iGPU AMD Radeon 780M. No se mencionan resultados en RTX 4090 ni otras consumer GPU.
- Opciones de despliegue: SDK Desert Ant (Swift package `desert-ant-core` >= 7.0.0, CLI `da run` / `da bench`); los pesos `.antk` son propietarios del SDK. La comparativa incluye `llama.cpp` Q4_K_M como referencia externa, pero el repositorio no distribuye pesos GGUF.
- Latencia y throughput: ver tabla de rendimiento (desde 42,5 tok/s en Radeon 780M hasta 882,2 tok/s especulativos en RTX 5090). En iPhone, 59,3 tok/s en rafaga y 28,9 tok/s sostenidos por throttling termico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| Ministral 3 3B (upstream BF16) | 3B | no disponible | 72,63% | 89,50% | 72,56% | Apache-2.0 | safetensors (BF16) |
| Desert Ant Standard NL4 | 3B | no disponible | 71,40% | 87,50% | 76,22% | Apache-2.0 | `.antk` (4-bit) |
| Desert Ant Silver | 3B | no disponible | 69,30% | 87,00% | 70,12% | Apache-2.0 | `.antk` (sub-4-bit) |
| `llama.cpp` Q4_K_M | 3B | no disponible | 71,23% | 90,50% | 73,78% | Apache-2.0 | GGUF (4-bit) |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos de 3B comparables. Frente a la version upstream BF16, las ediciones cuantizadas pierden entre 1,2 y 3,3 puntos en MMLU y entre 0,5 y 2,5 puntos en GSM8K; en HumanEval, NL4 supera al BF16 (76,22% frente a 72,56%). Frente a `llama.cpp` Q4_K_M, NL4 ocupa menos espacio (1,95 GB frente a 2,15 GB) con MMLU y HumanEval ligeramente superiores, aunque GSM8K algo inferior.

## Limitaciones y advertencias

- Los pesos cuantizados en 4 bits y sub-4-bit Silver son con perdida respecto al checkpoint BF16 upstream; Silver pierde mas calidad (MMLU 69,30% frente a 72,63% del BF16).
- Los limites de capacidad, la precision factual y el comportamiento de seguridad siguen al modelo upstream `mistralai/Ministral-3-3B-Instruct-2512-BF16`; no se han evaluado especificamente en esta conversion.
- En telefonos, la velocidad sostenida es inferior a la de rafaga por throttling termico (28,9 frente a 59,3 tok/s en iPhone 18 Pro).
- La decodificacion autorregresiva en CUDA usa actualmente muestreo greedy; el muestreo no greedy solo funciona en Metal segun la model card.
- El formato `.antk` es propietario del SDK Desert Ant y no es directamente interoperable con `llama.cpp`, vLLM, Ollama o TGI; requiere el runtime Desert Ant.
- Estado del repositorio: Beta, con 0 descargas y 0 likes en el momento de la consulta.
- La longitud de contexto, los idiomas soportados y el soporte de tool calling no estan documentados en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad para esta conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/desert-ant-labs/ministral3-3b
- Pesos version v0.2.0: https://huggingface.co/desert-ant-labs/ministral3-3b/tree/v0.2.0
- Modelo base upstream: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Guia LLM del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- Documentacion fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core (ruta `docs/models/ministral3-3b.md`)

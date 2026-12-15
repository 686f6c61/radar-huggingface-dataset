# desert-ant-labs/gemma4-e4b

## Resumen

Gemma 4 E4B es un modelo de lenguaje compacto de aproximadamente 4B de parametros efectivos desarrollado originalmente por Google DeepMind (checkpoint `google/gemma-4-E4B-it`) y redistribuido por Desert Ant Labs en formato propietario `.antk` para su SDK multiplataforma. Esta ficha cubre la conversion publicada por Desert Ant Labs, que empaqueta los pesos cuantizados para ejecucion nativa en Apple Silicon, iPhone, CUDA, Vulkan y CPU.

El modelo resuelve el problema del despliegue local de un LLM conversacional en dispositivos con 8 GB o mas de memoria, incluyendo telefonos. Su rasgo diferencial es la cuantizacion agresiva combinada con embeddings por capa (PLE) en streaming desde almacenamiento mapeado en memoria, lo que reduce la memoria GPU activa a 2,13 GB en la edicion Silver. Incluye cabezas de decodificacion especulativa (Assistant MTP de Google y EAGLE-3) que aceleran la generacion con paridad greedy del 100 % respecto a la decodificacion no especulativa.

La relevancia actual radica en que demuestra que un modelo de 4B puede alcanzar velocidades de 356 tok/s en RTX 5090 y 37 tok/s en iPhone con calidad cercana al checkpoint BF16 original en tareas de razonamiento, matematicas y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura base de Gemma 4 E4B-it, con embeddings por capa y cuantizacion no lineal) |
| Parametros totales | 4B efectivos (segun el model card, "4B-effective") |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NL4 (Standard) y sub-4-bit Silver (3-bit FFN AWQ+GPTQ, 4-bit attention, PLE de 8 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (formato propietario de Desert Ant SDK) |
| Tamano del repositorio | 10,9 GB |
| Plataformas soportadas | iOS, macOS, tvOS, visionOS, Linux, Windows |
| Libreria | desert-ant |
| Estado | Beta |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E4B-it`, un transformer de aproximadamente 4B de parametros efectivos entrenado por Google DeepMind. Desert Ant Labs no ha entrenado el modelo: su aportacion es la conversion a `.antk` y la cuantizacion optimizada para inferencia local. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el checkpoint original.

La innovacion tecnica principal de esta distribucion es la combinacion de cuantizacion no lineal (NL4) con embeddings por capa (PLE) en 8 bits, que se transmiten en streaming desde almacenamiento mapeado en memoria. Esto permite mantener la memoria GPU activa en 2,13 GB con la edicion Silver, apta para iPhone de 8 GB. Se incluyen dos cabezas de decodificacion especulativa: Assistant MTP (51,0 MB) y EAGLE-3 en 4-bit NL4 (90,2 MB), que segun las mediciones del autor mantienen paridad greedy del 100 % con la decodificacion estandar (1024/1024 tokens en escritorio, 512/512 en iPhone).

## Capacidades

- Generacion de texto conversacional multi-turno en local.
- Razonamiento y matematicas (GSM8K del 85,5 % en BF16 upstream, 89,0 % en Silver).
- Generacion de codigo (HumanEval del 80,49 % en BF16 upstream, 75,0 % en Silver).
- Modo thinking (mencionado en la guia del SDK; en la evaluacion GSM8K se desactiva con `enable_thinking=False`).
- Decodificacion especulativa con cabezas Assistant MTP y EAGLE-3.
- Streaming de tokens en Swift (`llm.stream`).
- Seleccion explicita de backend (CUDA, Metal, Vulkan, CPU).
- Capacidades multimodales: no disponibles en este repositorio (solo pesos de texto; los encoders multimodales del checkpoint original no se incluyen).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Chat local en escritorio: el modelo puede gestionar conversaciones multi-turno en macOS, Linux y Windows con 8 GB o mas de memoria, usando la edicion Silver con 2,13 GB de GPU activa. Adecuado para asistentes personales sin conexion.
- Asistente en iPhone: la edicion Silver cabe en iPhone de 8 GB y ofrece 25,6 tok/s sostenidos, lo que permite chat en tiempo real en movilidad sin depender de la nube.
- Resumen y redaccion en portatiles: con 60,8 tok/s en Apple M6 y 135,4 tok/s en M3 Ultra, el modelo es adecuado para tareas de escritura y resumen interactivas.
- Generacion de codigo asistida en local: HumanEval del 75 % en Silver permite autocompletado y generacion de funciones en editores, con privacidad total al no enviar codigo a servidores externos.
- Razonamiento matematico en dispositivos: GSM8K del 89 % en Silver con decodificacion greedy lo hace util para tutoria o resolucion de problemas paso a paso en local.
- Despliegue en GPU de consumo con decodificacion especulativa: en RTX 5090 alcanza 531,4 tok/s con EAGLE-3, apto para prototipado rapido de aplicaciones conversacionales.
- Integracion en apps Swift/iOS: el paquete Swift `desert-ant-core` (version 7.0.0) permite cargar el modelo con `LLM.load(.gemma4E4B)` y transmitir respuestas, adecuado para apps nativas de Apple.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye pesos NL4 y Silver con hashes SHA-256, util para investigacion sobre el impacto de la cuantizacion en calidad.

## Benchmarks y rendimiento

Calidad (NVIDIA CUDA, decodificacion greedy, mismo tokenizador y harness):

| Motor | Precision / Tamano | MMLU (570, 5-shot) | GSM8K (200, greedy) | HumanEval (164, pass@1) |
|---|---|---|---|---|
| Upstream BF16 (`google/gemma-4-E4B-it`) | BF16 | 62,46 % (356/570) | 85,50 % (171/200) | 80,49 % (132/164) |
| `llama.cpp` Q4_K_M | 4-bit Q4_K_M (4,98 GB) | 59,47 % (339/570) | 86,00 % (172/200) | 79,88 % (131/164) |
| Desert Ant Standard (NL4) | 4-bit NL4 (5,61 GB) | 55,96 % (319/570) | 84,00 % (168/200) | 75,00 % (123/164) |
| Desert Ant Silver | Sub-4-bit (5,12 GB, 2,13 GB GPU activa) | 56,32 % (321/570) | 89,00 % (178/200) | 75,00 % (123/164) |

Velocidad de decodificacion (B=1, Desert Ant Silver salvo indicacion):

| Dispositivo (backend) | Plain (tok/s) | Especulativa (tok/s) | Cabeza especulativa | Huella de memoria |
|---|---|---|---|---|
| NVIDIA RTX 5090 (CUDA) | 356,7 | 531,4 | EAGLE-3 | 5,93 GB VRAM (Standard NL4: 358,6 tok/s plain) |
| Apple M6 (Metal) | 60,8 | 130,7 | Assistant MTP | 2,13 GB GPU activa mmap, 224 MB RAM sucia |
| Apple M3 Ultra (Metal) | 135,4 | 234,3 | Assistant MTP | 2,13 GB GPU activa mmap, 462 MB RAM sucia |
| iPhone 18 Pro (Metal) | 37,3 burst (25,6 sostenido) | 34,5 sostenido | EAGLE-3 | 2,13 GB GPU activa mmap, 262 MB RAM sucia |
| AMD Radeon 780M (Vulkan) | 29,5 | 77,3 | Assistant MTP | 2,13 GB GPU activa mmap |

Paridad greedy del 100 % entre decodificacion especulativa y no especulativa: 1024/1024 tokens en escritorio y 512/512 en iPhone.

## Requisitos de hardware

- VRAM estimada: 5,93 GB en RTX 5090 con Standard NL4; 2,13 GB de GPU activa con Silver (streaming de PLE desde mmap).
- Memoria del sistema: 8 GB o mas recomendados para ejecucion comoda; Silver cabe en iPhone de 8 GB.
- GPU recomendadas: NVIDIA RTX 5090 (CUDA, 356,7 tok/s plain), Apple M3 Ultra y M6 (Metal), iPhone 18 Pro (Metal), AMD Radeon 780M (Vulkan, 29,5 tok/s).
- GPU de consumo: si, cabe en GPU de consumo con 6 GB o mas de VRAM (Standard NL4) y en telefonos de 8 GB (Silver).
- Opciones de despliegue: Desert Ant SDK 7.0 (Swift, CLI `da run` / `da bench`), con backends CUDA, Metal, Vulkan y CPU. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio (aunque los benchmarks comparan contra `llama.cpp` Q4_K_M, no se indica que sea un formato soportado por este repo).
- Latencia y throughput: ver tabla de rendimiento anterior; los datos son medianas limpias de 4 prompts x 3 ejecuciones en hardware ocioso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Gemma 4 E4B (upstream BF16) | 4B efectivos | No disponible | 62,46 % | 85,50 % | 80,49 % | Apache-2.0 | Hugging Face |
| Gemma 4 E4B Desert Ant Silver | 4B efectivos (sub-4-bit) | No disponible | 56,32 % | 89,00 % | 75,00 % | Apache-2.0 | Hugging Face (`.antk`) |
| Gemma 4 E4B Desert Ant Standard NL4 | 4B efectivos (4-bit) | No disponible | 55,96 % | 84,00 % | 75,00 % | Apache-2.0 | Hugging Face (`.antk`) |
| `llama.cpp` Q4_K_M (mismo modelo base) | 4B efectivos (4-bit) | No disponible | 59,47 % | 86,00 % | 79,88 % | Apache-2.0 | Hugging Face (GGUF) |

No se dispone de datos de otros modelos de la misma categoria (por ejemplo, otros 4B como Qwen o Llama) en la informacion proporcionada. La comparativa se limita a las distintas cuantizaciones del mismo checkpoint base.

## Limitaciones y advertencias

- Los pesos cuantizados 4-bit y sub-4-bit Silver son con perdida respecto al checkpoint BF16 original: MMLU cae entre 6 y 6,5 puntos porcentuales en Desert Ant frente al upstream, y HumanEval cae unos 5,5 puntos.
- El repositorio contiene solo pesos de texto; los encoders multimodales del checkpoint original de Gemma 4 no se incluyen.
- La cuantizacion Silver usa 3-bit en FFN y 4-bit en atencion, lo que puede degradar tareas sensibles a precision numerica.
- El formato `.antk` es propietario de Desert Ant Labs y requiere su SDK; no es directamente portable a vLLM, llama.cpp, Ollama o TGI.
- Estado Beta: la API y el formato pueden cambiar entre versiones.
- No se dispone de informacion sobre sesgos, riesgos de alucinacion, idiomas soportados ni restricciones adicionales de licencia mas alla de Apache-2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion comunitaria independiente.
- La licencia Apache-2.0 permite uso comercial, pero el formato propietario y el SDK pueden imponer condiciones adicionales no detalladas en la informacion disponible.
- La model card esta truncada en la seccion de limitaciones ("Capabili..."), por lo que puede haber caveats adicionales no recogidos aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/desert-ant-labs/gemma4-e4b
- Modelo base upstream: https://huggingface.co/google/gemma-4-E4B-it
- Pesos version v0.2.0: https://huggingface.co/desert-ant-labs/gemma4-e4b/tree/v0.2.0
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Guia del LLM: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift

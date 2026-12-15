# desert-ant-labs/qwen35-4b

## Resumen

desert-ant-labs/qwen35-4b es la conversion a formato `.antk` del modelo Qwen3.5-4B (Qwen Team, Alibaba Cloud) realizada por Desert Ant Labs para su SDK homonimo. No es un modelo entrenado desde cero: es un empaquetado cuantizado del checkpoint upstream, orientado a inferencia local en dispositivos que van desde iPhone y Apple Silicon hasta GPU NVIDIA CUDA, Vulkan y CPU. El repositorio ocupa 4,6 GB e incluye dos ediciones cuantizadas (NL4 de 4 bits y Silver sub-4-bit) mas el tokenizador original.

El modelo base es un transformer hibrido de 4B parametros con atencion completa y capas DeltaNet, y dispone de una cabeza nativa de prediccion multi-token (MTP) que Desert Ant aprovecha para decodificacion especulativa. La propuesta de valor es ejecutar un modelo de 4B con calidad cercana al BF16 en equipos con 6 GB de memoria o mas, con velocidades de hasta 836,6 tok/s en una RTX 5090 y 60,5 tok/s en un iPhone 18 Pro en modo burst.

El proyecto se encuentra en estado beta y la libreria `desert-ant` es propia, por lo que la integracion no es directa con ecosistemas estandar como transformers o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas DeltaNet y atencion completa; cabeza nativa MTP (multi-token prediction) |
| Parametros totales | 4B (heredados de Qwen/Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit no lineal (NL4) en todas las capas; Silver sub-4-bit (3-bit FFN AWQ+GPTQ, 4-bit DeltaNet y atencion) con MTP embebido |
| Idiomas soportados | No disponibles en la model card del repositorio convertido |
| Licencia | Apache-2.0 (heredada del modelo upstream) |
| Formato de pesos | `.antk` (formato propietario del Desert Ant SDK); tokenizer.json en formato estandar |
| Tamano de pesos | 2,38 GB (NL4) / 2,16 GB (Silver) |
| Plataformas soportadas | iOS, macOS, tvOS, visionOS, Linux, Windows |
| Libreria | desert-ant (SDK 7.0) |

## Arquitectura y entrenamiento

El modelo upstream Qwen3.5-4B combina capas de atencion completa con capas DeltaNet, un mecanismo de atencion lineal recurrente, lo que reduce el coste de memoria de la cache KV en secuencias largas. Ademas incorpora una cabeza nativa de prediccion multi-token (MTP) que permite decodificacion especulativa sin modelo draft separado. Desert Ant no ha entrenado el modelo: ha convertido los pesos BF16 originales a cuantizacion no lineal y ha empaquetado la cabeza MTP dentro del mismo archivo `.antk` en la edicion Silver.

La cuantizacion Silver aplica 3 bits con AWQ+GPTQ a las capas FFN y 4 bits NL4 a las capas DeltaNet y de atencion completa, logrando 2,16 GB frente a los 2,38 GB de la edicion NL4 uniforme. Segun la model card, la decodificacion especulativa con MTP (K=2, shortlist de 32k) mantiene paridad greedy token a token con la decodificacion no especulativa: 1024/1024 tokens en escritorio y 512/512 en iPhone.

## Capacidades

- Generacion de texto y chat general, orientado a respuestas rapidas en local.
- Razonamiento y matematicas: 89,00% en GSM8K (200 problemas, greedy) en BF16 y en Silver, 87,50% en NL4.
- Generacion de codigo: 81,71% pass@1 en HumanEval en BF16; 78,66% en NL4 y 70,12% en Silver.
- Modo de razonamiento ("thinking mode") mencionado en la guia del SDK; en la evaluacion GSM8K se desactiva (`enable_thinking=False`).
- Sesiones multi-turno soportadas por el SDK (API `LLM.load` con streaming).
- Decodificacion especulativa con MTP nativo (hasta 836,6 tok/s en RTX 5090).
- Capacidades multilingues: no disponibles en la informacion proporcionada (el repositorio convertido no las declara).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en movil: con 2,16 GB en mmap y 320 MB de RAM sucia en iPhone 18 Pro, el modelo puede ofrecer autocompletado y explicacion de codigo en apps iOS sin salida a red, a 42,6 tok/s en burst.
- Chat local en portatiles Apple Silicon: en un M6 alcanza 63,8 tok/s en modo plain y 119,3 tok/s con especulacion, suficiente para un asistente conversacional offline con el modelo cargado en 2,16 GB.
- Servicio de inferencia en GPU de consumo: en una RTX 5090 logra 502,1 tok/s plain y 836,6 tok/s con MTP, apto para atender peticiones concurrentes de un equipo pequeno en una estacion de trabajo.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica resultados comparativos de NL4, Silver y Q4_K_M sobre los mismos benchmarks, util para investigadores que estudien el impacto de la cuantizacion sub-4-bit en tareas de codigo y matematicas.
- Procesamiento de codigo en entornos con GPU integrada: con 32,3 tok/s plain y 58,7 tok/s especulativo en AMD Radeon 780M (Vulkan), es viable para generacion de scripts y resumenes de repositorios en portatiles sin GPU dedicada.
- Prototipado multiplataforma con Swift: el SDK expone una API `LLM` con streaming asincrono, lo que permite integrar el modelo en apps de macOS, iOS y visionOS con el mismo codigo.
- Benchmarks reproducibles de decodificacion especulativa: la paridad greedy 1024/1024 documentada sirve como referencia para validar implementaciones de MTP en otros runtimes.

## Benchmarks y rendimiento

Calidad (NVIDIA CUDA, greedy, mismos token IDs y stop tokens en los cuatro motores; MMLU 570 preguntas 5-shot, GSM8K 200 problemas, HumanEval 164 problemas pass@1):

| Motor | Precision / Tamano | MMLU | GSM8K | HumanEval |
|---|---|---:|---:|---:|
| Upstream BF16 | BF16 | 72,11% (411/570) | 89,00% (178/200) | 81,71% (134/164) |
| llama.cpp Q4_K_M | 4-bit Q4_K_M (2,74 GB) | 70,70% (403/570) | 85,00% (170/200) | 84,15% (138/164) |
| Desert Ant Standard (NL4) | 4-bit NL4 (2,38 GB) | 71,23% (406/570) | 87,50% (175/200) | 78,66% (129/164) |
| Desert Ant Silver | Sub-4-bit 3/4-bit + MTP (2,16 GB) | 72,81% (415/570) | 89,00% (178/200) | 70,12% (115/164) |

Velocidad de decodificacion (B=1, single-stream, Desert Ant Silver salvo indicacion):

| Dispositivo (backend) | Plain (tok/s) | Especulativa (tok/s) | Huella de memoria |
|---|---:|---:|---|
| NVIDIA RTX 5090 (CUDA) | 502,1 | 836,6 | 2,73 GB VRAM (NL4: 483,9 tok/s plain) |
| Apple M6 (Metal) | 63,8 | 119,3 | 2,16 GB mmap, 277 MB RAM sucia |
| Apple M3 Ultra (Metal) | 195,0 | 262,8 | 2,16 GB mmap, 541 MB RAM sucia |
| iPhone 18 Pro (Metal) | 42,6 burst (30,5 sostenido) | 60,5 burst | 2,16 GB mmap, 320 MB RAM sucia |
| AMD Radeon 780M (Vulkan) | 32,3 | 58,7 | 2,16 GB mmap |

Mediciones con medianas de 3 ejecuciones sobre 4 prompts en hardware en reposo. Paridad greedy 100% entre decodificacion especulativa y no especulativa (1024/1024 en escritorio, 512/512 en iPhone).

## Requisitos de hardware

- Memoria minima: 6 GB de RAM/VRAM segun la model card; los pesos ocupan 2,16 GB (Silver) o 2,38 GB (NL4) y la huella medida en RTX 5090 es de 2,73 GB de VRAM.
- GPU recomendadas: NVIDIA RTX 5090 (836,6 tok/s con especulacion); Apple M3 Ultra (262,8 tok/s) y M6 (119,3 tok/s); AMD Radeon 780M via Vulkan (58,7 tok/s).
- GPU de consumo: si, cabe en cualquier GPU con 3 GB o mas de VRAM y en Apple Silicon con 6 GB de memoria unificada; incluso en iPhone 18 Pro con 2,16 GB en mmap.
- Opciones de despliegue: Desert Ant SDK 7.0 (Swift package, CLI `da run` y `da bench`) sobre Metal, CUDA, Vulkan y CPU. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI con este formato `.antk`; llama.cpp Q4_K_M aparece solo como referencia comparativa sobre el modelo upstream.
- Latencia y throughput: ver tabla de rendimiento; en CUDA la decodificacion autorregresiva usa muestreo greedy, y el muestreo no greedy solo esta disponible en Metal, Vulkan o CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (5-shot, 570) | GSM8K (200) | HumanEval (164) | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| desert-ant-labs/qwen35-4b (Silver) | 4B | No disponible | 72,81% | 89,00% | 70,12% | Apache-2.0 | `.antk` |
| desert-ant-labs/qwen35-4b (NL4) | 4B | No disponible | 71,23% | 87,50% | 78,66% | Apache-2.0 | `.antk` |
| Qwen/Qwen3.5-4B (BF16) | 4B | No disponible | 72,11% | 89,00% | 81,71% | Apache-2.0 | safetensors |
| Qwen3.5-4B en llama.cpp Q4_K_M | 4B | No disponible | 70,70% | 85,00% | 84,15% | Apache-2.0 | GGUF |

La comparativa se limita al mismo modelo base en distintas cuantizaciones, ya que la informacion disponible no incluye otros modelos de 4B comparables. El contexto de Qwen3.5-4B no aparece en la documentacion proporcionada.

## Limitaciones y advertencias

- Los pesos cuantizados a 4 bits y sub-4-bit (Silver) son con perdida respecto al checkpoint BF16 upstream. En HumanEval, Silver cae a 70,12% frente al 81,71% del BF16 (-11,6 puntos), aunque mantiene GSM8K en 89,00% y mejora MMLU en 0,7 puntos.
- Los limites de capacidad, la precision factual y el comportamiento de seguridad son los del modelo upstream Qwen/Qwen3.5-4B; Desert Ant no ha realizado ajuste adicional.
- En telefonos, la velocidad sostenida bajo throttling termico es inferior a la velocidad burst (30,5 tok/s sostenido frente a 42,6 tok/s burst en iPhone 18 Pro).
- En CUDA la decodificacion autorregresiva solo admite muestreo greedy; para muestreo no greedy hay que usar Metal, Vulkan o CPU.
- El formato `.antk` y la libreria `desert-ant` son propietarios del SDK de Desert Ant Labs; la licencia del SDK y del runtime es Source-Available (texto truncado en la model card), distinta de la Apache-2.0 de los pesos.
- Estado beta: la model card lo declara explicitamente.
- No se declaran idiomas soportados en el repositorio convertido; hay que consultar la model card del modelo upstream.
- No se dispone de datos sobre sesgos, contexto maximo ni soporte de tool calling en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/desert-ant-labs/qwen35-4b
- Version de pesos v0.2.0: https://huggingface.co/desert-ant-labs/qwen35-4b/tree/v0.2.0
- Modelo upstream Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del SDK (desert-ant-core): https://github.com/Desert-Ant-Labs/desert-ant-core
- Guia del modulo LLM: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- Documentacion fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/qwen35-4b.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

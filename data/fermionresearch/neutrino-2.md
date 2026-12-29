# FermionResearch/Neutrino-2

## Resumen

Neutrino-2 es un modelo de razonamiento de 26.400 millones de parametros con arquitectura looped, desarrollado por Fermion Research a partir de Inkling-2-Mini de Thinking Machines Lab. Su propuesta principal es la compresion extrema: partiendo de unos pesos de 52,14 GB en 16 bits (y de la release oficial de 19,53 GB), Fermion Research lo reduce a 4,80 GB, un factor de compresion de 10,87x, manteniendo segun el autor el 98,8% de la precision de la release oficial en nueve benchmarks (86,97% frente a 88,01%).

El modelo esta pensado para IA de borde y agentes locales: cabe en un MacBook Air fanless de 16 GB con Apple Silicon, donde alcanza 102,1 tok/s con cabeza de decodificacion especulativa y sostiene 131.072 tokens de contexto en unos 6,3 GB de RAM con Fermion-KV. En una NVIDIA H100 llega a 2.073 tok/s con batch 288. Es relevante porque demuestra que es posible conservar capacidades de razonamiento de un modelo de decenas de miles de millones de parametros en un fichero de menos de 5 GB, algo que habilita ejecucion local en portatiles y GPUs de 8 a 16 GB.

Soporta 11 idiomas (ingles, chino, aleman, espanol, frances, japones, ruso, suajili, telugu, tailandes y bengali), se distribuye con licencia comunitaria propia (fermion-community-license-1.1) y el repositorio ocupa 9,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura looped (pesos cuantizados y comprimidos; base model relation: quantized sobre Inkling-2-Mini) |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (con Fermion-KV); 32K recomendado en GPUs de 8 GB; 16K en GPUs de 6 GB |
| Tipos de cuantizacion | Compresion propietaria a menos de 2 bits (4,80 GB frente a 52,14 GB en 16 bits); cache KV 4 bits via Fermion-KV |
| Idiomas soportados | en, zh, de, es, fr, ja, ru, sw, te, th, bn (11 idiomas) |
| Licencia | fermion-community-license-1.1 (license: other) |
| Formato de pesos | Ficheros propietarios `.weights` (neutrino-2-mac.weights para Apple Silicon y neutrino-2-server.weights para NVIDIA), mas tokenizer.json, config.json, chat_template.jinja y WEIGHTS_MANIFEST.json |

Otros datos: tamano del repo 9,7 GB; 17.366 descargas y 773 likes en Hugging Face; pipeline text-generation; creado el 23 de diciembre de 2026 y actualizado el 27 de diciembre de 2026.

## Arquitectura y entrenamiento

Neutrino-2 no es un modelo entrenado desde cero, sino una cuantizacion y compresion propietaria de thinkingmachines/Inkling-2-Mini, modelo de Thinking Machines Lab, indicado en los metadatos como base_model_relation: quantized. La arquitectura heredada es de tipo looped, con capas que iteran sobre el mismo bloque de pesos, y sobre ella Fermion Research aplica un esquema de compresion por debajo de 2 bits que reduce los pesos de 16 bits (52,14 GB) a 4,80 GB, un factor de 10,87x. La compresion se complementa con Fermion-KV, una cache KV de 4 bits que permite mantener 131.072 tokens de contexto en unos 6,3 GB de RAM.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que el modelo no se entrena aqui sino que se destila por cuantizacion. Si se documenta la metodologia de evaluacion: 11.689 prompts sobre nueve benchmarks, presupuesto de razonamiento de 30.000 tokens, ejecucion de codigo en sandbox para HumanEval+ y MBPP+ e IFEval en modo prompt-strict. Tambien se distribuye una cabeza de decodificacion especulativa de 131 MB en FermionResearch/Neutrino-2-Draft, que duplica con creces el rendimiento de decodificacion (de 44,4 a 102,1 tok/s en un MacBook Air M5).

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo de razonamiento acotado por presupuesto (hasta 30.000 tokens en las evaluaciones).
- Razonamiento matematico de alto nivel: MATH-500 al 98,40% y GSM8K al 96,36%.
- Generacion y resolucion de codigo: HumanEval+ al 93,29% y MBPP+ al 76,19%, ejecutados en sandbox.
- Soporte de function calling: BFCL single-turn al 78,06%.
- Seguimiento de instrucciones: IFEval prompt-strict al 89,65%.
- Capacidades multilingues en 11 idiomas, con MGSM al 89,78% sobre 11 lenguas.
- Orientado a agentes locales y ejecucion en el dispositivo (tags local-agents, edge-ai).
- Decodificacion especulativa mediante cabeza dedicada de 131 MB.
- Gestion de contexto largo (131.072 tokens) con cache KV de 4 bits.
- No se mencionan capacidades de vision, audio ni modalidades adicionales.

## Casos de uso

- Asistente local en portatil con Apple Silicon: un MacBook Air fanless de 16 GB ejecuta el modelo a 102,1 tok/s con la cabeza especulativa y sostiene hasta 131K de contexto en 6,3 GB de RAM, suficiente para un asistente personal offline sin servicios en la nube.
- Agente local con herramientas (tool calling): el modelo posiciona BFCL al 78,06% y se integra con el agente Fermion Collider, por lo que puede orquestar llamadas a funciones en flujos multi-paso ejecutados en local.
- Resolucion de problemas matematicos en dispositivos sin GPU dedicada: MATH-500 al 98,40% y GSM8K al 96,36% permiten usarlo como tutor de matematicas en un portatil, con decodificacion de 80,5 tok/s en tareas matematicas.
- Generacion y revision de codigo en entornos aislados: HumanEval+ al 93,29% y soporte de ejecucion en sandbox lo hacen apto para revisiones automáticas de parches o generacion de tests en entornos que exigen neutralidad de red y privacidad.
- Atendimiento multilingue de bajo coste: los 11 idiomas soportados y MGSM al 89,78% permiten cubrir soporte en suajili, telugu, tailandes o bengali sin depender de APIs de terceros.
- Servicio de alto rendimiento en servidor: en una H100 alcanza 2.073 tok/s con batch 288, util para backends de inferencia con muchas peticiones concurrentes donde el coste por token y la huella de memoria (unos 4,8 GB) pesan.
- Despliegue en GPUs consumer: con 6 GB de VRAM ya funciona (expertos en memoria del sistema y contexto de 16K) y con 8 GB sostiene 32K, lo que permite montar un servidor de agentes en una RTX 20 series o superior.
- Inferencia solo con CPU: 17,3 tok/s en CPU sugiere usos de procesamiento por lotes o entornos sin GPU donde la latencia no es critica.

## Benchmarks y rendimiento

Evaluacion sobre nueve benchmarks, 11.689 prompts, presupuesto de pensamiento de 30.000 tokens, codigo en sandbox para HumanEval+ y MBPP+, e IFEval en modo prompt-strict.

| Benchmark | Neutrino-2 (4,80 GB) | Inkling-2-Mini (19,53 GB) | Retencion |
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

Retencion frente a otras releases por debajo de 2 bits (datos del autor):

| Modelo | Tamano | Retencion | Base |
|---|---:|---:|---|
| Neutrino-2 | 4,8 GB | 98,8% | nueve benchmarks propios |
| Majorana-1 | 5,6 GB | 98,3% | nueve benchmarks propios |
| Bonsai 2.5 27B | 6,0 GB | 97,4% | reportado, suite de 16 benchmarks |
| Majorana-1S | 4,9 GB | 96,9% | reportado, suite de 14 benchmarks |
| LookAtMyQuant v4 | 4,7 GB | 93,6% | nueve benchmarks propios |
| Loyal Pack-of-Pups | 16,1 GB | 92,0% | reportado, suite de 7 benchmarks |
| Loyal-Puli 30B | 7,0 GB | 85,0% | reportado, suite de 8 benchmarks |

Eficiencia por GB en MMLU-Pro y GPQA-Diamond:

| Modelo | Tamano | MMLU-Pro | GPQA-Diamond | Media | Puntos por GB |
|---|---:|---:|---:|---:|---:|
| Neutrino-2 | 4,8 GB | 82,2% | 78,8% | 80,5% | 16,8 |
| LookAtMyQuant v4 | 4,7 GB | 79,2% | 75,0% | 77,1% | 16,4 |
| Majorana-1 | 5,6 GB | 82,0% | 77,8% | 79,9% | 14,3 |
| Gemma 4 12B QAT | 7,0 GB | 77,2% | 78,8% | 78,0% | 11,2 |
| Qwen3.5-4B | 9,3 GB | 79,1% | 76,2% | 77,7% | 8,3 |
| Release oficial | 19,5 GB | 84,1% | 85,6% | 84,8% | 4,3 |
| Nemotron-3.5 30B NVFP4 | 21,6 GB | 81,9% | 75,4% | 78,7% | 3,6 |
| Mistral-Small-4 119B FP8 | 120,9 GB | 78,0% | 71,2% | 74,6% | 0,6 |

Decodificacion en MacBook Air M5 de 16 GB (fanless):

| Modelo y runtime | Tamano | Decode (tok/s) |
|---|---:|---:|
| Neutrino-2 con cabeza especulativa | 4,8 GB + 131 MB | 102,1 (80,5 en matematicas, picos de 150) |
| Neutrino-2 con Fermion-KV a 32K | 4,8 GB + 131 MB | 98,9 |
| Neutrino-2 sin cabeza | 4,8 GB | 44,4 |
| Neutrino-2 solo CPU | 4,8 GB | 17,3 |
| AtomicChat 26B (llama.cpp Metal) | 6,9 GB | 26,3 |
| Ministral-3 8B (Metal) | 5,2 GB | 20,9 |
| Unsloth 26B (llama.cpp Metal) | 7,8 GB | 20,7 |
| LookAtMyQuant v4 (MLX) | 4,7 GB | 19,0 |
| Bonsai 2.5 27B (PrismML Metal) | 6,0 GB | 16,2 |
| Gemma 4 12B (Metal) | 7,0 GB | 14,0 |
| Loyal-Puli 30B (MLX) | 7,0 GB | 8,6 |
| Liquid LFM2.5 24B Q4 | 13,6 GB | sin memoria |

## Requisitos de hardware

- Apple Silicon: macOS 26 o superior con runtime Metal propio; en un MacBook Air M5 de 16 GB fanless sostiene 102,1 tok/s y 131K de contexto en 6,3 GB de RAM con Fermion-KV.
- NVIDIA: Linux (x86_64 o Arm64) y Windows 10/11 con GPU Turing o superior (T4, RTX 20 a 50 series, A100, L4, H100, Grace Hopper, DGX Spark) y al menos 6 GB de VRAM.
- VRAM por tamano de contexto con Fermion-KV (cache 4 bits): 8 GB para 32K, 16 GB o mas para 131K; con 6 GB el modelo carga manteniendo expertos de algunas capas en memoria del sistema y contexto de 16K (fermion-research 0.3.38+).
- H100: 2.073 tok/s a batch 288 en una sola GPU.
- CPU: 17,3 tok/s en CPU sola (medido sobre M5); AMD e Intel via Vulkan con `--backend vulkan` en Linux x86_64 y Windows, y CPUs x86 o Arm.
- Opciones de despliegue: paquete oficial `fermion-research` (`pip install -U fermion-research`, comando `fermion chat neutrino-2`), con verificacion de SHA-256 de los ficheros; backend Vulkan para GPU AMD e Intel. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI en los formatos propietarios `.weights`.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | MMLU-Pro | GPQA-Diamond | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Neutrino-2 | 4,8 GB | 131.072 | 82,2% | 78,8% | fermion-community-license-1.1 | Hugging Face y runtime fermion-research |
| Majorana-1 | 5,6 GB | no disponible | 82,0% | 77,8% | no disponible | mencionado en la comparativa del autor |
| LookAtMyQuant v4 | 4,7 GB | no disponible | 79,2% | 75,0% | no disponible | mencionado en la comparativa del autor |
| Gemma 4 12B QAT | 7,0 GB | no disponible | 77,2% | 78,8% | no disponible | mencionado en la comparativa del autor |
| Bonsai 2.5 27B | 6,0 GB | no disponible | no disponible | no disponible | no disponible | mencionado en la comparativa del autor |
| Inkling-2-Mini (base) | 19,53 GB | no disponible | 84,05% | 85,61% | no disponible | thinkingmachines/Inkling-2-Mini |

Datos de modelos externos tomados de las cifras citadas por Fermion Research (ery de reportados o de la model card de cada modelo).

## Limitaciones y advertencias

- Perdida notable en razonamiento cientifico: GPQA-Diamond cae de 85,61% a 78,79% (retencion del 92,0%) y MMLU-Pro baja de 84,05% a 82,20%, muy por debajo de la release oficial en tareas de conocimiento avanzado.
- IFEval baja 3,33 puntos (89,65% frente a 92,98%), por lo que el seguimiento estricto de formato e instrucciones es menos fiable que en el modelo base.
- Metodologia de evaluacion sesgada hacia el propio autor: todos los benchmarks se ejecutan con 30.000 tokens de presupuesto de pensamiento, codigo en sandbox e IFEval prompt-strict, lo que reduce la comparabilidad directa con terceros.
- Imprecision por debajo de 2 bits: los datos no miden el deterioro en tareas fuera de los nueve benchmarks ni la degradacion con contextos muy largos por encima de 32K.
- Licencia comunitaria propia (fermion-community-license-1.1): no es una licencia open source estandar; hay que revisar LICENSE.md antes de un uso comercial o de redistribucion.
- Formatos de pesos propietarios `.weights`: no hay versiones GGUF ni safetensors, lo que limita el despliegue a los runtimes soportados (fermion-research, Metal, CUDA y Vulkan). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Idiomas cubiertos: 11, sin evidencias de calidad detallada fuera de MGSM; el soporte del espanol y del resto de lenguas no esta evaluado con benchmarks especificos.
- Riesgo de alucinacion: el modelo es de razonamiento con presupuesto de hasta 30.000 tokens; no se reportan tasas de alucinacion ni evaluaciones de verdad factual.
- La cabeza de decodificacion especulativa (FermionResearch/Neutrino-2-Draft, 131 MB) es un componente adicional necesario para el rendimiento anunciado; sin ella la decodificacion cae a 44,4 tok/s.
- En GPUs de 6 GB solo se dispone de 16K de contexto con parte de los expertos en memoria del sistema, lo que reduce el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FermionResearch/Neutrino-2
- Cabeza especulativa: https://huggingface.co/FermionResearch/Neutrino-2-Draft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Post de lanzamiento: https://www.fermionresearch.com/research/neutrino-2/
- Licencia: LICENSE.md incluido en el repositorio de Hugging Face

# FermionResearch/Neutrino-2

## Resumen

Neutrino-2 es un modelo de razonamiento de 26.400 millones de parametros desarrollado por Fermion Research, construido sobre Inkling-2-Mini de Thinking Machines Lab y comprimido un factor de 10,87x hasta 4,80 GB (frente a los 52,14 GB de los pesos en 16 bits y los 19,53 GB de la publicacion oficial). Utiliza una arquitectura "looped" (con capas recorridas de forma iterativa) y un esquema de cache de atencion propio denominado Fermion-KV.

Su relevancia radica en que conserva el 98,8% de la precision de la version oficial en una bateria de nueve benchmarks (86,97% frente a 88,01% de media) ocupando menos de 5 GB, lo que permite ejecutar razonamiento de nivel 26B en un portatil sin ventilador de 16 GB o en GPUs de consumo. Admite una ventana de contexto de 131.072 tokens en 6,3 GB de RAM y velocidad sostenida superior a 100 tokens por segundo en un MacBook Air con chip M5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura looped (capas recorridas iterativamente); detalles internos no disponibles |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (con Fermion-KV, 6,3 GB de RAM) |
| Tipos de cuantizacion | Compresion interna a menos de 2 bits (4,80 GB); version oficial en 16 bits de referencia; sin listado explicito de Q4/Q8/GGUF |
| Idiomas soportados | en, zh, de, es, fr, ja, ru, sw, te, th, bn (11 idiomas) |
| Licencia | fermion-community-license-1.1 (etiqueta "other") |
| Formato de pesos | Dos ficheros propietarios: `neutrino-2-mac.weights` (Apple silicon, 4,84 GB) y `neutrino-2-server.weights` (NVIDIA, 4,80 GB), mas `chat_template.jinja`, `tokenizer.json`, `config.json` y `WEIGHTS_MANIFEST.json` |

## Arquitectura y entrenamiento

Neutrino-2 emplea una arquitectura looped en la que determinadas capas se recorren de forma iterativa, una tecnica que permite ampliar la profundidad efectiva sin aumentar proporcionalmente el numero de parametros. Sobre esa base, Fermion Research aplica una compresion a menos de 2 bits que reduce los pesos de 52,14 GB (16 bits) a 4,80 GB, un factor de 10,87x; la comparacion con la version oficial publicada (19,53 GB) supone un factor de 4,07x. El mecanismo Fermion-KV gestiona la cache de atencion con cuantizacion de 4 bits y permite sostener la ventana completa de 131.072 tokens en 6,3 GB de RAM.

El entrenamiento original corresponde al modelo base Inkling-2-Mini de Thinking Machines Lab; la informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La contribucion de Fermion Research se centra en la compresion y en el runtime: un cabezal de decodificacion especulativa de 131 MB (publicado aparte como Neutrino-2-Draft) que eleva la velocidad de decodificacion en MacBook Air M5 de 44,4 a 102,1 tokens por segundo. Las evaluaciones se realizaron con un presupuesto de razonamiento de 30.000 tokens, ejecucion de codigo en sandbox para HumanEval+ y MBPP+, y una evaluacion IFEval estricta de prompts.

## Capacidades

- Generacion de texto conversacional en modo multi-turno, con plantilla de chat propia (`chat_template.jinja`).
- Razonamiento matematico: MATH-500 (98,40%) y GSM8K (96,36%), con presupuesto de razonamiento de hasta 30.000 tokens.
- Generacion y resolucion de codigo: HumanEval+ (93,29%) y MBPP+ (76,19%), con ejecucion en sandbox.
- Multilingue: MGSM evaluado en 11 idiomas (89,78%); el modelo declara soporte para en, zh, de, es, fr, ja, ru, sw, te, th y bn.
- Tool calling / function calling: evaluado con BFCL en modo single-turn (78,06%).
- Modo agente y razonamiento multi-paso: el modelo se distribuye con el runtime `fermion` y el agente open source Fermion Collider, y lleva la etiqueta `local-agents`.
- Modo de razonamiento extendido mediante presupuesto de thinking (30.000 tokens en las evaluaciones publicadas).
- Despliegue orientado a edge AI: Apple silicon, NVIDIA y modo CPU, con el backend Vulkan para GPUs AMD e Intel.

## Casos de uso

- Agentes locales autonomos en portatil: el modelo se ejecuta en un MacBook Air de 16 GB sin ventilador a mas de 100 tokens por segundo y con 131K tokens de contexto, lo que permite mantener conversaciones y subtareas largas de un agente multi-paso en local sin depender de la nube.
- Tutorizacion de matematicas con razonamiento extenso: el modo thinking con presupuesto de hasta 30.000 tokens y los resultados de MATH-500 y GSM8K lo hacen adecuado para resolver y explicar problemas de forma detallada paso a paso, incluso en un dispositivo de consumo.
- Copiloto de codigo en entornos con poca VRAM: con HumanEval+ de 93,29% y MBPP+ de 76,19%, puede integrarse en editores o pipelines de CI/CD que requieran generar tests o parchear codigo sin GPU dedicada, ejecutandose en CPU (17,3 tok/s) o en una GPU de 8 GB.
- Asistente multilingue para mercados emergentes: cubre 11 idiomas, incluidos swahili, telugu, tailandes y bengali, con MGSM de 89,78%; encaja en aplicaciones de atencion al cliente o traduccion asistida en dispositivos de gama media.
- Servicio de inferencia de alto rendimiento en un solo H100: con 2.073 tokens por segundo a batch 288, puede servir varios cientos de peticiones concurrentes en un unico acelerador, adecuado para backend de API interna con presupuesto de memoria limitado.
- Integracion en flujos con tool calling: BFCL single-turn de 78,06% permite usarlo como planificador de llamadas a funciones en asistentes locales con el agente Fermion Collider o en orquestadores propios.
- Analisis de documentos largos en escritorio: los 131.072 tokens de contexto en 6,3 GB de RAM permiten resumir o consultar contratos, informes o bases de codigo completas sin salir del equipo.

## Benchmarks y rendimiento

Neutrino-2 comparado con su modelo base oficial (Inkling-2-Mini, 19,53 GB), mismo protocolo de evaluacion:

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

Retencion frente a otras publicaciones sub-2-bit:

| Modelo | Tamano | Retencion | Base de medida |
|---|---:|---:|---|
| Neutrino-2 | 4,8 GB | 98,8% | nueve benchmarks propios |
| Majorana-1 | 5,6 GB | 98,3% | nueve benchmarks propios |
| Bonsai 2.5 27B | 6,0 GB | 97,4% | reportado, suite de 16 benchmarks |
| Majorana-1S | 4,9 GB | 96,9% | reportado, suite de 14 benchmarks |
| LookAtMyQuant v4 | 4,7 GB | 93,6% | nueve benchmarks propios |
| Loyal Pack-of-Pups | 16,1 GB | 92,0% | reportado, suite de 7 benchmarks |
| Loyal-Puli 30B | 7,0 GB | 85,0% | reportado, suite de 8 benchmarks |

Puntos de MMLU-Pro y GPQA-Diamond por GB:

| Modelo | Tamano | MMLU-Pro | GPQA-Diamond | Media | Puntos/GB |
|---|---:|---:|---:|---:|---:|
| Neutrino-2 | 4,8 GB | 82,2% | 78,8% | 80,5% | 16,8 |
| LookAtMyQuant v4 | 4,7 GB | 79,2% | 75,0% | 77,1% | 16,4 |
| Majorana-1 | 5,6 GB | 82,0% | 77,8% | 79,9% | 14,3 |
| Gemma 4 12B QAT | 7,0 GB | 77,2% | 78,8% | 78,0% | 11,2 |
| Qwen3.5-4B | 9,3 GB | 79,1% | 76,2% | 77,7% | 8,3 |
| Publicacion oficial | 19,5 GB | 84,1% | 85,6% | 84,8% | 4,3 |
| Nemotron-3.5 30B NVFP4 | 21,6 GB | 81,9% | 75,4% | 78,7% | 3,6 |
| Mistral-Small-4 119B FP8 | 120,9 GB | 78,0% | 71,2% | 74,6% | 0,6 |

Rendimiento en un MacBook Air de 16 GB sin ventilador (M5):

| Modelo y runtime | Tamano | Decodificacion (tok/s) |
|---|---:|---:|
| Neutrino-2 con cabezal especulativo | 4,8 GB + 131 MB | 102,1 (80,5 en matematicas, picos de 150) |
| Neutrino-2 con Fermion-KV a 32K | 4,8 GB + 131 MB | 98,9 |
| Neutrino-2 sin cabezal | 4,8 GB | 44,4 |
| Neutrino-2 solo en CPU | 4,8 GB | 17,3 |
| Bonsai 2.5 27B (PrismML Metal) | 6,0 GB | 16,2 |
| LookAtMyQuant v4 (MLX) | 4,7 GB | 19,0 |

En NVIDIA H100: 2.073 tokens por segundo a batch 288 en una sola GPU.

## Requisitos de hardware

- Inferencia minima: 4,80 GB de pesos comprimidos; mas el cabezal especulativo opcional de 131 MB. La RAM efectiva depende de la longitud de contexto.
- Contexto: 131.072 tokens en 6,3 GB de RAM con Fermion-KV en un MacBook Air de 16 GB; con la cache de 4 bits de Fermion-KV, una GPU de 8 GB admite 32K de contexto y una de 16 GB o mas admite los 131K completos.
- Apple silicon: macOS 26 o posterior; 102,1 tok/s sostenidos en M5 de 16 GB, con picos de 150 tok/s.
- NVIDIA: Linux (x86_64 o Arm64) y Windows 10/11, GPU Turing o superior (T4, RTX 20 a 50, A100, L4, H100, Grace Hopper, DGX Spark) con 6 GB o mas de memoria. Desde fermion-research 0.3.38, las tarjetas de 6 GB ejecutan el modelo con parte de los expertos en memoria del sistema y contexto de 16K.
- AMD e Intel: mediante el backend Vulkan.
- CPU: Linux y Windows con `--backend cpu` a 17,3 tok/s.
- Despliegue: runtime oficial `pip install -U fermion-research` y `fermion chat neutrino-2`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Retencion | Licencia |
|---|---|---:|---|---:|---|
| Neutrino-2 | 26,4B | 4,80 GB | 131.072 tokens | 98,8% | fermion-community-license-1.1 |
| Majorana-1 | no disponible | 5,6 GB | no disponible | 98,3% | no disponible |
| Majorana-1S | no disponible | 4,9 GB | no disponible | 96,9% | no disponible |
| Bonsai 2.5 27B | 27B | 6,0 GB | no disponible | 97,4% | no disponible |
| LookAtMyQuant v4 | no disponible | 4,7 GB | no disponible | 93,6% | no disponible |
| Gemma 4 12B QAT | 12B | 7,0 GB | no disponible | no disponible (MMLU-Pro 77,2%) | no disponible |
| Nemotron-3.5 30B NVFP4 | 30B | 21,6 GB | no disponible | no disponible (MMLU-Pro 81,9%) | no disponible |

## Limitaciones y advertencias

- La compresion a menos de 2 bits reduce la precision frente al modelo oficial en tareas exigentes: GPQA-Diamond cae al 92,0% de retencion (78,79% frente a 85,61%) e IFEval al 96,4% (89,65% frente a 92,98%); conviene validar estas tareas antes de sustituir la version oficial en produccion.
- La licencia fermion-community-license-1.1 no se detalla en la informacion disponible; es necesario leer `LICENSE.md` para confirmar las restricciones de uso comercial antes de desplegarlo.
- Los formatos de pesos son propietarios (`.weights`), no safetensors ni GGUF: no se puede desplegar con herramientas estandar como vLLM, llama.cpp u Ollama, sino con el runtime `fermion`.
- En tarjetas de 6 GB, algunas capas mantienen los expertos en memoria del sistema y el contexto se limita a 16K; el modelo completo de 131K requiere 16 GB o mas de VRAM.
- Los resultados de benchmarks proceden de evaluaciones publicadas por el propio autor; los modeloscomparados usan suites de distinto tamano (9, 14, 16 o 7 benchmarks), por lo que las cifras de retencion no son directamente commensurables.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni calidad en los idiomas menos representados (sw, te, th, bn) mas alla de MGSM agregado.
- El rendimiento en CPU (17,3 tok/s) puede resultar insuficiente para aplicaciones interactivas.
- El cabezal especulativo es un artefacto separado (Neutrino-2-Draft) y requiere la coincidencia de checksums SHA-256 verificada por el runtime.

## Enlaces

- Hugging Face: https://huggingface.co/FermionResearch/Neutrino-2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cabezal de decodificacion especulativa: https://huggingface.co/FermionResearch/Neutrino-2-Draft
- Post de lanzamiento: https://www.fermionresearch.com/research/neutrino-2/

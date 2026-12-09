# hstolte/d1-Omni-2B-HTR-SO4

## Resumen

d1-Omni-2B-HTR-SO4 es una cuantizacion derivada del modelo multimodal LiquidAI/d1-Omni-2B, publicada por el usuario hstolte. No se trata de un modelo nuevo, sino de una version comprimida y calibrada del backbone de 2B parametros del modelo original, empaquetada en un formato propietario denominado HTR-XDNA-SO4 (trellis quantization) y disenada especificamente para ejecutarse sin GPU en las NPU AMD XDNA2 presentes en los procesadores Strix Halo. El objetivo declarado es servir de motor de inferencia para la "System One / Jev Decisions API" (`/api/v1/decide`), es decir, tareas de decision y puntuacion de opciones mas que generacion libre de texto.

El checkpoint incluye el backbone cuantizado (`weights_so4.bin`), las torres de vision y audio en BF16 sin cuantizar (`omni_mm.safetensors`), un fichero de calibracion y modulos Python para construir prompts y puntuar decisiones. Se ofrecen dos variantes: `main` con 5.000 bits por peso (1.08 GB de backbone, 2.22 GB totales) y `k3` con 3.000 bits por peso (648 MB de backbone, 1.79 GB totales). La relevancia actual reside en que demuestra una ruta de despliegue multimodal (audio, vision, texto) sobre hardware de consumo con NPU integrada, sin depender de CUDA.

La licencia es la LFM Open License v1.0 heredada del modelo base, lo que condiciona el uso comercial. El modelo base, LiquidAI/d1-Omni-2B, pertenece a la familia LFM3 de Liquid AI y esta orientado a razonamiento de tipo "System One" (respuestas rapidas y directas), con capacidades multimodales de audio y vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia LFM3, base LiquidAI/d1-Omni-2B) con backbone cuantizado en formato trellis HTR-XDNA-SO4 y torres de vision/audio en BF16 |
| Parametros totales | 2B (modelo base d1-Omni-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la calibracion cubre ventanas de 2K, 4K y 8K tokens) |
| Tipos de cuantizacion | HTR-XDNA-SO4-5.00 (5.000 BPW, V=2, rama `main`) y HTR-XDNA-SO4-3.00 (3.000 BPW, V=4, rama `k3`) |
| Idiomas soportados | no disponible (la calibracion incluye un dominio `multilingual_2k`, pero no se enumeran idiomas) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | `weights_so4.bin` (backbone cuantizado) + `omni_mm.safetensors` (torres multimodales BF16) + `calibration.json` |

## Arquitectura y entrenamiento

El modelo base d1-Omni-2B es un transformer multimodal de la familia LFM3 de Liquid AI, con torres separadas para vision y audio que se mantienen en BF16 en esta distribucion. La cuantizacion aplicada es un esquema trellis propietario (HTR-XDNA-SO4) que combina flujo dual BF16 con GPTAQ (`beta=0.5`, `damp=0.01`), rotacion RHT-128 en ambos lados, Block-LDLQ de 16 columnas, `CurveTQ`, un remate QTIP tail-biting (`L=11`, LUT `vldb.4x32` de 16 KiB) y un refit de escalas de fila ponderado por Hessiano en FP32. La verificacion de dequantizacion por losa reporta `max_abs_err < 1e-4`.

El proceso de calibracion v2 utilizo 4.016.128 tokens unicos repartidos en ventanas de 2K, 4K y 8K (proporciones 0.50, 0.28, 0.22), combinando siete dominios reales off-policy (aproximadamente el 80%) con un 19.99% de prompts nativos de decision System One (`Choice`, `Noul`, `Score`, `Read`). No se documenta en la informacion disponible el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la model card de LiquidAI/d1-Omni-2B.

## Capacidades

- Decision y puntuacion de opciones: el checkpoint esta calibrado especificamente para los modos `Choice`, `Noul`, `Score` y `Read` de la Decisions API.
- Procesamiento multimodal: entrada de audio y vision a traves de las torres BF16 incluidas en `omni_mm.safetensors`, con salida de texto.
- Razonamiento de tipo System One: respuestas directas y de baja latencia, orientadas a toma de decisiones mas que a cadenas de pensamiento largas.
- Generacion de codigo: el dominio `code_4k` de la calibracion sugiere cobertura de tareas de programacion, con PPL v2 K5 de 17.81 frente a 17.56 en BF16.
- Manejo de documentos largos: la calibracion incluye `long_doc_8k`, con ventanas de hasta 8K tokens.
- Capacidades multilingues: presentes en la calibracion (`multilingual_2k`), aunque sin enumeracion de idiomas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: el dominio `agentic_4k` de la calibracion apunta a escenarios agenticos, pero no se detalla el mecanismo.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Enrutado y clasificacion de decisiones en produccion: el modelo esta disenado para el endpoint `/api/v1/decide`, de modo que puede puntuar opciones candidatas (`Choice`) o asignar scores (`Score`) en pipelines de seleccion, con una concordancia Top-1 del 95.83% respecto a BF16 en la variante K5.
- Despliegue en portatiles y mini-PC con AMD Strix Halo: al ejecutarse sobre NPU XDNA2 sin GPU, permite integrar inferencia multimodal en equipos de consumo con un consumo energetico bajo y un checkpoint de 2.22 GB (o 1.79 GB en la variante k3).
- Asistentes de voz locales: la torre de audio en BF16 permite transcripcion y comprension de audio en el dispositivo, util para dictado, actas de reunion o interfaces manos libres sin enviar datos a la nube.
- Analisis de documentos con imagen y texto: combinando vision y ventanas de 8K, se puede usar para extraer y decidir sobre informacion de facturas, formularios o capturas.
- Filtrado y moderacion de contenido: la puntuacion rapida de opciones encaja en clasificadores de seguridad o calidad que necesitan baja latencia y ejecucion local.
- Evaluacion de codigo en CI/CD: el dominio `code_4k` con PPL cercana a BF16 permite tareas de puntuacion de parches o respuestas de codigo dentro de pipelines, siempre que se acepte la perdida de fidelidad de la cuantizacion.
- Prototipado de agentes con restricciones de hardware: el dominio `agentic_4k` calibrado facilita experimentar con bucles de decision en entornos sin GPU dedicada.

## Benchmarks y rendimiento

Los datos publicados comparan la fidelidad de la cuantizacion frente al modelo BF16 de referencia, no el rendimiento absoluto del modelo en tareas estandar.

Paridad en slots de decision (72 prompts disjuntos `Choice`/`Noul`/`Score`):

| Variante | KL de opciones vs BF16 | KL de slot full-vocab | Concordancia Top-1 exacta |
|---|---:|---:|---:|
| v1 SO4-3.00 (sin calibrar) | 0.046703 | 0.155365 | 84.72% (61/72) |
| v2 SO4-3.00 (`k3`) | 0.011688 | 0.021711 | 91.67% (66/72) |
| v2 SO4-5.00 (`main`) | 0.000867 | 0.002287 | 95.83% (69/72) |

KL FP64 sobre vocabulario de 128.000 tokens y perplejidad por dominio:

| Dominio | BF16 PPL | v2 K3 PPL | v2 K5 PPL | v2 K3 Top-1 | v2 K5 Top-1 |
|---|---:|---:|---:|---:|---:|
| `reasoning_2k` | 2.4762 | 2.5824 | 2.4802 | 92.55% | 98.01% |
| `code_4k` | 17.5637 | 19.9536 | 17.8148 | 86.77% | 95.86% |
| `long_doc_8k` | 41.4621 | 49.7859 | 41.5871 | 82.44% | 94.60% |
| `factual_2k` | 46.3247 | 52.9660 | 46.7979 | 81.91% | 94.64% |
| `multilingual_2k` | 341.4585 | 456.7897 | 341.5243 | 71.12% | 91.40% |
| `agentic_4k` | 90.7565 | 108.4407 | 93.4469 | 82.13% | 94.13% |
| 6DOM_OVERALL | 37.0555 | 43.4525 | 37.4179 | 82.82% | 94.77% |
| `wikitext2_16x2048` | 71.6974 | 93.8550 | 73.5926 | 78.45% | 93.85% |
| `wikitext2_64x4096` | 56.7042 | 75.9900 | 57.6970 | 79.13% | 94.19% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU AMD XDNA2 integrada en procesadores Strix Halo; el modelo se ejecuta sin GPU (zero-GPU).
- VRAM: no aplica en el escenario objetivo; en GPU, el checkpoint total de 2.22 GB (K5) o 1.79 GB (K3) cabe en cualquier GPU consumer con 4 GB o mas de memoria, aunque el runtime oficial no es CUDA.
- GPU recomendadas: no disponible para el formato HTR-XDNA; el runtime `htr-xdna-server` esta pensado para NPU.
- Cabe en GPU consumer: si, por tamano (2.22 GB), pero la ruta de ejecucion documentada es la NPU XDNA2.
- Opciones de despliegue: `HawgAuto/htr-xdna-server` con `openai_server.py` (interfaz compatible con OpenAI, `--kv-dtype int8`, puerto configurable). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-Omni-2B-HTR-SO4 (este) | 2B | no disponible (calibrado hasta 8K) | HTR-XDNA-SO4, NPU XDNA2 | LFM Open License v1.0 | Hugging Face, 36 descargas |
| LiquidAI/d1-Omni-2B (base) | 2B | no disponible | BF16, GPU convencional | LFM Open License v1.0 | Hugging Face |
| hstolte/LFM3-Omni-2B-HTR-SO4 | 2B | no disponible | HTR-XDNA-SO4, NPU XDNA2 | LFM Open License v1.0 | Hugging Face |
| hstolte/LFM3-1.7B-HTR-SO4 | 1.7B | no disponible | HTR-XDNA-SO4, NPU XDNA2 | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de rendimiento estandar que permitan comparar directamente con alternativas de otros fabricantes en la misma categoria.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda todas las limitaciones del modelo base y anade perdida de fidelidad medible (KL de 0.00694 en la variante K5 y 0.08215 en K3 sobre el conjunto de seis dominios).
- La variante K3 degrada notablemente el rendimiento en `multilingual_2k` (PPL 456.79 frente a 341.46 en BF16) y en `long_doc_8k` (49.79 frente a 41.46), por lo que no es recomendable para esos dominios en produccion.
- Dependencia fuerte de hardware: el formato HTR-XDNA-SO4 y el runtime estan atados a NPU AMD XDNA2 (Strix Halo); no hay soporte documentado para CUDA, ROCm generico ni CPU.
- El modelo esta calibrado para tareas de decision (`Choice`, `Noul`, `Score`, `Read`); su uso como generador de texto libre no esta validado en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la model card; debe evaluarse en el dominio concreto antes de desplegar.
- Sesgos conocidos: no documentados.
- Idiomas: no se enumeran; la calibracion multilingue muestra la mayor degradacion relativa entre dominios.
- Licencia LFM Open License v1.0: impone condiciones al uso comercial; es necesario revisar el fichero LICENSE antes de integrar en producto.
- Comunidad muy reducida (36 descargas, 0 likes) y publicacion reciente; no hay validacion independiente de los resultados reportados.
- El repositorio incluye codigo Python personalizado (`custom_code`), lo que exige auditar el codigo antes de ejecutarlo en entornos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hstolte/d1-Omni-2B-HTR-SO4
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Runtime y servidor Decisions API: https://github.com/HawgAuto/htr-xdna-server
- Cuantizador y especificacion del codec: https://github.com/HawgAuto/HTR
- Especificacion XDNA_SO4: https://github.com/HawgAuto/HTR/blob/main/docs/XDNA_SO4.md
- Checkpoint hermano LFM3-Omni-2B: https://huggingface.co/hstolte/LFM3-Omni-2B-HTR-SO4
- Checkpoint hermano LFM3-1.7B: https://huggingface.co/hstolte/LFM3-1.7B-HTR-SO4
- Checkpoint hermano Qwen4-35B-A3B: https://huggingface.co/hstolte/Qwen4-35B-A3B-HTR-SO4

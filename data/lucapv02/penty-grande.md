# lucapv02/penty-grande

## Resumen
Penty Grande es el componente de mayor tamano del sistema Penty-LLM, desarrollado por lucapv02 (Quantum Agents, Luca Eliseo Pavesi), un proyecto de modelo italiano entrenado desde cero y complementado en tiempo de ejecucion con modelos open source. Segun la model card, Penty Grande tiene aproximadamente 412 mil millones de parametros y se presenta como un "orizzonte dichiarato" (horizonte declarado), no como un objetivo operativo: su configuracion existe en el repositorio, pero el modelo no ha sido entrenado. No hay checkpoint publicado de este componente.

El sistema Penty-LLM incluye otros dos modelos propios de menor tamano: Penty Piccolo (33.694.208 parametros, byte-level, vocabulario de 256 bytes) y Penty Medio (402.965.504 parametros, misma arquitectura), ambos con arquitectura decoder estilo Llama (RMSNorm, RoPE, SwiGLU, embedding compartido). Penty Grande se encuadra como la evolucion escalada de esa arquitectura.

Su relevancia actual es limitada: el repositorio (11,7 GB) recibe 0 descargas y 0 likes, y el propio autor indica que el sistema no se ofrece a clientes todavia. La ficha describe el modelo tal como se documenta, dejando claro que no hay pesos entrenados ni benchmarks para este componente.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (RMSNorm, RoPE, SwiGLU, embedding compartido); byte-level |
| Parametros totales | ~412 mil millones (segun model card; sin checkpoint entrenado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card senala que el contexto efectivo de los modelos byte-level es breve) |
| Tipos de cuantizacion | No disponible para Penty Grande; cuantizaciones Q4_0 y Q4_K_M aplican a los modelos "musculo" de terceros del sistema |
| Idiomas soportados | Italiano (it) |
| Licencia | Todos los derechos reservados ("tutti-i-diritti-riservati", licencia other) |
| Formato de pesos | No disponible: solo se describe configuracion (no pesos entrenados). Otros componentes usan GGUF y .pt/.bin |

## Arquitectura y entrenamiento
Penty Grande comparte la arquitectura de Penty Piccolo y Penty Medio: un decoder estilo Llama con RMSNorm, RoPE, SwiGLU y embedding compartido, con tokenizacion byte-level de vocabulario de 256 tokens. En el sistema completo los "musculos" de terceros (Gemma 4 E2B-it, Qwen3-1.7B, DeepSeek-R1-Distill-Qwen-7B) se cargan en tiempo de ejecucion y no se redistribuyen en el repositorio.

Segun la model card, Penty Grande no ha sido entrenado: se describe como horizonte declarado y su configuracion reside en `configurazioni/grande/`. En el sistema, la regla de entrenamiento indicada es que ningun output de modelos de IA entra en los datos de entrenamiento: solo dominio publico, CC0 aprobado y frases ensenadas por el autor, con registro de procedencia y hash SHA-256. El corpus declarado ("Corpus v1.2") alcanza 3.135 textos y 575.158.854 bytes (825 textos de Gutenberg, 2.277 obras de Wikisource de dominio publico y 33 textos de la cohorte 1956). No se documentan datos de entrenamiento especificos para Penty Grande.

## Capacidades
- Penty Grande no dispone de checkpoint entrenado; no se documentan capacidades operativas verificadas para este modelo.
- El sistema Penty-LLM en su conjunto (con Penty Piccolo/Medio y musculos de terceros) ofrece generacion de texto en italiano, vision y audio (Gemma 4 E2B-it con mmproj), razonamiento largo (DeepSeek-R1-Distill-Qwen-7B) y clasificacion de seguridad (Qwen3Guard-Gen-0.6B).
- Recuperacion de citas exactas sobre una biblioteca de dominio publico mediante BM25 (165 textos y 6.853 pasajes disponibles en la sede Quantum Agents; el corpus v1 completo tiene 825 textos y 319.447 pasajes).
- Soporte multilingue a nivel de sistema: 119 idiomas en la capa Safeguard; el modelo propio es solo italiano.
- No se documenta soporte de tool calling, function calling ni uso de agentes multi-paso para el modelo.

## Casos de uso
- Prototipado de investigacion en arquitecturas escaladas: la configuracion de ~412 mil millones puede servir como referencia para estudios de escalado, aunque no existe checkpoint entrenado que permita evaluarla.
- Reproduccion de la arquitectura byte-level: el codigo en `codice/` (modelo, entrenamiento reanudable por bloques, router de musculos, safeguard, retrieval) permite a investigadores reimplementar la pila y probar variantes de tamano.
- Documentacion de trazabilidad de datos: el registro de corpus con SHA-256 y base juridica por obra es aplicable a pipelines de curación de datos de dominio publico.
- Evaluacion de sesgos de corpus historico: el sesgo declarado (italiano literario de autores fallecidos antes de 1956) sirve como caso de estudio para medir el impacto de fuentes historicas en tareas de generacion.
- Sistema de consulta de clasicos con cita exacta: la Biblioteca BM25 (con retrieval semantico preparado sobre embeddings y reranker Apache 2.0) encaja en casos donde la cita verificable es requisito.
- Ejecucion local en CPU: el sistema completo se ha probado localmente en CPU (Gemma 4 E2B-it Q4_0 a 4,01 tokens/s; DeepSeek-R1-Distill-Qwen-7B Q4_K_M a ~1,66 tokens/s), util para entornos sin GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones equivalentes para Penty Grande. Los unicos datos de rendimiento declarados corresponden a los musculos de terceros en CPU: 4,01 tokens/s (Gemma 4 E2B-it, Q4_0, llama.cpp) y ~1,66 tokens/s (DeepSeek-R1-Distill-Qwen-7B, Q4_K_M).

## Requisitos de hardware
- VRAM estimada para Penty Grande en inferencia: no disponible; con ~412 mil millones de parametros en BF16 se situaria en varioscientos de GB, muy fuera de GPU de consumo, pero no hay datos oficiales al no existir checkpoint.
- GPU recomendadas: no disponible para Penty Grande. El resto del sistema se ha ejecutado en CPU; los entrenamientos de Piccolo y Medio se describen como "ora GPU" (una hora de GPU por sesion) en GPU gratuita.
- GPU de consumo: Penty Grande no cabe en GPU de consumo. Penty Piccolo (33,7 M) y Penty Medio (403 M) si son compatibles con GPU consumer; los musculos Q4_0 y Q4_K_M se documentan en CPU mediante llama.cpp.
- Opciones de despliegue: no disponibles para Penty Grande. Para el resto del sistema se mencionan llama.cpp (GGUF en los musculos) y codigo propio en `codice/`.
- Latencia y throughput: no disponibles para Penty Grande. El autor declara que el musculo profundo tarda ~8-10 minutos por respuesta completa en CPU y que solo cabe un musculo pesado en memoria a la vez.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Penty Grande (lucapv02) | ~412 mil millones | No disponible | Sin benchmarks; no entrenado | Todos los derechos reservados | Solo configuracion |
| Penty Medio (lucapv02) | 402.965.504 | No disponible | Perdida 1,5423 en paso 3.128 | Todos los derechos reservados | Checkpoint ligeros (.pt/.bin) |
| Penty Piccolo (lucapv02) | 33.694.208 | No disponible | Perdida 1,2149 en paso 19.030 | Todos los derechos reservados | Pesos en el repo (11,7 GB) |
| DeepSeek-R1-Distill-Qwen-7B (musculo del sistema) | ~7 mil millones | No disponible | ~1,66 tokens/s en CPU | MIT (base Qwen2.5 Apache 2.0) | GGUF publico |
| Gemma 4 E2B-it (musculo del sistema) | No disponible | No disponible | 4,01 tokens/s en CPU | Apache 2.0 | GGUF publico |

La comparativa mas justa es con los otros componentes del propio Penty-LLM: Penty Grande no tiene checkpoint, mientras que Piccolo y Medio si disponen de pesos entrenados y de perdidas declaradas. Sobre alternativas externas de ~400 mil millones de parametros no hay datos en la informacion disponible.

## Limitaciones y advertencias
- Penty Grande no ha sido entrenado: no es utilizable para inferencia y no existe checkpoint publicado.
- Sesgo del corpus: italiano literario historico de autores fallecidos antes de 1956; lengua, valores, roles de genero y vision del mundo corresponden a siglos pasados, con escaso italiano contemporaneo, tecnico y hablado. El autor lo declara como eleccion, no como neutralidad.
- Riesgo de alucinacion: los modelos propios (Piccolo/Medio) inventan palabras y hechos; los musculos de terceros pueden equivocarse con seguridad. Solo las citas de la Biblioteca son texto exacto con procedencia verificable.
- Limitaciones tecnicas: tokenizacion byte-level con contexto efectivo breve; CPU lenta; un solo musculo pesado en memoria a la vez; DeepSeek-R1-Distill-Qwen-7B tarda ~8-10 minutos en CPU.
- Licencia: todos los derechos reservados para los pesos y el codigo de Penty (Luca Eliseo Pavesi / Quantum Agents); no se permite uso comercial sin autorizacion expresa.
- Los pesos de los musculos de terceros no se redistribuyen en el repositorio y dependen de sus licencias (Apache 2.0, MIT) en `licenze/`.
- Estado del proyecto: el sistema no se ofrece a clientes todavia; la capa Safeguard opera en modo observacion (registra, no bloquea) y aun no se han decidido umbrales ni conformidad.
- El repositorio no registra descargas ni likes y la documentacion advierte de que la originalidad y el registro de datos son verificables mediante hash, pero no hay evaluacion externa independiente.

## Enlaces
- Hugging Face: https://huggingface.co/lucapv02/penty-grande
- DOI (revision actual): https://doi.org/10.57967/hf/13019
- DOI de la version del 2026-12-31 (en la badge de la model card): https://doi.org/10.57967/hf/12969 (la model card muestra 12969 en el badge y 12919/13019 en los metadatos; ambas referencias figuran en la informacion disponible)
- Repositorio del proyecto (componentes en `codice/`, `notebook/`, `corpus/`, `licenze/`, `configurazioni/grande/`): https://huggingface.co/lucapv02/penty-grande/tree/main

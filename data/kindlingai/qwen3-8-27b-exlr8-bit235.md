# kindlingai/qwen3.8-27b-exlr8-bit235

## Resumen

Qwen3.8-27B exlr8 (`bit235`) es una cuantización mixta de tipo trellis del modelo Qwen/Qwen3.8-27B, publicada por KindlingAI (kindlingai) con créditos a Albert Lee / BertholomusAI. El objetivo es hacer viable un modelo denso de 27.000 millones de parámetros con contexto completo de 262.144 tokens en Macs Apple Silicon con 24 GB de memoria unificada, usando una cuantización `exlr8-v4` PMCGX que promedia 2,350 bits por peso (bpw) en las 400 capas lineales densas.

El paquete incluye los pesos densos cuantizados (7,33 GB), vocabulario y cabeza de salida (5,09 GB), un drafter MTP nativo de una capa (0,85 GB) para decodificación especulativa sin pérdida, y la torre de visión ViT BF16 de 27 capas (0,94 GB). La descarga total es de 14,21 GB con visión y 13,27 GB en modo solo texto.

La relevancia de esta ficha radica en que demuestra una receta concreta de cuantización extrema combinada con decodificación especulativa y caché KV en FP8 para servir un modelo multimodal de 27B con 262K de contexto en hardware de consumo, con métricas de calidad frente a BF16 publicadas (KLD 0,1216, perplejidad 5,7219, acuerdo top-1 del 83,51 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B) con torre de visión ViT de 27 capas y drafter MTP de 1 capa; cuantización trellis `exlr8-v4` PMCGX |
| Parametros totales | 27B (modelo base); pesos cuantizados a 2,350 bpw promedio en 400 capas lineales densas |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Trellis mixta `K2`/`K3` (`bit235`: 165/400 matrices a K3, 235/400 a K2); cabeza `lm_head` en BF16 repackada a `int4_g32` en Metal; caché KV en FP8 |
| Idiomas soportados | No disponible (la model card no detalla el listado; el modelo base Qwen3.8-27B es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards `dense/exlr8-dense-000..063.safetensors`, `exlr8-vocab.safetensors`, `exlr8-extra-mtp.safetensors`, `exlr8-extra-vision.safetensors`) + manifiesto JSON y hashes SHA256 |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen3.8-27B denso, no un reentrenamiento: no se aportan datos sobre el corpus de entrenamiento original ni sobre fases de RLHF/DPO. La contribución técnica está en la cuantización `exlr8-v4` PMCGX, que asigna `K2` o `K3` a cada una de las 400 matrices lineales densas según la relación `(herr_k2 - herr_k3) / bytes`, es decir, priorizando precisión donde el error de cuantización a K2 es mayor por byte consumido. Los shards densos están alineados a 64 KiB y el `embed_tokens` no está atado a la cabeza de salida (untied), servido desde el `PleStore` del host.

Sobre el modelo base se añaden dos componentes: un drafter MTP (multi-token prediction) nativo de una capa que comparte la `lm_head` del modelo objetivo mediante un prefijo adaptativo `DraftVocab`, y la torre de visión nativa de Qwen3.5 (ViT BF16 de 27 capas con merger espacial 2×2). La decodificación especulativa MTP-7 es sin pérdida: la model card reporta paridad greedy del 100 % token a token frente a la ejecución sin MTP. El motor de inferencia es `tesserax` (KindlingAI Tessera), que exige la versión v0.4.16 o superior para cargar la torre de visión.

## Capacidades

- Generación de texto en prosa, código (Python), matemáticas y JSON estructurado, con modos directo y de razonamiento (thinking).
- Decodificación especulativa nativa MTP-7 con paridad exacta respecto a la generación sin drafter.
- Visión multimodal: localización espacial, OCR de gráficos y razonamiento sobre múltiples imágenes, mediante la torre ViT Qwen3.5 y M-RoPE 3D.
- Soporte de contexto largo de hasta 262.144 tokens con caché KV paginada en FP8.
- Servicio concurrente con 4 slots y hasta 512 filas de batch (`--max-batch-rows 512`).
- Capacidades multilingües heredadas del modelo base (la model card no detalla el listado de idiomas; se reporta throughput específico para CJK).
- Integración con la API de chat multimodal de OpenAI (`image_url`) a través de `tesserax`.

## Casos de uso

- Asistente de código local en Mac: el modelo alcanza 15,27–18,74 tok/s en Python, entre 3,0× y más rápido que sin MTP, lo que permite autocompletado y generación de funciones en un portátil o mini de 24 GB sin GPU dedicada.
- Análisis de documentos largos: con 262.144 tokens de contexto se pueden procesar contratos, informes o bases de código completas en una sola pasada, manteniendo el contexto íntegro gracias a la caché KV en FP8.
- Extracción de datos estructurados: la generación de JSON estructurado a 18,62 tok/s lo hace adecuado para pipelines de parsing de facturas, currículos o tickets hacia esquemas definidos.
- Razonamiento matemático asistido: 16,53 tok/s en tareas de matemáticas y suite de QA en modo thinking con 10/10 de acierto, útil para tutoría o verificación de cálculos paso a paso.
- Procesamiento multimodal de capturas y gráficos: la torre de visión permite OCR de gráficos y localización espacial exacta, aplicable a digitalización de tablas, revisión de dashboards o accesibilidad de imágenes.
- Servicio multiusuario en un solo equipo: con 4 slots concurrentes y 21,63–24,34 tok/s agregados en cargas mixtas, puede atender a un pequeño equipo de desarrollo o investigación desde una única máquina de 24 GB.
- Prototipado de agentes con tool calling: el formato de chat de Qwen y el soporte de contexto largo permiten encadenar llamadas a herramientas y razonamiento multi-paso en local antes de desplegar en infraestructura mayor.

## Benchmarks y rendimiento

Calidad frente a BF16 (datos de la model card):

| Métrica | `bit235` + cabeza `int4_g32` |
|---|---:|
| KLD vs BF16 | 0,1216 |
| Perplejidad | 5,7219 |
| Acuerdo top-1 | 83,51 % |
| Suite QA directa / thinking | 9/10 directa, 10/10 thinking |
| Paridad greedy MTP vs sin MTP | 100 % de coincidencia exacta token a token |

Throughput en Apple M4 Mac mini de 24 GB (contexto 262.144, 4 slots, MTP-7 adaptativo):

| Carga | Rendimiento |
|---|---:|
| Prosa en solitario (4 categorías) | 10,36–12,17 tok/s |
| CJK en solitario | 11,91 tok/s |
| Código Python en solitario | 15,27–18,74 tok/s (3,0× vs sin MTP) |
| Matemáticas en solitario | 16,53 tok/s |
| JSON estructurado en solitario | 18,62 tok/s |
| QA thinking (mediana) | 12,69 tok/s (rango 10,74–15,15) |
| Prosa concurrente N=1/2/3/4 | 10,73 / 16,23 / 20,46 / 21,63 tok/s |
| Mixta concurrente N=2/3/4 | 18,24 / 23,67 / 24,34 tok/s |

Memoria: 12 GB en uso con visión y 10 GB en modo texto, sin OOM. Verificación estática de `tesserax size` con 262K de contexto y 4 slots: 18,92 GB frente a 19,07 GB disponibles (`fits: true`).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Objetivo: Macs Apple Silicon con 24 GB de memoria unificada (`iogpu.wired_limit_mb=0`, working set Metal de 17,76 GiB). El caso medido es un Mac mini M4 de 24 GB.
- VRAM/memoria estimada: 12 GB en uso con visión y 10 GB en modo texto; el paquete completo ocupa 14,21 GB en disco.
- GPU recomendadas: Apple Silicon de 24 GB o superior (M4 y familia). No hay datos de despliegue en GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en Apple Silicon de 24 GB; no se reporta soporte para GPUs de consumo NVIDIA.
- Opciones de despliegue: `tesserax` v0.4.16 o superior (motor Tessera). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,36–18,74 tok/s en solitario según carga y 21,63–24,34 tok/s agregados con 4 slots concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B exlr8 `bit235` (este) | 27B densos, 2,350 bpw | 262.144 | Apache 2.0 | Hugging Face, motor `tesserax` | Cuantización para Apple Silicon de 24 GB con visión y MTP |
| Qwen/Qwen3.8-27B (BF16) | 27B densos | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base sin cuantizar; requiere más memoria que 24 GB |
| Alternativas de 27B cuantizadas para Apple Silicon | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Dependencia de un motor específico: requiere `tesserax` v0.4.16 o superior; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- La descarga integrada del Hub (`--model hf:...`) omite los ficheros de la torre de visión en v0.4.16; es necesario usar `hf download` para obtener la funcionalidad multimodal.
- La cuantización a 2,350 bpw introduce degradación medible: KLD de 0,1216, perplejidad de 5,7219 y acuerdo top-1 del 83,51 % frente a BF16. No es equivalente al modelo original en precisión.
- Riesgo de alucinación inherente al modelo base; no se aportan evaluaciones específicas de sesgo ni de robustez.
- La model card no detalla el listado de idiomas soportados ni evaluaciones por idioma; solo se reporta throughput en CJK.
- El rendimiento está medido exclusivamente en Apple Silicon; no hay datos de latencia o throughput en GPUs NVIDIA o AMD.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.8-27B y de las dependencias del motor `tesserax`.
- El modelo fue creado y actualizado el 30 de noviembre de 2026; conviene comprobar si existen revisiones posteriores del manifiesto o del motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/qwen3.8-27b-exlr8-bit235
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor Tessera (KindlingAI): https://github.com/kindlingai/tessera
- Pull request de soporte de visión: https://github.com/kindlingai/tessera/pull/1377

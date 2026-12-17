# hanyuec8/violet-translate-model

## Resumen

Violet-translate-model es un repositorio de modelos GGUF cuantizados en Q4_0, publicados por el usuario hanyuec8, orientados a la traduccion de manga japones a coreano en la aplicacion `violet.ai` (Violet Lite / translation_lab_v2). El repositorio agrupa dos tiers: un Tier 1 basado en `tencent/HY-MT1.5-1.8B` con vocabulario podado a 49.152 tokens (1,64B parametros reales, 909,1 MiB en disco) y un Tier 2 basado en `Qwen/Qwen3-0.6B` con vocabulario podado a 32.768 tokens (0,47B parametros reales, 263,9 MiB), afinado con SFT y DPO sobre pares japones-coreano.

Su relevancia practica reside en el enfoque: modelos muy pequenos, con vocabulario reducido y cuantizacion Q4_0, disenados para ejecucion en dispositivo (movil), con mediciones reales de latencia y consumo de memoria en un Galaxy S25 usando la NPU. Es un caso de estudio util para quien necesite traduccion especializada de bajo coste en lugar de un LLM generalista grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base `tencent/HY-MT1.5-1.8B` en Tier 1; `Qwen/Qwen3-0.6B` en Tier 2), con vocabulario podado |
| Parametros totales | Tier 1: 1.644.308.480 (1,64B). Tier 2: 474.021.888 (0,47B) |
| Parametros activos | No disponible (no se indica que sean MoE) |
| Longitud de contexto | No disponible (el Tier 2 se etiqueta como `32k`, sin detalle de contexto efectivo) |
| Tipos de cuantizacion | Q4_0 (GGUF) |
| Idiomas soportados | ja, ko, en, zh (la tarea principal es ja a ko) |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 1,5 GB |
| Vocabulario | Tier 1: 49.152 tokens. Tier 2: 32.768 tokens |

## Arquitectura y entrenamiento

Ambos tiers parten de modelos base publicos de arquitectura transformer decoder-only, a los que se ha aplicado una poda de vocabulario (de ahi la reduccion de parametros reales frente al modelo original) y una cuantizacion Q4_0 para GGUF. El Tier 1 se describe como base preentrenada con vocabulario podado, sin detalle adicional de entrenamiento.

El Tier 2 es el mas documentado: parte de Qwen3-0.6B, se poda el vocabulario a 32.768 tokens y se somete a un SFT con 274.000 ejemplos (version `v3`) seguido de DPO on-policy con 8.000 ejemplos. El conjunto de datos se genero con profesores `Qwen/Qwen3-32B-AWQ` y `qwen/qwen3.8-27b`, produciendo 280.823 pares unicos, orientados a la traduccion de dialogos de manga japones-coreano. No se detallan hiperparametros, duracion de entrenamiento ni composicion exacta del dataset.

## Capacidades

- Traduccion de texto japones a coreano, con salida que respeta un formato estricto de burbuja (`1|`), con un 100 % de cumplimiento en el holdout evaluado.
- Traduccion multilingue limitada a los idiomas declarados: ja, ko, en, zh.
- Generacion de texto conversacional (etiqueta `conversational` en el Hub), aunque el ajuste esta orientado a traduccion.
- Ejecucion en dispositivo con aceleracion por NPU (HTP, 28/28 capas) y modo solo CPU.
- Salida en streaming por burbuja, con metrica de primer token/burbuja.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de manga en aplicacion movil: el Tier 2 (263,9 MiB) cabe en memoria de un telefono y procesa una pagina de 20 paneles en 25,35 s con NPU, lo que permite traducir capitulos completos en local sin conexion.
- Traduccion por burbuja con streaming: la latencia media de 598,7 ms por burbuja en NPU permite mostrar traducciones progresivas mientras el usuario lee, con un primer resultado en 663,2 ms.
- Aplicaciones de lectura sin conexion: al ejecutarse con llama.cpp y pesos Q4_0, no requiere servidor ni API externa, util para lectores de manga offline.
- Traduccion de dialogos en juegos o visual novels japonesas: el ajuste sobre pares ja-ko de dialogo encaja con lineas cortas y contexto conversacional.
- Prototipado de pipelines de traduccion especializada: el Tier 1 (1,64B) sirve como base para fine-tuning adicional con vocabulario reducido y menor huella de memoria.
- Evaluacion de cuantizacion y despliegue en edge: el repositorio incluye manifiestos (`model_manifest.json`) y metricas de RAM/RSS que facilitan reproducir el despliegue en Android con NPU.
- Traduccion asistida en entornos con recursos limitados: el modo solo CPU mantiene 84,9 caracteres por segundo con 751 MB de RAM media, viable en dispositivos sin NPU.

## Benchmarks y rendimiento

Holdout offline (`manga_holdout.jsonl`, 391 lineas) para el Tier 2 (`qwen3-0.47b-jako-32k-v3-dpo-q4_0`):

| Metrica | Valor |
|---|---|
| chrF++ (word_order=2) | 27,15 (frente a baseline Stage 2: 19,31; v2: 25,04) |
| Cumplimiento de formato (`1\|`) | 391 / 391 (100 %) |
| Profesores | Qwen3-32B-AWQ y qwen3.8-27b (280.823 pares unicos) |

Benchmark en dispositivo real (20 paginas de manga, Galaxy S25 / SM_S931N, 111/112 burbujas):

| Metrica | NPU (HTP, 28/28 capas) | Solo CPU |
|---|---|---|
| Espera percibida media / total 20 paginas | 1.267,3 ms / 25,35 s | 1.691,2 ms / 33,82 s |
| Latencia de traduccion media | 598,7 ms | 1.172,4 ms |
| Primera burbuja (streaming medio) | 663,2 ms | 1.030,4 ms |
| Velocidad de generacion | 135,0 c/s | 84,9 c/s |
| Uso de CPU | 35,7 % (2,86 / 8 nucleos) | 59,0 % (4,72 / 8 nucleos) |
| RAM media / maxima | 414 MB / 641 MB | 751 MB / 928 MB |
| RSS media / maxima | 596 MB / 889 MB | 1.191 MB / 1.424 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Tier 1 (1,64B, Q4_0, 909,1 MiB): inferencia viable en GPU consumer de 8 GB o menos; en CPU requiere aproximadamente 1 GB de RAM mas overhead. No se proporcionan mediciones de latencia para este tier.
- Tier 2 (0,47B, Q4_0, 263,9 MiB): cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y en moviles; medido en Galaxy S25 con 414 MB de RAM media en NPU y 751 MB en CPU.
- Aceleracion: la NPU HTP del Snapdragon del Galaxy S25 ejecuta las 28/28 capas, reduciendo la latencia media de traduccion de 1.172,4 ms a 598,7 ms.
- Despliegue: llama.cpp (formato GGUF nativo, etiqueta `llama.cpp`), integrable en Ollama o servidores compatibles con endpoints; no se documenta soporte de vLLM ni TGI.
- Throughput: 135,0 c/s en NPU y 84,9 c/s en CPU para el Tier 2 en el dispositivo medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| violet-translate-model Tier 2 | 0,47B (Q4_0) | No disponible | Traduccion ja-ko de manga en dispositivo | No disponible | GGUF en Hugging Face |
| Qwen3-0.6B (base) | 0,6B | No disponible en esta ficha | LLM generalista multilingue | Apache 2.0 (segun el autor) | Hugging Face |
| tencent/HY-MT1.5-1.8B (base Tier 1) | 1,8B | No disponible en esta ficha | Traduccion automatica | No disponible | Hugging Face |

La ventaja del modelo frente a sus bases es la reduccion de vocabulario y la cuantizacion Q4_0, que disminuyen el tamano a 263,9 MiB (Tier 2) y 909,1 MiB (Tier 1) y permiten ejecucion movil; el coste es una especializacion fuerte en ja-ko que limita su uso generalista.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste se centra en traduccion ja-ko de dialogos de manga; el rendimiento fuera de ese dominio no esta evaluado.
- Licencia no disponible: no se indica licencia en el Hub ni en la model card, lo que impide confirmar si el uso comercial esta permitido; conviene verificar antes de integrarlo en produccion.
- Herencia de licencias: al derivar de Qwen3-0.6B y HY-MT1.5-1.8B, las condiciones de los modelos base pueden aplicar y no se detallan.
- Riesgo de alucinacion en traduccion: no se reportan metricas de fidelidad semantica mas alla de chrF++ (27,15), que es una metrica de solapamiento de caracteres y no garantiza correccion de contenido.
- Cobertura de idiomas declarada (ja, ko, en, zh) sin evaluacion por idioma; el uso fuera de ja-ko no esta validado.
- Contexto efectivo no documentado: la etiqueta `32k` del Tier 2 no aclara si es longitud de entrenamiento o ventana real de inferencia.
- Datos de entrenamiento generados por profesores LLM: pueden introducir sesgos y errores sistematicos heredados de los modelos profesores.
- Metricas de dispositivo limitadas a un unico terminal (Galaxy S25); el rendimiento en otros SoC o sin NPU puede diferir.
- Sin soporte documentado de tool calling, agentes ni vision, lo que restringe su uso a tareas de traduccion y generacion de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hanyuec8/violet-translate-model
- Tier 1 (GGUF): https://huggingface.co/hanyuec8/violet-translate-model/blob/main/tier1/hy-mt1.5-1.6b-cjk-en-base-q4_0.gguf
- Tier 2 (GGUF): https://huggingface.co/hanyuec8/violet-translate-model/blob/main/tier2/qwen3-0.47b-jako-32k-q4_0.gguf
- Manifiesto Tier 1: https://huggingface.co/hanyuec8/violet-translate-model/blob/main/tier1/model_manifest.json
- Manifiesto Tier 2: https://huggingface.co/hanyuec8/violet-translate-model/blob/main/tier2/model_manifest.json
- Modelo base Tier 1: https://huggingface.co/tencent/HY-MT1.5-1.8B
- Modelo base Tier 2: https://huggingface.co/Qwen/Qwen3-0.6B

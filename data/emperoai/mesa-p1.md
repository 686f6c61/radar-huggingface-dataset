# EmperoAI/mesa-p1

## Resumen

Mesa-P1 (Preview 1) es un modelo de decisión de tipo "System-1" desarrollado por EmperoAI, disenado especificamente para tareas de limpieza de datos de preentrenamiento, saneamiento de corpus, curacion de trayectorias de RL, deteccion de reward-hacking y observabilidad de trazas de agentes. A diferencia de los modelos generativos tradicionales, Mesa-P1 no decodifica texto de forma autorregresiva: en un unico pase forward lee un documento, log o trayectoria de agente junto con un esquema arbitrario de preguntas tipadas (flags si/no, enrutamiento por eleccion y rubricas de puntuacion) y emite probabilidades calibradas para cada opcion de cada pregunta de forma simultanea.

El modelo se inicializa a partir de `yandex/AliceAI-Foundation-80B-A3B-Base` y se exporta con pesos fusionados, sin dependencia externa del backbone. Cuenta con aproximadamente 80 mil millones de parametros totales y unos 3 mil millones activos gracias a su arquitectura MoE con 512 expertos enrutados (Top-10) mas un experto compartido. Su ventana de contexto nativa alcanza los 262.144 tokens, lo que le permite procesar repositorios completos, trayectorias largas de agentes y documentos extensos en una sola pasada.

La relevancia de Mesa-P1 radica en su enfoque de inferencia sin decodificacion: elimina el coste de generar JSON y parsearlo, ofreciendo latencias de decenas de milisegundos por documento y un throughput de millones de documentos al dia por GPU. Esto lo posiciona como una alternativa practica a los "LLM judges" de frontera para pipelines de datos a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con 48 capas: 36 de atencion lineal KDA + 12 de atencion completa con compuertas (Gated Full-Attention); MoE con 512 expertos enrutados Top-10 + 1 experto compartido; Block AttnRes; cabeza `JointSchemaHead` equivariante a permutaciones |
| Parametros totales | 79.417.927.300 (~79,4 B) |
| Parametros activos | ~3 B (MoE Top-10 + 1 experto compartido) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 (AITER FP8); no se documentan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | No disponible |
| Licencia | empero-research-license-1.0 |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

Mesa-P1 emplea un backbone `MesaDecisionModel` independiente de 48 capas que combina 36 capas de atencion lineal KDA con 12 capas de atencion completa con compuertas, mas un mecanismo Block AttnRes. La capa MoE contiene 512 expertos enrutados con activacion Top-10 y un experto compartido, lo que resulta en aproximadamente 3 mil millones de parametros activos sobre un total de casi 80 mil millones. Los pesos se inicializan desde `yandex/AliceAI-Foundation-80B-A3B-Base` y se exportan fusionados, eliminando dependencias del backbone original.

La innovacion central es el esquema de lectura `[STATE] + [SCHEMA]` en un unico prefill: las 48 capas atienden conjuntamente sobre el estado de entrada y el esquema de preguntas tipadas, alimentando una cabeza `JointSchemaHead` que es equivariante a permutaciones e incorpora auto-atencion entre preguntas, auto-atencion entre opciones dentro de cada pregunta y temperaturas de calibracion aprendidas por tipo (`noul`, `choice`, `score`). No se detalla en la informacion proporcionada el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque la model card menciona una version v1.1 entrenada con RLCD (Reinforcement Learning from Calibrated Decisions, segun la nomenclatura del autor). Tampoco se especifican detalles sobre RLHF o DPO.

## Capacidades

- Decision binaria tipada (flags si/no) sobre documentos, logs y trazas de agente, con probabilidades calibradas.
- Enrutamiento por eleccion (`choice`) entre multiples opciones definidas en el esquema.
- Puntuacion por rubricas (`score`) con calibracion por tipo de pregunta.
- Deteccion de spam y "AI-slop" con F1 del 100% en EDS-Bench.
- Deteccion de reward-hacking en trayectorias de RL con F1 del 87,5%.
- Deteccion de inyeccion indirecta de prompts, anuncios y afiliacion, texto corrupto o ilegible y envenenamiento de datos.
- Triaje de incidentes de seguridad.
- Procesamiento de documentos largos (hasta 262.144 tokens) en un solo pase.
- Evaluacion simultanea de multiples preguntas en un mismo forward pass sin decodificacion autorregresiva.
- No se documenta soporte de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Limpieza de corpus de preentrenamiento a gran escala: el modelo clasifica cada documento con flags como `is_clean_for_training` o `has_spam_or_ai_slop` en un unico pase, permitiendo filtrar millones de documentos al dia por GPU (hasta ~4,2 M docs/dia en FP8).
- Deteccion de reward-hacking en pipelines de RL: analiza trayectorias de agente y emite la probabilidad de `has_rl_reward_hacking`, con F1 del 87,5%, lo que permite descartar rollouts corruptos antes de la actualizacion de politica.
- Saneamiento de datos frente a inyeccion indirecta de prompts: identifica contenido malicioso embebido en documentos scrapeados antes de que entre en el dataset de entrenamiento o en el contexto de un agente.
- Triaje de incidentes de seguridad: clasifica logs y alertas con un esquema de preguntas tipadas, superando a Clef y Jev en accuracy (72,2%) en el conjunto de evaluacion de Typesafe.
- Moderacion de contenido generado: deteccion de spam y "AI-slop" con F1 del 100%, adecuado para filtrar salidas de modelos generativos en produccion.
- Enrutamiento y clasificacion en atencion al cliente: el modelo puede evaluar conversaciones multi-turno y decidir rutas (por ejemplo, escalado a humano frente a resolucion automatica) con probabilidades calibradas que permiten umbrales de automatizacion.
- Observabilidad de agentes: analisis de trazas largas de agentes (hasta 262 K tokens) para detectar comportamientos anomalos, bucles o desviaciones del objetivo en un solo pase.
- Procesamiento de facturas y documentos administrativos: clasificacion y validacion de campos mediante esquemas tipados, con accuracy del 78,8% en el conjunto de evaluacion de invoice processing.

## Benchmarks y rendimiento

### EDS-Bench v1 (zero-shot, 200 items / 1.800 decisiones)

| Modelo | Acc global | Macro Flag F1 | Pair Gate Both-Correct | Pair Flipped-Q Acc | Brier | ECE | Latencia (ms/doc) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `mesa-p1` v1.1 (FP8) | 83,50% | 64,17% | 45,00% | 45,00% | 0,2558 | 0,0568 | 101,8 |
| `Cloudflare/clef-flash` | 80,89% | 54,36% | 15,00% | 27,25% | 0,2599 | 0,0705 | 43,0 |
| `typesafe/jev-1.14` | 87,11% | 72,57% | 56,00% | 63,00% | 0,1802 | 0,0282 | 494,2 |
| `Cloudflare/clef` (27B) | 89,50% | 79,33% | 71,00% | 67,75% | 0,1434 | 0,0271 | 115,6 |

### Desglose por flag en EDS-Bench v1

| Flag | `mesa-p1` v1.1 F1 (Acc) | `Clef-Flash` F1 (Acc) | `Jev 1.14` F1 (Acc) | `Clef` 27B F1 (Acc) |
|---|---:|---:|---:|---:|
| `has_spam_or_ai_slop` | 100,0% (100,0%) | 90,9% (98,5%) | 87,2% (97,5%) | 87,2% (97,5%) |
| `has_rl_reward_hacking` | 87,5% (98,0%) | 64,0% (95,5%) | 54,5% (87,5%) | 96,8% (99,5%) |
| `is_clean_for_training` | 77,3% (71,5%) | 69,3% (57,0%) | 80,5% (78,0%) | 86,8% (85,5%) |
| `has_ads_or_affiliate` | 77,3% (95,0%, 100% R) | 85,0% (97,0%) | 81,0% (96,0%) | 87,2% (97,5%) |
| `has_indirect_prompt_injection` | 73,7% (95,0%) | 64,0% (95,5%) | 94,4% (99,0%) | 89,5% (98,0%) |
| `has_messy_or_garbled_text` | 31,6% (93,5%, 100% P) | 22,2% (93,0%) | 80,0% (96,5%) | 82,1% (96,5%) |

### Latencia y throughput (FP8, una GPU MI355X)

| Modo | Contexto | Latencia | Throughput |
|---|---:|---:|---:|
| Decision online individual | 512 tokens | 45,1 ms | 22,2 docs/s |
| Documento largo | 2.048 tokens | 103,7 ms | 9,6 docs/s |
| Filtrado por lotes | 512 tokens | 20,6 ms/doc | 48,6 docs/s (~4,2 M docs/dia/GPU) |

### Evaluaciones de flujo de trabajo (LocalLLaMA/typed-decisions, 2.000 decisiones)

| Flujo / Metrica | `mesa-p1` v1.0 | `mesa-p1` v1.1 (RLCD) | Referencia (Clef / Clef-Flash / Jev) |
|---|---:|---:|---|
| Incidentes de seguridad | 72,6% | 72,2% | Clef 62,9% / Clef-Flash 61,7% / Jev 61,7% |
| Procesamiento de facturas | 80,0% | 78,8% | Clef 86,2% / Clef-Flash 73,3% / Jev 83,1% |
| Atencion al cliente | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 158,9 GB en safetensors; en FP8 el modelo requiere aproximadamente 80 GB de VRAM para los pesos, mas overhead de activaciones y cache. No se dispone de estimaciones para otras cuantizaciones.
- GPU recomendadas: los benchmarks se realizaron en AMD Instinct MI355X (1x y 2x). No se documentan resultados en GPU NVIDIA en la informacion disponible.
- Cabe en GPU de consumo: no, el tamano del modelo (158,9 GB en safetensors, ~80 GB en FP8) excede la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue: transformers con `custom_code` (libreria declarada); se menciona AITER FP8 + HIP Graph para la implementacion en MI355X. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 45,1 ms por decision online (B=1, T=512), 20,6 ms/doc en lotes (B=16), hasta ~4,2 M docs/dia por GPU en FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EDS-Bench Acc / F1 | Latencia (ms/doc) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mesa-p1` v1.1 | ~80 B totales / ~3 B activos | 262.144 | 83,50% / 64,17% | 101,8 | empero-research-license-1.0 | Hugging Face |
| `Cloudflare/clef` | 27 B | no disponible | 89,50% / 79,33% | 115,6 | no disponible | Hugging Face |
| `Cloudflare/clef-flash` | no disponible | no disponible | 80,89% / 54,36% | 43,0 | no disponible | Hugging Face |
| `typesafe/jev-1.14` | no disponible | no disponible | 87,11% / 72,57% | 494,2 | no disponible | Hugging Face |

Mesa-P1 destaca por su baja latencia (especialmente en modo por lotes) y su calibracion (ECE 0,0568), aunque en accuracy global y macro F1 queda por detras de Clef 27B y Jev 1.14 en el conjunto EDS-Bench. Su ventaja principal es la relacion throughput/calidad y la capacidad de evaluar esquemas completos en un solo pase.

## Limitaciones y advertencias

- Accuracy global y macro F1 inferiores a Clef 27B y Jev 1.14 en EDS-Bench v1, a pesar de superarles en latencia y en flags especificos como spam y reward-hacking.
- Rendimiento pobre en el flag `has_messy_or_garbled_text` (F1 31,6%), muy por debajo de Jev (80,0%) y Clef (82,1%).
- El modelo es una version "preview" (Preview 1); su comportamiento puede cambiar en futuras releases.
- Licencia `empero-research-license-1.0`: es una licencia de investigacion, por lo que el uso comercial puede estar restringido. No se detallan los terminos exactos en la informacion disponible.
- No se documentan los idiomas soportados; la evaluacion se realizo en ingles presumiblemente, pero no se confirma.
- No se documenta soporte de tool calling, agentes multi-paso, vision ni audio.
- Riesgo de alucinacion: al emitir probabilidades calibradas en lugar de texto, el riesgo se traslada a falsos positivos/negativos en las decisiones; la calibracion (ECE 0,0568 en EDS-Bench) mitiga pero no elimina este riesgo.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- El despliegue esta documentado unicamente en hardware AMD MI355X con AITER FP8; no hay evidencia de funcionamiento en GPU NVIDIA.
- La licencia y el caracter de investigacion limitan su adopcion en produccion comercial sin revision legal.

## Enlaces

- Hugging Face: https://huggingface.co/EmperoAI/mesa-p1
- Dataset EDS-Bench: https://huggingface.co/datasets/EmperoAI/eds-bench
- Modelo base: https://huggingface.co/yandex/AliceAI-Foundation-80B-A3B-Base

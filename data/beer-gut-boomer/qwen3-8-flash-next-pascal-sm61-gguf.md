# Beer-Gut-Boomer/Qwen3.8-Flash-Next-Pascal-sm61-GGUF

## Resumen

Qwen3.8-Flash-Next-Pascal-sm61-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario Beer-Gut-Boomer dentro de su proyecto "Pascal Factory". Su propósito no es entrenar un modelo nuevo, sino adaptar un MoE gigante (la model card menciona el rango 39B–177B y una variante 177B-A3.5B) para que pueda ejecutarse en GPUs NVIDIA Pascal (sm_61) mediante cuantización Q4_K_M y decodificación especulativa fuera de VRAM.

La relevancia de esta ficha radica en su enfoque técnico poco habitual: aplica una calibración imatrix acumulada en FP64 seguido de una requantización de una sola pasada orientada a sm_61, eliminando formatos que Pascal no ejecuta eficientemente (BF16, F16, IQ*, Q3_K, Q5_K) y priorizando Q4_K/Q4_1/Q6_K/Q8_0 con normas y routers en F32. El resultado son 5 shards que suman unos 146,20 GiB, lo que obliga a un motor personalizado con streaming de expertos desde RAM del host.

Se trata, por tanto, de un artefacto experimental y muy especializado, destinado a entornos con dos GTX 1080 Ti, dos Tesla P40 o dos Quadro P6000 y 192–256 GB de memoria de sistema, no a un despliegue estándar en CUDA moderno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (Giant Sparse MoE, variante 177B-A3.5B segun la model card); detalles internos no disponibles |
| Parametros totales | No disponible con cifra exacta (la model card menciona el rango 39B–177B y una variante 177B-A3.5B; el recuento del Hub no esta verificado) |
| Parametros activos | 3,5B segun la variante "177B-A3.5B" citada (no verificado) |
| Longitud de contexto | 131.072 tokens segun la model card (presupuesto de razonamiento: 32.768) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 en 5 shards (`qwen3.8-flash-next-PF-Q4_K_M-00001..00005.gguf`) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-Flash-Next, un MoE disperso. El repositorio no documenta la arquitectura interna del modelo base (número de capas, dimensiones, configuración de expertos ni proceso de entrenamiento original), por lo que esos datos quedan como no disponibles. Lo que sí documenta la model card es el pipeline de cuantización aplicado: se trata de la "optimización Tier-2", es decir, calibración imatrix acumulada en FP64 sobre pesos de alta precisión seguida de una requantización en una sola pasada a formatos ejecutables en Pascal sm_61 (Q4_K/Q4_1/Q6_K/Q8_0, con normas y routers en F32), sin adaptadores LoRA/DoRA. La calibración imatrix ocupa 1,16 GB.

El autor define una escala de cuatro niveles (Tier-1 a Tier-4) que abarca desde la requantización pura hasta técnicas más elaboradas como REAP (poda de expertos) en FP64 y recuperación posterior con KL-DoRA. Este repositorio corresponde únicamente al Tier-2. Además, los shards superan el límite de 50 GB por archivo de Hugging Face, por lo que se dividieron con `llama-gguf-split --split-max-size 44G`; el primer shard debe pasarse directamente al motor y los demás se cargan en secuencia.

## Capacidades

- Generación de texto conversacional (la model card incluye la etiqueta `conversational`).
- Razonamiento técnico y resolución de problemas de depuración multiturno.
- Generación y refactorización de código, según los "Suggested Uses" del autor.
- Tool calling y uso agéntico (la model card menciona "agentic tool-calling").
- Modo de razonamiento con un presupuesto de 32.768 tokens (etiquetas think según la model card).
- Ventana de contexto de 131.072 tokens.
- Capacidades multilingües: no disponibles (el repositorio no lista idiomas).
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistencia a la depuración multiturno: el modelo puede mantener conversaciones largas sobre un mismo fallo gracias a su ventana de 131.072 tokens, lo que permite adjuntar trazas y fragmentos de código extensos sin recortar.
- Refactorización de código en lotes: con un presupuesto de razonamiento de 32.768 tokens, puede analizar módulos completos, proponer cambios y justificarlos antes de emitir el parche.
- Agentes de tool calling en pipelines internos: la model card lo orienta explícitamente a "agentic tool-calling", por lo que encaja en flujos donde el modelo invoca herramientas y encadena varios pasos.
- Laboratorio de evaluación de cuantizaciones en GPUs legacy: al ser un artefacto Tier-2 documentado con pipeline exacto (imatrix FP64 + requant Pascal), sirve para medir la pérdida de calidad frente al modelo base en hardware antiguo.
- Recuperación de hardware Pascal en entornos con RAM abundante: equipos con dos Tesla P40 o dos Quadro P6000 y 192–256 GB de RAM del host pueden servir inferencia de un MoE de este tamaño mediante streaming de expertos, algo inviable con los motores estándar.
- Investigación sobre decodificación fuera de VRAM: el repositorio documenta el uso de motores propios (`strata-poly`, `pf-engine`) con scheduler Strata, lo que lo convierte en un caso de estudio para técnicas de offloading de expertos.
- Docencia y demostraciones de formatos GGUF fragmentados: los cinco shards con SHA-256 parcial permiten ilustrar el particionado con `llama-gguf-split` y la carga secuencial de shards.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el conjunto de shards ocupa 146,20 GiB en disco (Q4_K_M), muy por encima de los 44,5 GiB que el propio autor marca como umbral para cargar en VRAM; la model card indica que requiere un motor de streaming de expertos fuera de VRAM.
- GPU objetivo declaradas: NVIDIA Pascal sm_61, en concreto GT 1030, GTX 1050 Ti, 1060, 1070, 1080, GTX 1080 Ti (simple y doble), Tesla P40 y Quadro P6000. Para este tamaño concreto se recomienda Dual P6000 (48 GB), Dual P40 (48 GB) o Dual GTX 1080 Ti (22 GB).
- Memoria del host: 192–256 GB de RAM del sistema para el motor `PolyStrata` / `pf-engine`.
- No cabe en una GPU de consumo convencional; el propio autor advierte que no debe usarse con `-ngl 99` estándar.
- Stack requerido: driver 580 LTS (o nvdriver P2P) y CUDA 12.6–12.9 (inferior a 13.0); GGUF v3 estándar.
- Motores de despliegue: `strata-poly`, `pf-engine` (scheduler Strata) o `llama-cli` para carga de shards. vLLM, TGI y Ollama no están documentados en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Pascal-sm61-GGUF (este) | No disponible con cifra exacta (rango 39B–177B; variante 177B-A3.5B) | 131.072 tokens | Sin benchmarks publicados | Apache 2.0 | Hugging Face, GGUF en 5 shards, 147,4 GB de repo, 33 descargas |
| Qwen/Qwen3.8-Flash-Next (modelo base) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de modelos de la misma familia | No disponible | No disponible | No disponible | Segun el publicador | No disponible |

No se han encontrado en la información proporcionada alternativas comparables con datos verificables de parámetros, contexto o rendimiento, por lo que la comparación queda limitada al modelo base.

## Limitaciones y advertencias

- Es un artefacto derivado: cualquier sesgo, riesgo de alucinación o limitación idiomática proviene del modelo base Qwen/Qwen3.8-Flash-Next, cuyas características no se detallan en el repositorio.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado; al ser una cuantización Q4_K_M, cabe esperar degradación frente al modelo base, aunque el autor no publica métricas comparativas.
- Idiomas soportados sin especificar: el Hub no lista idiomas, por lo que no se puede garantizar cobertura multilingüe.
- Restricción operativa grave: no funciona con los motores GGUF estándar (`-ngl 99`) ni presumiblemente con vLLM u Ollama; requiere los motores propios del autor y un host con 192–256 GB de RAM.
- Dependencia de una versión de driver concreta (580 LTS) y de un rango de CUDA (12.6–12.9, inferior a 13.0).
- La licencia Apache 2.0 permite uso comercial, pero el proyecto depende de software auxiliar (`strata-poly`, `pf-engine`) cuya licencia no se detalla en la información disponible.
- El repositorio no aporta verificación independiente del pipeline imatrix ni del tamaño exacto de parámetros; el propio Hub advierte que el recuento de parámetros no está verificado.
- El repositorio incluye enlaces de donación y se autodenomina proyecto de autor individual, sin auditoría externa documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.8-Flash-Next-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Guía de arquitectura sm_61 (hub y buscador de GPU): https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Colección "Pascal Factory tier collection": https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-giant-moe-reap-and-polystrata-39b177b-6b32251f70350b9df5679f18
- Colección completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Donaciones del autor: https://buy.stripe.com/6oU28r4U30UCfmmd4G2Nq00 y https://buy.stripe.com/fZueVd3PZavceii9Su2Nq01

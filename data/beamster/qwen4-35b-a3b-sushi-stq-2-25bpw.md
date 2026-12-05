# beamster/Qwen4-35B-A3B-Sushi-STQ-2.25bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-2.25bpw es una cuantizacion mixta de precision del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta version concreta la publica el usuario beamster bajo el identificador beamster/Qwen4-35B-A3B-Sushi-STQ-2.25bpw, y esta especificamente optimizada para ejecutarse sobre Apple Silicon mediante el motor de inferencia Sushi (https://github.com/beamivalice/sushi).

El modelo base declara 35B parametros en su nomenclatura comercial, pero los pesos reales en safetensors suman 27.414.736.275 parametros totales, con activacion dispersa MoE (la nomenclatura A3B sugiere aproximadamente 3B parametros activos por token, aunque este dato no se confirma en la informacion disponible). La cuantizacion reduce el peso en GPU a unos 11,85 GiB de pesos residentes, lo que permite ejecutar el modelo en equipos con 24 GB de memoria unificada.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantizacion por sensibilidad (STQ) que asigna distintas tasas de bits a distintos componentes del modelo (expertos enrutados a 2,25 bpw, tronco denso a 6,0 bpw, vision y routers en BF16), logrando una calidad medida por KLD de 0,1759 frente a la referencia BF16. Incluye ademas una torre de vision, una capa MTP (multi-token prediction) para decodificacion especulativa y una tabla N-gram PLE de 38,15 GiB que reside en SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision, capa MTP y tabla N-gram PLE |
| Parametros totales | 27.414.736.275 (pesos reales en safetensors); nomenclatura comercial 35B |
| Parametros activos | Aproximadamente 3B por token segun nomenclatura A3B (no confirmado en la informacion disponible) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) con kv-quant=8, mtp=on y vision=on; 425k contexto en Macs de 24 GB con vision desactivada |
| Tipos de cuantizacion | STQ PAIR1 2.25 bpw (expertos enrutados), STQ SPEC1 K6.0 (tronco denso y lm_head), STQ PAIR1 K4.0 (expertos MTP), affine 8-bit (embeddings, HC, gates GDN, proyecciones PLE), BF16/F32 (vision, routers, norms) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (54 shards, 54,0 GB de repo); libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 40 capas y 256 expertos por capa en la parte enrutada, segun se deduce de la tabla de cuantizacion de la model card. Incorpora componentes adicionales poco habituales: una torre de vision (preservada en BF16), gates GDN (probablemente gated delta networks o similar), proyecciones PLE, y una capa MTP (multi-token prediction) descrita como hyper-connected QSA+MoE que actua como draft layer para decodificacion especulativa. Tambien incluye una tabla N-gram PLE de 11 shards en BF16 que ocupa 38,15 GiB y reside exclusivamente en SSD mediante mmap y pread fragmentado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta publicacion es la cuantizacion STQ (sensitivity-allocated rate groups) con alineacion KL end-to-end: los expertos enrutados se dividen en tres grupos de tasa (30% a K2.0, 40% a K2.25, 30% a K2.5) segun su sensibilidad, mientras que el tronco denso y el lm_head usan trellis de 6,0 bpw. La capa MTP usa K4.0 para sus expertos enrutados.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de vision: la torre de vision se preserva en BF16, por lo que el modelo mantiene capacidades multimodales imagen-texto.
- Decodificacion especulativa mediante la capa MTP, que acelera la generacion (hasta 237,8 tok/s en M5 Max a contexto 8k).
- Contexto largo extremo: soporta hasta 1.048.576 tokens con configuracion adecuada de kv-quant.
- Capacidad de gestionar conversaciones multi-turno con contexto extenso gracias a la ventana de 1M tokens.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque es esperable en un modelo Qwen4 de esta generacion.
- Capacidades multilingues: no disponible.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos en local: con 1M tokens de contexto y 30,68 GiB de factura total en GPU, el modelo puede procesar libros completos, expedientes o bases de codigo en un Mac de gama alta sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Asistencia de codigo en Apple Silicon: la cuantizacion a 2,25 bpw en expertos y 6,0 bpw en tronco permite ejecutar un modelo de ~27B parametros reales en Macs de 24 GB, habilitando autocompletado y generacion de codigo en local con latencia de decodificacion de ~200 tok/s en M5 Max.
- Procesamiento multimodal de imagenes y texto: la torre de vision en BF16 permite tareas como descripcion de imagenes, extraccion de informacion de capturas o analisis de documentos escaneados, manteniendo la calidad de la parte visual sin cuantizar.
- Investigacion sobre cuantizacion: el modelo sirve como caso de estudio reproducible de cuantizacion por sensibilidad con metricas KLD publicadas (0,1759 en fixture 8cat, 0,1327 en code8-prose8), util para comparar estrategias STQ frente a cuantizaciones uniformes.
- Despliegue edge en portatiles: con 11,85 GiB de pesos residentes en GPU y 12,75 GiB de factura total con vision desactivada, cabe en un MacBook de 24 GB, lo que permite asistentes personales offline con contexto de 425k tokens.
- Evaluacion de decodificacion especulativa: la capa MTP integrada permite medir el impacto de multi-token prediction en throughput real (200-237 tok/s) frente a decodificacion autoregresiva estandar, util para ingenieros que disenan pipelines de inferencia.
- Prototipado de agentes con contexto largo: la combinacion de contexto 1M, vision y MTP facilita construir agentes que mantienen estado a lo largo de sesiones extensas en hardware de consumo.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar reporta metricas de calidad de cuantizacion (KLD frente a BF16) y throughput en Apple Silicon M5 Max de 128 GB.

| Metrica | Valor |
|---|---|
| KLD medio fixture 8cat (16x512) | 0,175900 |
| Top-1 agreement 8cat | 88,06% |
| KLD medio fixture code8-prose8 (16x512) | 0,132691 (0,133878 completo) |
| Top-1 agreement code8-prose8 | 89,55% |

| Contexto | Prefill (tok/s) | TTFT | Decode con MTP (tok/s) |
|---|---:|---:|---:|
| 4k | 4.611 | 0,93 s | 200,8 |
| 8k | 4.250 | 1,04 s | 237,8 |
| 16k | 4.205 | 2,02 s | 204,8 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Pesos residentes en GPU: 11,85 GiB (8,59 GiB expertos enrutados + 2,27 GiB tronco/lm_head/embed_tokens + 442,4 MiB MTP + 576,1 MiB vision).
- Factura total con chunk de prefill de 4096 filas: 14,75 GiB; con chunk de 512 filas y vision activa: 13,08 GiB; con presupuesto de 20 GiB y vision desactivada: 12,75 GiB (permite 425k de contexto en Macs de 24 GB).
- Contexto completo de 1M tokens (1.048.576) con kv-quant=8, mtp=on y vision=on: 30,68 GiB de factura total en GPU.
- Almacenamiento: 50,26 GiB en disco (12,11 GiB de pesos + 38,15 GiB de shards N-gram PLE en SSD, que no ocupan RAM de GPU).
- GPU recomendadas: Apple Silicon con memoria unificada. Funciona en Macs de 24 GB (vision desactivada) y de forma holgada en M5 Max de 128 GB. No se mencionan GPU NVIDIA; el motor Sushi esta orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada. No aplica a GPU dedicadas convencionales por el formato mlx.
- Opciones de despliegue: motor Sushi (https://github.com/beamivalice/sushi) sobre Apple Silicon con MLX. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 4.205-4.611 tok/s y decodificacion de 200,8-237,8 tok/s en M5 Max de 128 GB segun la tabla de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-2.25bpw (este) | 27,4B reales (35B nominales, ~3B activos) | Hasta 1M tokens | Apache 2.0 | Safetensors MLX / Sushi, Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales | No disponible en la informacion proporcionada | Apache 2.0 (heredada) | Safetensors BF16 |
| Cuantizaciones GGUF tipicas de modelos MoE de ~30B | Variable | Depende del motor | Segun modelo base | GGUF / llama.cpp, multiplataforma |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de calidad y throughput no esta disponible.

## Limitaciones y advertencias

- La cuantizacion a 2,25 bpw en expertos enrutados introduce degradacion medible: KLD de 0,1759 y acuerdo top-1 del 88,06% frente a BF16 en el fixture 8cat. No es equivalente al modelo original en tareas sensibles.
- El modelo esta atado al motor Sushi y al formato MLX; no es portable directamente a vLLM, llama.cpp u otros runners sin conversion adicional.
- La tabla N-gram PLE requiere 38,15 GiB en SSD y acceso mediante mmap; en discos lentos o con poco espacio libre el rendimiento puede degradarse.
- El contexto de 1M tokens exige 30,68 GiB de factura en GPU, lo que limita su uso a equipos de 32 GB o mas de memoria unificada.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar del modelo base Qwen4, es esperable que arrastre los sesgos del dataset original, pero no se documentan.
- Riesgo de alucinacion: no cuantificado en la model card; la cuantizacion agresiva puede incrementarlo en tareas de razonamiento largo.
- Idiomas soportados: no disponible; no se confirma cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias y la responsabilidad sobre el modelo base recae en Qwen/Alibaba.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente del comportamiento en produccion.
- No se documentan resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), lo que impide comparar su calidad absoluta con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Sushi: https://github.com/beamivalice/sushi

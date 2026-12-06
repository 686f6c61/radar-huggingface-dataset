# ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash

## Resumen

M5 Ultra 256 - CVQ - GLM-5.3-Flash es una cuantización del modelo GLM-5.3-Flash de Z.AI, empaquetada en el formato propietario CVQ (Ciru Vector Quantization) por el usuario ciruai. Se trata de un transformer de tipo mixture-of-experts con arquitectura `glm5_next`, 45 capas principales (34 KDA y 11 DSA, con 3 capas densas y 42 MoE enrutadas) más una capa nativa MTP-0 de decodificación especulativa. El modelo fuente declara 320.000 millones de parámetros totales con unos 15.000 millones activos, aunque el checkpoint cuantizado publicado contiene 50.647.302.174 parámetros en safetensors.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo, sino de una compresión calibrada directamente desde el BF16 original (598,54 GiB) hasta 150,43 GiB, pensada para ejecutarse en una única máquina Apple M5 Ultra con 256 GiB de memoria unificada. El objetivo declarado es caber sin paginación de memoria cableada en macOS de serie, con contexto de hasta 528K tokens.

El punto crítico es que estos pesos solo cargan en el motor Ciru RCS (versión 0.2.0-beta.25 o superior) sobre Apple Silicon. No son compatibles con Transformers, MLX ni llama.cpp, lo que limita enormemente su portabilidad y su uso en infraestructura convencional de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `glm5_next`: 45 capas principales (34 KDA + 11 DSA; 3 densas + 42 MoE enrutadas) + 1 capa nativa MTP-0 |
| Parametros totales | 50.647.302.174 en el checkpoint cuantizado; el modelo fuente declara 320B totales |
| Parametros activos | ~15B (MoE, segun model card) |
| Longitud de contexto | Hasta 528K tokens (8.448 paginas KV) en M5 Ultra de 256 GiB |
| Tipos de cuantizacion | CVQ propietario: mezcla VQ4-3.0 (3,125 bpw) y G4 (4,125 bpw) por experto, 3,88 bpw medios; capas no MoE en oQ8; mHC-4 y normas en FP32/BF16 |
| Idiomas soportados | No disponible (la model card menciona prosa EN+ZH en la evaluacion) |
| Licencia | MIT (Z.AI Co., Ltd) |
| Formato de pesos | safetensors (43 shards, 150,43 GiB), solo cargable en Ciru RCS |

## Arquitectura y entrenamiento

La arquitectura `glm5_next` combina dos mecanismos de atención: 34 capas KDA y 11 capas DSA, organizadas en 3 capas densas y 42 capas MoE enrutadas. Incluye además una capa MTP-0 (multi-token prediction) nativa que actúa como drafter especulativo, integrada en el mismo checkpoint. El modelo base es GLM-5.3-Flash-BF16 de Z.AI, en revision `f9fed3bb`, con 598,54 GiB en BF16.

El proceso de cuantizacion CVQ calibra desde el BF16 real con códebooks duales `256×4D H_32` por modelo y asignación mixta por experto: un 66,8% de los pesos `w13` en G4, un 92,9% de `w2` en G4 y el 100% de la capa MTP-0 en G4, con empaquetado GPTQ. Los detalles completos de calibración y cualificación de kernels están en el archivo `CIRU_RCS_EDITION.md` del repositorio. No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino (prosa EN+ZH evaluada).
- Razonamiento matemático con modo de pensamiento (la evaluación incluye el dominio Math con etiquetas think).
- Generación de código, con un KL de 0,0346 y Top-1 del 95,04% frente al BF16 de referencia.
- Tool calling y uso en flujos de tipo chat/tool, evaluado como dominio independiente.
- Decodificación especulativa nativa mediante la capa MTP-0, con tasas de aceptación del 60,7% al 67,1% en tareas de código.
- Soporte de contexto largo: recuperación exacta verificada en pruebas needle a 256K tokens.
- Multi-turno con caché de prefijo entre sesiones (95,9% de caché reutilizada en la prueba de 3 sesiones).
- Capacidades de visión, audio o agentes multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en estación de trabajo Apple: el caso de uso principal y prácticamente único, ejecutar un MoE de gran tamaño en una sola M5 Ultra de 256 GiB sin paginación, gracias al ajuste `autoFit=0` y a los 170,64 GiB residentes con 528K de contexto.
- Asistencia de código en local: con 85,7 tok/s en modo híbrido MTP-0 (greedy) y 72,8 tok/s a temperatura 0,6, es viable para autocompletado y generación de funciones en un entorno de desarrollo sin conexión a la nube.
- Procesamiento de documentos largos: la recuperación exacta a 256K tokens con 2.457 tok/s en prefill permite analizar contratos, informes o bases de código extensas en una sola pasada.
- Razonamiento matemático asistido: el modo de pensamiento y los 93,3 tok/s en tareas matemáticas lo hacen adecuado para resolución paso a paso de problemas en local.
- Agentes con tool calling: los 94,4 tok/s en tareas de tipo tool y el soporte de chat template permiten construir asistentes que invocan funciones externas, siempre dentro del ecosistema Ciru RCS.
- Servicio multiusuario ligero: con batching continuo de 103,5 tok/s agregados a B=4 y 116,6 a B=8, puede atender a un equipo pequeño en una única máquina.
- Prototipado de investigación sobre cuantización: el repositorio incluye `pack_plan.json` y notas de calibración, útiles para estudiar asignaciones mixtas VQ4/G4 por experto.

## Benchmarks y rendimiento

Rendimiento medido en una Apple M5 Ultra (GPU de 80 núcleos) con Ciru RCS 0.2.0-beta.25:

| Medicion | CVQ (150,43 GiB) | oQ4e-mtp legacy (174,0 GiB) | Delta |
|---|---:|---:|---:|
| Decode M=1 @ 4K | 51,6 tok/s | 50,2 tok/s | +2,7% |
| Decode M=1 @ 32K | 50,6 tok/s | no disponible | no disponible |
| Híbrido MTP-0 (code, greedy) | 85,7 tok/s (67,1% aceptación) | 78,5 tok/s (63,5%) | +9,2% |
| Híbrido MTP-0 (code, T=0.6) | 72,8 tok/s (60,7%) | 66,7 tok/s (57,2%) | +9,1% |
| Híbrido MTP-0 (math / tool / copy) | 93,3 / 94,4 / 187,5 tok/s | no disponible | no disponible |
| Batching B=4 / B=8 | 103,5 / 116,6 tok/s agg | no disponible | no disponible |
| Prefill M=512 | 1.359 tok/s | 963 tok/s | +41,1% |
| Prefill M=2048 | 2.298 tok/s | 1.849 tok/s | +24,3% |
| Prefill M=4096 | 2.542 tok/s | 2.181 tok/s | +16,5% |

Fidelidad frente al BF16 de referencia (15.712 tokens retenidos, 4 dominios):

| Checkpoint | Pesos | bpw MoE | KL global | Top-1 | Top-10 | PPL |
|---|---:|---:|---:|---:|---:|---:|
| oQ4e-mtp legacy | 174,0 GiB | 4,50 | 0,05022 | 93,34% | 99,89% | 3,5966 |
| CVQ-3.125 (VQ4 puro) | 123,0 GiB | 3,125 | 0,12665 | 89,68% | 99,63% | 3,8560 |
| CVQ (este repo) | 150,43 GiB | 3,88 | 0,07360 | 92,34% | 99,79% | 3,7092 |
| CVQ-4.125 (G4 puro) | 159,3 GiB | 4,125 | 0,06135 | 92,95% | 99,82% | 3,6853 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware mínimo: Apple M5 Ultra con 256 GiB de memoria unificada, macOS de serie sin modificar el límite de memoria cableada.
- Memoria residente: 170,64 GiB con contexto de 528K, 8 slots, `chunk=16384` y MTP-0 cargado, dentro del límite cableado del 69% (176,64 GiB).
- Descarga: 150,43 GiB en 43 shards safetensors.
- No cabe en ninguna GPU de consumo ni profesional convencional: el formato CVQ no carga en CUDA, ROCm ni Metal genérico.
- Opciones de despliegue: exclusivamente Ciru RCS 0.2.0-beta.25 o superior. No compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni MLX.
- Rendimiento: 51,6 tok/s en decode M=1 a 4K, hasta 187,5 tok/s en tareas de copia con MTP-0, y 2.542 tok/s en prefill de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M5 Ultra 256 - CVQ - GLM-5.3-Flash (este) | 50,6B en checkpoint; 320B/15B activos declarados | 528K | CVQ (solo Ciru RCS) | MIT | Apple M5 Ultra 256 GiB |
| GLM-5.3-Flash-BF16 (base) | 320B totales | no disponible | safetensors BF16 | MIT | GPU con ~600 GiB |
| M5 Ultra 256 - CVQ - Inkling 2 Mini | no disponible | no disponible | CVQ | no disponible | Apple M5 Ultra 256 GiB |
| M5 Ultra 512 - CVQ - Amazon Ergo 1.1T | no disponible | no disponible | CVQ | no disponible | Apple M5 Ultra 512 GiB |

La comparación con alternativas de propósito general no es significativa porque el formato CVQ está atado a un motor y a un hardware concretos. Frente al BF16 original, este checkpoint reduce el peso un 74,8% a costa de un incremento de KL de 0,07360 frente a la referencia.

## Limitaciones y advertencias

- Portabilidad nula: los pesos solo cargan en Ciru RCS sobre Apple M5 Ultra; no funcionan en Transformers, MLX, llama.cpp ni ninguna GPU NVIDIA o AMD.
- Licencia MIT heredada de Z.AI, pero el formato CVQ y el motor Ciru RCS son propietarios; conviene revisar las condiciones de uso comercial del motor.
- Degradación de fidelidad medible: KL global de 0,07360 y Top-1 del 92,34% frente al BF16, con caída más acusada en matemáticas (KL 0,0430) que en código (0,0346).
- Idiomas no declarados oficialmente; la evaluación solo cubre prosa en inglés y chino.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Sesgos del modelo original no documentados.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes en el momento de la ficha); es un artefacto recién publicado.
- El contexto de 528K consume prácticamente toda la memoria cableada disponible en macOS de serie; reducir slots o contexto si se necesita margen.
- La capa MTP-0 debe cargarse para obtener los rendimientos de decodificación especulativa anunciados; sin ella el throughput baja a los valores de decode estándar.
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados, solo métricas de velocidad y divergencia KL.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Página de lanzamiento de CVQ: https://downloads.ciru.ai/cvq
- Guía y descargas de Ciru RCS: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
- Checkpoint hermano M5 Ultra 512 - CVQ - Amazon Ergo 1.1T: https://huggingface.co/ciruai/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T
- Checkpoint hermano M5 Ultra 256 - CVQ - Inkling 2 Mini: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Mini

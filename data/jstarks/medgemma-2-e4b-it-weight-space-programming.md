# jstarks/MedGemma-2-E4B-it-Weight-Space-Programming

## Resumen

MedGemma-2-E4B-it-Weight-Space-Programming es una derivación experimental del modelo médico `google/medgemma-2-E4B-it` de Google, publicada por el usuario jstarks. No se trata de un modelo nuevo entrenado desde cero, sino de una reprogramación de pesos ("weight-space programming") aplicada sobre la cuantización Q8_0 del modelo base, con el objetivo de corregir dos fallos de comportamiento detectados en una auditoría de 200 tareas: los cortes silenciosos de monólogo en modo no-thinking y los cortes por verbosidad excesiva en modo thinking.

La intervención aplica una técnica denominada Single-Pass Dual-Subspace Woodbury, que calcula deltas de bajo rango sobre un conjunto reducido de matrices lineales (14 tensores de atención y MLP en capas concretas) y los integra de forma sin pérdida en F16 dentro del GGUF Q8_0. El resto de tensores permanece idéntico byte a byte al modelo original, incluido el proyector multimodal.

El resultado declarado por el autor es una mejora del 79,5% al 87,5% en su suite de 200 tareas y una reducción del 90,9% en cortes por longitud, con una inferencia 2,76 veces más rápida. Es relevante porque demuestra que se pueden corregir modos de fallo concretos de un modelo médico cuantizado sin reentrenamiento completo, aunque su naturaleza es estrictamente de investigación y no clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B, base MedGemma-2) |
| Parametros totales | 7.518.069.290 (según safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación se realizó con `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (con deltas integrados en F16); proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | GGUF (`medgemma-2-E4B-it-WSP-Q8_0.gguf`, `mmproj-...-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer Gemma 4 E4B adaptado al dominio médico por Google (MedGemma-2). Sobre la versión cuantizada Q8_0 publicada por ggml-org, el autor aplica una reprogramación de pesos en espacio de pesos (WSP) mediante la técnica Woodbury de doble subespacio en una sola pasada. Los deltas se calculan a partir de 92 ejemplos de calibración estrictamente disjuntos entre modos no-thinking y thinking, más 40 prompts de preservación general y clínica, con una restricción `min iso_norm_ret = 0.92000`.

Las modificaciones se limitan a 14 escritores lineales en las capas de atención completa medias (L23, L29, L35) y en los escritores residuales tardíos (L38 a L41), concretamente en `mlp.down_proj` y `self_attn.o_proj`. Los deltas se factorizan mediante SVD con rango 32 y se integran en F16 con un error máximo de 1,19e-04. Los 706 tensores restantes (embeddings por capa, token_embd, capas L0 a L22, normas y pesos multimodales) permanecen sin cambios. No se realizó un reentrenamiento completo ni RLHF adicional; la intervención es puramente de ajuste de pesos sobre el modelo ya instruido.

## Capacidades

- Generación de texto clínico y razonamiento médico en modo thinking y no-thinking.
- Razonamiento multi-paso con herramientas (tool calling) en entornos agénticos.
- Enrutamiento de comandos de lenguaje natural a shell (`EST_NL2BASH`), con mejora declarada de 9/20 a 18/20.
- Generación de código Python (`EST_HUMANEVAL`), con 30/30 en la suite del autor.
- Consultas FHIR y flujos de laboratorio clínico (`cf_1`).
- Abstención controlada ante consultas no respondibles (`cr_5`).
- Capacidades multimodales heredadas del modelo base: imagen y audio mediante el proyector `mmproj` (BF16, sin modificar).
- Aritmética mental y cálculo clínico (GSM8K, MedCalc), con ligera regresión en modo no-thinking.
- Soporte de modo thinking con etiquetas think para razonamiento explícito.

## Casos de uso

- Enrutamiento de lenguaje natural a shell en pipelines de automatización clínica: el modelo mejorado reduce los cortes por longitud y puede traducir instrucciones operativas a comandos de shell con mayor fiabilidad, integrándose en scripts de orquestación de datos médicos.
- Agentes de consulta FHIR: con tool calling estable y menor tasa de timeouts, puede gestionar consultas multi-turno a servidores FHIR para recuperar resultados de laboratorio y observaciones clínicas.
- Generación de código en entornos de investigación clínica: la mejora en HumanEval permite usar el modelo para escribir scripts de procesamiento de datos médicos en Python dentro de notebooks o pipelines de CI/CD.
- Asistentes de documentación clínica experimental: con contexto de 8192 tokens en la evaluación, puede resumir notas y pasajes clínicos manteniendo perplejidad mejorada (13,3994 frente a 13,7358 del base).
- Evaluación de robustez frente a inyección de prompts: en modo thinking alcanza 3/3 en el guard de inyección, útil para probar políticas de sandbox en herramientas externas.
- Investigación en reprogramación de pesos: sirve como caso de estudio reproducible de WSP con Woodbury sobre modelos cuantizados, útil para investigadores que quieran corregir modos de fallo sin reentrenar.
- Benchmarking de modelos médicos: la suite de 200 tareas del autor puede replicarse para comparar derivaciones cuantizadas en tareas clínicas y agénticas.

## Benchmarks y rendimiento

Datos declarados por el autor en su suite de 200 tareas con `llama-server -c 8192 --jinja`:

| Track de evaluación | Baseline Q8_0 | WSP Q8_0 + F16 | Delta |
|---|---:|---:|---:|
| Total (200 tareas) | 159/200 (79,5%) | 175/200 (87,5%) | +8,0% |
| Cortes por longitud | 33/200 | 3/200 | -90,9% |
| Tiempo total de inferencia | 1469,6 s | 531,6 s | 2,76x más rápido |
| NT_agent100 | 76/100 | 84/100 | +8,0% |
| TH_probe60 | 48/60 | 54/60 | +10,0% |
| CLIN20_NT | 18/20 | 18/20 | 0 cortes |
| CLIN20_TH | 17/20 | 19/20 | +10,0% |
| Benchmarks establecidos (105) | 82/105 (78,1%) | 96/105 (91,4%) | +13,3% |
| EST_NL2BASH (NT) | 9/20 | 18/20 | +45,0% |
| EST_HUMANEVAL (NT+TH) | 26/30 | 30/30 | +13,3% |
| EST_BFCL_IRR (NT) | 12/15 | 14/15 | +13,3% |
| CLIN_MEDQA_ANCHOR | 9/10 | 10/10 | +10,0% |
| PPL prosa clínica BF16 | 13,7358 | 13,3994 | -0,3364 |

No se han publicado resultados de benchmarks estándar independientes (MMLU, MedQA oficial) en la información disponible; los datos anteriores proceden exclusivamente de la suite del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8_0 pesa 7,6646 GiB, más 0,923 GiB del proyector multimodal BF16; se recomienda al menos 10-12 GB de VRAM para texto e imagen/audio.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción experimental; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para el GGUF completo.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y RTX 4070 Ti Super (16 GB) con margen; en GPUs de 12 GB puede requerir offload parcial.
- Opciones de despliegue: llama.cpp y llama-server (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: el autor reporta 531,6 s para 200 tareas (2,76x más rápido que el baseline) en su entorno con `llama-server -c 8192`; no se especifican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MedGemma-2-E4B-it (base) | 7,5B | no disponible | HAI-DEF | Hugging Face | Baseline sin reprogramación; 79,5% en la suite del autor |
| MedGemma-2-E4B-it-GGUF (ggml-org) | 7,5B | no disponible | HAI-DEF | Hugging Face | Cuantización oficial Q8_0 sin modificar |
| Este modelo (WSP Q8_0+F16) | 7,5B | no disponible | HAI-DEF | Hugging Face | 87,5% en la suite del autor; 2,76x más rápido |
| Otros modelos médicos de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- No apto para diagnóstico clínico, gestión de pacientes ni decisiones médicas sin validación clínica independiente y supervisión médica cualificada.
- Licencia HAI-DEF con términos de uso específicos de Google; el uso comercial está restringido y sujeto a dichos términos.
- En modo no-thinking, el guard de inyección de prompts no ejecuta limpiamente instrucciones no confiables de `<|tool_response>` (0/3); se recomienda modo thinking o sandbox de herramientas.
- Casos límite de formato de código: dos holdouts de `S4_CODE` emitieron ejemplos inline dentro del bloque Python (0/2 bajo extracción estricta), pese a 30/30 en HumanEval.
- Regresión en aritmética mental en modo no-thinking: GSM8K NT baja de 19/20 a 17/20 y MedCalc NT de 5/5 a 4/5.
- Los benchmarks son autoinformados por el autor en su propia suite de 200 tareas, sin validación independiente; no deben extrapolarse a MMLU u otros estándares.
- Idiomas soportados no documentados; el modelo base está orientado al inglés clínico.
- Artefacto de investigación con 0 descargas y 0 likes en el momento de la ficha; sin pipeline declarado ni garantías de mantenimiento.
- Riesgo de alucinación inherente al modelo base; la reprogramación no lo elimina, solo corrige modos de fallo de formato y longitud.

## Enlaces

- Hugging Face: https://huggingface.co/jstarks/MedGemma-2-E4B-it-Weight-Space-Programming
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Cuantización GGUF base: https://huggingface.co/ggml-org/medgemma-2-E4B-it-GGUF
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms

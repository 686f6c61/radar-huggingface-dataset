# BobClawblaw/Ergo-EXL3-5.0bpw

## Resumen

Ergo-EXL3-5.0bpw es una cuantización de precisión reducida del modelo Amazon-FMR/Ergo-bf16, un transformer MoE de 1,1 billones de parámetros totales y 55 mil millones activos, desarrollado por Amazon FMR. La cuantización, realizada por BobClawblaw, emplea el formato EXL3 con codebook `mul1` a 5,0 bits por peso (bpw) y calibración Hessian por capas, reduciendo el modelo original de 2,06 TiB en BF16 a 678,26 GiB repartidos en 65 shards safetensors.

El modelo base destaca por su contexto de 1 millón de tokens, 64 capas y 256 expertos enrutados más un experto compartido por capa. La relevancia de esta versión cuantizada radica en que permite ejecutar un modelo de escala de billón de parámetros en hardware de consumo y estaciones Apple Silicon de gran memoria (dos M5 Ultra de 512 GB), con una pérdida de fidelidad mínima frente al BF16 original: un incremento de perplejidad del 0,019 % y una tasa de coincidencia Top-1 del 97,25 % en predicciones held-out.

La cuantización se completó íntegramente en una única NVIDIA GeForce RTX 5090 de 32 GiB de VRAM mediante un pipeline de streaming capa a capa, lo que demuestra la viabilidad de cuantizar modelos de escala frontera con hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con atencion hibrida RoPE local / NoPE global |
| Parametros totales | 361.844.211.456 (metadatos Hub); 1,1 billones segun model card |
| Parametros activos | 55 mil millones (55B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | EXL3 `mul1` a 5,0 bpw (expertos enrutados); resto en BF16/FP32 nativo |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (65 shards, 678,26 GiB) |
| Capas | 64 |
| Expertos | 256 enrutados + 1 compartido por capa |
| Tamano del repo | 728,3 GB |
| Modelo base | Amazon-FMR/Ergo-bf16 |
| Descargas | 43 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 64 capas, 256 expertos enrutados más un experto compartido por capa, y un contexto de 1 millón de tokens. Emplea una arquitectura de atención híbrida con ventana local RoPE de 512 tokens en proporción 3:1 frente a capas globales NoPE, enrutamiento sigmoid con bias top-8 y escalado 2√2, activación ReLU², RMSNorm por experto y salida compartida, y un residual stream esférico con `rms_norm_eps = 1e-12`. Incluye tokens de control `<ctrl0>..<ctrl100>` para razonamiento y llamadas a herramientas.

El proceso de cuantización utilizó calibración con 524.288 tokens (256 × 2.048) distribuidos en cinco dominios (code, technical, wiki, c4, multilingual) más turnos de razonamiento y tool-call. Se aplicaron Hessians ponderados por afinidad en dos etapas: primero sobre `up_proj[e]` y después tras la cuantización, propagando el residual stream en FP32 con el redondeo de referencia exacto de Ergo. Los expertos enrutados de las capas L01–L63 se cuantizaron a EXL3 `mul1` 5,0 bpw (1.082,3B parámetros, 32.256 matrices), mientras que embeddings, LM head, normas, bloques de atención, capa densa L00, expertos compartidos, routers y escalas RMSNorm se mantuvieron en BF16/FP32 nativo (47,5 GiB). El coste computacional fue de 11,23 horas puras de RTX 5090 (~474 W), con VRAM estable por debajo de 8 GiB y RAM host por debajo de 65 GiB.

## Capacidades

- Generación de texto y razonamiento de largo alcance gracias a su contexto de 1M tokens.
- Soporte de tokens de control `<ctrl0>..<ctrl100>` para modos de razonamiento y llamadas a herramientas (tool calling / function calling).
- Capacidades de agente y razonamiento multi-paso, inferidas del entrenamiento con turnos de tool-call.
- Capacidades multilingües (el conjunto de calibración incluye un dominio multilingual, aunque no se detallan los idiomas concretos).
- Cuantización dirigida a Apple Silicon y Metal (tags `apple-silicon`, `metal`), además de servir en GPUs NVIDIA.
- Decodificación especulativa compatible con el drafter recomendado Amazon-FMR/Ergo-dspark.
- Evaluación de fidelidad verificada en FP64 sobre vocabulario completo de 262.144 tokens.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1M tokens, manteniendo el historial completo de la interacción sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión, generación y refactorización de código, con una fidelidad de cuantización del 98,72 % de coincidencia Top-1 en el dominio Code.
- Agentes autónomos de razonamiento multi-paso: los tokens de control `<ctrl0>..<ctrl100>` permiten estructurar cadenas de razonamiento y llamadas a herramientas en flujos agénticos complejos.
- Análisis de documentación técnica extensa: el contexto de 1M tokens permite procesar manuales, especificaciones o bases de código completas en una sola pasada, con un ΔPPL de −0,052 % en el dominio Technical.
- Despliegue en estaciones Apple Silicon de gran memoria: los 678,26 GiB caben en dos M5 Ultra de 512 GB (~339 GiB por Mac), habilitando inferencia local de un modelo de billón de parámetros sin infraestructura de datacenter.
- Investigación sobre cuantización de modelos MoE a gran escala: el pipeline reproducible y la telemetría L00–L63 documentada sirven como referencia para estudiar técnicas EXL3 y Hessian en modelos de escala frontera.
- Servicio de generación aumentada por recuperación (RAG) sobre corpus masivos: la combinación de contexto de 1M tokens y fidelidad casi sin pérdida (Top-5 del 99,992 %) permite inyectar grandes volúmenes de contexto recuperado sin degradar la calidad.

## Benchmarks y rendimiento

Evaluación en FP64 exacto sobre 65.472 predicciones held-out (64 × 1.024 secuencias en Code, Technical, Wiki y C4, separadas del texto de calibración por un gap de 10 KB):

| Metrica | Amazon MXFP4 oficial | TFQ 3.00 bpw | Ergo-EXL3-5.0bpw |
|---|---:|---:|---:|
| Huella en disco / memoria | 583,1 GiB | 426,4 GiB | 678,26 GiB |
| Forward KL global | 0,0270 | 0,0304 | 0,00530 |
| Reverse KL global | — | — | 0,00528 |
| Coincidencia Top-1 | 95,87 % | 95,89 % | 97,25 % |
| Coincidencia Top-5 | — | — | 99,992 % |
| Perplejidad (Gold → Quant) | — | — | 5,5434 → 5,5445 (+0,019 %) |

Desglose por dominio (16.368 tokens cada uno):

| Dominio | Forward KL | Reverse KL | Top-1 | Top-5 | PPL Gold → Quant (ΔPPL) |
|---|---:|---:|---:|---:|---|
| Code | 0,00326 | 0,00316 | 98,72 % | 99,994 % | 1,8053 → 1,8074 (+0,113 %) |
| Technical | 0,00471 | 0,00470 | 97,09 % | 99,994 % | 9,5637 → 9,5588 (−0,052 %) |
| Wiki | 0,00568 | 0,00569 | 97,26 % | 100,000 % | 4,7508 → 4,7473 (−0,075 %) |
| C4 | 0,00755 | 0,00758 | 95,93 % | 99,982 % | 11,5126 → 11,5227 (+0,088 %) |

Frente a la cuantización MXFP4 oficial de Amazon, la Forward KL es 5,09 veces menor y la coincidencia Top-1 mejora 1,38 puntos porcentuales (33,4 % menos de flips Top-1).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 678,26 GiB de pesos en disco; el modelo no cabe en una única GPU de consumo. Requiere al menos ~700 GiB de memoria unificada o VRAM agregada.
- GPU recomendadas: configuraciones multi-GPU de datacenter (varias A100/H100 de 80 GB) o estaciones Apple Silicon de gran memoria; el autor indica que cabe en dos M5 Ultra de 512 GB (~339 GiB por Mac).
- GPU de consumo: no cabe en una única RTX 4090 (24 GB) ni RTX 5090 (32 GB) para inferencia completa; la RTX 5090 se usó solo para la cuantización (VRAM < 8 GiB por streaming).
- Opciones de despliegue: la model card referencia el repositorio BobClawblaw/ergo-exl3-2x-m5-ultra con la receta de serving para Apple Silicon/Metal; no se detallan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Decodificación especulativa: se recomienda el drafter Amazon-FMR/Ergo-dspark.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Huella | Forward KL | Licencia |
|---|---|---|---|---|---|
| Ergo-EXL3-5.0bpw | 1,1T totales / 55B activos | 1M | 678,26 GiB | 0,00530 | amazon-ergo-open-weight-license |
| Amazon-FMR/Ergo (MXFP4 oficial) | 1,1T totales / 55B activos | 1M | 583,1 GiB | 0,0270 | amazon-ergo-open-weight-license |
| TFQ 3.00 bpw (misma familia) | 1,1T totales / 55B activos | 1M | 426,4 GiB | 0,0304 | no disponible |

La versión EXL3 5.0 bpw ofrece la mejor fidelidad (menor KL, mayor coincidencia Top-1) a costa de una huella mayor que MXFP4 y TFQ 3.00 bpw. No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones de alucinación específicas para esta cuantización; el ΔPPL de +0,019 % sugiere degradación mínima, pero no la elimina.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas: la model card no detalla la lista de idiomas soportados, aunque la calibración incluyó un dominio multilingual.
- Licencia: amazon-ergo-open-weight-license (licencia "other"); es necesario revisar LICENSE.md para conocer las restricciones de uso comercial antes de desplegar en producción.
- Requisitos de memoria: 678,26 GiB hacen inviable el despliegue en GPUs de consumo individuales; requiere infraestructura multi-GPU o Apple Silicon de gran memoria.
- Compatibilidad de formatos: la cuantización EXL3 `mul1` está orientada a Apple Silicon/Metal y requiere el runtime adecuado; no se confirma compatibilidad con vLLM, llama.cpp u otros motores estándar.
- Inconsistencia de metadatos: los metadatos del Hub indican 361.844.211.456 parámetros, mientras que la model card cifra el modelo base en 1,1 billones; conviene verificar antes de dimensionar infraestructura.
- El modelo base es Amazon-FMR/Ergo-bf16; los caveats del modelo original (no detallados aquí) se heredan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ergo-EXL3-5.0bpw
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Drafter especulativo recomendado: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Repositorio de serving y pipeline reproducible: https://github.com/BobClawblaw/ergo-exl3-2x-m5-ultra
- Informe técnico de cuantización: https://huggingface.co/BobClawblaw/Ergo-EXL3-5.0bpw/blob/main/QUANTIZATION.md
- Evaluación: https://huggingface.co/BobClawblaw/Ergo-EXL3-5.0bpw/blob/main/eval_report.json
- Checksums: https://huggingface.co/BobClawblaw/Ergo-EXL3-5.0bpw/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/BobClawblaw/Ergo-EXL3-5.0bpw/blob/main/LICENSE.md

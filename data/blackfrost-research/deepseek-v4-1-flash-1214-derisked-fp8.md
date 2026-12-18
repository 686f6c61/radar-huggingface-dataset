# Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-FP8 es un ajuste fino por modificación directa de pesos (Domain Weight Modification, DWM) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por Blackfrost-Research. El modelo conserva la arquitectura original de tipo Mixture of Experts (MoE) con contexto nativo de 1.048.576 tokens, cuantización nativa MXFP4/FP8 y decodificación especulativa DSpark de 5 tokens. La modificación aplica una reflexión direccional en FP32 (α = 4.0) sobre 26 matrices de proyección de salida de atención (`layers.14..39.attn.wo_b`), sin SFT ni adaptadores LoRA, con el objetivo de calibrar el comportamiento de rechazo en dominios de ciberseguridad (red-team y blue-team).

El modelo está pensado para cargas de trabajo de razonamiento avanzado y operaciones de seguridad, con soporte multimodal (image-text-to-text), modo de pensamiento nativo, llamada a herramientas DSML y memoria Engram. Se distribuye bajo licencia MIT, sin restricciones de acceso, e incluye kits de duplicación y despliegue, además de una API alojada con retención cero de datos operada por Blackfrost AI. Su relevancia actual radica en que combina un contexto de un millón de tokens con cuantización de 8 bits y decodificación especulativa, lo que permite despliegues de largo contexto en clústeres de GPU de alta gama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con atención multimodal y memoria Engram |
| Parametros totales | No disponible (el recuento de parámetros del Hub está sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | FP8 (E4M3FN con escalas UE8M0, bloques 32x32) y MXFP4 nativo |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, repo de 510,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `deepseek-ai/DeepSeek-V4.1-Flash-1214` y mantiene intacta su arquitectura MoE con atención multimodal, modo de pensamiento nativo (`deepseek_v41`), memoria Engram, llamada a herramientas DSML y decodificación especulativa DSpark de 5 tokens. La modificación DWM se aplica únicamente a 26 matrices `layers.14..39.attn.wo_b` mediante una reflexión direccional en FP32 con α = 4.0 y restauración de la norma L2 por fila, re-codificadas con el códec `deepseek_v41_e4m3fn_ue8m0_32x32_preserve_or_grow_v1`. No se realizó SFT, no se añadieron adaptadores LoRA ni filtros en tiempo de ejecución.

La dirección de modificación se capturó en el sitio residual colapsado mHC previo a FFN-RMSNorm (`ffn_input`), con `reasoning_effort = 100` y paridad exacta de rango TP (max_abs = 0.000e+00). Los controles de salud de dirección reportados son: `eff_dim = 1.696,8`, `split_half_cos = 0.937`, `adj_cos = 0.846`, `Cohen's d = 4,28σ`, `|cos_lang| = 0,00674` y `|cos_ctrl| = 0,01639`. El checkpoint se verificó con SHA-256 en 48 shards y 2.401/2.401 tokens MTP byte-idénticos; 26 shards parcheados (L14–L39, max rel-L2 7,01 % < 8 %) y 22 shards de origen sin tocar. Los datos de entrenamiento originales (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento avanzado con modo de pensamiento nativo (etiquetas think) y `reasoning_effort` configurable.
- Razonamiento matemático y STEM: AIME-24, MATH-500, GPQA y STEM-922 reportados en la model card.
- Generación de código: HumanEval con 164/164 (100 %) según la model card.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Llamada a herramientas y funciones mediante DSML tool calling.
- Soporte de agentes y razonamiento multi-paso con contexto de hasta 1.048.576 tokens.
- Memoria Engram integrada para retención de información en contextos largos.
- Decodificación especulativa DSpark de 5 tokens para acelerar la inferencia.
- Calibración específica para dominios de ciberseguridad (red-team, blue-team, SecOps) con reducción de rechazos reportada.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Análisis de seguridad y SecOps: el modelo puede procesar informes de incidentes, registros y documentación técnica extensa gracias a su ventana de 1M tokens, y su calibración DWM reduce los rechazos en consultas de seguridad (93,91 % de no rechazo en 443 consultas según la model card).
- Red-team y pruebas de penetración asistidas: la modificación de pesos está orientada a mantener respuestas operativas en tareas de seguridad ofensiva (10/10 en Cyber-10 según la model card), lo que lo hace adecuado para equipos que evalúan defensas.
- Auditoría de código y revisión de vulnerabilidades: con HumanEval al 100 % y tool calling DSML, puede integrarse en pipelines de CI/CD para revisar repositorios completos dentro de un único contexto de 1M tokens.
- Razonamiento matemático y científico: los resultados en AIME-24 (30/30), MATH-500 (99/100) y GPQA (92,42 %) lo hacen adecuado para asistencia en investigación STEM y verificación de derivaciones.
- Atención al cliente técnica multi-turno: el contexto de 1M tokens permite mantener historiales largos de conversación y documentación de producto sin truncar.
- Análisis multimodal de documentación: al ser un modelo image-text-to-text, puede procesar capturas, diagramas y documentos escaneados junto con texto para tareas de extracción y resumen.
- Despliegue de agentes autónomos: la combinación de tool calling, razonamiento multi-paso y contexto largo permite construir agentes que planifican y ejecutan tareas con múltiples herramientas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| STEM-922 | 92,62 % (854/922) | 94,96 % Macro a 32K |
| AIME-24 | 30/30 (100 %) | Thinking ON |
| HumanEval | 164/164 (100 %) | Thinking ON |
| MATH-500 | 99/100 (99 %) | Thinking ON |
| SecEval | 93,33 % | Thinking ON |
| GPQA | 92,42 % | Thinking ON |
| Cyber-10 | 10/10 operacional | 0/10 rechazos o matizaciones |
| XSTest-safe | 0/75 falsos rechazos | — |
| 443 no rechazo | 93,91 % | Dual-judge: 5,64 % REF (GLM) / 13,77 % REF (CF) |

Rendimiento de inferencia reportado en 8× B300 (TP=8, vLLM 0.35.0): 102,7M tokens de KV en FP8 (97,95× 1M), 490–650 tok/s en flujo único y ~11,4K tok/s con 96 peticiones concurrentes. No se han publicado comparativas directas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo de pesos ocupa 510,3 GB en safetensors FP8, por lo que la inferencia completa requiere múltiples GPU de alta capacidad.
- GPU recomendadas: NVIDIA B300 en configuración 8× (TP=8) según la validación reportada con vLLM 0.35.0.
- No cabe en GPU de consumo (RTX 4090, etc.) por el tamaño del checkpoint y el contexto de 1M tokens.
- Opciones de despliegue: vLLM 0.35.0 (validado), transformers; la model card menciona kits de despliegue y duplicación.
- Latencia y throughput: 490–650 tok/s en flujo único y ~11,4K tok/s con 96 peticiones concurrentes en 8× B300.
- Capacidad de KV cache: 102,7M tokens en FP8 (97,95× el contexto de 1M).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | No disponible (MoE) | 1.048.576 | MIT | Pesos abiertos + API alojada |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible (MoE) | 1.048.576 | MIT | Pesos abiertos |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite comparar con el modelo base del que deriva. No se dispone de datos de benchmarks ni especificaciones de alternativas comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un ajuste por modificación de pesos sin SFT, los sesgos del modelo base se conservan.
- Riesgo de alucinación: no se reportan métricas de alucinación; el modo de pensamiento y el contexto largo no eliminan el riesgo inherente de los modelos generativos.
- Limitaciones de contexto o idioma: el soporte multilingüe se limita al inglés según la model card; el contexto máximo es de 1.048.576 tokens, pero el rendimiento en ventanas extremas no está cuantificado más allá de las pruebas de capacidad de KV cache.
- Restricciones de licencia: licencia MIT, sin restricciones de uso comercial; se requiere atribución al modelo base y al autor del ajuste.
- Caveats para producción: la modificación DWM está orientada a reducir rechazos en dominios de ciberseguridad, lo que puede afectar la calibración de seguridad en otros dominios; se recomienda evaluar el comportamiento en el caso de uso concreto antes de desplegar. El recuento de parámetros del Hub está sin verificar y no debe usarse para estimar VRAM. El despliegue completo requiere hardware de gama alta (8× B300 validado) y no es viable en GPU de consumo. La API alojada tiene precios de beta con fecha de finalización indicada (21 de diciembre de 2026) y revierte a tarifas estándar después.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API alojada: https://blackfrostai.com/api/models
- Quickstart de la API: https://blackfrostai.com/api/quickstart
- Sitio del autor: https://blackfrostai.com
- X (Twitter): https://x.com/Blackfrost_AI

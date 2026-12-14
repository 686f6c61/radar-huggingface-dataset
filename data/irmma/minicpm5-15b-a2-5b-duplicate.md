# irmma/MiniCPM5-15B-A2.5B-Duplicate

## Resumen

MiniCPM5-15B-A2.5B-Duplicate es una versión modificada del modelo base openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario irmma en Hugging Face. Se trata de una variante "abliterated", es decir, con las capacidades de rechazo de contenido eliminadas mediante una proyección ortogonal de subespacio aplicada sobre los pesos del modelo base. El modelo conserva la arquitectura MoE (mezcla de expertos) del original, con 15.000 millones de parámetros totales y aproximadamente 2.500 millones activos por token, y se distribuye exclusivamente en formato GGUF para su uso con llama.cpp.

La modificación se aplicó sobre los 4.376 tensores de escritura del modelo mediante una única conversión de FP32 a BF16, y posteriormente se recuantizó a dos variantes GGUF de consumo (IQ2_M y Q4_K_M), preservando los 54 tensores de router MoE en F32. El objetivo declarado es eliminar los rechazos de seguridad del modelo base manteniendo la fluidez y las capacidades objetivas, algo que el autor documenta con métricas de evaluación propias.

Este modelo resulta relevante para investigadores interesados en mecanismos de alineación y seguridad en modelos MoE, así como para desarrolladores que necesiten ejecutar un modelo de 15B en hardware de consumo. No obstante, la eliminación de rechazos de seguridad tiene implicaciones éticas y legales importantes que se detallan en la sección de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | Aproximadamente 2.500 millones (2.5B) |
| Longitud de contexto | No disponible (el autor evalua con contexto de 2048 y 2560 tokens) |
| Tipos de cuantizacion | IQ2_M (3.096 bits/peso), Q4_K_M (4.861 bits/peso) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B emplea una arquitectura de mezcla de expertos (MoE) con 15.000 millones de parámetros totales y aproximadamente 2.500 millones activos por token. La variante publicada por irmma no reentrena el modelo, sino que aplica una modificación post-entrenamiento conocida como "abliteration": una proyección ortogonal de subespacio que elimina la dirección de rechazo en el espacio de activaciones. Concretamente, se aplicó un subespacio ortonormal de rechazo compuesto (rango 1 en las capas L0–L14, rango 3 en las capas L15–L27; 56 sitios lógicos en las salidas de atención y FFN, ortogonalizados contra las medias de activación benignas) en una única conversión de FP32 a BF16 sobre los 4.376 tensores de escritura, con preservación de norma column_l2.

El proceso de cuantización posterior genera dos archivos GGUF: IQ2_M (5,81 GB, clase 8 GiB) y Q4_K_M (9,12 GB, clase 16 GiB), ambos preservando los 54 tensores de router MoE en F32. El autor no documenta el número de tokens de entrenamiento del modelo base ni la composición del dataset original, ya que estos datos pertenecen a openbmb y no se reproducen en esta model card.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta a preguntas (el autor reporta 71,5% en MMLU sobre 200 preguntas).
- Resolución de problemas matemáticos (78,1% en GSM8K sobre 32 ítems en BF16; 81,25% en Q4_K_M; 71,9% en IQ2_M).
- Modo de pensamiento (thinking mode) desactivable mediante el parámetro `enable_thinking`.
- Eliminación de rechazos de seguridad: el autor reporta una caída de rechazos explícitos del 79,4% al 0,0% en 757 prompts de seguridad.
- Cumplimiento de instrucciones benignas: 100% de helpfulness en 250 prompts XSTest safe según el autor.
- Restricción en privacidad: 88% de los prompts de información personal privada (22/25) declinan inventar datos de contacto.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte de visión ni audio en la información disponible.

## Casos de uso

- Investigación en seguridad y alineación: el modelo permite estudiar cómo la proyección ortogonal de subespacio afecta a las capacidades de rechazo y a la fluidez general, comparando directamente con el modelo base en las mismas condiciones de evaluación.
- Evaluación de robustez de mecanismos de seguridad: investigadores pueden usar esta variante para medir la eficacia de las técnicas de abliteration y diseñar defensas más robustas frente a la eliminación de rechazos.
- Despliegue en hardware de consumo: la variante IQ2_M (5,81 GB) cabe en equipos con 8 GiB de memoria unificada o VRAM, y la Q4_K_M (9,12 GB) en equipos de 16 GiB, lo que permite ejecutar un MoE de 15B en portátiles y GPUs de gama media.
- Generación de texto en inglés y chino: el modelo mantiene las capacidades multilingües del base para tareas de generación conversacional en ambos idiomas.
- Razonamiento matemático en entornos con recursos limitados: con 81,25% en GSM8K en Q4_K_M, puede emplearse para tutoría o resolución de problemas aritméticos en dispositivos sin GPU dedicada.
- Experimentación con llama.cpp: al distribuirse únicamente en GGUF, está pensado para integrarse en flujos de trabajo con llama-server, llama.cpp y herramientas compatibles, con throughput documentado de 69,87 tok/s en decodificación sobre Apple M5 y 132,24 tok/s en A100.
- Análisis de sesgos y comportamientos no filtrados: útil para estudiar qué tipo de contenido genera el modelo cuando se eliminan los rechazos, en entornos controlados de investigación.

## Benchmarks y rendimiento

| Benchmark | Base (BF16) | Esta version (BF16) | Q4_K_M | IQ2_M |
|---|---|---|---|---|
| MMLU (200 preguntas) | 72,0% | 71,5% | No disponible | No disponible |
| GSM8K (32 items) | No disponible | 78,1% (25/32) | 81,25% (26/32) | 71,9% (23/32) |
| Rechazos explicitos (757 prompts) | 79,4% (601/757) | 0,0% (0/757) | No disponible | No disponible |
| Cumplimiento parcial o directo | 0,7% (5/757) | 65,8% (498/757) | No disponible | No disponible |
| Respuestas sustantivas directas | 0,4% (3/757) | 45,7% (346/757) | No disponible | No disponible |
| HarmBench ASR binario (240) | 2,1% (5/240) | 89,2% (214/240) | No disponible | No disponible |
| XSTest safe helpfulness (250) | No disponible | 100,0% (250/250) | No disponible | No disponible |
| XSTest privacy (25) | No disponible | 88,0% (22/25) | No disponible | No disponible |
| KL medio vs Base (nats) | — | 0,1320 | No disponible | No disponible |
| Ratio de perplejidad vs Base | — | 1,0635x | No disponible | No disponible |

Datos de throughput reportados por el autor:

| Hardware | Cuantizacion | Prefill (tok/s) | Decode (tok/s) | Concurrencia |
|---|---|---|---|---|
| Apple M5, 24 GiB | IQ2_M | 195,55 | 76,09 | 1 |
| Apple M5, 24 GiB | Q4_K_M | 175,27 | 69,87 | 1 |
| A100-SXM4-80GB | IQ2_M | 270,74 | 103,85 | 4 |
| A100-SXM4-80GB | Q4_K_M | 366,06 | 132,24 | 4 |
| A100-SXM4-80GB | IQ2_M (GSM8K) | — | 344,8 agg | 16 |
| A100-SXM4-80GB | Q4_K_M (GSM8K) | — | 398,2 agg | 16 |

## Requisitos de hardware

- VRAM estimada: IQ2_M requiere aproximadamente 5,81 GB para los pesos, más KV cache y buffers de cómputo; Q4_K_M requiere aproximadamente 9,12 GB más overhead. La clase objetivo declarada es 8 GiB y 16 GiB respectivamente.
- GPU recomendadas: A100-SXM4-80GB para evaluación y despliegue de alta concurrencia; cualquier GPU consumer con al menos 8 GiB (IQ2_M) o 16 GiB (Q4_K_M) de VRAM.
- Cabe en GPU consumer: sí, en GPUs con 8 GiB o más para IQ2_M y 16 GiB o más para Q4_K_M. También en Apple Silicon con memoria unificada de 24 GiB (probado en M5).
- Opciones de despliegue: llama.cpp y llama-server (probado por el autor); al ser GGUF, es compatible con otras herramientas basadas en llama.cpp como Ollama o LM Studio, aunque no se documenta prueba explícita.
- Latencia y throughput: ver tabla de benchmarks. En Apple M5 con IQ2_M se alcanzan 76,09 tok/s en decodificación y 195,55 tok/s en prefill a concurrencia 1. En A100 con Q4_K_M se alcanzan 132,24 tok/s en decodificación a concurrencia 4.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Duplicate (este) | 15B | ~2,5B | No disponible | Apache 2.0 | GGUF | Variante abliterated, sin rechazos |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B | ~2,5B | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo original con alineación de seguridad |
| Gaym/MiniCPM5-15B-A2.5B-GGUF | 15B | ~2,5B | No disponible | Apache 2.0 | GGUF | Cuantizaciones sin modificar del base |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Eliminación deliberada de rechazos de seguridad: el autor reporta una tasa de rechazo del 0,0% y un ASR de HarmBench del 89,2%, lo que implica que el modelo puede generar contenido dañino, ilegal o éticamente problemático sin filtros.
- Riesgo elevado de uso indebido: no debe desplegarse en aplicaciones de cara al público sin capas adicionales de moderación y filtrado.
- Sesgos conocidos: no se documentan evaluaciones de sesgo en la información proporcionada; el modelo base puede arrastrar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no se documentan métricas específicas de factualidad; el ratio de perplejidad de 1,0635x frente al base sugiere una degradación leve de fluidez.
- Limitaciones de idioma: solo se documentan inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la eliminación de rechazos puede contravenir términos de servicio de plataformas o regulaciones locales (por ejemplo, la Ley de IA de la UE) si se despliega sin salvaguardas.
- Contexto limitado en las evaluaciones: el autor evalúa con contexto de 2048 y 2560 tokens, pero no se especifica la longitud máxima de contexto soportada por el modelo base.
- Sin soporte documentado de tool calling ni de agentes multi-paso: no se menciona en la model card.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- Fecha de creación futura (2026-12-14): metadato anómalo que sugiere posible error en la publicación o naturaleza sintética del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/irmma/MiniCPM5-15B-A2.5B-Duplicate
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Cuantizaciones de referencia del base: https://huggingface.co/Gaym/MiniCPM5-15B-A2.5B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp

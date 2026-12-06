# maternion/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B-GGUF es la distribución en formato GGUF del modelo MiniCPM5-15B-A2.5B, desarrollado por OpenBMB y cuantizado por el usuario independiente maternion. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) dispersa con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, diseñado específicamente para agentes que se ejecutan en dispositivo (on-device agents) en teléfonos y ordenadores personales.

El modelo base pertenece a la serie MiniCPM5 de OpenBMB y está orientado a tareas de agente general y de agente de programación, con compatibilidad declarada con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy. Su propuesta central es ofrecer capacidades de agente y razonamiento de nivel competitivo con un coste de inferencia reducido gracias a la activación dispersa de expertos, manteniendo los datos privados del usuario en el propio dispositivo.

Esta ficha corresponde a la versión cuantizada dinámica publicada por maternion, que emplea precisión mixta por tensor en lugar de tipos ggml uniformes. Los ficheros van desde 5,33 GB (2,84 bpw) hasta 15,93 GB (8,50 bpw), lo que permite desplegar el modelo en hardware muy distinto según el equilibrio deseado entre tamaño y fidelidad respecto al modelo BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) dispersa, transformer |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2.500 millones (~2,5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (2,84 bpw), IQ2_M (3,17 bpw), IQ3_XXS (3,50 bpw), Q3_K_M (4,00 bpw), IQ4_XS (4,60 bpw), IQ4_NL (4,92 bpw), Q4_K_M (5,21 bpw), Q5_K_M (6,18 bpw), Q6_K (6,57 bpw), Q8_K_XL (8,50 bpw); layouts mixtos por tensor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts disperso de la familia MiniCPM5, con 15B parámetros totales de los que aproximadamente 2,5B se activan por token. La model card del cuantizador menciona que el modelo incorpora entrenamiento nativo de prefetch-routing, una evolución de LES 1.0 que mejora la precisión de predicción de expertos para la precarga en aproximadamente un 11% de media. Esta técnica está orientada a la inferencia en dispositivo, donde la memoria es limitada y la predicción anticipada de qué expertos se necesitarán reduce los accesos a memoria.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni la presencia de fases de RLHF o DPO. La model card referencia el informe técnico de MiniCPM (arXiv:2506.07900) y una segunda referencia (arXiv:2602.09003) para obtener esos detalles. La cuantización de maternion no modifica el entrenamiento, sino que aplica una asignación de precisión por tensor: por ejemplo, en el build Q8_K_XL la atención, los expertos compartidos y el bloque denso se mantienen en bf16, mientras que los expertos enrutados usan q8_0/q6_k, lo que produce un fichero ligeramente menor que un Q8_0 estándar con menos de la mitad de su divergencia KL media.

## Capacidades

- Generación de texto conversacional y razonamiento general.
- Razonamiento matemático de alto nivel: certificación de oro en la Olimpiada Matemática China (CMO 2026) con 123 de 126 puntos y puntuación de 32 en autoevaluación de la IMO 2026, por encima del corte de oro de 29.
- Capacidades de agente de programación (coding agent) y de agente de trabajo general.
- Compatibilidad con arneses de agente: Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Inferencia local en dispositivo con velocidades declaradas de 52 tokens/s en un iPhone 18 Pro Max sin restricción de memoria y 30 tokens/s con unos 3 GB de uso de memoria.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de programación en local: el modelo puede integrarse en arneses como Claude Code o Codex para tareas de edición de código, refactorización y generación de parches sin enviar el código a servidores externos, lo que es adecuado para entornos con requisitos de confidencialidad.
- Asistente personal en teléfono: con el cuantizado IQ2_M (5,94 GB) o IQ3_XXS (6,56 GB) y unos 3 GB de memoria en uso según la model card, puede ejecutarse en dispositivos móviles de gama alta para tareas de agente conversacional con datos que permanecen en el dispositivo.
- Automatización de tareas de oficina en PC: el modelo está diseñado para agentes de trabajo general, por lo que puede emplearse en flujos de gestión de documentos, correo y hojas de cálculo ejecutados localmente con llama.cpp.
- Resolución de problemas matemáticos y razonamiento paso a paso: su rendimiento declarado en CMO e IMO lo hace adecuado para asistentes de estudio y verificación de demostraciones, aunque conviene validar las respuestas por el riesgo de alucinación.
- Despliegue en estaciones de trabajo sin GPU dedicada: el fichero IQ2_S de 5,33 GB permite ejecutar el modelo en CPU con llama.cpp en equipos con 8 GB de RAM, a costa de una mayor divergencia respecto al modelo de referencia.
- Prototipado de agentes multi-paso en investigación: la combinación de licencia Apache 2.0 y formato GGUF facilita experimentar con pipelines de agente y evaluar el comportamiento de la activación dispersa en hardware modesto.
- Servicio de inferencia en servidor con vLLM o llama.cpp: el build Q8_K_XL (15,93 GB) ofrece la mayor fidelidad del conjunto y puede servirse en una GPU de 24 GB para aplicaciones conversacionales de producción.

## Benchmarks y rendimiento

La model card del cuantizador publica métricas de fidelidad de la cuantización frente al modelo BF16, medidas sobre wikitext-2 (100 fragmentos, contexto 512):

| Fichero | Tamano (GB) | bpw | KLD media |
|---|---:|---:|---:|
| IQ2_S | 5,33 | 2,84 | 0,234461 |
| IQ2_M | 5,94 | 3,17 | 0,160576 |
| IQ3_XXS | 6,56 | 3,50 | 0,097919 |
| Q3_K_M | 7,51 | 4,00 | 0,057995 |
| IQ4_XS | 8,63 | 4,60 | 0,027499 |
| IQ4_NL | 9,22 | 4,92 | 0,022633 |
| Q4_K_M | 9,78 | 5,21 | 0,019118 |
| Q5_K_M | 11,60 | 6,18 | 0,010356 |
| Q6_K | 12,33 | 6,57 | 0,009132 |
| Q8_K_XL | 15,93 | 8,50 | 0,003188 |

La model card del modelo base declara además una puntuación de 11 en el índice AA-Index, con el primer puesto entre modelos de menos de 20B, y afirma que supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parámetros totales. No se han publicado en la información disponible resultados numéricos de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde unos 6 GB para IQ2_S hasta unos 17 GB para Q8_K_XL, incluyendo overhead del runtime.
- GPU recomendadas: RTX 4090 (24 GB) o A100/H100 para los builds de mayor precisión; RTX 4060 Ti de 16 GB o RTX 4070 Ti Super para Q4_K_M e inferiores.
- Cabe en GPU de consumo: sí, desde el build IQ2_S en tarjetas de 8 GB hasta Q6_K en tarjetas de 16 GB; Q8_K_XL requiere 24 GB.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; el modelo está etiquetado como endpoints_compatible. No se confirma soporte de vLLM ni TGI para este formato.
- Latencia y throughput: la model card declara 52 tokens/s en un iPhone 18 Pro Max sin restricción de memoria y 30 tokens/s con unos 3 GB de uso de memoria. No se dispone de cifras para GPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B | ~2,5B | no disponible | Apache 2.0 | GGUF (esta ficha) |
| Qwen3.6-35B-A3B | 35B | ~3B | no disponible | no disponible | no disponible |
| Qwen3.5-35B-A3B | 35B | ~3B | no disponible | no disponible | no disponible |
| Gemma-4-26B-A4B-it | 26B | ~4B | no disponible | no disponible | no disponible |
| LFM2.5-24B-A2B | 24B | ~2B | no disponible | no disponible | no disponible |

La model card sitúa a MiniCPM5-15B-A2.5B por delante de Qwen3.6-35B-A3B en capacidad global y en el primer puesto del AA-Index por debajo de 20B. Los datos de contexto, licencia y disponibilidad de los modelos comparados no figuran en la información proporcionada.

## Limitaciones y advertencias

- Los builds de baja precisión (IQ2_S, IQ2_M, IQ3_XXS) presentan una divergencia KL considerable respecto al BF16 (0,23, 0,16 y 0,098 respectivamente), lo que puede degradar tareas sensibles como el razonamiento matemático o la generación de código.
- Las etiquetas de tamaño de los ficheros no corresponden a los tipos ggml internos: cada fichero es un layout mixto por tensor y el número bpw del nombre es la referencia fiable.
- Riesgo de alucinación inherente a los modelos de lenguaje; las afirmaciones de rendimiento en competiciones matemáticas provienen de la model card del autor y no se han verificado de forma independiente en esta ficha.
- No se dispone de información sobre sesgos conocidos, cobertura idiomática ni longitud de contexto, lo que limita la evaluación para producción multilingüe o con documentos largos.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar que la cuantización derivada mantiene esa licencia, que la model card del repositorio declara como apache-2.0.
- El repositorio ocupa 190,4 GB en total; descargar solo el fichero GGUF deseado en lugar del repositorio completo.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/maternion/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Informe técnico MiniCPM: https://arxiv.org/pdf/2506.07900
- Segunda referencia arXiv: https://arxiv.org/abs/2602.09003
- Repositorio GitHub de OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Model card en chino: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/main/README-cn.md

# bartowski/zlaabsi_Gemma-4-26B-A4B-Crypto-Frontier-GGUF

## Resumen

`zlaabsi_Gemma-4-26B-A4B-Crypto-Frontier` es un ajuste fino (fine-tune) de tipo model soup con DPO sobre el modelo instruccional Gemma 4 26B-A4B de Google, una arquitectura de mezcla de expertos (MoE). El modelo está especializado en criptografía defensiva e ingeniería post-cuántica: auditoría de parámetros de retículos, reparación de código ML-KEM frente a vectores de prueba y planificación de migraciones a intercambio de claves híbrido. Lo desarrolla el usuario `zlaabsi` y esta ficha corresponde a la versión cuantizada en GGUF producida por `bartowski` con llama.cpp (release b13311) e imatrix.

El checkpoint base tiene 26B de parámetros totales y 4B activos por token (MoE), con 25.233.142.046 parámetros de pesos completos según los metadatos del Hub. El pipeline declarado es `any-to-any`, con soporte de entrada de texto, imagen y audio (este último requiere el archivo mmproj). La licencia es Apache 2.0 y el único idioma declarado es inglés. Es relevante ahora porque combina un modelo MoE de tamaño medio con una especialización vertical poco común (criptografía post-cuántica) y soporte de tool calling, lo que permite integrarlo en flujos de auditoría y migración criptográfica.

Esta ficha documenta exclusivamente la cuantización GGUF de bartowski; los datos de entrenamiento, benchmarks y arquitectura interna del checkpoint original no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Gemma 4 26B-A4B; transformer, detalles internos no disponibles |
| Parametros totales | 26B (25.233.142.046 parámetros de pesos completos según metadatos del Hub) |
| Parametros activos | 4B (según el sufijo A4B del nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_1, Q4_K_S, IQ4_NL, Q4_0 (cuantización con imatrix) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13311); el checkpoint original está en safetensors presumiblemente, no confirmado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo instruccional Gemma 4 26B-A4B de Google, una arquitectura de mezcla de expertos con 26B de parámetros totales y 4B activos. El ajuste combina técnicas de model soup y DPO (Direct Preference Optimization), según las etiquetas de la model card. El dataset de entrenamiento declarado es `zlaabsi/Crypto-Frontier-Dataset`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni detalles de la fase de RLHF/DPO más allá de la mención en las etiquetas.

La model card indica que el modelo está construido para "criptografía defensiva e ingeniería post-cuántica", incluyendo auditoría de parámetros de retículos, reparación de código ML-KEM frente a vectores de prueba y planificación de migraciones a intercambio de claves híbrido. La cuantización GGUF se realizó con llama.cpp b13311 usando imatrix (importancia matrix), lo que mejora la calidad de las cuantizaciones de baja precisión. No se declara decodificación especulativa. El formato de prompt usa etiquetas de turno de Gemma 4 (`<|turn>`, `<turn|>`) y un canal de pensamiento (`<|channel>thought`), con soporte para declaraciones de herramientas en el prompt de sistema.

## Capacidades

- Generación de texto conversacional multi-turno con formato de chat de Gemma 4.
- Razonamiento especializado en criptografía defensiva y post-cuántica: auditoría de parámetros de retículos, revisión de implementaciones ML-KEM contra vectores de prueba, planificación de migraciones a intercambio de claves híbrido.
- Soporte de tool calling / function calling mediante declaraciones de herramientas en el prompt de sistema.
- Capacidades multimodales de entrada: texto, imagen y audio (el audio requiere el archivo mmproj).
- Canal de pensamiento (etiquetas think) para razonamiento interno antes de la respuesta.
- Capacidad de agente y razonamiento multi-paso (etiqueta `conversational`, `tool-use`).
- Multilingüe: limitado a inglés según los metadatos.

## Casos de uso

- Auditoría de parámetros de retículos: el modelo puede revisar parámetros de esquemas basados en retículos (como ML-KEM) y señalar desviaciones respecto a las recomendaciones de seguridad, aprovechando su ajuste específico en criptografía post-cuántica.
- Reparación de código ML-KEM: dado un fragmento de implementación y un conjunto de vectores de prueba, el modelo puede proponer correcciones y explicar las discrepancias, integrándose en pipelines de CI para validación criptográfica.
- Planificación de migraciones a intercambio de claves híbrido: el modelo puede generar planes de migración paso a paso, con hitos y compatibilidad hacia atrás, usando su soporte de tool calling para consultar inventarios o documentación.
- Asistente de revisión de código criptográfico: en revisión de pull requests, el modelo puede detectar patrones inseguros o usos incorrectos de primitivas, apoyándose en su conocimiento especializado y en el canal de pensamiento para razonar antes de responder.
- Chat de soporte técnico especializado: conversaciones multi-turno con contexto de ingeniería criptográfica, donde el modelo mantiene el hilo y puede invocar herramientas para consultar estado de sistemas o documentación.
- Análisis de documentación multimodal: al aceptar imagen y audio (con mmproj), el modelo puede procesar capturas de diagramas de protocolos o transcripciones de reuniones técnicas y extraer requisitos de seguridad.
- Generación de informes de cumplimiento: el modelo puede redactar resúmenes técnicos de hallazgos criptográficos y recomendaciones, con estructura consistente gracias a su ajuste instruccional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q4_K_M (17,64 GB) requiere aproximadamente 18-20 GB de VRAM; Q5_K_M (19,81 GB) unos 20-22 GB; Q6_K (23,79 GB) unos 24-26 GB; Q8_0 (26,86 GB) unos 27-29 GB; bf16 (50,51 GB) unos 52-55 GB.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q8_0 se recomienda A100 40GB/80GB o H100; para bf16 se necesita A100 80GB o H100.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) solo con cuantizaciones Q4_K_S o inferiores, con posible offload a RAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, release b13311), Ollama, LM Studio, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa, requerirían el checkpoint original en safetensors (no disponible en esta ficha).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zlaabsi_Gemma-4-26B-A4B-Crypto-Frontier (GGUF) | 26B totales / 4B activos | No disponible | Apache 2.0 | GGUF en HF (bartowski) | Especializado en criptografía post-cuántica, multimodal, tool calling |
| Gemma 4 26B-A4B (base instruccional) | 26B totales / 4B activos | No disponible | Apache 2.0 (según modelo base) | HF | Modelo generalista sin especialización criptográfica |
| Alternativas MoE de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un ajuste fino sobre un modelo base, hereda los sesgos del modelo original de Google.
- Riesgo de alucinación: presente como en cualquier LLM; en un dominio técnico como la criptografía, las alucinaciones sobre parámetros o vectores de prueba pueden ser especialmente peligrosas, por lo que se recomienda validación humana y con vectores de prueba reales.
- Limitaciones de contexto o idioma: solo inglés declarado; la longitud de contexto no está documentada en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Gemma 4 de Google, que puede imponer términos adicionales.
- Caveats para producción: las cuantizaciones GGUF de baja precisión (Q4 y menores) pueden degradar la precisión en tareas criptográficas sensibles; se recomienda Q6_K o superior para auditorías. El soporte de audio requiere el archivo mmproj, no incluido en los GGUF principales. El modelo está especializado en criptografía defensiva; no debe usarse para fines ofensivos o de criptoanálisis malicioso.

## Enlaces

- [Hugging Face: bartowski/zlaabsi_Gemma-4-26B-A4B-Crypto-Frontier-GGUF](https://huggingface.co/bartowski/zlaabsi_Gemma-4-26B-A4B-Crypto-Frontier-GGUF)
- [Modelo original: zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier](https://huggingface.co/zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier)
- [Dataset: zlaabsi/Crypto-Frontier-Dataset](https://huggingface.co/datasets/zlaabsi/Crypto-Frontier-Dataset)
- [llama.cpp release b13311](https://github.com/ggml-org/llama.cpp/releases/tag/b13311)
- [llama.cpp repositorio](https://github.com/ggml-org/llama.cpp/)

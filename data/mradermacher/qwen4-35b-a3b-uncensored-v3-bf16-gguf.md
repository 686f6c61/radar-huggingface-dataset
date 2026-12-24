# mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-GGUF` es una reproducción en formato GGUF de los pesos BF16 del modelo `hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16`, un modelo de tipo Mixture-of-Experts (MoE) derivado de la familia Qwen4 con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, según la nomenclatura del identificador. El repositorio lo publica el usuario mradermacher, especializado en generar cuantizaciones estáticas de modelos ya existentes para su uso con llama.cpp y entornos compatibles con GGUF.

El propósito del paquete es ofrecer versiones cuantizadas (de Q2_K a Q8_0, además de BF16/F16) que reduzcan el espacio en disco y la memoria necesaria para ejecutar el modelo en GPUs de consumo o en CPU. El repo ocupa 122,6 GB y los metadatos del Hub indican 56.376.690.560 parámetros en los pesos, lo que sugiere un total de pesos superior a los 35.000 millones nominales del identificador (posiblemente por el componente de visión o por pesos adicionales no reflejados en el nombre).

La relevancia de esta ficha es limitada pero concreta: se trata de una variante "uncensored" (sin los filtros de alineación habituales) de un modelo MoE reciente, distribuida únicamente como cuantizaciones estáticas. No hay información pública sobre el entrenamiento, la licencia ni los datos de evaluación, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, según la nomenclatura "A3B"; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); 35B nominales según el identificador |
| Parametros activos | ~3B (según "A3B" en el nombre); confirmación no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16/F16 (base), x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

El modelo base se presenta con la convención de nombres "35B-A3B", que en la familia Qwen designa una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Sin embargo, ni la model card ni los metadatos del repositorio detallan la configuración de expertos (número de expertos por capa, dimensión de la capa oculta, tipo de atención, posible uso de atención lineal o híbrida) ni la longitud de contexto soportada.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas como RLHF, DPO o RL con verificadores, ni sobre el proceso de "uncensoring" aplicado por el autor del modelo base (`hletrd`). El repositorio de mradermacher es únicamente una conversión/cuantización: el README indica que se trata de "static quants" del modelo BF16 original y que se ha realizado con una versión 2 del script de cuantización y conversión de tipo `hf`.

## Capacidades

- Generación de texto conversacional (la etiqueta `conversational` está presente en el Hub y la pipeline declarada es "text-generation").
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Razonamiento y conocimiento general: presumible, pero sin datos públicos de evaluación.
- Generación de código y matemáticas: presumible por la familia Qwen, pero no confirmado en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Modo "uncensored": el nombre indica que se han eliminado o reducido los mecanismos de rechazo de contenido, pero no se documenta cómo ni con qué metodología.
- Capacidad de visión: los pesos incluyen 56,4B parámetros frente a 35B nominales, lo que podría sugerir un componente multimodal, pero no está confirmado.

## Casos de uso

- Investigación sobre alineación y censura: el modelo permite estudiar el comportamiento de un MoE sin filtros de seguridad comparándolo con la versión alineada de Qwen, útil para papers sobre seguridad de LLM y evaluación de jailbreaks.
- Despliegue local en estaciones de trabajo con GPU de consumo: al disponer de cuantizaciones Q4_K_M y Q3_K_M, se puede ejecutar en una RTX 4090 o similar con 24 GB de VRAM si la arquitectura MoE activa solo ~3B parámetros, permitiendo experimentar con un modelo de 35B en hardware asequible.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo donde los filtros de seguridad de los modelos alineados interrumpen la generación; el modo "uncensored" evita rechazos en temáticas sensibles.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece simultáneamente Q2_K, Q3_K, Q4_K, Q5_K, Q6_K, Q8_0 e IQ4_XS, lo que permite medir el impacto de la cuantización en perplejidad y calidad de generación sobre un mismo modelo base.
- Integración en pipelines con llama.cpp u Ollama: el formato GGUF es directamente consumible por estas herramientas, lo que facilita prototipos de asistentes conversacionales en local sin depender de APIs externas.
- Experimentos de destilación o fine-tuning: los pesos BF16/F16 incluidos en el repo pueden servir como punto de partida para fine-tuning adicional o para destilar el comportamiento de un MoE de 35B en modelos más pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según el tamaño de los quants y sin datos oficiales):
  - Q8_0: ~60 GB (no cabe en GPU de consumo).
  - Q6_K: ~45-50 GB.
  - Q5_K_M: ~38-42 GB.
  - Q4_K_M: ~30-35 GB.
  - Q3_K_M: ~22-26 GB.
  - Q2_K: ~15-18 GB.
  - IQ4_XS: ~28-32 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16/F16 y cuantizaciones altas (Q8_0, Q6_K); A6000 48 GB o L40S 48 GB para Q4_K_M/Q5_K_M; RTX 4090 24 GB para Q3_K_M o Q2_K con posible offload parcial a CPU.
- ¿Cabe en consumer GPU? Solo en cuantizaciones bajas (Q3_K_M, Q2_K) y con offload de expertos a RAM del sistema, gracias a que solo ~3B parámetros están activos por token.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; vLLM y TGI no consumen GGUF de forma nativa (requieren conversión a safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3 (este, GGUF) | 35B nominales / ~3B activos (56,4B en pesos) | no disponible | no disponible | Hugging Face, solo GGUF | no disponible |
| hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16 | 35B nominales / ~3B activos | no disponible | no disponible | Hugging Face, BF16 | no disponible |
| Qwen3-30B-A3B (referencia de familia anterior) | 30,5B / 3,3B activos | 32K nativo, 128K con RoPE scaling | Apache 2.0 (según versión pública) | Hugging Face, GGUF oficiales | Benchmarks públicos en model card |
| Qwen3-32B (denso) | 32,8B densos | 128K | Apache 2.0 | Hugging Face, GGUF oficiales | Benchmarks públicos en model card |

Nota: la comparación con Qwen3 se ofrece a modo orientativo por pertenecer a la familia; no se dispone de datos de rendimiento del modelo aquí descrito ni confirmación oficial de que exista una "familia Qwen4" pública.

## Limitaciones y advertencias

- Licencia no declarada en el repositorio: no se puede asumir uso comercial permitido; habría que consultar la licencia del modelo base `hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16` antes de cualquier despliegue en producción.
- Modelo "uncensored": al haberse eliminado o reducido los filtros de alineación, el riesgo de generar contenido dañino, ofensivo o ilegal es significativamente mayor; no es apto para aplicaciones orientadas al público sin capas de moderación externas.
- Riesgo de alucinación: no hay datos de evaluación que permitan estimarlo; los modelos de la familia Qwen sin alineación completa suelen tener mayor tendencia a inventar hechos y citas.
- Idiomas y contexto no declarados: no hay garantía de soporte multilingüe ni de una ventana de contexto concreta.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta y fue creado el 2026-12-24, por lo que no existe validación comunitaria del funcionamiento de las cuantizaciones.
- La discrepancia entre el nombre (35B) y los metadatos del Hub (56,4B) sugiere que el identificador no refleja exactamente el contenido de los pesos; conviene verificar los archivos concretos antes de asumir tamaños de VRAM.
- No se documenta metodología alguna del proceso de "uncensoring", lo que impide evaluar si el modelo conserva capacidades de razonamiento tras el proceso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-GGUF
- Modelo base BF16: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Perfil del autor: https://huggingface.co/mradermacher
- Paper, blog o demo: no disponibles en la información proporcionada.

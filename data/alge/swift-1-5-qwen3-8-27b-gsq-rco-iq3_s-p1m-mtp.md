# AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M-MTP

## Resumen

Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1M MTP es una cuantización GGUF de 11,58 GB del modelo Swift 1.5 Qwen3.8-27B, un modelo de 26.101.646.336 parámetros derivado de la familia Qwen. La publica el usuario AlGe sobre el trabajo previo de ukisai, y está pensada para inferencia local con llama.cpp y Ollama, incluyendo decodificación especulativa mediante una cabeza MTP (multi-token prediction) integrada.

La variante concreta que nos ocupa aplica dos transformaciones sobre el modelo base: una poda de vocabulario («P1M», que reduce el vocabulario a 129.272 tokens) y una cuantización IQ3_S. El resultado es un único fichero GGUF de 11,58 GB que conserva 866 tensores, de los cuales 864 son idénticos byte a byte al origen IQ3_S. La cabeza MTP permite acelerar la generación mediante speculative decoding en llama.cpp y en Unsloth Studio.

El modelo está orientado a código en inglés con matemáticas, con soporte de ASCII, flechas, desigualdades y tipografía. No es un lanzamiento oficial de UkisAI, sino una build de terceros. Su relevancia radica en ofrecer un modelo de ~27B ejecutable en hardware de consumo con aceleración especulativa nativa, aunque con licencia propia (Swift Open License v1.0) que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, tag `qwen3_8`); detalles de atención no disponibles |
| Parametros totales | 26.101.646.336 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (configurado en Ollama vía `num_ctx 16384`); máximo nativo no disponible |
| Tipos de cuantizacion | IQ3_S (esta variante); otras variantes en el repo completo no detalladas |
| Idiomas soportados | en (inglés) |
| Licencia | swift-open-license-1.0 (base Qwen bajo Apache 2.0) |
| Formato de pesos | GGUF (llama.cpp); 866 tensores, 15 tensores `blk.64.nextn.*` de la cabeza MTP |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3_8` y la indicación de que se trata de un transformer de la familia Qwen. El modelo base es ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF, del que esta ficha es una cuantización. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable es la integración de una cabeza MTP (multi-token prediction) que habilita decodificación especulativa. El fichero conserva el tensor `qwen35.nextn_predict_layers` y los 15 tensores `blk.64.nextn.*` de la cabeza original de UkisAI. Además, la variante P1M aplica poda de vocabulario (vocabulary pruning) hasta 129.272 tokens, lo que reduce el tamaño del embedding y acelera la inferencia. La build se ha verificado con un smoke test en CPU usando `--spec-type draft-mtp --spec-draft-n-max 2`.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Codificación agéntica (`agentic-coding`): pensada para tareas de código en inglés con matemáticas.
- Razonamiento matemático combinado con código, según la model card («English code with math»).
- Decodificación especulativa nativa mediante cabeza MTP, con `draft_num_predict 4` por defecto.
- Soporte de glifos ASCII, flechas, desigualdades y tipografía (la variante P1G cubre griego y box-drawing).
- Compatible con endpoints (`endpoints_compatible`) y con llama.cpp y Ollama.
- Capacidades multilingües limitadas: solo se declara inglés.
- No se declara soporte explícito de tool calling, visión ni audio en la información disponible.

## Casos de uso

- Asistencia de código en local: el modelo puede autocompletar y generar funciones en inglés con soporte matemático, ejecutándose en un único fichero GGUF de 11,58 GB con llama.cpp u Ollama, sin dependencia de la nube.
- Pipelines de CI/CD con revisión de código: al ser compatible con endpoints y con llama.cpp, puede integrarse como servicio de inferencia para sugerencias o comprobaciones en pull requests, con la ventaja de la decodificación especulativa para reducir latencia.
- Prototipado de agentes de código: la etiqueta `agentic-coding` y el modo conversacional permiten construir bucles de razonamiento multi-paso sobre tareas de programación, aunque el contexto está limitado a 16.384 tokens en la configuración de Ollama.
- Despliegue en estaciones de trabajo con GPU de consumo: el tamaño de 11,58 GB en IQ3_S permite cargar el modelo en GPUs de 16 GB o superiores, útil para desarrolladores que quieren un modelo de ~27B sin infraestructura dedicada.
- Experimentación con decodificación especulativa: la cabeza MTP incluida permite medir el impacto del speculative decoding (se reportan 73,6 tok/s en la comparación de cabezas) en entornos de investigación.
- Generación de documentación técnica y expresiones matemáticas: la variante P1M está optimizada para ASCII, flechas y desigualdades, adecuada para producir texto técnico con notación matemática en inglés.
- Evaluación de cuantizaciones IQ3_S: sirve como referencia para comparar calidad y velocidad frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El único dato de rendimiento es la comparación de cabezas MTP medida en GPU sobre el prompt de agente:

| Metrica | Cabeza MTP stock | Cabeza MTP1 reentrenada |
|---|---|---|
| Throughput (tok/s) | 73,6 | 74,2 |

Ambas cabezas empatan bajo borradores greedy; la stock resulta más rápida con `--spec-draft-sampling probabilistic`.

## Requisitos de hardware

- VRAM estimada: en torno a 12-14 GB para cargar el fichero IQ3_S de 11,58 GB más el contexto de 16.384 tokens.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080/4070 Ti Super (16 GB), A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo de 16 GB o más; en 12 GB requeriría reducir contexto o usar offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`--spec-type ngram-mod,draft-mtp --spec-draft-n-max 4`), Ollama (`ollama run hf.co/AlGe/...`), Unsloth Studio (GUI con MTP activado por defecto).
- Throughput medido: 73,6 tok/s en GPU con la cabeza stock; latencia no disponible.
- Recomendación del autor: mantener una petición a la vez al usar MTP en la GUI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1M MTP (esta ficha) | 26,1B | 16.384 (config.) | Swift Open License 1.0 | GGUF IQ3_S | Cabeza MTP stock, vocabulario podado P1M |
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1M MTP1 | 26,1B | 16.384 (config.) | Swift Open License 1.0 | GGUF IQ3_S | Cabeza MTP1 reentrenada, 74,2 tok/s |
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1G | 26,1B | 16.384 (config.) | Swift Open License 1.0 | GGUF IQ3_S | Variante para griego, box-drawing y glifos de estado |

No se dispone de datos de benchmarks para comparar rendimiento con modelos de otras familias; la comparación se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La poda de vocabulario P1M está optimizada para ASCII y glifos técnicos; otros alfabetos (griego, box-drawing) requieren la variante P1G.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Licencia Swift Open License v1.0, distinta de Apache 2.0; es necesario revisar los términos para uso comercial antes de desplegar en producción.
- No es un lanzamiento oficial de UkisAI; es una build de terceros verificada por el autor mediante SHA-256 y smoke test.
- El contexto configurado en Ollama es de 16.384 tokens; superarlo puede provocar degradación o errores.
- La decodificación especulativa requiere `draft_num_predict 4`; con `0` se desactiva y se pierde la aceleración.
- En Unsloth Studio se recomienda una petición concurrente al usar MTP; la concurrencia alta puede degradar el rendimiento.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M-MTP
- Repo completo de variantes: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M
- Variante con cabeza MTP1: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M-MTP1
- Modelo base (GGUF): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE

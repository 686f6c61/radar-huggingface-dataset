# AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G2-MTP

## Resumen

Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G2-MTP es una cuantización GGUF IQ3_S de un modelo de lenguaje de 27B parámetros derivado de la familia Qwen3.8, publicada por el usuario AlGe sobre el modelo base de UkisAI. El modelo incorpora dos innovaciones técnicas principales: GSQ-RCO (una variante de cuantización con poda de vocabulario y reordenación de canales) y una cabeza MTP (Multi-Token Prediction) que habilita decodificación especulativa nativa en llama.cpp. El archivo pesa 11,634 GB y contiene 142.085 tokens de vocabulario.

La variante P1G2 se distingue por su política de vocabulario: combina el conjunto P1G (con caracteres Latin-1 y Latin Extended-A añadidos) con el conjunto P2, lo que la hace adecuada para texto mixto en latín y código. Es la más grande de las cinco variantes de poda, con solo un 0,5% más de tamaño que la variante mínima P1M. El modelo está pensado para ejecución local en llama.cpp y Ollama, con soporte de decodificación especulativa mediante la cabeza MTP embebida.

La relevancia de esta ficha radica en que documenta un caso de cuantización agresiva (IQ3_S) sobre un modelo de 27B que cabe en 11,6 GB, permitiendo su despliegue en GPUs de consumo con 12-16 GB de VRAM. No obstante, se trata de un artefacto de cuantización de terceros, no de un lanzamiento oficial de UkisAI ni de Alibaba, y su licencia (Swift Open License v1.0) no es la Apache 2.0 del modelo Qwen subyacente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8) con cabeza MTP para decodificación especulativa |
| Parámetros totales | 26.232.851.456 (26,2B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (configurado en el archivo `params` de Ollama); contexto nativo del modelo base no disponible |
| Tipos de cuantización | IQ3_S (GSQ-RCO con poda de vocabulario) |
| Idiomas soportados | Inglés (según model card); vocabulario ampliado con Latin-1 y Latin Extended-A para texto mixto en latín |
| Licencia | Swift Open License v1.0 (modelo base Qwen bajo Apache 2.0) |
| Formato de pesos | GGUF (866 tensores, 11.633.994.208 bytes) |

## Arquitectura y entrenamiento

El modelo es una cuantización IQ3_S del modelo base `ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF`, que a su vez deriva de la arquitectura Qwen3.8. Se trata de un transformer denso de 26,2B parámetros con 64 bloques (blk.0 a blk.63) más una cabeza MTP adicional en `blk.64.nextn.*` compuesta por 15 tensores. La cabeza MTP permite la predicción de múltiples tokens por paso, habilitando decodificación especulativa sin necesidad de un modelo draft separado.

La innovación técnica principal es GSQ-RCO, que combina cuantización IQ3_S con poda de vocabulario (vocabulary pruning) y reordenación de canales. La variante P1G2 emplea una política de vocabulario que une los conjuntos P1G (con Latin-1 y Latin Extended-A) y P2, resultando en 142.085 tokens. Según la model card, 864 de los 866 tensores son byte-idénticos al fuente IQ3_S, y se preserva `qwen35.nextn_predict_layers`. No se dispone de información sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés, con soporte mejorado para texto mixto en latín (Latin-1 y Latin Extended-A) gracias a la política de vocabulario P1G2.
- Codificación agéntica (agentic coding): el tag `agentic-coding` sugiere capacidades orientadas a tareas de código multi-paso, aunque no se detallan en la model card.
- Decodificación especulativa nativa mediante cabeza MTP, con `draft_num_predict 4` configurado por defecto en Ollama.
- Compatibilidad con llama.cpp y Ollama para despliegue local.
- Soporte de etiquetas think (modo de razonamiento) heredado del modelo base Qwen3.8, aunque no se confirma explícitamente en la model card.
- No se documenta soporte de tool calling, function calling, visión, audio ni capacidades multilingües más allá del inglés y latín.

## Casos de uso

- Asistencia de código en local: el modelo puede integrarse en entornos de desarrollo con llama.cpp u Ollama para autocompletado y generación de código, aprovechando la decodificación especulativa MTP para reducir latencia en GPUs de consumo.
- Procesamiento de texto mixto latín-inglés: la política de vocabulario P1G2 (con Latin-1 y Latin Extended-A) lo hace adecuado para documentos que combinan inglés con caracteres acentuados, nombres propios europeos o texto técnico con símbolos latinos.
- Despliegue en estaciones de trabajo con VRAM limitada: con 11,6 GB en IQ3_S, cabe en GPUs de 12-16 GB, permitiendo inferencia local sin dependencia de la nube.
- Prototipado de agentes conversacionales: el tag `agentic-coding` y el contexto de 16K tokens permiten gestionar conversaciones multi-turno con historial moderado en tareas de asistencia técnica.
- Experimentación con decodificación especulativa: la cabeza MTP embebida sirve como banco de pruebas para comparar estrategias de drafting (greedy vs. probabilística) en llama.cpp.
- Evaluación de cuantizaciones GSQ-RCO: investigadores que estudien el impacto de la poda de vocabulario y la reordenación de canales pueden usar esta variante como referencia frente a las otras cuatro políticas (P1M, P1G, P2, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que "no hay benchmark en GPU para este archivo exacto" y que las mediciones de las dos cabezas MTP se realizaron sobre el par P1G en el repositorio completo, donde empatan bajo drafts greedy. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,6 GB solo para los pesos en IQ3_S; con overhead de contexto (16K tokens) y KV cache, se recomienda un mínimo de 14-16 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB), A100 (40/80 GB) para mayor margen de contexto y throughput.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más (RTX 4080, 4070 Ti Super, 4060 Ti 16 GB). En GPUs de 12 GB (RTX 3060 12 GB, 4070) requeriría reducir contexto o usar offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (con `--spec-type ngram-mod,draft-mtp --spec-draft-n-max 4`), Ollama (`ollama run hf.co/AlGe/...`), Unsloth Studio (habilita MTP por defecto al detectar la cabeza).
- Latencia y throughput: no disponibles. La model card no proporciona cifras de tokens por segundo ni latencia medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G2-MTP (este) | 26,2B | 16K (config. Ollama) | IQ3_S | Swift Open License v1.0 | Hugging Face (AlGe) |
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M | 26,2B | 16K (config. Ollama) | IQ3_S | Swift Open License v1.0 | Hugging Face (AlGe) |
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G2-MTP1 | 26,2B | 16K (config. Ollama) | IQ3_S | Swift Open License v1.0 | Hugging Face (AlGe) |
| Qwen3.8-27B (base, sin cuantizar) | ~27B | no disponible | BF16/FP16 | Apache 2.0 | Hugging Face (UkisAI / Alibaba) |

Las variantes P1M y P1G2-MTP1 son alternativas directas del mismo autor con distintas políticas de vocabulario y cabeza MTP (stock vs. reentrenada). El modelo base sin cuantizar ofrece la referencia de calidad, pero requiere ~54 GB en BF16, fuera del alcance de GPUs de consumo.

## Limitaciones y advertencias

- Es un artefacto de cuantización de terceros (AlGe), no un lanzamiento oficial de UkisAI ni de Alibaba; la model card lo declara explícitamente.
- La licencia Swift Open License v1.0 no es Apache 2.0; es necesario revisar `LICENSE`, `NOTICE` y `MODIFICATIONS.md` antes de uso comercial, ya que las restricciones no se detallan en la información disponible.
- El modelo solo declara soporte de inglés; el vocabulario ampliado con Latin-1/Ext-A mejora la tokenización de texto latino, pero no implica capacidades multilingües reales.
- La cuantización IQ3_S introduce pérdida de calidad respecto al modelo en BF16; no hay benchmarks que cuantifiquen esta degradación en esta variante concreta.
- Riesgo de alucinación inherente a modelos de 27B cuantizados a 3 bits; no se han publicado evaluaciones de fidelidad factual.
- La decodificación especulativa MTP requiere configuración específica (`draft_num_predict 4`); con `0` se desactiva y se pierde la ventaja de latencia.
- No hay benchmark en GPU para este archivo exacto; el rendimiento medido en las cabezas MTP se realizó sobre el par P1G, no sobre P1G2.
- Contexto configurado en 16K tokens en Ollama; superar este límite puede degradar la calidad o provocar errores, y no se confirma el contexto nativo máximo del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G2-MTP
- Modelo base (GGUF): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Repositorio completo de variantes: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M
- Variante con cabeza MTP reentrenada: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G2-MTP1
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE

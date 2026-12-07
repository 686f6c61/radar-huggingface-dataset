# AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P2-MTP1

## Resumen

Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P2-MTP1 es una cuantización GGUF en formato IQ3_S de un modelo de 27B (26.223.184.896 parámetros reales) derivado de la familia Qwen3.8 y publicado por el usuario AlGe. Se trata de una variante altamente especializada: aplica poda de vocabulario (vocabulary pruning) sobre el tokenizador original, conservando un vocabulario reducido de 141.141 tokens centrado en ASCII más acentos Latin-1 y Latin Extended-A, lo que la orienta a prosa europea y latina. El modelo base es la build GGUF de ukisai, y esta versión concreta incorpora una cabeza MTP1 (multi-token prediction) reentrenada procedente de un donante externo, pensada para habilitar decodificación especulativa en llama.cpp y Ollama.

La relevancia de esta ficha reside en su carácter de artefacto de inferencia optimizado: no es un modelo fundacional nuevo, sino un empaquetado de un solo archivo (11,63 GB) que combina cuantización agresiva de 3 bits, vocabulario podado y decodificación especulativa integrada. Esto lo hace interesante para desarrolladores que necesitan ejecutar un modelo de ~27B en hardware de consumo o en entornos con restricciones de memoria, a costa de renunciar a cobertura multilingüe amplia y a parte de la fidelidad de la cuantización.

La licencia es Swift Open License v1.0 (marcada como "other" en Hugging Face), con la base Qwen bajo Apache 2.0 según la model card. No es un lanzamiento oficial de UkisAI, y el autor lo declara explícitamente. El modelo está etiquetado para generación de texto y agentic coding, con soporte declarado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8), con cabeza MTP1 para decodificacion especulativa; cuantizacion GGUF IQ3_S |
| Parametros totales | 26.223.184.896 (~26,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor `num_ctx` por defecto en el repo de Ollama); maximo nativo no disponible |
| Tipos de cuantizacion | IQ3_S (esta build); el repo base ofrece otras variantes GGUF |
| Idiomas soportados | Ingles (unico idioma declarado); orientado a prosa europea/latina por vocabulario |
| Licencia | Swift Open License v1.0 (base Qwen bajo Apache 2.0) |
| Formato de pesos | GGUF (un solo archivo, 11.629.686.432 bytes) |
| Vocabulario | 141.141 tokens (podado; ASCII + Latin-1 + Latin Extended-A) |
| SHA-256 | f9164e93484253f345a509fc10c3de77305c8324340de0d15e35ece2b37ddf13 |
| Libreria | gguf / llama.cpp |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de la familia Qwen3.8 con aproximadamente 26,2B parámetros. Sobre esa base, esta build introduce dos modificaciones principales. La primera es la poda de vocabulario (vocabulary pruning): el tokenizador se reduce a 141.141 tokens, conservando ASCII, Latin-1 y Latin Extended-A, y eliminando 20 tokens Unicode de flechas y relaciones que sí mantiene la variante P1M. La segunda es la sustitución de la cabeza MTP por una versión reentrenada (MTP1) procedente de un donante (Safasfly/lnieuwenhuis), que habilita decodificación especulativa con borradores multi-token.

El proceso de verificación reportado por el autor es concreto: 15/15 tensores de la cabeza `blk.64.*` coinciden con el donante, 851/851 tensores no-cabeza coinciden con el archivo stock-MTP P2, y el tokenizador no se modificó antes del trasplante de cabeza. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO para el modelo base. La innovación técnica destacable es la combinación de cuantización IQ3_S con vocabulario podado y decodificación especulativa embebida, verificada con llama.cpp b12359.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline declarado `text-generation` y tag `conversational`.
- Codificación agéntica (agentic coding), según los tags del repo; orientado a tareas de código multi-paso.
- Decodificación especulativa mediante cabeza MTP1 embebida, con `draft_num_predict 4` configurado por defecto en Ollama.
- Razonamiento multi-paso y soporte de agentes (declarado vía tag `agentic-coding`).
- Prosa europea y latina mejorada por el vocabulario podado (ASCII + Latin-1 + Latin Extended-A).
- Compatibilidad con endpoints (`endpoints_compatible` en tags).
- No se declara soporte de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Generación de prosa en lenguas europeas: el vocabulario podado conserva Latin-1 y Latin Extended-A, lo que reduce la fragmentación de tokens en textos con acentos y caracteres propios del español, francés, alemán o portugués, mejorando la eficiencia por token frente a tokenizadores Unicode completos.
- Asistencia de código en local: con 11,63 GB en disco y cuantización IQ3_S, puede desplegarse en estaciones de trabajo con GPU de consumo para autocompletado, revisión de parches y generación de tests en pipelines de desarrollo.
- Agentes de codificación multi-paso: la cabeza MTP1 y la decodificación especulativa reducen la latencia en generación de borradores, lo que resulta adecuado para bucles agénticos donde se encadenan muchas llamadas cortas.
- Chat conversacional con contexto medio: los 16.384 tokens de contexto por defecto permiten conversaciones multi-turno con historial moderado, suficiente para atención al cliente o asistentes técnicos sin documentos muy extensos.
- Despliegue en hardware limitado: al ser un único archivo GGUF de 11,63 GB, encaja en escenarios de inferencia en CPU o GPU con VRAM ajustada mediante llama.cpp u Ollama, sin necesidad de infraestructura de servidor.
- Experimentación con decodificación especulativa: sirve como banco de pruebas para comparar cabezas MTP reentrenadas frente a cabezas stock en tareas de agente y chat, dado que el autor reporta métricas A/B del donante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas A/B del donante de la cabeza MTP sobre la variante P2: +13,3% en agente en caliente (warm), +12,4% en chat y +7,9% en longitud aceptada en held-out. No hay datos de MMLU, HumanEval, GSM8K ni similares, ni benchmark de GPU sobre este archivo exacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el archivo pesa 11,63 GB, por lo que se requiere al menos esa cantidad de memoria (GPU o RAM) más overhead de contexto y caché KV.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU de 16 GB o superior (RTX 4080/4090, A100, H100) permitiría carga completa con margen para contexto.
- ¿Cabe en GPU de consumo? Probablemente en GPUs de 16 GB o más con cuantización IQ3_S, aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: llama.cpp (verificado con b12359), Ollama (`ollama run hf.co/AlGe/...`), Unsloth Studio (GUI, con MTP activado por defecto). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles para este archivo exacto; el autor indica que no hay benchmark de GPU sobre él.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P2-MTP1 | ~26,2B | 16.384 (por defecto) | IQ3_S | Swift Open License v1.0 | Vocabulario podado, cabeza MTP1 reentrenada |
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1 | ~26,2B | no disponible | IQ3_S | Swift Open License v1.0 | Build recomendada por el autor para código |
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P2-MTP | ~26,2B | no disponible | IQ3_S | Swift Open License v1.0 | Gemela con cabeza stock |
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M | ~26,2B | no disponible | IQ3_S | Swift Open License v1.0 | Variante con 20 tokens Unicode de flechas extra |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las métricas A/B del donante citadas en la model card.

## Limitaciones y advertencias

- Idioma: solo se declara inglés; el vocabulario podado elimina cobertura Unicode amplia, lo que degrada el rendimiento en idiomas no latinos (cirílico, árabe, CJK, etc.).
- Cuantización agresiva: IQ3_S de 3 bits introduce pérdida de fidelidad frente a pesos originales; no apto para tareas que requieran máxima precisión numérica o de razonamiento.
- Alucinación: no hay evaluación publicada de tasas de alucinación en la información disponible.
- Licencia: Swift Open License v1.0 es una licencia "other" no estándar; es necesario revisar `LICENSE`, `NOTICE` y `MODIFICATIONS.md` antes de uso comercial. La base Qwen está bajo Apache 2.0, pero la licencia del empaquetado puede imponer restricciones adicionales.
- No es un lanzamiento oficial de UkisAI; el autor lo declara explícitamente, lo que implica ausencia de soporte o garantías del desarrollador original.
- Decodificación especulativa: requiere configuración específica (`draft_num_predict 4`); con `0` se desactiva. El autor indica que la cabeza stock es más rápida con muestreo probabilístico de borradores, por lo que la ventaja de MTP1 no es universal.
- Sin benchmark de GPU sobre este archivo exacto; el rendimiento real en producción debe medirse.
- Contexto por defecto de 16.384 tokens puede ser insuficiente para documentos largos o agentes con historial extenso.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P2-MTP1
- Repo de variantes completo: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M
- Build recomendada para código (P1G-MTP1): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1
- Gemela con cabeza stock (P2-MTP): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P2-MTP
- Modelo base GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE

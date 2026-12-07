# AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G2-MTP1

## Resumen

Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G2-MTP1 es una cuantización GGUF de un modelo de lenguaje de 27.000 millones de parámetros derivado de la familia Qwen3.8 y publicado por el usuario AlGe. Se trata de una build de un solo archivo (single-file GUI build) que combina la cuantización IQ3_S con una poda de vocabulario específica (denominada P1G2, que añade Latin-1 y Latin Extended-A al conjunto base P1G) y una cabeza MTP (multi-token prediction) reentrenada para decodificación especulativa integrada. El modelo base es ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF, y esta variante concreta se distribuye bajo la Swift Open License v1.0.

El modelo está orientado a generación de texto y, según la model card, rinde mejor en texto latino mixto combinado con código, lo que lo sitúa en el nicho del coding agéntico. Incorpora un vocabulario de 142.085 tokens resultante del proceso GSQ-RCO (vocabulary pruning) y una cabeza MTP1 que permite decodificación especulativa sin necesidad de un modelo draft separado, con `draft_num_predict 4` como valor recomendado.

La relevancia actual de esta ficha reside en que ejemplifica una tendencia creciente: variantes comunitarias que optimizan modelos base para despliegue local en llama.cpp y Ollama, con poda de vocabulario para reducir el tamaño del embedding y cabezas MTP para acelerar la inferencia. El archivo pesa 11,634 GB y cuenta con 1.313 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.8) con cabeza MTP1 integrada |
| Parametros totales | 26.232.851.456 (26,23 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (`num_ctx 16384` en la configuracion de Ollama) |
| Tipos de cuantizacion | IQ3_S (GGUF); el repo base ofrece otras variantes |
| Idiomas soportados | en (inglés); el vocabulario P1G2 incluye Latin-1 y Latin Extended-A para texto europeo |
| Licencia | swift-open-license-1.0 (base Qwen bajo Apache 2.0) |
| Formato de pesos | GGUF (single-file, 11.633.994.208 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.8, cuantizado a IQ3_S mediante llama.cpp. La innovación principal de esta build es la sustitución de la cabeza MTP original por una cabeza MTP1 reentrenada, donada por Safasfly/lnieuwenhuis, que habilita decodificación especulativa integrada en el propio archivo GGUF. La verificación reportada indica que 15/15 tensores `blk.64.*` de la cabeza coinciden con el donante y que 851/851 tensores no-cabeza coinciden con el archivo stock-MTP P1G2, con el tokenizador sin cambios antes del trasplante.

El proceso GSQ-RCO implica una poda de vocabulario que reduce el conjunto de tokens a 142.085, con la variante P1G2 añadiendo cobertura de Latin-1 y Latin Extended-A sobre la base P1G. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La verificación se realizó con llama.cpp b12359 y no se reporta benchmark de GPU sobre este archivo exacto; en los hermanos P1M y P1G las dos cabezas empatan con drafts greedy, y la cabeza stock es más rápida con muestreo probabilístico de draft. El A/B del donante en P2 midió +13,3% en agente en caliente, +12,4% en chat y +7,9% en longitud aceptada en held-out.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline `text-generation` y tag `conversational`.
- Codificación agéntica: la model card lo etiqueta explícitamente como `agentic-coding` y lo recomienda para texto latino mixto más código.
- Decodificación especulativa integrada mediante cabeza MTP1, sin modelo draft externo, con `draft_num_predict 4`.
- Soporte de caracteres europeos (Latin-1 y Latin Extended-A) gracias al vocabulario P1G2, además de glifos ASCII y de codificación.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp, Ollama y Unsloth Studio.
- Capacidades multilingües limitadas: el campo `language` declara únicamente `en`, aunque el vocabulario ampliado cubre texto europeo.
- No se documentan capacidades de visión, audio, tool calling explícito ni modo thinking en la información disponible.

## Casos de uso

- Asistencia de código en local: el modelo puede generar y completar código en entornos sin conexión usando llama.cpp u Ollama, aprovechando su orientación a coding agéntico y su tamaño de 11,6 GB que cabe en GPUs de consumo con suficiente VRAM.
- Autocompletado y edición de código con decodificación especulativa: la cabeza MTP1 integrada permite acelerar la generación token a token con `draft_num_predict 4`, adecuada para IDE plugins que requieren baja latencia.
- Chat conversacional multi-turno: con 16.384 tokens de contexto puede mantener conversaciones con historial moderado, útil para asistentes técnicos en documentación o soporte interno.
- Procesamiento de texto europeo mixto: el vocabulario P1G2 con Latin-1 y Latin Extended-A lo hace adecuado para corpus con acentos y caracteres extendidos combinados con código, como documentación técnica en varios idiomas europeos.
- Pipelines de agentes de codificación: la orientación agentic-coding y el soporte en Unsloth Studio con MTP habilitado por defecto permiten integrarlo en flujos de razonamiento multi-paso para tareas de refactorización o generación de tests.
- Despliegue en estaciones de trabajo con GPU única: el formato GGUF single-file y la compatibilidad con Ollama (`ollama run hf.co/...`) facilitan prototipado rápido y evaluación local sin infraestructura de servidor.
- Experimentación con decodificación especulativa: investigadores pueden comparar la cabeza MTP1 reentrenada frente a la stock usando los flags `--spec-type ngram-mod,draft-mtp` de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas relativas del A/B del donante de la cabeza MTP1 (P2): +13,3% en agente en caliente, +12,4% en chat y +7,9% en longitud aceptada en held-out, sin valores absolutos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 11,634 GB, por lo que se requiere al menos ~12 GB de VRAM para cargarlo completo en GPU; con offloading parcial a CPU puede ejecutarse con menos.
- GPU recomendadas: tarjetas con 16 GB o más de VRAM (RTX 4080, RTX 4090, A100, H100) para inferencia totalmente en GPU; en GPUs de 12 GB (RTX 3060 12GB, RTX 4070) puede caber justo con contexto reducido.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más de VRAM, con margen ajustado en los de 12 GB.
- Opciones de despliegue: llama.cpp (verificado con b12359), Ollama (comando `ollama run hf.co/AlGe/...`), Unsloth Studio (habilita MTP por defecto); no se documenta soporte de vLLM ni TGI para este archivo GGUF.
- Latencia y throughput: no disponibles; no se reporta benchmark de GPU sobre este archivo exacto. La decodificación especulativa con MTP1 está pensada para reducir latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G2-MTP1 (este) | 26,23 B | 16.384 | IQ3_S GGUF | swift-open-license-1.0 | Hugging Face, 1.313 descargas |
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1 | no disponible | no disponible | IQ3_S GGUF | swift-open-license-1.0 | Hugging Face (variante hermana recomendada para coding) |
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G2-MTP | no disponible | no disponible | IQ3_S GGUF | swift-open-license-1.0 | Hugging Face (gemelo con cabeza stock) |
| ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF (base) | no disponible | no disponible | GGUF (varias) | swift-open-license-1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá del empate entre cabezas con drafts greedy y la ventaja de la cabeza stock con muestreo probabilístico, reportado en los hermanos P1M y P1G.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al ser un modelo derivado de Qwen, hereda los sesgos del base, no evaluados aquí.
- Riesgo de alucinación: no se reporta ninguna evaluación específica; aplican las limitaciones habituales de un modelo de 26 B cuantizado a IQ3_S, donde la cuantización agresiva puede degradar la fidelidad.
- Limitaciones de contexto e idioma: contexto de 16.384 tokens, moderado; el campo `language` declara solo inglés, aunque el vocabulario P1G2 cubre Latin-1 y Latin Extended-A, sin garantía de calidad en otros idiomas.
- Restricciones de licencia: Swift Open License v1.0 (no es una licencia permisiva estándar); la base Qwen está bajo Apache 2.0. Es necesario revisar `LICENSE`, `LICENSE-APACHE-2.0`, `NOTICE` y `MODIFICATIONS.md` antes de uso comercial.
- No es un release oficial de UkisAI; es una build comunitaria de AlGe, con verificación limitada a llama.cpp b12359 y sin benchmark de GPU sobre este archivo exacto.
- La decodificación especulativa requiere `draft_num_predict 4`; con `0` se deshabilita la cabeza MTP. El rendimiento relativo de la cabeza reentrenada frente a la stock depende del modo de muestreo de draft.
- La cuantización IQ3_S es de baja precisión; para producción sensible a calidad conviene evaluar variantes de mayor bit-depth del repo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G2-MTP1
- Repo de variantes completo: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M
- Variante recomendada para coding (P1G-MTP1): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1
- Gemelo con cabeza stock (P1G2-MTP): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G2-MTP
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE

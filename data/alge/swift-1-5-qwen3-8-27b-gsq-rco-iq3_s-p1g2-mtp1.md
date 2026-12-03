# AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G2-MTP1

## Resumen

Swift 1.5 Qwen3.8-27B es un modelo de lenguaje de 26.230 millones de parametros derivado de la familia Qwen3.8 y publicado por el usuario AlGe como cuantizacion GGUF lista para su uso en llama.cpp y Ollama. Esta ficha concreta corresponde a la variante GSQ-RCO IQ3_S con vocabulario P1G2 y cabeza MTP1 reentrenada, un build de fichero unico orientado a texto latino mixto y generacion de codigo. El modelo base es la cuantizacion de ukisai sobre el modelo Swift 1.5 Qwen3.8-27B.

La particularidad de esta variante es el uso de GSQ (una tecnica de cuantizacion propia del autor) y RCO, junto con una poda de vocabulario que reduce el tokenizer a 142.085 tokens e incorpora Latin-1 y Latin Extended-A, lo que mejora la cobertura de texto europeo. Ademas, incorpora una cabeza MTP1 (multi-token prediction) reentrenada a partir de un donante externo, que permite decodificacion especulativa y acelera la generacion.

Es relevante para desarrolladores que necesitan desplegar un modelo de ~27B en hardware de consumo con cuantizacion agresiva (11,6 GB) y aceleracion por speculative decoding, manteniendo capacidades de codigo agente y conversacion. La licencia es Swift Open License v1.0, no Apache, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8), con cabeza MTP1 para prediccion multi-token |
| Parametros totales | 26.232.851.456 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (GSQ-RCO) en este repo; variantes P1G, P1G2 y stock-head en el repo completo |
| Idiomas soportados | en (ingles declarado); el vocabulario anade Latin-1 y Latin Extended-A para texto europeo |
| Licencia | swift-open-license-1.0 (base Qwen bajo Apache 2.0) |
| Formato de pesos | GGUF (fichero unico de 11.633.994.208 bytes) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.8, un transformer denso de aproximadamente 26.230 millones de parametros. Sobre esa base, el autor aplica GSQ (un esquema de cuantizacion propietario) y RCO, y realiza una poda de vocabulario que deja el tokenizer en 142.085 tokens, enriquecido con caracteres Latin-1 y Latin Extended-A. El objetivo declarado es cubrir tanto texto europeo como glifos de programacion, lo que explica su orientacion a "mixed Latin text plus coding".

La innovacion principal es la sustitucion de la cabeza MTP por una MTP1 reentrenada procedente del donante Safasfly/lnieuwenhuis. La model card verifica que los 15 tensores `blk.64.*` de la cabeza coinciden con el donante y que los 851 tensores no-cabeza coinciden con el fichero P1G2 de cabeza stock, y que el tokenizer no se modifico antes del trasplante. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La verificacion se realizo con llama.cpp b12359.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Generacion de codigo y asistencia a programacion agente (tag agentic-coding).
- Decodificacion especulativa mediante la cabeza MTP1 (speculative-decoding, mtp1).
- Cobertura mejorada de texto latino y europeo gracias al vocabulario P1G2 con Latin-1 y Latin Extended-A.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de vision, audio o thinking mode: no disponible en la informacion.
- Capacidades multilingues: limitadas a ingles declarado mas cobertura de caracteres europeos por vocabulario.

## Casos de uso

- Asistencia de codigo en local: el modelo esta etiquetado como agentic-coding y su cuantizacion IQ3_S de 11,6 GB permite ejecutarlo en una GPU de consumo, integrandolo en editores o CLI de programacion.
- Generacion de texto en lenguas europeas: el vocabulario P1G2 con Latin-1 y Latin Extended-A reduce la fragmentacion de tokens en textos con acentos y caracteres extendidos, util para procesamiento de documentos europeos.
- Despliegue en Ollama para prototipado: la model card proporciona el comando `ollama run` directo y fija `draft_num_predict 4`, lo que facilita pruebas rapidas sin infraestructura dedicada.
- Inferencia acelerada con llama.cpp: el uso de `--spec-type draft-mtp,ngram-mod --spec-draft-n-max 4` permite aprovechar la cabeza MTP1 para reducir latencia en generacion interactiva.
- Chatbot conversacional de un solo usuario: la recomendacion de "keep one request at a time" lo orienta a asistentes personales o demos con baja concurrencia.
- Experimentacion con cuantizacion GSQ: util para investigadores que quieran evaluar el impacto de GSQ-RCO frente a cuantizaciones estandar en tareas de codigo y texto mixto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una medicion A/B del donante de la cabeza MTP1: +13,3% en agente en caliente, +12,4% en chat y +7,9% en longitud aceptada en held-out. No hay benchmark de GPU sobre este fichero exacto.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 11,634 GB, por lo que se necesita al menos ~12 GB de VRAM o memoria unificada para cargarlo completo; con offloading parcial a RAM puede ejecutarse en GPUs menores.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para carga completa; A100 o H100 sobredimensionadas para este tamano; GPUs de 16 GB como RTX 4080 pueden requerir offloading.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM, con margen ajustado en 12 GB.
- Opciones de despliegue: llama.cpp (verificado con b12359) y Ollama; vLLM y TGI no estan confirmados en la informacion.
- Latencia y throughput: no disponibles para este fichero exacto; la decodificacion especulativa MTP1 deberia mejorar el throughput respecto a la cabeza stock segun las cifras del donante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1G2 MTP1 (este) | 26,23 B | no disponible | IQ3_S GGUF 11,6 GB | Swift Open License 1.0 | Hugging Face, Ollama |
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1G-MTP1 | ~26,23 B | no disponible | IQ3_S GGUF | Swift Open License 1.0 | Hugging Face (recomendado por el autor para codigo) |
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S stock-head | ~26,23 B | no disponible | IQ3_S GGUF | Swift Open License 1.0 | Hugging Face (repo de variantes) |

No se dispone de datos de benchmarks para establecer una comparacion de rendimiento con modelos de otras familias.

## Limitaciones y advertencias

- La licencia Swift Open License v1.0 no es Apache 2.0; es necesario revisar `LICENSE`, `NOTICE` y `MODIFICATIONS.md` antes de un uso comercial.
- No es un lanzamiento oficial de UkisAI, sino una modificacion de terceros; el soporte y la trazabilidad dependen del autor.
- Idioma declarado unicamente ingles; el soporte real de otras lenguas no esta verificado.
- La cuantizacion IQ3_S es agresiva y puede degradar la calidad frente a cuantizaciones mayores (Q4, Q5, Q8).
- La cabeza MTP1 procede de un donante externo y su verificacion se limita a coincidencia de tensores y a pruebas con llama.cpp b12359; no hay benchmark de GPU sobre este fichero.
- Recomendado un solo request simultaneo; no apto para alta concurrencia sin validacion adicional.
- Riesgo de alucinacion inherente a modelos de este tamano y cuantizacion; no se documentan sesgos especificos.
- Longitud de contexto no disponible, lo que impide garantizar ventanas largas en produccion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G2-MTP1
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Repo de variantes completo: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M
- Variante recomendada para codigo: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE

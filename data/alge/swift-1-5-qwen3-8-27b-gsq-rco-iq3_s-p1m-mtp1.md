# AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M-MTP1

## Resumen

Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M-MTP1 es una cuantizacion GGUF de un modelo de lenguaje de 27B parametros derivado de la familia Qwen3, publicada por el usuario AlGe sobre el modelo base de UkisAI. El modelo combina tres tecnicas: poda de vocabulario (vocabulary pruning) para reducir el tamano del embedding, un esquema de cuantizacion GSQ-RCO en formato IQ3_S, y una cabeza MTP (multi-token prediction) reentrenada para habilitar decodificacion especulativa en llama.cpp.

El resultado es un fichero unico de 11,576 GB con 129.272 tokens de vocabulario, pensado para ejecutarse en hardware de consumo con llama.cpp u Ollama. La cabeza MTP permite generar varios tokens por paso de verificacion, lo que incrementa el throughput sin cambiar el modelo base. Segun el autor, la cabeza donante aporta mejoras medidas de +13,3% en tareas agente en caliente, +12,4% en chat y +7,9% en longitud aceptada en held-out.

Es relevante porque demuestra un flujo de trabajo reproducible para injertar cabezas de decodificacion especulativa en modelos cuantizados de gran tamano, manteniendo un unico fichero desplegable y verificando la integridad tensor a tensor (851/851 tensores no-cabeza coinciden con el fichero stock, 15/15 tensores de la cabeza coinciden con el donante). No es un lanzamiento oficial de UkisAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), con cabeza MTP adicional |
| Parametros totales | 26.101.646.336 (26,1B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (GSQ-RCO), fichero unico de 11,576 GB |
| Idiomas soportados | en (ingles) |
| Licencia | swift-open-license-1.0 (base Qwen bajo Apache 2.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3 con aproximadamente 26,1B parametros. Sobre el se aplica una poda de vocabulario (P1M) que reduce el espacio de tokens a 129.272, lo que disminuye el tamano de la matriz de embedding y acelera la inferencia en CPU y GPU de gama media. La cuantizacion GSQ-RCO en formato IQ3_S reduce el peso a 11,576 GB manteniendo precision aceptable para tareas de codigo y matematicas.

La innovacion principal es la sustitucion de la cabeza MTP original por una cabeza MTP1 reentrenada, procedente de los donantes Safasfly/lnieuwenhuis. Esta cabeza habilita decodificacion especulativa en llama.cpp mediante el flag `--spec-type draft-mtp,ngram-mod --spec-draft-n-max 4`, generando hasta cuatro tokens draft por paso. El autor verifico que los 851 tensores no-cabeza son identicos al fichero stock y que los 15 tensores `blk.64.*` de la cabeza coinciden con el donante, y que el tokenizer no se modifico antes del injerto. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico y codigo, segun el autor "best at English code with math".
- Soporte de decodificacion especulativa via cabeza MTP1 (hasta 4 tokens draft por paso).
- Flujo agente y de codificacion agentica (tag `agentic-coding`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de vocabulario ASCII con flechas, desigualdades, operadores de conjuntos y tipografia.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- No se documenta soporte de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Asistencia de codigo en local: el modelo puede generar y completar codigo en ingles con soporte de matematicas, adecuado para entornos de desarrollo sin conexion gracias al fichero unico GGUF de 11,576 GB.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion IQ3_S permite cargar el modelo en GPUs con 12-16 GB de VRAM, habilitando inferencia local para prototipos.
- Agentes de codificacion multi-paso: el tag `agentic-coding` y la cabeza MTP1 con decodificacion especulativa reducen la latencia en bucles de razonamiento iterativo.
- Chat conversacional de un solo usuario: el autor recomienda mantener una peticion a la vez, lo que encaja en asistentes personales o herramientas de escritorio.
- Evaluacion de tecnicas de cuantizacion: util para investigadores que comparan GSQ-RCO frente a otros esquemas IQ en tareas de codigo y matematicas.
- Pruebas de decodificacion especulativa en llama.cpp: sirve como banco de pruebas reproducible para medir el impacto de cabezas MTP injertadas en modelos cuantizados.
- Generacion de documentacion tecnica en ingles con notacion matematica (flechas, desigualdades, operadores de conjuntos) gracias al vocabulario ASCII extendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente mediciones A/B de la cabeza MTP donante:

| Metrica | Mejora reportada |
|---|---|
| Agente en caliente (warm) | +13,3% |
| Chat | +12,4% |
| Longitud aceptada en held-out | +7,9% |

No hay benchmark de GPU para este fichero exacto; la verificacion se realizo con llama.cpp b12359.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12-14 GB en IQ3_S (fichero de 11,576 GB mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 4090 (24 GB) para holgura con contexto largo; RTX 4080/4070 Ti (16 GB) para contexto moderado; A100/H100 no necesarias pero validas para despliegue multiusuario.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas, con contexto reducido.
- Opciones de despliegue: llama.cpp (recomendado, con flags de decodificacion especulativa), Ollama (`ollama run hf.co/AlGe/...`), GUI con soporte MTP.
- Latencia y throughput: no disponibles de forma absoluta; la mejora relativa por MTP es de +7,9% a +13,3% segun el donante. El autor recomienda una peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B IQ3_S P1M-MTP1 (este) | 26,1B | no disponible | IQ3_S, 11,576 GB | swift-open-license-1.0 | Hugging Face, GGUF |
| Swift-1.5-Qwen3.8-27B IQ3_S P1G-MTP1 | 26,1B | no disponible | IQ3_S | swift-open-license-1.0 | Hugging Face (recomendado por el autor para codigo) |
| Qwen3 base (familia) | ~27B | no disponible | multiples | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; no apto para produccion en castellano u otros idiomas.
- Riesgo de alucinacion inherente a modelos de 27B cuantizados a IQ3_S; la perdida de precision puede agravarse en tareas de razonamiento largo.
- La licencia swift-open-license-1.0 no es Apache 2.0; es necesario revisar `LICENSE`, `NOTICE` y `MODIFICATIONS.md` antes de uso comercial. La base Qwen si esta bajo Apache 2.0.
- No es un lanzamiento oficial de UkisAI; el autor lo declara explicitamente.
- La cabeza MTP1 procede de donantes externos (Safasfly/lnieuwenhuis); su comportamiento puede diferir del modelo original.
- Recomendado un solo request concurrente; no disenado para servir multiples usuarios en produccion.
- No hay benchmark de GPU para este fichero exacto; el rendimiento real puede variar.
- El contexto maximo no esta documentado en la informacion disponible.
- La poda de vocabulario puede degradar el rendimiento en dominios con vocabulario especializado fuera del conjunto ASCII/matematico.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M-MTP1
- Repo de variantes completo: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M
- Variante recomendada para codigo (P1G-MTP1): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE
- Donante de la cabeza MTP: Safasfly/lnieuwenhuis (referenciado en la model card)

# AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1

## Resumen

Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1 es una cuantizacion GGUF de tipo IQ3_S del modelo Swift 1.5 Qwen3.8-27B, un derivado de la familia Qwen3.8 con 26.109.305.856 parametros totales (unos 26,1 mil millones). Lo publica el usuario AlGe sobre el trabajo previo de ukisai, y esta pensado para ejecutarse en llama.cpp y Ollama con un unico fichero de 11,579 GB. La variante combina una politica de vocabulario denominada P1G (poda de vocabulario con ASCII, matematicas, griego, dibujo de cajas, glifos de estado, unidades y moneda) con una cabeza MTP1 reentrenada para decodificacion especulativa.

El modelo esta orientado a "agentic coding" y trabajo de conocimiento: identificadores en griego, salida en arbol o cajas, glifos de estado y unidades. Su contexto nativo es de 262.144 tokens con `qwen35.rope.freq_base=10.000.000`, sin necesidad de YaRN. La licencia es Swift Open License v1.0 sobre una base Qwen bajo Apache 2.0, y no se trata de un lanzamiento oficial de UkisAI.

Es relevante porque demuestra una via practica para acelerar la inferencia de un modelo de ~26B en hardware de consumo (16 GB de VRAM) mediante decodificacion especulativa con cabeza MTP integrada, a costa de una politica de vocabulario especializada y de un formato de cuantizacion agresivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.8 (según tags `qwen3_8`); no disponible el detalle exacto de capas |
| Parametros totales | 26.109.305.856 (~26,1B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos (`qwen35.rope.freq_base=10.000.000`) |
| Tipos de cuantizacion | IQ3_S (este fichero); el repo base ofrece variantes de politica P1, P1M, P2 y P1G2 |
| Idiomas soportados | Ingles (`en`) declarado; el vocabulario P1G incluye griego, ASCII, matematicas, unidades y moneda |
| Licencia | Swift Open License v1.0 (base Qwen bajo Apache 2.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Se trata de un transformer denso de ~26B parametros derivado de Qwen3.8, cuantizado a IQ3_S en un unico fichero GGUF de 11,579 GB. La innovacion principal no esta en el entrenamiento base sino en dos modificaciones de inferencia: (1) una poda de vocabulario llamada P1G, que parte de P1M y anade letras griegas, dibujo de cajas, glifos de estado, unidades y moneda, con un coste de 748 tokens (~3,4 MB) sobre P1M y evitando fallbacks de 2-4 bytes para esos caracteres; y (2) una cabeza MTP1 (Multi-Token Prediction) reentrenada, copiada byte a byte del repo de variante completa `AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M`, donada por Safasfly/lnieuwenhuis.

La verificacion reportada por el autor es detallada: 15/15 tensores `blk.64.*` de la cabeza coinciden con el donante, 851/851 tensores no-cabeza coinciden con el fichero P1G de cabeza stock, y 1.878/1.878 piezas del tokenizer son identicas antes del trasplante de cabeza. La validacion se hizo con llama.cpp b12359. No se detalla el dataset de entrenamiento base ni si hubo RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y de codigo, con enfasis en "agentic coding" y trabajo de conocimiento.
- Soporte de identificadores en griego, salida en arbol/cajas, glifos de estado, unidades y moneda gracias al vocabulario P1G.
- Decodificacion especulativa mediante cabeza MTP1 integrada (aceleracion de generacion).
- Compatible con tool calling y flujos de agente multi-paso (por su orientacion a agentic coding).
- Capacidades multilingues limitadas: solo ingles declarado, con vocabulario extendido a griego y simbolos.
- Contexto largo nativo de 262.144 tokens, apto para repositorios y documentos extensos.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD o editores para autocompletar y refactorizar, apoyandose en su contexto de 262k tokens para razonar sobre repositorios completos y en la cabeza MTP1 para reducir latencia.
- Agentes de codigo autonomos: su orientacion a "agentic coding" y el soporte de tool calling lo hacen adecuado para tareas multi-paso como abrir issues, generar parches y ejecutar tests.
- Trabajo de conocimiento con notacion tecnica: el vocabulario P1G evita fallbacks al generar identificadores griegos, diagramas en cajas, unidades y simbolos de estado, util en documentacion tecnica y matematicas.
- Despliegue en estaciones de trabajo de 16 GB: con cuantizacion q4_0 del KV cache permite contextos de ~226k headless o ~75k con escritorio Windows, adecuado para asistentes locales sin GPU de datacenter.
- Servicio conversacional de bajo coste: al caber en una sola GPU de consumo, sirve para chatbots internos o prototipos con una peticion simultanea.
- Investigacion sobre decodificacion especulativa: sirve como banco de pruebas para medir aceptacion de borradores MTP y politicas de vocabulario en llama.cpp.
- Generacion de informes tecnicos con tablas y diagramas ASCII: la poda de vocabulario favorece salidas estructuradas sin caracteres corruptos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta unicamente una comparativa A/B del donante sobre la variante P2: +13,3% en agente en caliente, +12,4% en chat y +7,9% en longitud aceptada en held-out. No hay benchmark de GPU sobre este fichero exacto.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 11,579 GB; con KV cache f16 cabe ~56k de contexto headless o ~18k con escritorio Windows en 16 GB; con q8_0 ~113k / ~37k; con q4_0 ~226k / ~75k.
- Contexto completo de 262k requiere el fork de KV-streaming.
- GPU recomendadas: no disponibles de forma explicita; por tamano, encaja en GPUs de consumo de 16 GB (p. ej. RTX 4080/4090 con cuantizacion agresiva) y en A100/H100 para contexto completo.
- Cabe en GPU de consumo: si, con cuantizacion IQ3_S y KV cache reducido.
- Despliegue: llama.cpp (b12359 verificado), Ollama (`ollama run hf.co/...`), GUI con MTP/speculative decoding habilitado.
- Flags de llama.cpp: `--spec-type draft-mtp,ngram-mod --spec-draft-n-max 4`.
- Latencia y throughput: no disponibles; el autor no publica benchmark de GPU sobre este fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1 | ~26,1B | 262.144 | Swift Open License v1.0 | GGUF en HF |
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M (variante) | ~26,1B | 262.144 | Swift Open License v1.0 | GGUF en HF |
| Qwen3.8-27B base | ~27B | no disponible | Apache 2.0 | safetensors/GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el vocabulario extendido a griego y simbolos no implica competencia linguistica en otros idiomas.
- La cuantizacion IQ3_S introduce perdida de precision frente al modelo en f16 o bf16; no hay benchmark de calidad publicado para este fichero.
- No se debe anadir YaRN: el autor advierte que puede degradar la calidad y la aceptacion del borrador a 95k, ya que el contexto nativo ya es 262k.
- Las cifras de contexto maximo en 16 GB son estimaciones del autor y deben medirse con el monitor de VRAM del runtime.
- La licencia Swift Open License v1.0 no es Apache 2.0 pese a la base Qwen; revisar `LICENSE`, `NOTICE` y `MODIFICATIONS.md` antes de uso comercial.
- No es un lanzamiento oficial de UkisAI.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Recomendado mantener una peticion simultanea al usar MTP/speculative decoding.

## Enlaces

- Hugging Face: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1
- Repo de variante completa: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE

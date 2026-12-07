# AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1-MTP1

## Resumen

Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1-MTP1 es una cuantizacion GGUF de un modelo de lenguaje de aproximadamente 26.100 millones de parametros, derivado de la familia Swift 1.5 basada en Qwen3.8. La publica el usuario AlGe como build de un solo fichero orientado a interfaz grafica, partiendo del repositorio base de ukisai. El modelo incorpora una cabeza MTP (multi-token prediction) reentrenada que habilita decodificacion especulativa embebida, lo que reduce la latencia de generacion sin necesidad de un modelo borrador separado.

La variante concreta emplea una cuantizacion IQ3_S (aproximadamente 3 bits por peso) con poda de vocabulario P1, que reduce el vocabulario a 129.006 tokens y restringe la salida a ASCII estricto. Esta pensada para cargas de trabajo de codigo y agente en ingles puro, donde no se requiere tipografia Unicode ni matematicas con simbolos especiales, y donde prima el tamano de fichero minimo (11,574 GB).

Su relevancia actual radica en la combinacion de cuantizacion agresiva, poda de vocabulario y decodificacion especulativa integrada, que permite ejecutar un modelo de 27B en hardware de consumo con aceleracion de generacion. No es un lanzamiento oficial de UkisAI y su licencia es la Swift Open License 1.0, distinta de la Apache 2.0 del modelo Qwen subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8) con cabeza MTP para decodificacion especulativa |
| Parametros totales | 26.098.922.496 (aprox. 26,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurado por defecto en Ollama via `num_ctx`) |
| Tipos de cuantizacion | IQ3_S (unica en este repo; el repo base ofrece otras variantes) |
| Idiomas soportados | ingles (en) |
| Licencia | swift-open-license-1.0 (base Qwen bajo Apache 2.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 26,1B parametros heredado de Qwen3.8, cuantizado a IQ3_S mediante la herramienta GSQ (cuantizacion con poda de vocabulario). La modificacion clave respecto al modelo base es la incorporacion de una cabeza MTP1 reentrenada, trasplantada desde el donante Safasfly/lnieuwenhuis. La verificacion reportada confirma que los 15 tensores `blk.64.*` de la cabeza coinciden con el donante y que los 851 tensores no pertenecientes a la cabeza coinciden con el fichero P1 de cabeza estandar, con tokenizador inalterado antes del trasplante.

La poda de vocabulario P1 reduce el vocabulario a 129.006 tokens y restringe la salida a ASCII estricto, eliminando tipografia Unicode y simbolos matematicos especializados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La innovacion tecnica destacable es la decodificacion especulativa embebida: la cabeza MTP actua como borrador interno con `draft_num_predict 4`, eliminando la necesidad de un modelo borrador externo.

## Capacidades

- Generacion de texto y razonamiento en ingles, heredadas del modelo Qwen3.8 base.
- Generacion de codigo y tareas de codificacion agentica (tag `agentic-coding`).
- Decodificacion especulativa integrada mediante cabeza MTP1, con hasta 4 tokens borrador por paso.
- Salida restringida a ASCII estricto: adecuada para codigo y texto plano en ingles.
- Compatible con tool calling y function calling (capacidad heredada del modelo base, no verificada en esta ficha).
- Soporte de conversacion multi-turno dentro de la ventana de 16.384 tokens.
- No soporta vision, audio ni tipografia Unicode o simbolos matematicos especializados.

## Casos de uso

- Asistencia de codigo en IDE: el modelo genera y completa codigo en ingles puro con salida ASCII, lo que evita problemas de codificacion en editores y pipelines de CI/CD.
- Agente de codificacion autonomo: la cabeza MTP1 acelera la generacion de pasos intermedios en bucles multi-paso, reduciendo la latencia por iteracion en tareas de refactorizacion o correccion de tests.
- Despliegue en estacion de trabajo con GPU de consumo: el fichero de 11,574 GB cabe en GPUs de 16 GB o mas con cuantizacion IQ3_S, permitiendo inferencia local sin servidores dedicados.
- Generacion de documentacion tecnica y comentarios de codigo en ingles, donde la restriccion ASCII es una ventaja para ficheros fuente y READMEs.
- Automatizacion de tareas de shell y scripting: el modelo puede generar comandos y scripts en texto plano ASCII, integrable en herramientas de linea de comandos.
- Prototipado rapido con Ollama o llama.cpp: la configuracion por defecto (`num_ctx 16384`, `draft_num_predict 4`) permite arrancar un asistente conversacional local en minutos.
- Evaluacion de tecnicas de decodificacion especulativa: util para investigadores que comparan cabezas MTP reentrenadas frente a cabezas estandar en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta unicamente mediciones de la cabeza MTP del donante en la variante P2: +13,3% en agente en caliente, +12,4% en chat y +7,9% en longitud aceptada en held-out. No hay benchmark de GPU sobre este fichero exacto; en los hermanos P1M y P1G ambas cabezas empatan con borradores greedy, y la cabeza estandar es mas rapida con muestreo probabilistico de borradores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12-13 GB con la cuantizacion IQ3_S (fichero de 11,574 GB mas overhead de contexto y cache KV).
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 3090 (24 GB); A100 y H100 para despliegues multiusuario.
- Cabe en GPU de consumo de 16 GB o superior; en 12 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (verificado con build b12359), Ollama (comando `ollama run hf.co/...`), Unsloth Studio (habilita MTP por defecto al detectar la cabeza).
- Flags de llama.cpp: `--spec-type ngram-mod,draft-mtp --spec-draft-n-max 4`.
- Latencia y throughput: no disponibles para este fichero exacto; la decodificacion especulativa con MTP1 reduce la latencia frente a generacion autoregresiva estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B-GSQ-RCO IQ3_S P1-MTP1 (este) | 26,1B | 16.384 | IQ3_S, ASCII estricto, MTP1 | swift-open-license-1.0 | GGUF en HF |
| Swift-1.5-Qwen3.8-27B-GSQ-RCO IQ3_S P1G-MTP1 | 26,1B | 16.384 | IQ3_S, P1G (recomendado para codigo) | swift-open-license-1.0 | GGUF en HF |
| Swift-1.5-Qwen3.8-27B-GSQ-RCO IQ3_S P1-MTP | 26,1B | 16.384 | IQ3_S, cabeza estandar | swift-open-license-1.0 | GGUF en HF |
| Qwen3.8 base (familia) | no disponible | no disponible | multiples | Apache 2.0 | safetensors en HF |

Los tres builds Swift comparten pesos y solo difieren en la cabeza MTP y el vocabulario; el P1G-MTP1 es el recomendado por el autor para codigo.

## Limitaciones y advertencias

- Restriccion a ASCII estricto: no genera tipografia Unicode, simbolos matematicos especiales ni texto en alfabetos no latinos.
- Solo soporta ingles; no es adecuado para produccion en castellano u otros idiomas.
- Riesgo de alucinacion inherente a modelos de 27B cuantizados a 3 bits; la cuantizacion IQ3_S puede degradar la precision en tareas de razonamiento complejo.
- Licencia swift-open-license-1.0: revisar terminos para uso comercial antes de desplegar; no es Apache 2.0 aunque el modelo base Qwen si lo sea.
- No es un lanzamiento oficial de UkisAI; el mantenimiento y soporte dependen de terceros (AlGe, ukisai).
- Sin benchmark de GPU sobre este fichero exacto; el rendimiento de la cabeza MTP1 puede variar segun el backend y el muestreo.
- Ventana de contexto de 16.384 tokens configurada por defecto; contextos mayores pueden requerir ajuste manual y mas VRAM.
- La decodificacion especulativa requiere mantener una sola peticion a la vez en Unsloth Studio para aprovechar la cabeza MTP.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1-MTP1
- Repositorio de variantes completo (P1M): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M
- Build recomendado para codigo (P1G-MTP1): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1
- Gemelo con cabeza estandar (P1-MTP): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1-MTP
- Modelo base (ukisai): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE

# AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M-MTP1

## Resumen

Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1M MTP1 es una cuantizacion GGUF de un modelo derivado de la familia Qwen3, publicada por el usuario AlGe sobre el modelo base ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF. Se trata de una build de un solo fichero pensada para su uso en interfaces graficas (GUI) y en llama.cpp, que combina una cuantizacion IQ3_S con una poda de vocabulario (vocabulary pruning) denominada P1M y una cabeza MTP1 reentrenada para decodificacion especulativa. El modelo esta orientado a generacion de texto y, segun la model card, rinde especialmente bien en codigo en ingles con matematicas.

El modelo cuenta con 26.101.646.336 parametros totales (segun los safetensors del modelo base) y se distribuye como un unico fichero GGUF de 11.575.562.400 bytes (11,576 GB). El vocabulario resultante tras la poda es de 129.272 tokens. La licencia es la Swift Open License v1.0, con la base Qwen bajo Apache 2.0. No es un lanzamiento oficial de UkisAI.

La relevancia de esta ficha radica en que ilustra una practica creciente: la publicacion de variantes cuantizadas y modificadas (poda de vocabulario, cabezas de decodificacion especulativa) sobre modelos base, con verificaciones explicitas de integridad de tensores. Ello permite desplegar modelos de ~27B en hardware mas modesto, manteniendo capacidades de codigo y matematicas, aunque con caveats importantes sobre soporte de idiomas y licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8), con cabeza MTP1 para decodificacion especulativa; cuantizacion GGUF IQ3_S |
| Parametros totales | 26.101.646.336 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la configuracion de Ollama sugiere num_ctx 16384) |
| Tipos de cuantizacion | IQ3_S (unica variante en este repo); existen otras variantes en el repo completo (P1G-MTP1, P1M-MTP, etc.) |
| Idiomas soportados | en (ingles) |
| Licencia | swift-open-license-1.0 (base Qwen bajo Apache 2.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo derivado de Qwen3.8 con 26.101.646.336 parametros y que incorpora una cabeza MTP1 (multi-token prediction) reentrenada, procedente de un donante (Safasfly/lnieuwenhuis), destinada a decodificacion especulativa. El modelo base es ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF, sobre el que se aplica una poda de vocabulario (P1M) que reduce el vocabulario a 129.272 tokens, incluyendo ASCII, flechas, desigualdades, operadores de conjuntos y tipografia.

La model card indica que la cabeza MTP1 fue trasplantada y verificada: 15/15 tensores de la cabeza `blk.64.*` coinciden con el donante, 851/851 tensores no-cabeza coinciden con el fichero P1M de cabeza stock, y el tokenizer no se modifico antes del trasplante. Se verifico con llama.cpp b12359. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO. La innovacion destacable es la inclusion de la cabeza MTP1 para decodificacion especulativa, con un A/B medido por el donante de +13,3% en agente en caliente, +12,4% en chat y +7,9% en longitud aceptada en held-out.

## Capacidades

- Generacion de texto conversacional en ingles.
- Codigo en ingles con matematicas: la model card lo describe como "best at English code with math".
- Soporte de decodificacion especulativa mediante la cabeza MTP1 integrada (requiere `draft_num_predict 4` en Ollama o `--spec-type ngram-mod,draft-mtp --spec-draft-n-max 4` en llama.cpp).
- Soporte de vocabulario ampliado con ASCII, flechas, desigualdades, operadores de conjuntos y tipografia.
- Capacidades agenticas: la model card menciona mejoras medidas en "agent warm" (+13,3%), lo que sugiere uso en flujos de agente.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo esta optimizado para codigo en ingles con matematicas y puede integrarse en pipelines de generacion y revision de codigo, aprovechando la decodificacion especulativa para reducir latencia.
- Asistente de matematicas y notacion tecnica: la poda de vocabulario P1M conserva ASCII, flechas, desigualdades y operadores de conjuntos, lo que lo hace adecuado para generar formulas y notacion matematica en texto plano.
- Agentes de codigo multi-paso: la mejora medida en "agent warm" (+13,3%) sugiere su uso en bucles de agente que requieren multiples llamadas encadenadas.
- Despliegue en hardware de consumo: al ser un GGUF IQ3_S de 11,576 GB, puede ejecutarse en GPU consumer con suficiente VRAM o en CPU via llama.cpp/Ollama.
- Chat conversacional tecnico en ingles: la mejora del +12,4% en chat respalda su uso en asistentes conversacionales orientados a desarrolladores.
- Experimentacion con decodificacion especulativa: la cabeza MTP1 permite comparar estrategias de drafting (greedy vs. probabilistic) en llama.cpp, util para investigacion de tecnicas de aceleracion.
- Prototipado rapido en GUI: la model card indica que Unsloth Studio habilita MTP/decodificacion especulativa por defecto al detectar la cabeza, lo que facilita pruebas interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta comparativas internas de la cabeza MTP1 frente a la cabeza stock:

| Metrica | Resultado |
|---|---|
| Agent warm (A/B del donante) | +13,3% |
| Chat (A/B del donante) | +12,4% |
| Held-out accepted length | +7,9% |
| Comparativa de cabezas | Empate bajo drafts greedy; la cabeza stock es mas rapida con `--spec-draft-sampling probabilistic` |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 11,576 GB; se requiere al menos esa cantidad de VRAM (o RAM) mas overhead de contexto. Con `num_ctx 16384` conviene reservar margen adicional.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, encaja en GPU con 16-24 GB de VRAM (por ejemplo, RTX 4090, RTX 3090, A5000) y en GPU de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: si, en modelos con 16 GB o mas de VRAM, siempre que se ajuste el contexto.
- Opciones de despliegue: llama.cpp (verificado con b12359), Ollama (`ollama run hf.co/AlGe/...`), Unsloth Studio (GUI). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles de forma absoluta; la decodificacion especulativa con MTP1 busca reducir latencia, y la model card reporta mejoras relativas del +13,3% (agent warm) y +12,4% (chat).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1M MTP1 (este) | 26,1B | no disponible | swift-open-license-1.0 | GGUF IQ3_S | Poda de vocabulario P1M, cabeza MTP1 reentrenada |
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M-MTP (cabeza stock) | 26,1B | no disponible | swift-open-license-1.0 | GGUF IQ3_S | Misma base, cabeza MTP stock; mas rapido con draft probabilistico |
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1 | 26,1B | no disponible | swift-open-license-1.0 | GGUF IQ3_S | Variante recomendada para coding, segun la model card |
| Modelo base ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF | 26,1B | no disponible | swift-open-license-1.0 | GGUF | Modelo del que deriva esta cuantizacion |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de otros autores; la comparativa se limita a variantes del mismo linaje.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: la longitud de contexto no se documenta; la configuracion de Ollama sugiere 16.384 tokens, inferior a la de muchos modelos actuales.
- Licencia: Swift Open License v1.0 (no Apache 2.0 para el modelo derivado), con la base Qwen bajo Apache 2.0; es necesario revisar `LICENSE`, `NOTICE` y `MODIFICATIONS.md` antes de uso comercial.
- No es un lanzamiento oficial de UkisAI; el autor es un tercero (AlGe), lo que implica menor soporte y garantias.
- La cuantizacion IQ3_S introduce perdida de precision frente al modelo en safetensors; puede afectar a tareas sensibles.
- La poda de vocabulario (P1M) puede degradar el rendimiento en dominios que requieran tokens eliminados.
- La cabeza MTP1 requiere configuracion especifica (`draft_num_predict 4`); con `0` se desactiva la decodificacion especulativa. Bajo drafts greedy empata con la cabeza stock.
- Riesgo de alucinacion: no se documentan evaluaciones de fiabilidad ni tasas de alucinacion.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- La model card recomienda mantener una sola peticion a la vez en Unsloth Studio al usar MTP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M-MTP1
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Repo completo de variantes: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M
- Variante recomendada para coding (P1G-MTP1): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1
- Variante con cabeza stock (P1M-MTP): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M-MTP
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE

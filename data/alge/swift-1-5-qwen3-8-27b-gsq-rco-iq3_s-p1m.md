# AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M

## Resumen

Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1M es una cuantizacion GGUF derivada del modelo base `ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF`, publicada por el usuario AlGe. Se trata de un derivado no oficial que aplica una poda de vocabulario bajo la politica `P1M`: elimina las filas no ASCII del vocabulario manteniendo intactas todas las filas supervivientes, sin desquantizar ni recuantizar. El resultado es un modelo orientado a generacion de codigo y flujos agente, con una huella de tokens reducida y pensado para ejecutarse en llama.cpp y Ollama.

El modelo conserva el post-entrenamiento de Swift 1.5 y la asignacion de precision mixta GSQ-RCO en formato IQ3_S. Incluye una cabeza MTP (multi-token prediction) que habilita decodificacion especulativa en llama.cpp y Ollama, con dos variantes: cabeza MTP original (stock) y cabeza MTP reentrenada (MTP1). Segun la model card, ambas cabezas empatan bajo drafting greedy, pero la stock es mas rapida con muestreo probabilistico de drafts.

Con aproximadamente 26.100 millones de parametros y un contexto declarado de 16.384 tokens en la configuracion de Ollama, el modelo se posiciona como una opcion de codigo y trabajo agente en ingles, con licencia propietaria `swift-open-license-1.0` y soporte unicamente del idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8), con cabeza MTP para decodificacion especulativa |
| Parametros totales | 26.098.922.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuracion Ollama; reducible a 8.192) |
| Tipos de cuantizacion | IQ3_S (GSQ-RCO, precision mixta) |
| Idiomas soportados | Ingles (en) |
| Licencia | swift-open-license-1.0 (other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 26.100 millones de parametros, derivado de Qwen3.8, con post-entrenamiento propio de Swift 1.5. La cuantizacion IQ3_S emplea una asignacion de precision mixta GSQ-RCO que preserva las capas sensibles a mayor precision. La innovacion principal de esta ficha es la poda de vocabulario bajo la politica `P1M`: se eliminan las filas no ASCII de `token_embd.weight` y `output.weight` mediante recoleccion por filas en espacio cuantizado, de modo que cada fila superviviente es identica bit a bit al fichero origen. No hay desquantizacion ni recuantizacion.

El modelo incorpora una cabeza MTP (multi-token prediction) que permite decodificacion especulativa. La variante estandar copia los 849 tensores no de vocabulario byte a byte; la variante stock-MTP copia 864 tensores, incluidos los 15 tensores `blk.64.nextn.*` de la cabeza MTP; la variante MTP1 sustituye esos 15 tensores por una cabeza reentrenada procedente de `Safasfly/...-P2-MTP1-GGUF`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) empleadas en el modelo base.

## Capacidades

- Generacion de texto y codigo en ingles, con enfasis en codigo preciso y flujos agente.
- Razonamiento multi-paso y soporte para agentes de codigo (etiquetado como `agentic-coding`).
- Decodificacion especulativa mediante cabeza MTP embebida, activada con `draft_num_predict 4` en Ollama.
- Eficiencia de tokens gracias a la poda de vocabulario (politica `P1M`: ASCII mas flechas, desigualdades y tipografia).
- Capacidades matematicas basicas preservadas via tokens de flechas y relaciones Unicode.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (la poda P1M elimina caracteres no ASCII salvo el conjunto tipografico y matematico indicado).
- Modo thinking: la model card menciona la temperatura de thinking-mode de Qwen, lo que sugiere soporte de razonamiento extendido, aunque no se detalla explicitamente.

## Casos de uso

- Agentes de codigo en produccion: el modelo esta etiquetado como `agentic-coding` y la politica P1M conserva tokens de flechas y tipografia necesarios para trazas de razonamiento y diffs, lo que lo hace adecuado para pipelines de generacion y revision de codigo.
- Asistente de programacion en IDE local: con 11,5 GB en formato IQ3_S y contexto de 16.384 tokens, puede ejecutarse en una GPU de consumo de 16 GB compartiendo contexto reducido a 8.192, integrado via Ollama o llama.cpp.
- Generacion de codigo en CI/CD: la decodificacion especulativa con cabeza MTP reduce la latencia en tareas de autocompletado y generacion de tests dentro de pipelines automatizados.
- Trabajo de conocimiento en ingles: la politica P1M mantiene tipografia y simbolos matematicos, util para resumenes tecnicos, documentacion y extraccion de datos estructurados.
- Despliegue en entornos con VRAM limitada: la cuantizacion IQ3_S y la poda de vocabulario reducen el tamano del fichero, permitiendo servir el modelo en una sola GPU consumer o en CPU con llama.cpp.
- Prototipado rapido con Ollama: un unico comando (`ollama run hf.co/AlGe/...-P1M-MTP`) levanta el modelo con configuracion medida (temperatura 1.0, top_p 0.95, top_k 20), ideal para evaluacion rapida de capacidades de codigo.
- Evaluacion de tecnicas de poda de vocabulario: investigadores pueden comparar las politicas P1, P1M, P1G, P2 y P1G2 sobre los mismos pesos para medir el impacto en calidad y eficiencia de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,5 GB para el fichero IQ3_S de la variante P1G-MTP; la variante P1M es ligeramente menor (unos 3,4 MB menos que P1G).
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB) con contexto reducido a 8.192, A100 y H100 para despliegues con contexto completo y concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores con `num_ctx` reducido a 8.192; en 24 GB con contexto completo de 16.384.
- Opciones de despliegue: llama.cpp, Ollama, Unsloth Studio (con MTP/speculative decoding activado por defecto al detectar la cabeza).
- Latencia y throughput: no disponibles de forma numerica; la model card indica que la cabeza MTP stock es mas rapida con `--spec-draft-sampling probabilistic` y que ambas cabezas empatan bajo drafting greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Idiomas |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-27B IQ3_S P1M (este) | 26,1 B | 16.384 | IQ3_S GSQ-RCO | swift-open-license-1.0 | en |
| Swift 1.5 Qwen3.8-27B IQ3_S P1G-MTP | 26,1 B | 16.384 | IQ3_S GSQ-RCO | swift-open-license-1.0 | en |
| Swift 1.5 Qwen3.8-27B IQ3_S P2-MTP1 | 26,1 B | 16.384 | IQ3_S GSQ-RCO | swift-open-license-1.0 | en, latin |
| Modelo base ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF | 26,1 B | no disponible | GSQ-RCO | swift-open-license-1.0 | no disponible |

Las alternativas directas son las otras variantes de poda del mismo autor (P1, P1G, P2, P1G2), que comparten pesos y solo difieren en el vocabulario. No se dispone de datos de rendimiento comparativo entre ellas mas alla de la indicacion cualitativa de la model card.

## Limitaciones y advertencias

- Modelo solo en ingles: la poda P1M elimina caracteres no ASCII salvo el conjunto tipografico y matematico, por lo que el texto en castellano u otros idiomas con acentos producira tokens fragmentados o incorrectos.
- Derivado no oficial: no es un modelo publicado por el autor original de Swift 1.5 ni por Qwen; la calidad depende del modelo base y de la poda aplicada.
- Licencia propietaria `swift-open-license-1.0`: es necesario revisar los terminos en el enlace de licencia antes de uso comercial; no es una licencia open source estandar.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; al ser un modelo de codigo, puede generar APIs o funciones inexistentes.
- La politica P1M no conserva identificadores griegos, caracteres de dibujo de cajas ni simbolos de estado; para flujos agente se recomienda P1G segun la model card.
- El contexto efectivo en Ollama se limita a 16.384 tokens y debe reducirse a 8.192 en GPUs de 16 GB compartidas.
- La cabeza MTP1 y la stock empatan bajo drafting greedy; la stock es mas rapida con muestreo probabilistico, por lo que MTP1 no aporta ventaja de velocidad en la configuracion por defecto.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE
- Variante recomendada P1G-MTP: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP
- Variante P1G-MTP1: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1
- Variante P1-MTP1: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1-MTP1
- Variante P1M-MTP1: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M-MTP1
- Variante P2-MTP1: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P2-MTP1
- Variante P1G2-MTP1: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G2-MTP1
- Cabeza MTP1 de origen: https://huggingface.co/Safasfly/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P2-MTP1-GGUF
- Documento de variantes: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M/blob/main/VARIANTS.md

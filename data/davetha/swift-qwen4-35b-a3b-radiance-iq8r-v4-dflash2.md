# davetha/Swift-Qwen4-35B-A3B-Radiance-IQ8R-V4-DFlash2

## Resumen

Swift-Qwen4-35B-A3B-Radiance-IQ8R-V4-DFlash2 es una cuantizacion en int8 de un modelo MoE de 35B parametros totales con 3B activos, derivado de ukisai/Swift-Qwen4-35B-A3B, que a su vez es una variante afinada de Qwen4-35B-A3B. La publica el usuario davetha dentro del ecosistema del runtime Radiance, orientado a GPUs AMD (ROCm, RDNA4 y CDNA2), e incorpora un drafter DFlash2 de RadixArk para decodificacion especulativa.

El modelo no es una version oficial de Qwen: es un contenedor de inferencia propietario del runtime Radiance (formato `.rad`) con pesos int8 cuantizados mediante GPTQ en los tensores con datos de calibracion, combinado con un drafter especulativo que sustituye la cabeza MTP original. Su relevancia radica en que demuestra un flujo de cuantizacion int8 + decodificacion especulativa funcional sobre GPUs Radeon AI PRO R9700, con 361 tok/s de decodificacion media en un benchmark de un solo stream con tensor parallelism 2.

El autor advierte explicitamente de que la receta IQ8R-V4 para el modelo de 35B es una adaptacion propia de la receta del 27B, y que la divergencia KL frente a bf16 es menor que la de IQ4R-V4, pero menos de lo esperable para pesos de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (con delta net, atencion y expertos enrutados; base Qwen4-35B-A3B) |
| Parametros totales | 35B (35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | 200K (configuracion de servicio tp2); verificado con needle a 73K tokens |
| Tipos de cuantizacion | int8 (IQ8R-V4, GPTQ en tensores calibrados; round-to-nearest en el resto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen4-35B-A3B con 35B parametros totales y 3B activos por token, que incluye proyecciones de atencion, una delta net, expertos enrutados, un experto compartido, tabla n-gram y cabeza MTP. Respecto al Qwen4-35B-A3B original, Swift difiere en 161 de 1.466 tensores: 130 proyecciones de atencion y delta net (cada una con ~0,1% de cambio relativo) y 31 en la cabeza MTP. Los expertos enrutados, el experto compartido, los routers, la tabla n-gram, los embeddings y `lm_head` son identicos bit a bit al modelo original, y el tokenizer y la plantilla de chat no cambian.

La cuantizacion IQ8R-V4 aplica codigos int8, escalas y kernels de IQ8R, pero con GPTQ en lugar de round-to-nearest en todos los pesos int8 con datos de calibracion: expertos enrutados, q/gate de atencion, k y v, la proyeccion de entrada de la delta net y el gate_up del experto compartido. Las proyecciones de salida, el down compartido, las proyecciones n-gram y `lm_head` permanecen en round-to-nearest. Sobre esta base se fusiona el drafter DFlash2 de RadixArk/Qwen4-35B-A3B-Dflash2, que sustituye la cabeza MTP original; el drafter fue entrenado sobre el Qwen4-35B-A3B de serie, no sobre Swift. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el dataset del modelo base.

## Capacidades

- Generacion de texto en dominios tecnicos: codigo fuente, Q&A de codigo y prosa tecnica (segun los documentos de evaluacion KL).
- Razonamiento y matemeticas: no hay datos especificos publicados en la informacion disponible.
- Tool calling / function calling: verificado en los checks de correccion del autor.
- Contexto largo: needle a 73K tokens verificado; configuracion de servicio a 200K tokens y 32 secuencias.
- Decodificacion especulativa mediante drafter DFlash2 integrado.
- Capacidades multilingues: no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Inferencia de codigo en produccion sobre GPUs AMD: el contenedor `.rad` con 3B parametros activos y 361 tok/s de decodificacion media permite servir un modelo de 35B en dos Radeon AI PRO R9700 con tensor parallelism 2, adecuado para autocompletado y generacion de codigo con tool calling.
- Asistentes con contexto largo: la ventana de 200K tokens y la verificacion de needle a 73K permiten resumir repositorios completos, analizar documentos tecnicos extensos o mantener conversaciones multi-turno con historial amplio.
- Pipelines de agentes con tool calling: los checks de correccion incluyen tool call, y el drafter especulativo acelera la generacion de llamadas a herramientas en flujos multi-paso.
- Despliegue en infraestructura AMD/ROCm: el modelo esta pensado para entornos con ROCm y GPUs RDNA4 o CDNA2, donde el runtime Radiance ofrece kernels y cuantizacion nativos que no estan disponibles en vLLM ni llama.cpp.
- Evaluacion de cuantizacion: las metricas KL frente a bf16 (0,0205 de media, 94,8% de top-1 match) lo convierten en una referencia para validar recetas int8 en modelos MoE de 35B.
- Servicio de Q&A tecnico: los documentos de evaluacion cubren Q&A de codigo y prosa tecnica, por lo que es adecuado para asistentes de documentacion interna.

## Benchmarks y rendimiento

Calidad de cuantizacion medida con el evaluador KL de Radiance (top-512 + cola) frente a un contenedor bf16 de Swift, sobre 48 documentos retenidos y 106.780 posiciones puntuadas (codigo fuente, Q&A de codigo, tool calling, prosa tecnica y documentos de contexto largo de ~24K tokens):

| Build | Mean KL | Median | p99 | p99.9 | Top-1 match | PPL vs bf16 |
|---|---:|---:|---:|---:|---:|---:|
| Swift IQ8R-V4 (vs Swift bf16) | 0.0205 | 0.0045 | 0.198 | 1.10 | 94.8% | +0.07% |
| Swift IQ4R-V4 (vs Swift bf16) | 0.0306 | 0.0075 | 0.308 | 1.28 | 93.6% | +0.29% |

Rendimiento de inferencia: BetterBench quick, single stream, 40/40 tareas, tp 2 sobre dos Radeon AI PRO R9700 con Radiance 2.6.0: 361,0 tok/s de decodificacion media. El autor advierte de que esta cifra no es comparable con las de builds de una sola tarjeta.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 58,2 GB en int8; con overhead de runtime y KV cache para 200K de contexto y 32 secuencias, el despliegue de referencia usa dos GPUs con tensor parallelism 2.
- GPU recomendadas: Radeon AI PRO R9700 (verificado en tp 2); el runtime Radiance soporta ROCm, RDNA4 y CDNA2.
- Consumer GPU: no disponible; no se documenta despliegue en una sola tarjeta consumer.
- Opciones de despliegue: exclusivamente el runtime Radiance (version 2.5.0 o superior, probado en 2.6.0) mediante el contenedor `stilldeadcode/radiance:2.6.0` y el fichero `swift-qwen4-35b-iq8r-df2-tp2.radiance.yaml`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 361,0 tok/s de decodificacion media en single stream con tp 2 (BetterBench quick, 40/40 tareas). No se publica latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Radiance-IQ8R-V4-DFlash2 | 35B totales / 3B activos | 200K (servicio) | 361 tok/s decode (tp 2, R9700); KL 0.0205 vs bf16 | Apache 2.0 | Contenedor `.rad`, solo Radiance/ROCm |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | no disponible | Apache 2.0 | Pesos bf16 en Hugging Face |
| Swift IQ4R-V4 (misma familia) | 35B / 3B activos | no disponible | KL 0.0306 vs bf16, 93.6% top-1 | Apache 2.0 | Contenedor Radiance |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El autor califica el build como "solido" y no "casi sin perdida": la KL de 0.0205 es menor que la de IQ4R-V4, pero menos de lo esperable para pesos de 8 bits.
- La receta IQ8R-V4 para el 35B no es oficial: es una adaptacion propia de la receta del 27B, por lo que la calibracion puede no ser optima para esta arquitectura.
- El drafter DFlash2 fue entrenado sobre el Qwen4-35B-A3B de serie, no sobre Swift; la velocidad reportada se midio sobre Swift, pero la calidad del borrador especulativo puede diferir.
- La cifra de 361 tok/s corresponde a tp 2 y no es comparable con builds de una sola tarjeta.
- Dependencia fuerte del runtime Radiance: no hay pesos en safetensors, GGUF ni formatos estandar, lo que impide usar vLLM, llama.cpp, Ollama o TGI.
- Requiere ROCm y GPUs AMD (RDNA4/CDNA2); no se documenta funcionamiento en NVIDIA.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el contenedor y las recetas son contribuciones de la comunidad sin garantia de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-IQ8R-V4-DFlash2
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80

# mrDayz/Mzansi-Qwen3.5-4B-GGUF

## Resumen

Mzansi-Qwen3.5-4B-GGUF es la distribucion en formato GGUF del modelo Mzansi-Qwen3.5-4B, un ajuste fino del Qwen/Qwen3.5-4B orientado a las once lenguas oficiales escritas de Sudafrica, ademas de jerga local y code-switching tipico de WhatsApp. Lo publica el usuario mrDayz y esta pensado para ejecutarse en local, sin conexion, en equipos modestos mediante llama.cpp u Ollama.

El modelo parte de pesos LoRA int4 con QAT de Unsloth y aplica una imatrix calibrada especificamente con las once lenguas sudafricanas y vocabulario coloquial. El resultado son cuantizaciones dinamicas que preservan los tensores de embedding y de salida en Q6_K para no degradar el vocabulario multilingue, algo especialmente sensible en lenguas de bajos recursos.

Con 4.326 millones de parametros y un repositorio de 12,3 GB que agrupa varias cuantizaciones, la ficha resulta relevante para quien necesite un asistente conversacional multilingue sudafricano en hardware de consumo (desde una Raspberry Pi 5 hasta un PC de 8 GB), con licencia Apache 2.0 y sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de despliegue usan `-c 4096` |
| Tipos de cuantizacion | IQ4_XS, Q4_K_XL, IQ3_M, Q4_K_M, Q8_0 (dinamicas con imatrix) |
| Idiomas soportados | en, af, zu, xh, ss, nr, nso, tn, st, ts, ve |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base: 4.326.350.848 parametros) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B, un transformer decoder-only de aproximadamente 4.300 millones de parametros. Sobre esa base se entreno un LoRA en int4 con cuantizacion consciente del entrenamiento (QAT) siguiendo el flujo de Unsloth, y despues se generaron las cuantizaciones GGUF con una imatrix calibrada con las once lenguas oficiales sudafricanas y vocabulario coloquial de WhatsApp.

La innovacion principal del empaquetado es la proteccion dinamica de tensores al estilo Unsloth: los tensores `token_embd` y `output` se mantienen en Q6_K mientras el resto del modelo baja a 4 o 3 bits, lo que reduce la perdida de calidad en el vocabulario multilingue. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multilingue en las once lenguas oficiales escritas de Sudafrica (ingles, afrikaans, zulu, xhosa, swati, ndebele del sur, sotho del norte, tswana, sotho del sur, tsonga y venda).
- Comprension de jerga sudafricana, kaaps y code-switching tipico de WhatsApp, calibrada explicitamente en las cuantizaciones.
- Traduccion de lenguas sudafricanas al ingles con mejoras notables en chrF++ segun la model card.
- Clasificacion de intenciones (Injongo-Intent) y analisis de sentimiento en tuits (AfriSenti) en lenguas locales.
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp/Ollama.
- Soporte de modo razonamiento desactivable mediante `--reasoning-budget 0` en llama-server, lo que sugiere herencia de las etiquetas think del Qwen base.
- Capacidades de tool calling y agentes: no confirmadas en la informacion disponible.

## Casos de uso

- Atencion al cliente en Sudafrica: el modelo puede gestionar conversaciones multi-turno en zulu, xhosa o afrikaans, y cambiar de lengua segun el usuario, gracias al entrenamiento especifico en code-switching y jerga local.
- Moderacion y clasificacion de mensajes de WhatsApp: con la calibracion en coloquialismos (92,1% en la prueba WhatsApp Colloquial con IQ4_XS), es adecuado para detectar intenciones y filtrar contenido en grupos comunitarios.
- Traduccion asistida de documentacion oficial: la mejora de chrF++ de 43,3 a 52,6 en diez lenguas al ingles permite usarlo como borrador de traduccion en entornos administrativos o educativos.
- Analisis de sentimiento en redes sociales: el rendimiento en AfriSenti (56,7% en tsonga) lo hace util para monitorizar opinion publica en lenguas de bajos recursos donde los modelos genericos fallan.
- Despliegue en bibliotecas o escuelas con hardware limitado: la cuantizacion IQ4_XS (2,44 GB, 2,62 GB de RSS) corre en una Raspberry Pi 5 o en PCs de 4-8 GB, permitiendo asistentes educativos offline.
- Prototipado de asistentes de voz o chat en kioscos comunitarios sin conectividad: el servidor web integrado de llama.cpp (`llama-server`) permite servir el modelo en red local sin Internet.
- Investigacion en NLP de lenguas africanas: sirve como linea base cuantizada y reproducible para experimentos de traduccion, intencion y sentimiento en las once lenguas.

## Benchmarks y rendimiento

Datos publicados en la model card comparando `UD-Q4_K_XL` con el `Qwen3.5-4B Q4_K_M` base, en CPU pura:

| Benchmark | Base Qwen3.5-4B | Mzansi UD-Q4_K_XL | Variacion |
|---|---|---|---|
| 10-Lang SA → English chrF++ (BF16) | 43,3 | 52,6 | +9,3 |
| Injongo-Intent (zul/xho/sot) | 47,7% | 65,3% | +17,7 pp |
| Injongo-Intent xho | 52% | 76% | +24 pp |
| Injongo-Intent zul | 46% | 64% | +18 pp |
| AfriSenti tso (Xitsonga tweets) | 49,6% | 56,7% | +7,1 pp |
| Mzansi WhatsApp Colloquial | 82,5% | 90,0% (IQ4_XS: 92,1%) | +7,5 pp |
| Mzansi SA Slang / Kaaps | 71,7% | 79,2% | +7,5 pp |

Mejoras por lengua en chrF++: tshivenda +21,8, xitsonga +14,5, siswati +13,0.

Rendimiento de inferencia en CPU (4 hilos) segun la model card:

| Fichero | Tamano | RSS pico | Velocidad CPU |
|---|---|---|---|
| UD-IQ4_XS | 2,44 GB | 2,62 GB | 19,3 tok/s |
| UD-Q4_K_XL | 2,62 GB | 4,26 GB | 18,6 tok/s |
| UD-IQ3_M | 2,10 GB | 2,79 GB | 11,8 tok/s |
| Q4_K_M | 2,62 GB | 4,26 GB | 18,5 tok/s |
| Q8_0 | 4,29 GB | 4,41 GB | 11,8 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada: entre 2,1 GB (IQ3_M) y 4,3 GB (Q8_0) de pesos; el RSS pico medido va de 2,62 GB (IQ4_XS) a 4,41 GB (Q8_0).
- GPU recomendadas: no se publican datos de GPU; los benchmarks son en CPU pura. Por tamano, cualquier GPU consumer con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4090) puede alojar las cuantizaciones Q4 completas en VRAM.
- Cabe en GPU consumer: si, en tarjetas de 4 GB o mas con IQ4_XS, y en 8 GB con Q4_K_XL o Q8_0.
- Cabe en hardware de placa unica: si, la IQ4_XS esta recomendada explicitamente para Raspberry Pi 5.
- Opciones de despliegue: Ollama (`ollama create` + `ollama run`), llama.cpp con `llama-server` y UI web integrada, y cualquier runtime compatible con GGUF (llama-cpp-python, etc.).
- Throughput estimado: 18-19 tok/s en CPU de 4 hilos con las cuantizaciones de 4 bits; 11,8 tok/s con IQ3_M y Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mzansi-Qwen3.5-4B-GGUF | 4,33 B | no disponible | 11 lenguas sudafricanas + ingles | Apache 2.0 | GGUF |
| Qwen3.5-4B (base) | 4,33 B | no disponible | multilingue general | Apache 2.0 | safetensors/GGUF |
| Modelos GGUF de 4B genericos (p. ej. Llama 3.2 3B, Gemma 3 4B) | 3-4 B | variable | multilingue general, sin foco sudafricano | licencias propias | GGUF |

La ventaja diferencial del Mzansi es el ajuste y la calibracion imatrix sobre lenguas sudafricanas, con mejoras medibles frente al Qwen3.5-4B base en traduccion, intencion y sentimiento. Frente a modelos genericos de tamano similar, ofrece mejor cobertura de zulu, xhosa, tsonga o venda, aunque no se dispone de comparaciones directas publicadas con esos modelos en la informacion disponible.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo; al entrenarse sobre datos coloquiales sudafricanos puede reproducir estereotipos o jerga ofensiva presente en el corpus.
- Riesgo de alucinacion propio de un modelo de 4B, especialmente en tareas de conocimiento factual y en lenguas de bajos recursos con menos datos.
- La longitud de contexto no se especifica en la model card; los ejemplos usan 4096 tokens, por lo que no conviene asumir ventanas mayores sin verificar.
- La calidad varia por lengua: las mejoras son mayores en tshivenda, xitsonga y siswati, pero el rendimiento absoluto en tsonga (56,7%) sigue siendo limitado.
- El tag `base_model:quantized` y la ausencia de pesos safetensors del ajuste en este repositorio implican que solo se distribuyen GGUF; para reentrenar habria que acudir al repositorio original `mrDayz/Mzansi-Qwen3.5-4B`.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.5-4B antes de un uso comercial a gran escala.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrDayz/Mzansi-Qwen3.5-4B-GGUF
- Modelo original ajustado: https://huggingface.co/mrDayz/Mzansi-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Unsloth (framework de cuantizacion y QAT): https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com

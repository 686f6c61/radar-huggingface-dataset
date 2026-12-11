# kyunle/Cyber-Frost-35B-MLfix-v3.1-Q8ngram-Basalt

## Resumen

Cyber-Frost-35B-MLfix-v3.1-Q8ngram-Basalt es un repack del modelo Cyber-Frost-35B-MLfix-v3.1-Basalt, publicado por el usuario kyunle. Se trata de una cuantizacion alternativa del mismo modelo que sustituye la tabla n-gram (PLE, per-layer embedding) cuantizada en IQ4_NL por una tabla en Q8_0, manteniendo el resto de secciones byte a byte identicas al pack original. El modelo subyacente es un transformer MoE de Qwen (familia Qwen4-35B-A3B) con modificaciones de dominio en ciberseguridad realizadas por Blackfrost-AI y un ajuste multilingue fusionado en la cabeza de salida.

El modelo resuelve el problema de precision en la tabla n-gram, que representa 20,5B de los parametros totales y que la comunidad solicitaba ejecutar sin cuantizar. Segun la documentacion de Basalt citada en la model card, la cuantizacion Q8_0 reduce la divergencia KL de 0,0360 (IQ4_NL) a 0,0321 manteniendo la misma velocidad de decodificacion. El resultado es un unico fichero de 44,62 GB que requiere Basalt 0.7.0 o superior y una GPU Blackwell (RTX 5090 de 32 GB) para su servicio.

La relevancia actual del modelo radica en su especializacion en ciberseguridad, su soporte multilingue en 18 idiomas, su pipeline image-text-to-text con torre de vision y su contexto de hasta 1.048.576 tokens. Es un modelo orientado a investigadores y desarrolladores que necesitan evaluar modelos de seguridad con capacidades multimodales y contexto largo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4), con tabla n-gram PLE, torre de vision y drafters DFlash 2 y MTP |
| Parametros totales | 35B (aproximado por denominacion; el fichero pesa 44,62 GB) |
| Parametros activos | no disponible (denominacion A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | hasta 1.048.576 tokens (`--max-context`) |
| Tipos de cuantizacion | Tabla n-gram en Q8_0 (20,3 GiB); expertos en NVFP4 (least squares); denso en int8; cabeza en int8; `hc_fp8`; KV cache opcional en int8 (`--kv int8`) |
| Idiomas soportados | en, ko, ja, zh, de, fr, es, pt, it, nl, pl, ru, uk, el, ar, he, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (formato propio del motor Basalt); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) basado en Qwen4-35B-A3B. La cadena de procedencia es verificable: los pesos base son de Qwen (Apache-2.0), modificados por Blackfrost-AI para dominio de ciberseguridad y "cyber-heal", manteniendo la tabla n-gram (137 tensores) byte a byte identica a Qwen. Posteriormente se fusiono el LoRA Multilingual-Fix v3.1 de LPFchan unicamente en `lm_head.weight`, y johnlockejrr genero el pack Basalt original. Este repack de kyunle solo cambia la tabla n-gram a Q8_0 mediante el conversor oficial de Basalt (`--ple-q q8_0`) con checkpoint de los 12 shards de Qwen que contienen los tensores n-gram.

La innovacion tecnica principal es la tabla n-gram PLE: en una capa, el modelo busca un embedding para los ultimos tres tokens, con cada n-grama hasheado en 16 cabezas de unos 10 millones de filas. Esta tabla supone 20,5B de parametros y se lee cada ventana por los drafters DFlash 2 y MTP. El repack eleva su precision a Q8_0 manteniendo la velocidad de decodificacion. La decodificacion especulativa con drafters esta verificada por Basalt: la salida greedy es bit a bit identica con o sin drafting. No se detallan en la informacion el numero de tokens de entrenamiento ni la composicion del dataset original.

## Capacidades

- Generacion de texto y razonamiento, con recomendacion de `reasoning_effort: xhigh` segun la release de Cyber-Frost.
- Capacidades de ciberseguridad por la modificacion de dominio de Blackfrost-AI.
- Vision-lenguaje: pipeline image-text-to-text con torre de vision incluida en el pack.
- Multilingue en 18 idiomas (en, ko, ja, zh, de, fr, es, pt, it, nl, pl, ru, uk, el, ar, he, th, vi) gracias al LoRA Multilingual-Fix v3.1 fusionado en la cabeza.
- Contexto largo de hasta 1.048.576 tokens.
- Decodificacion especulativa mediante los drafters DFlash 2 y MTP, con verificacion de tokens.
- Protocolo de chat `qwen4`.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidad de audio: no disponible.

## Casos de uso

- Analisis de seguridad y triaje de incidentes: el modelo puede procesar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, adecuado para correlacionar logs extensos y alertas en un unico contexto.
- Revision de codigo con orientacion a seguridad: dado su ajuste de dominio en ciberseguridad, puede emplearse para detectar patrones vulnerables en revisiones de codigo, aunque no se confirma soporte de tool calling.
- Documentacion tecnica multilingue: con 18 idiomas soportados, puede generar y traducir documentacion de seguridad entre ingles, coreano, japones, chino, espanol y otros.
- Analisis de capturas de pantalla e imagenes tecnicas: la torre de vision permite interpretar diagramas de red, capturas de terminal o interfaces en tareas de diagnostico.
- Asistencia a investigadores de seguridad: con `reasoning_effort: xhigh` y contexto largo, puede razonar sobre informes extensos y cadenas de ataque.
- Despliegue en hardware de consumo: al caber en una RTX 5090 de 32 GB con `--ple-io ram`, permite prototipado local de un modelo de 35B sin infraestructura de datacenter.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el efecto de Q8_0 frente a IQ4_NL en la tabla n-gram en tareas de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas de servicio medidas en su banco de pruebas:

| Metrica | Valor |
|---|---|
| Arranque (colocacion tabla n-gram) | `placed n-gram table 20.3GiB 8.6s` |
| Carga del modelo | `loaded 39.9GiB 18...` (dato truncado en la informacion) |
| KLD tabla IQ4_NL | 0,0360 |
| KLD tabla Q8_0 | 0,0321 |
| Tamano del fichero | 44,62 GB (41,560 GiB) |
| Tamano de la tabla n-gram | 20,3 GiB |

## Requisitos de hardware

- VRAM estimada: el modelo se sirvio en una RTX 5090 de 32 GB; la tabla n-gram reside en RAM del sistema con `--ple-io ram`.
- RAM del sistema: 20,3 GiB para la tabla n-gram; en el banco de pruebas con 60 GB de RAM y limite de 55 GiB, el uso de RAM por lane quedo cerca de 42 de 55 GiB.
- GPU recomendadas: una tarjeta Blackwell (RTX 5090 de 32 GB) segun los requisitos del fichero base, sin cambios.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB.
- Opciones de despliegue: motor Basalt 0.7.0 o superior (`bin/basalt serve ... --ple-io ram`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta el tiempo de colocacion de la tabla (8,6 s) y carga parcial (39,9 GiB en 18 s, dato truncado).
- Disco: el fichero ocupa ~9,7 GiB mas que el pack base (32,0 GiB a 41,7 GiB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B-MLfix-v3.1-Q8ngram-Basalt (este) | ~35B | 1.048.576 | `.basalt` | Apache-2.0 | Tabla n-gram Q8_0, 44,62 GB |
| johnlockejrr/Cyber-Frost-35B-MLfix-v3.1-Basalt | ~35B | 1.048.576 | `.basalt` | Apache-2.0 | Mismo modelo con tabla IQ4_NL, 32,0 GiB |
| Blackfrost-AI/Cyber-Frost-35B | ~35B | no disponible | no disponible | no disponible | Pesos base de dominio de ciberseguridad |
| Qwen/Qwen4-35B-A3B | ~35B | no disponible | no disponible | Apache-2.0 | Pesos base originales |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo se distribuye en formato `.basalt` y requiere el motor Basalt 0.7.0 o superior; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Requiere una GPU Blackwell (RTX 5090 de 32 GB) y al menos 20,3 GiB de RAM del sistema para la tabla n-gram, lo que limita su despliegue a hardware especifico.
- El fichero es ~9,7 GiB mas grande que el pack base, con mayor coste de disco y de carga.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que no puede evaluarse su rendimiento frente a alternativas.
- No se detallan sesgos conocidos ni tasas de alucinacion; al ser un modelo ajustado en dominio de ciberseguridad, puede presentar sesgos propios del corpus de entrenamiento, no documentados.
- El soporte de tool calling y de agentes no esta confirmado en la informacion.
- Aunque la licencia es Apache-2.0, conviene verificar el fichero LICENSE enlazado en el repositorio antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La fecha de creacion (2026-12-11) y la referencia a Qwen4 y Blackwell sugieren que la informacion puede corresponder a un contexto temporal concreto; verificar la vigencia de los datos.

## Enlaces

- Hugging Face: https://huggingface.co/kyunle/Cyber-Frost-35B-MLfix-v3.1-Q8ngram-Basalt
- Modelo base (pack Basalt original): https://huggingface.co/johnlockejrr/Cyber-Frost-35B-MLfix-v3.1-Basalt
- Modelo base de dominio: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Pesos originales Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de precision Qwen4-35B-A3B: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
- Documentacion del fichero de modelo: https://github.com/jesdga95/basalt/blob/main/docs/model-file/qwen4-35b-a3b.md
- Hilo de Reddit citado: https://www.reddit.com/r/LocalLLaMA/comments/1yhuo1a/i_judged_the_qwen_4_35b_a3b_too_soon/
- Licencia: https://huggingface.co/johnlockejrr/Cyber-Frost-35B-MLfix-v3.1-Basalt/blob/main/LICENSE

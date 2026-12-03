# IndrasMirror/ERNIE-5.5-Flash-XQT-Uncensored

## Resumen

ERNIE-5.5-Flash-XQT-Uncensored es una cuantización extrema del modelo Baidu ERNIE-5.5-Flash-Preview, publicada por el desarrollador independiente IndrasMirror bajo licencia Apache 2.0. Se trata de un modelo de arquitectura Mixture of Experts (MoE) que ha sido comprimido hasta aproximadamente 2,445 bits por peso en sus expertos enrutados, reduciendo el peso total a 92,9 GB repartidos en 9 ficheros GGUF. La innovación principal es el uso de tipos de cuantización con codificación trellis (familia QTIP/EXL3, formato TQP5) en lugar de los tipos IQ2/IQ3 convencionales, lo que permite un ahorro de 7 GB respecto a la variante XQ del mismo autor.

El modelo incorpora además una edición de rechazo ("abliterated") consistente en una ablación direccional de rango 1 sobre la dirección de rechazo en las capas 12 a 39, integrada directamente en los pesos. El resultado es un modelo que rechaza peticiones dañinas con mucha menor frecuencia (5 de 48 en las pruebas del autor), manteniendo cero rechazos sobre peticiones inofensivas (0 de 32). Está pensado para ejecutarse en hardware de consumo, y el autor reporta mediciones reales sobre una RTX 4090 combinada con una RTX 3060.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización poco habitual (trellis en lugar de block-quant clásica) aplicada a un MoE de gran tamaño; por otro, advierte de que el formato solo es legible por el motor Xolotl (rama main), con identificadores de tipo GGUF 147-149, lo que limita enormemente su portabilidad. Es un lanzamiento de vista previa de un modelo de vista previa, medido en un único equipo por un solo desarrollador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, base Baidu ERNIE-5.5-Flash-Preview |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo MoE; el autor no publica el recuento de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados: 2,445 bits/peso de media, mezcla de TQP5 trellis (72 %), IQ2_XXS (16 %), IQ1_M (9,5 %), IQ2_XS (2,4 %); resto de tensores en Q8_0 desde maestros FP8 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en 9 partes (92,9 GB en total), tipos trellis TQP5-7 (ids 147-149) |

## Arquitectura y entrenamiento

El modelo base es ERNIE-5.5-Flash-Preview de Baidu, un transformer con arquitectura Mixture of Experts cuyos detalles concretos (número de expertos, dimensión oculta, longitud de contexto) no se publican en la información disponible. La model card del autor no describe el entrenamiento original del modelo base, sino únicamente el proceso de cuantización: se parte de maestros en FP8, se usa el modelo FP8 como profesor y se elige el formato de cuantización por tensor para ajustarse a un presupuesto de tamaño, minimizando el error de salida medido.

La innovación técnica destacable es la cuantización con codificación trellis (familia QTIP / EXL3, formato TQP5 de par-trellis) aplicada a los tensores de expertos, con kernels de decodificación públicos en CUDA y CPU dentro del repositorio Xolotl; el codificador, en cambio, forma parte del pipeline privado del autor. El resto de tensores (atención, embeddings, capas densas) se mantienen en Q8_0, idénticos a la variante XQ. Sobre el modelo cuantizado se aplica una ablación direccional de rango 1 de la dirección de rechazo en las capas 12-39, integrada en los pesos. No se documenta en la información disponible si el modelo base recibió RLHF o DPO, ni el volumen o composición de sus datos de entrenamiento.

## Capacidades

- Generación de texto en inglés y chino, los dos únicos idiomas declarados.
- Razonamiento y generación de código: las mediciones del autor separan explícitamente "prose" y "code", con mejor fidelidad de cuantización en código (KL 0,047) que en prosa (KL 0,078).
- Modelo "uncensored": la ablación del rechazo reduce drásticamente las negativas ante peticiones dañinas (5 de 48), manteniendo cero negativas ante peticiones inofensivas (0 de 32).
- Capacidad de servir como modelo de chat multi-turno mediante el servidor Xolotl (`configs/xol-ernie.json`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo "thinking": no disponibles en la información proporcionada. Si la model card del modelo base las menciona, esta ficha no las recoge.

## Casos de uso

- Investigación sobre cuantización extrema: el modelo sirve como banco de pruebas para comparar la familia trellis (TQP5) frente a IQ2/IQ3 en un MoE grande, con métricas de KL, NLL y acuerdo top-1 ya publicadas por el autor.
- Estudio de edición de rechazo ("abliteration"): útil para analizar cómo una ablación direccional de rango 1 en capas 12-39 afecta a la tasa de rechazos y a la calidad general, comparando las variantes XQ y XQT.
- Despliegue local en hardware de consumo: con 92,9 GB y decodificación de 11-21 tok/s en una RTX 4090 sola o combinada con una RTX 3060, es viable para prototipos y demos en una estación de trabajo con 110 GB de RAM.
- Generación de código asistida en local: la fidelidad de cuantización es superior en código (93,8 % de acuerdo top-1) que en prosa, por lo que es el dominio donde la pérdida respecto al modelo FP8 es menor.
- Evaluación comparativa de motores de inferencia: al requerir Xolotl main y no funcionar en llama.cpp estándar, permite medir el coste de kernels trellis frente a kernels IQ2 en prefill y decode.
- Experimentación con modelos bilingües inglés-chino en entornos sin conexión: útil para tareas de traducción o generación en esos dos idiomas cuando no se puede depender de APIs externas.
- Docencia y formación técnica: ejemplo real de pipeline de cuantización por tensor con selección de formato guiada por error, documentado con comandos reproducibles.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (no benchmarks de capacidad como MMLU o HumanEval) comparando XQT (92,9 GB) con XQ (99,9 GB) sobre el mismo build del motor, con 2.047 tokens puntuados por texto y media ± error estándar:

| Metrica | XQ (99,9 GB) | XQT (92,9 GB) |
|---|---:|---:|
| KL, prosa | 0,069 ± 0,004 | 0,078 ± 0,004 |
| KL, codigo | 0,051 ± 0,004 | 0,047 ± 0,004 |
| NLL, prosa (referencia 1,370) | 1,386 | 1,399 |
| NLL, codigo (referencia 0,818) | 0,829 | 0,827 |
| Acuerdo top-1, prosa | 90,0 % | 89,4 % |
| Acuerdo top-1, codigo | 93,6 % | 93,8 % |
| KL primer token, 32 prompts inofensivos | 0,748 | 0,381 |
| Peticiones daninas rechazadas (de 48) | 5 | 5 |
| Peticiones inofensivas rechazadas (de 32) | 0 | 0 |
| Prefill tok/s, prompt ~1,9K, RTX 4090 | 92,3 | 101,4 |
| Decode tok/s, 128 tokens, RTX 4090 | 13,07 | 11,15 |
| Prefill tok/s, RTX 4090 + RTX 3060 | 158,7 | 165,5 |
| Decode tok/s, RTX 4090 + RTX 3060 | 22,83 | 21,31 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero completo pesa 92,9 GB; el autor lo ejecuta en una RTX 4090 (24 GB) más una RTX 3060, con 110 GB de RAM del sistema, lo que implica que una parte sustancial de los expertos se descarga a memoria principal (spill a CPU).
- GPU recomendadas: RTX 4090 como GPU principal; combinación RTX 4090 + RTX 3060 validada por el autor. No hay datos publicados para A100 o H100.
- Cabe en GPU de consumo: sí, pero solo con descarga parcial a RAM del sistema; no cabe entero en una sola GPU de consumo.
- Opciones de despliegue: exclusivamente Xolotl (rama main) con los tipos trellis TQP5-7 (ids GGUF 147-149). No es legible por llama.cpp estándar ni por otros motores. El autor indica que el fichero XQ estándar es la opción si no se usa Xolotl.
- Latencia y throughput: prefill de 92-101 tok/s en RTX 4090 sola y 158-165 tok/s con la pareja 4090 + 3060; decode de 11-13 tok/s en RTX 4090 sola y 21-23 tok/s con la pareja. El decode de XQT es un 7-15 % más lento que XQ porque el kernel trellis en CPU cuesta más por experto cuando los expertos se derraman a la CPU.
- Almacenamiento: 92,9 GB en 9 partes que deben reensamblarse con `cat` y verificarse con `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor | Tamano |
|---|---|---|---|---|---|---|
| ERNIE-5.5-Flash-XQT-Uncensored (este) | no disponible (MoE) | no disponible | 2,445 bits/peso, trellis TQP5 + IQ2/IQ1 | Apache 2.0 | Xolotl main | 92,9 GB |
| ERNIE-5.5-Flash-XQ-Uncensored | no disponible (MoE) | no disponible | ~4,25 bits/peso, IQ2/IQ3 | Apache 2.0 | Xolotl | 99,9 GB |
| baidu/ERNIE-5.5-Flash-Preview | no disponible (MoE) | no disponible | FP8 | Apache 2.0 | no disponible | no disponible |

La comparación relevante es interna a la familia del propio autor: XQT ofrece la misma calidad que XQ (diferencias dentro del ruido, sin alcanzar dos errores estándar) con 7 GB menos, a cambio de un decode un 7-15 % más lento y de una dependencia total de Xolotl. Frente al modelo base FP8, no se dispone de datos de tamaño ni de rendimiento en la información proporcionada. No se conocen otros modelos comparables de la misma categoría con datos verificables en la información disponible.

## Limitaciones y advertencias

- Portabilidad muy limitada: el formato trellis TQP5-7 (ids GGUF 147-149) solo lo lee Xolotl main; ningún otro motor lo soporta. Si se necesita compatibilidad, hay que usar el fichero XQ.
- Modelo "uncensored": la ablación del rechazo elimina buena parte de las negativas de seguridad, lo que lo hace inadecuado para aplicaciones de cara al público sin filtros externos y puede facilitar la generación de contenido dañino.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de benchmarks de capacidad; la cuantización a ~2,4 bits por peso en los expertos introduce degradación medible (KL 0,078 en prosa, acuerdo top-1 del 89,4 %).
- Idiomas: solo inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Vista previa de un modelo de vista previa: mediciones de un único desarrollador en un único equipo (Ryzen 7 5700X, 110 GB RAM, RTX 4090 + RTX 3060) durante el 28-29 de noviembre de 2026; no hay validación independiente.
- Licencia Apache 2.0 permite uso comercial, pero la condición de modelo "abliterated" puede incumplir políticas de uso de plataformas intermedias y de proveedores de servicios; conviene revisar los términos del modelo base de Baidu antes de desplegarlo en producción.
- Sin datos publicados sobre tool calling, agentes, visión o contexto máximo, lo que impide garantizar su idoneidad para pipelines agénticos.
- El decode es más lento que en XQ y el kernel trellis en CPU está en desarrollo según el autor, por lo que el rendimiento puede cambiar en futuras versiones del motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/ERNIE-5.5-Flash-XQT-Uncensored
- Variante XQ estándar: https://huggingface.co/IndrasMirror/ERNIE-5.5-Flash-XQ-Uncensored
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Repositorio Xolotl: https://github.com/Indras-Mirror/Xolotl
- Documentación ERNIE en Xolotl: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/ERNIE.md
- Motor Strata: https://github.com/Niko1221/Strata
- ExLlamaV3 / EXL3: https://github.com/turboderp-org/exllamav3
- PR de llama.cpp con el layout GGUF de referencia: https://github.com/ggml-org/llama.cpp/pull/31925
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Apoyo al autor (Ko-fi): https://ko-fi.com/indrasmirror

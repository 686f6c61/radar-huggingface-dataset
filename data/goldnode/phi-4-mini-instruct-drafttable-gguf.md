# goldnode/Phi-4-mini-instruct-DraftTable-GGUF

## Resumen

Repositorio de cuantizaciones GGUF de `microsoft/Phi-4-mini-instruct` publicadas por el usuario `goldnode`, acompañadas de una tabla de borrador (*draft table*) propietaria de la herramienta tensrun. El modelo base es un transformer denso de 3.836.021.856 parámetros (aproximadamente 3,8 mil millones) orientado a conversación, con licencia MIT. El repositorio ofrece tres cuantizaciones estándar de llama.cpp (IQ4_XS, Q6_K y Q8_0) generadas a partir de los pesos originales en BF16.

El valor diferencial del repositorio no está en los pesos, que son cuantizaciones convencionales, sino en el archivo `draft-table.tdt` (58 MB), una tabla de n-gramas de 2 a 8 tokens aprendida de las propias respuestas del modelo a 2.752 peticiones variadas. tensrun la usa para proponer tokens candidatos que el modelo verifica en una sola pasada, logrando entre 1,17x y 1,19x de velocidad de generación en una RTX de la serie 50 con 16 GB, sin segundo modelo ni memoria de GPU adicional.

Es relevante para desarrolladores que despliegan Phi-4-mini en local con llama.cpp, Ollama o LM Studio y buscan reducir latencia sin cambiar de modelo ni de cuantización. Las cuantizaciones son estándar y funcionan en cualquier runtime GGUF; la tabla solo aporta beneficio si se usa tensrun.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-instruct); el repositorio contiene cuantizaciones GGUF |
| Parámetros totales | 3.836.021.856 (aproximadamente 3,8 mil millones) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | IQ4_XS (4,63 bits por peso, con importance matrix), Q6_K (6,57 bpw), Q8_0 (8,51 bpw) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); tabla auxiliar en formato `.tdt` |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: parte de `microsoft/Phi-4-mini-instruct` en el commit `cfbefacb99257ffa30c83adab238a50856ac3083`, lo convierte a BF16 con `convert_hf_to_gguf.py` de llama.cpp y genera cada cuantización con `llama-quantize` usando la mezcla estándar de llama.cpp para su tipo. IQ4_XS se cuantiza con una importance matrix producida por `llama-imatrix` sobre 200 fragmentos de 512 tokens de WikiText-103 (primeros 600 KB de `wikitext-103-raw-v1`); Q6_K y Q8_0 se generan sin matriz. La matriz registra cuánto usa el modelo cada entrada de cada matriz de pesos sobre ese texto y guía el redondeo, sin ajustar ningún peso al corpus.

La innovación del repositorio es la *draft table*: para secuencias de 2 a 8 tokens, almacena el token que el modelo escribió con más frecuencia a continuación, aprendido de sus respuestas greedy (máximo 256 tokens cada una) a 2.752 peticiones variadas (explicaciones, tutoriales, código, comparaciones, consejos, redacción). Durante la generación, tensrun propone los siguientes tokens a partir de la tabla y el modelo los verifica en una sola pasada, conservando solo los que acepta. La tabla contiene números de token y recuentos, no pesos, y lleva una huella del tokenizador para validarse contra cada archivo. Se puede incrustar en los GGUF como clave de metadatos `tens.draft_table.data` (carpeta `with-draft-table/`). La calidad se midió con `llama-perplexity` frente al BF16 sobre 100 fragmentos de 512 tokens de WikiText-2 test.

## Capacidades

- Generación de texto conversacional en inglés (idiomas del modelo base no documentados en esta ficha).
- Razonamiento y respuestas paso a paso, según los patrones capturados en la tabla de borrador.
- Generación de código, donde la tabla de borrador reporta las mayores ganancias de velocidad.
- Escritura de explicaciones, tutoriales, comparaciones y consejos.
- Compatibilidad con cualquier runtime GGUF: llama.cpp, Ollama, LM Studio y similares.
- Aceleración opcional de decodificación mediante tabla de borrador en tensrun, con verificación de candidatos en una pasada.
- Aprendizaje opcional de una tabla propia a partir de las conversaciones del usuario en tensrun, solo si se activa explícitamente con `--learn`.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Asistente conversacional local: desplegar el GGUF Q6_K en Ollama o LM Studio para un chatbot de escritorio en una GPU de consumo; los 3,16 GB del archivo caben en tarjetas de 8 GB o menos.
- Generación de código asistida en el editor: usar Q6_K o Q8_0 como backend local de autocompletado o chat de código, donde la tabla de borrador aporta su mayor ganancia (patrones de código repetitivos).
- Servicio de respuestas paso a paso con baja latencia: con tensrun e IQ4_XS sobre una RTX de 16 GB se midieron 202,2 tokens/s en preguntas aisladas, adecuado para interfaces interactivas con streaming.
- Resumen y reescritura de documentos: el modelo procesa un documento y una instrucción; la tabla aporta menos aquí (1,00x en documentos, 1,07x en reescritura), pero el prompt lookup de tensrun cubre el texto copiado.
- Prototipado de aplicaciones de IA en equipos sin GPU de datacenter: el archivo IQ4_XS de 2,22 GB permite ejecutar el modelo en portátiles con GPU modesta o incluso en CPU vía llama.cpp.
- Evaluación de cuantizaciones en pipelines de investigación: el repositorio publica métricas de KLD, coincidencia de token principal y perplejidad frente al BF16, útiles para decidir el equilibrio tamaño/calidad antes de desplegar.
- Comparación de calidad por cuantización: elegir Q8_0 (KLD 0,0035, 96,3 % de coincidencia de token principal, perplejidad 10,008 frente a 9,963 del BF16) cuando la fidelidad prima sobre el tamaño.

## Benchmarks y rendimiento

Métricas de calidad de las cuantizaciones frente al BF16 original (perplejidad del BF16: 9,963 sobre el mismo texto):

| Archivo | Tamaño | Bits por peso | KLD medio | Mismo token principal | Perplejidad |
|---|---:|---:|---:|---:|---:|
| IQ4_XS | 2,22 GB | 4,63 | 0,0683 | 85,8 % | 10,555 |
| Q6_K | 3,16 GB | 6,57 | 0,0402 | 87,2 % | 10,427 |
| Q8_0 | 4,08 GB | 8,51 | 0,0035 | 96,3 % | 10,008 |
| draft-table.tdt | 58 MB | — | — | — | — |

Velocidad de generación con tensrun en una RTX de la serie 50 con 16 GB, sobre 84 preguntas aisladas no usadas para construir la tabla:

| Cuantización | Sin tabla (tokens/s) | Con tabla (tokens/s) | Ganancia |
|---|---:|---:|---:|
| IQ4_XS | 171,8 | 202,2 | 1,18x |
| Q6_K | 125,1 | 148,3 | 1,19x |
| Q8_0 | 98,8 | 115,4 | 1,17x |

En 120 peticiones ligadas a texto ya presente en la conversación (system prompt y pregunta, seguimiento, reescritura, documento), la ganancia con tabla fue de 1,06x en IQ4_XS en conjunto: 1,13x con system prompt y pregunta, 1,04x en seguimiento, 1,07x en reescritura y 1,00x en documentos. No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para IQ4_XS, 3,5-4 GB para Q6_K y 4,5-5 GB para Q8_0, sumando overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 6 GB o más para IQ4_XS; 8 GB para Q6_K; 8-10 GB para Q8_0. Las mediciones de velocidad se hicieron en una RTX de la serie 50 con 16 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores con cualquiera de las tres cuantizaciones; IQ4_XS puede caber en 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; tensrun para aprovechar la tabla de borrador (`tensrun pull -m goldnode/Phi-4-mini-instruct-DraftTable-GGUF:IQ4_XS`).
- Latencia y throughput: 171,8-202,2 tokens/s (IQ4_XS), 125,1-148,3 tokens/s (Q6_K) y 98,8-115,4 tokens/s (Q8_0) en RTX serie 50 de 16 GB con tensrun, según haya o no tabla de borrador.
- Tamaño del repositorio: 19,2 GB en total, incluyendo las variantes con tabla incrustada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-DraftTable-GGUF (este) | 3,8 mil millones | No disponible | MIT | GGUF + tabla .tdt | Cuantizaciones IQ4_XS, Q6_K, Q8_0; aceleración 1,17x-1,19x con tensrun |
| microsoft/Phi-4-mini-instruct (original) | 3,8 mil millones | No disponible | MIT | Safetensors (BF16) | Pesos de referencia; perplejidad 9,963 |
| Otras cuantizaciones GGUF de Phi-4-mini | 3,8 mil millones | No disponible | MIT | GGUF | Sin tabla de borrador; mismas cuantizaciones estándar de llama.cpp |

No se dispone en la información proporcionada de datos comparativos con modelos de otros fabricantes de tamaño similar (por ejemplo, series Qwen o Llama de 3-4 mil millones); no disponible.

## Limitaciones y advertencias

- La tabla de borrador solo aporta velocidad en tensrun; llama.cpp, Ollama y LM Studio la ignoran, por lo que en esos runtimes el rendimiento es el de una cuantización GGUF estándar.
- La ganancia de la tabla es menor cuando la respuesta está ligada a texto ya presente en la conversación (1,00x en documentos) y en escritura creativa.
- La tabla fija se construyó una sola vez a partir de 2.752 peticiones; no se adapta a dominios muy específicos salvo que se active el aprendizaje con `--learn`, que guarda datos de las conversaciones en disco.
- IQ4_XS pierde fidelidad de forma apreciable (KLD 0,0683, 85,8 % de coincidencia de token principal, perplejidad 10,555 frente a 9,963); para tareas sensibles a la precisión conviene Q8_0.
- Riesgo de alucinación inherente al modelo base; no hay datos de evaluación de sesgos en la información disponible.
- Idiomas soportados no documentados en esta ficha; el modelo base es principalmente inglés según su documentación habitual, pero no se confirma aquí.
- Licencia MIT: permite uso comercial con atribución; conservar el archivo `LICENSE` del repositorio.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- La cuantización IQ4_XS depende de una importance matrix generada sobre WikiText-103; el comportamiento en dominios muy alejados de ese corpus no está medido en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/Phi-4-mini-instruct-DraftTable-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Commit del modelo base usado: https://huggingface.co/microsoft/Phi-4-mini-instruct/tree/cfbefacb99257ffa30c83adab238a50856ac3083
- Herramienta tensrun: https://github.com/goldnode/tensrun
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/a9d9b7e28652799f30aae1dafb540fb4231bf034

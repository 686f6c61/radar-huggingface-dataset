# goldnode/Phi-4-mini-instruct-DraftTable-GGUF

## Resumen

Phi-4-mini-instruct-DraftTable-GGUF es una redistribucion cuantizada del modelo microsoft/Phi-4-mini-instruct (3.836 millones de parametros) en formato GGUF para llama.cpp, publicada por el usuario goldnode. Incluye tres cuantizaciones estandar (IQ4_XS, Q6_K y Q8_0) generadas con `llama-quantize` a partir de los pesos originales en BF16, mas una "draft table" (`draft-table.tdt`, 58 MB) que permite decodificacion especulativa sin segundo modelo.

El valor anadido de esta publicacion es la draft table: una tabla de n-gramas de 2 a 8 tokens aprendida de las propias respuestas del modelo a 2.752 peticiones variadas, que tensrun (runtime del mismo autor) usa para proponer tokens candidatos que el modelo verifica en una sola pasada. Segun el autor, esto acelera la generacion entre 1,17x y 1,19x en una RTX 50 de 16 GB, sin memoria adicional de GPU y sin modificar los pesos.

Es relevante para desarrolladores que ya despliegan Phi-4-mini en local con llama.cpp, Ollama o LM Studio: los archivos GGUF son compatibles con cualquier runtime estandar (que ignora la tabla), y solo tensrun aprovecha la aceleracion. La licencia MIT del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Phi-4-mini-instruct; detalles de atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 3.836.021.856 (3,84 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_XS (4,63 bpw, 2,22 GB), Q6_K (6,57 bpw, 3,16 GB), Q8_0 (8,51 bpw, 4,08 GB) |
| Idiomas soportados | No disponibles (la model card no los enumera; el modelo base soporta varios idiomas, pero no se detallan) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); draft table en formato .tdt (58 MB) |

## Arquitectura y entrenamiento

El modelo base es microsoft/Phi-4-mini-instruct, un transformer decoder-only de 3,84 mil millones de parametros. Esta publicacion no reentrena el modelo: parte del commit `cfbefacb99257ffa30c83adab238a50856ac3083` del repositorio original, lo convierte a BF16 con `convert_hf_to_gguf.py` y genera cada cuantizacion con `llama-quantize` a partir de ese BF16. IQ4_XS se cuantiza con una importance matrix generada por `llama-imatrix` sobre 200 chunks de 512 tokens de WikiText-103 (primeros 600 KB, sha256 `3d71e859...`); Q6_K y Q8_0 se generan sin matriz.

La innovacion tecnica es la draft table: una tabla que, para secuencias de 2 a 8 tokens, almacena el token que el modelo escribio con mas frecuencia a continuacion, aprendida de sus propias respuestas greedy (hasta 256 tokens cada una) a 2.752 peticiones (explicaciones, how-tos, codigo, comparativas, consejos, redaccion). En tensrun, mientras el modelo genera, se proponen los siguientes tokens desde la tabla y el modelo los verifica en una sola pasada, conservando solo los que acepta; la salida sigue siendo la del modelo. La tabla incluye una huella del tokenizer para validarse contra cada archivo, y se incrusta opcionalmente en la metadata como `tens.draft_table.data` en la carpeta `with-draft-table/`.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y resolucion de problemas de varios pasos (heredado de Phi-4-mini-instruct).
- Generacion de codigo y explicaciones tecnicas (la draft table rinde mas en codigo y respuestas paso a paso, segun el autor).
- Soporte multilingue: no detallado en la informacion proporcionada; la model card menciona "otros idiomas" en la evaluacion de la importance matrix.
- Compatible con tool calling / function calling segun las capacidades del modelo base (no verificado en esta publicacion).
- Decodificacion especulativa asistida por tabla (solo en tensrun): 1,17x-1,19x de aceleracion en generacion libre.
- Ejecutable en cualquier runtime GGUF (llama.cpp, Ollama, LM Studio), que ignoran la tabla.

## Casos de uso

- Asistente conversacional local en portatil o estacion de trabajo con GPU consumer: con IQ4_XS (2,22 GB) cabe en GPUs de 4-8 GB y ofrece respuestas multi-turno; la draft table acelera las respuestas en patrones familiares.
- Generacion de codigo en editor o CLI: Q6_K (3,16 GB) o Q8_0 (4,08 GB) dan mayor fidelidad al original (perplejidad 10,427 y 10,008 frente a 9,963 del BF16) y la tabla rinde especialmente en codigo y respuestas paso a paso.
- Servicio de preguntas y respuestas sobre documentos: el prompt lookup de tensrun propone texto copiado del contexto y la draft table complementa; el autor reporta 1,06x de mejora media en 120 peticiones con contexto (1,13x con system prompt y pregunta, 1,00x en resumenes de documentos).
- Prototipado de agentes y pipelines con tool calling: al ser compatible con llama.cpp y Ollama, se integra en orquestadores existentes sin cambios en el modelo.
- Educacion y tutoria tecnica: explicaciones paso a paso y how-tos son el dominio donde la draft table aprende mas patrones, con ganancias de hasta 1,18x-1,19x en generacion libre.
- Evaluacion comparativa de cuantizaciones: los tres archivos permiten medir el compromiso tamano/calidad (KLD 0,0683 / 0,0402 / 0,0035 y coincidencia de top token 85,8% / 87,2% / 96,3%) en un mismo entorno.
- Despliegue en entornos sin GPU dedicada: IQ4_XS en CPU con llama.cpp es viable para 3,84B parametros; la tabla es opcional y no anade memoria de pesos.

## Benchmarks y rendimiento

Datos de calidad de cuantizacion publicados por el autor (perplejidad con `llama-perplexity` sobre 100 chunks de 512 tokens de WikiText-2 test, sha256 `bbf94c53...`; BF16 original: perplejidad 9,963):

| Archivo | Tamano | Bits/peso | Mean KLD | Same top token | Perplejidad |
|---|---:|---:|---:|---:|---:|
| IQ4_XS | 2,22 GB | 4,63 | 0,0683 | 85,8% | 10,555 |
| Q6_K | 3,16 GB | 6,57 | 0,0402 | 87,2% | 10,427 |
| Q8_0 | 4,08 GB | 8,51 | 0,0035 | 96,3% | 10,008 |
| BF16 (original) | - | 16 | 0 | 100% | 9,963 |

Rendimiento con draft table en tensrun, RTX 50 de 16 GB, 84 preguntas no usadas para construir la tabla:

| Cuantizacion | Sin tabla (tok/s) | Con tabla (tok/s) | Mejora |
|---|---:|---:|---:|
| IQ4_XS | 171,8 | 202,2 | 1,18x |
| Q6_K | 125,1 | 148,3 | 1,19x |
| Q8_0 | 98,8 | 115,4 | 1,17x |

En 120 peticiones con contexto (system prompt y pregunta, follow-up, reescritura, documento), la mejora media con tabla fue 1,06x en IQ4_XS (1,13x / 1,04x / 1,07x / 1,00x respectivamente). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,5 GB para IQ4_XS, ~3,5 GB para Q6_K, ~4,5 GB para Q8_0 (pesos mas overhead de contexto KV; el contexto no esta detallado).
- GPU recomendadas: cualquier GPU con 4-6 GB o mas; el autor midio en una RTX 50 de 16 GB.
- Cabe en GPU consumer: si, desde GPUs de 4 GB (IQ4_XS) hasta 6-8 GB (Q8_0).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime GGUF; tensrun para aprovechar la draft table (`tensrun pull -m goldnode/Phi-4-mini-instruct-DraftTable-GGUF:IQ4_XS`).
- Throughput medido (tensrun, RTX 50 16 GB): 202,2 tok/s (IQ4_XS), 148,3 tok/s (Q6_K), 115,4 tok/s (Q8_0) con tabla en generacion libre. Latencia no reportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Phi-4-mini-instruct-DraftTable-GGUF (esta publicacion) | 3,84B | No disponible | MIT | GGUF en HF; draft table solo en tensrun |
| microsoft/Phi-4-mini-instruct (original) | 3,84B | No disponible en la informacion | MIT | Pesos originales en HF |
| Otras cuantizaciones GGUF de Phi-4-mini (p. ej. de terceros) | 3,84B | No disponible | MIT (heredada) | GGUF en HF, sin draft table |

No se dispone de datos comparativos de rendimiento frente a otros modelos de tamano similar (p. ej. Qwen o Llama de 3-4B) en la informacion proporcionada.

## Limitaciones y advertencias

- La draft table solo acelera en tensrun; llama.cpp, Ollama y LM Studio la ignoran y no obtienen ninguna mejora.
- La ganancia es menor en escritura creativa y en tareas ligadas a texto ya presente en la conversacion (hasta 1,00x en resumenes de documentos).
- La tabla es fija y se construyo una sola vez; tensrun puede aprender una propia de tus chats solo si se activa `--learn` (por defecto no se guarda nada).
- Riesgo de alucinacion y sesgos: no evaluados en esta publicacion; son los del modelo base Phi-4-mini-instruct.
- Idiomas soportados no detallados; el rendimiento multilingue no esta verificado.
- Longitud de contexto no disponible en la informacion proporcionada.
- La cuantizacion IQ4_XS reduce la fidelidad (85,8% de mismo top token, KLD 0,0683); para tareas sensibles conviene Q6_K o Q8_0.
- Licencia MIT heredada del modelo base; sin restricciones adicionales conocidas para uso comercial.
- Repositorio de 19,2 GB por incluir variantes duplicadas (carpeta `with-draft-table/`); descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/goldnode/Phi-4-mini-instruct-DraftTable-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Commit del modelo base usado: https://huggingface.co/microsoft/Phi-4-mini-instruct/tree/cfbefacb99257ffa30c83adab238a50856ac3083
- tensrun: https://github.com/goldnode/tensrun
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/a9d9b7e28652799f30aae1dafb540fb4231bf034

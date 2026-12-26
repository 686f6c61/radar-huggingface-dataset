# mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-GGUF

## Resumen

`Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-GGUF` es la version cuantizada en formato GGUF, publicada por mradermacher, del modelo `feng-ai-1022/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel`, un ajuste fino (SFT sobre LoRA) orientado a escritura creativa y novela en chino e ingles. El nombre delata su naturaleza: un modelo de la familia Qwen4 con arquitectura MoE de 35B de parametros totales y 3B activos, al que se le ha aplicado un proceso de "abliteracion" para eliminar mecanismos de rechazo y un ajuste adicional en contenido NSFW para generacion de ficcion.

El valor practico de esta publicacion es la disponibilidad de pesos en GGUF listos para llama.cpp, con un rango muy amplio de cuantizaciones (desde Q2_K de 25,3 GB hasta Q8_0 de 59,5 GB, ademas de ficheros mmproj multimodales). Esto permite ejecutar el modelo en hardware de consumo o en servidores modestos, algo imposible con los pesos originales en Precision reducida de 16 bits.

Es relevante tambien como objeto de estudio: muestra el ecosistema de "abliteracion" y ajuste sin censura aplicado a modelos MoE modernos, y sirve como ejemplo de publicacion derivada (quant by community) con licencia apache-2.0 heredada. El repositorio ocupa 406,9 GB en total y no registra descargas ni likes en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en transformer; inferido del identificador 35B-A3B y del tag `moe`. Detalles internos de capas y numero de expertos: no disponible |
| Parametros totales | 35B segun el identificador del modelo (dato no verificado; el recuento de parametros de la plataforma no esta verificado) |
| Parametros activos | 3B segun el identificador del modelo (dato no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS (mencionado en metadatos; no listado en la tabla de ficheros) y mmproj en f16 y Q8_0 |
| Idiomas soportados | zh (chino), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado a partir de la version Hugging Face/transformers del modelo base) |

## Arquitectura y entrenamiento

La model card disponible para esta ficha (la version cuantizada de mradermacher) no describe la arquitectura interna, los datos de entrenamiento, el numero de tokens ni el pipeline de alineacion del modelo base. Lo unico documentado en metadatos son los tags `qwen4`, `moe`, `lora`, `sft`, `creative-writing` y `chinese-novel`, y la referencia explicita al modelo `feng-ai-1022/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel` como origen.

A partir del identificador se deduce una arquitectura MoE con 35 mil millones de parametros totales y 3 mil millones activos por token (convencion habitual `Total-A-Active`), entrenada o ajustada con LoRA y SFT para escritura creativa en chino e ingles. El proceso de "abliteracion" y el ajuste en contenido NSFW se indican en el nombre del modelo base, pero no hay documentacion sobre metodo, dataset ni hiperparametros en la informacion proporcionada.

## Capacidades

- Generacion de texto en chino e ingles, orientada a ficcion y novela (`chinese-novel`, `creative-writing`).
- Conversacion multi-turno (tag `conversational`).
- Contenido sin censura gracias a la abliteracion del modelo base (uso adulto, tag `not-for-all-audiences`).
- Capacidades multimodales inferidas de la existencia de ficheros `mmproj` (f16 y Q8_0) para llama.cpp; el tipo de modalidad (vision, audio) no esta documentado.
- Compatible con endpoints (`endpoints_compatible`) y con el ecosistema `llama-cpp`.
- Tool calling, function calling, agentes, razonamiento multi-paso, matematicas o codigo: no disponible en la informacion proporcionada.

## Casos de uso

- Escritura de novelas en chino: el modelo esta ajustado especificamente sobre corpus de novela china (`chinese-novel`) y contenido sin censura, lo que lo hace adecuado para generar capitulos, dialogos y desarrollo de tramas adultas sin los rechazos tipicos de modelos alineados.
- Ficcion creativa en ingles: el tag `creative-writing` y el soporte de ingles permiten usarlo como asistente de redaccion narrativa, con la ventaja de no bloquear tematicas oscuras o explicitas.
- Traduccion y adaptacion literaria zh-en / en-zh: al manejar ambos idiomas con calidad de dominio narrativo, puede servir para trasladar ficcion manteniendo registro y estilo, aunque sin garantias de fidelidad idiomatica.
- Experimentacion en investigacion sobre alineacion y abliteracion: el modelo sirve para estudiar como el proceso de abliteracion afecta a la calidad linguistica y a la adherencia a instrucciones, comparando cuantizaciones Q2 a Q8.
- Generacion de contenido para juegos de rol y novelas visuales: la ventana de contexto (no documentada) y la naturaleza conversacional permiten conversaciones con personajes y ramificacion de narrativa.
- Demo y prototipado local: con los GGUF y llama.cpp se puede desplegar en un portatil o workstation para evaluar el comportamiento del modelo antes de invertir en hardware mayor.
- Audiencias de pruebas de red teaming: el tag `not-for-all-audiences` y la ausencia de rechazo lo hacen util para generar prompts adversarios y evaluar filtros de moderacion de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada solo por tamano de ficheros GGUF (no se infieren de parametros):
  - Q2_K: 25,3 GB de pesos; aproximadamente 30-32 GB de VRAM o RAM combinada.
  - Q4_K_S: 34,8 GB; alrededor de 40 GB de VRAM total; cabe en A100 40GB y en configuraciones 2xRTX 4090 (24 GB cada una) con offload parcial.
  - Q4_K_M: 36,1 GB; similar a Q4_K_S, un poco mas exigente.
  - Q6_K: 51,1 GB; requiere A100 80GB o H100, o 3xRTX 4090 con offload.
  - Q8_0: 59,5 GB; tambien requiere A100 80GB/H100 o agregacion de GPUs consumer.
  - Los ficheros `mmproj` (0,7-1,0 GB) son adicionales si se usa la parte multimodal.
- GPUs recomendadas: H100 80GB o A100 80GB para Q6_K y Q8_0; A100 40GB o configuraciones multi-GPU (2-4x RTX 4090) para Q4; GPUs consumer de 24 GB (RTX 4090) solo caben si se usa offload a RAM (Q2_K o Q3_K con `--n-gpu-layers` parcial).
- Cabe en consumer GPU: parcialmente. Q2_K (25,3 GB) y Q3_K_S (27,5 GB) requieren offload a RAM en tarjetas de 24 GB; con 48 GB o mas en consumer es viable en Q4.
- Opciones de despliegue: llama.cpp (soporte nativo de GGUF y de mmproj), Ollama y cualquier frontend que consuma GGUF; vLLM y TGI no estan documentados para este repositorio; los formatos de pesos en Hugging Face transformers del modelo base requieren fuentes no cuantizadas aparte.
- Latencia y throughput: no disponibles. Al ser MoE con 3B activos, se espera una velocidad de generacion muy superior a la de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| `mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-GGUF` (este) | 35B totales / 3B activos (segun ID, no verificado) | no disponible | apache-2.0 | GGUF, 0 descargas, 0 likes | Sin benchmarks publicados |
| `feng-ai-1022/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel` | 35B / 3B (segun ID) | no disponible | apache-2.0 | Modelo base en Hugging Face/transformers | Mismo ajuste; sin cuantizar |
| Qwen original de la misma familia | no disponible en la informacion | no disponible | apache-2.0 | Disponible en Hugging Face | Referencia de partida; no se dispone de datos concretos |

No se dispone de comparativas con modelos equivales de la misma categoria (ficcion sin censura con arquitectura MoE) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido explicitamente "abliterado" y ajustado en contenido NSFW: puede generar contenido sexista, violento, degradante o ilegal sin filtros. No es apto para uso general sin moderacion.
- Riesgo de alucinacion y de perdida de calidad tras el proceso de abliteracion y el SFT: no hay benchmarks que validen la fidelidad del modelo ni su adherencia a instrucciones.
- Se desconocen sesgos especificos, pero el dominio de entrenamiento (novela china e ingles) puede sesgar el estilo y el vocabulario.
- Solo se documentan los idiomas zh y en; el comportamiento en castellano u otros idiomas no esta garantizado.
- La licencia apache-2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el usuario; los terminos originales del modelo Qwen de partida no estan verificados.
- El recuento de parametros no esta verificado en la plataforma y el nombre "Qwen4" puede no corresponder a una version oficial publicada; conviene validar contra el modelo base.
- El repositorio es muy grande (406,9 GB) y no hay datos de descargas ni likes: bajo nivel de validacion comunitaria.
- Al usar cuantizaciones Q2_K y Q3_K se espera perdida notable de calidad (Q3_K_M se marca como "lower quality"); se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-GGUF
- Modelo base: https://huggingface.co/feng-ai-1022/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel
- Listado de descargas de cuantizaciones: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa de mradermacher: https://www.nethype.de/

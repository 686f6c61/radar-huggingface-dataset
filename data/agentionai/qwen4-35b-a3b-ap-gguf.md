# agentionai/Qwen4-35B-A3B-AP-GGUF

## Resumen

Qwen4-35B-A3B-AP-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.896 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token. El modelo base lo desarrolla Qwen (Alibaba) y esta publicada por el usuario agentionai bajo licencia Apache 2.0, con el objetivo de ofrecer ficheros listos para usar en llama.cpp upstream sin forks ni flags especiales.

La relevancia de esta publicacion radica en que el modelo incorpora una tabla de embeddings n-gram (denominada PLE en los ficheros) que representa mas de un tercio del peso total, y el autor la separa en ficheros opcionales (`-noPLE` + tabla PLE) para reducir la descarga sin cambiar la perplexidad. Ademas, se publican variantes "fast" re-codificadas con un encoder propio que, segun las mediciones del autor, decodifican aproximadamente un 8% mas rapido que las cuantizaciones de unsloth a igualdad o menor tamano.

El modelo esta pensado para generacion de texto conversacional, con modo de razonamiento activado por defecto y soporte de tool calling mediante plantillas Jinja (`--jinja`). La fecha de creacion (diciembre de 2026) y los 52.053 descargas registradas indican una adopcion temprana significativa dentro del ecosistema llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con capa de prediccion multi-token (MTP) y tabla de embeddings n-gram (PLE) |
| Parametros totales | 35.896.231.808 (~35,9B) |
| Parametros activos | ~3B por token (segun la model card: "3B active per token") |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de llama-server usan `-c 32768`) |
| Tipos de cuantizacion | Q8_0, AP-Q6_K, AP-Q5_K_M, AP-Q4_K_XL, AP-Q4_K_XL-fast, AP-Q3_K_XL-fast |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35,9B de parametros totales y unos 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La model card de esta cuantizacion menciona dos componentes tecnicos adicionales: una capa de prediccion multi-token (MTP), que llama.cpp ignora salvo que se active el drafting, y una tabla de embeddings n-gram (PLE) que ocupa mas de un tercio del fichero de pesos. El autor no documenta en esta ficha el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La aportacion tecnica de esta publicacion es la cuantizacion. Los ficheros AP-Q4_K_XL, AP-Q5_K_M y AP-Q6_K se comparan contra una referencia de 8 bits mediante divergencia KL media de la distribucion del siguiente token en cinco tipos de texto (texto reservado, codigo, transcripciones de tool-call, web y fuera de dominio). En texto reservado, AP-Q4_K_XL obtiene KL 0,0364 frente a 0,0391 de unsloth UD-Q4_K_XL, con un fichero de pesos 1,6 GB menor; la coincidencia del token top con la referencia es del 91,7% para AP-Q4_K_XL y del 92,8% para AP-Q5_K_M. Las variantes `-fast` se codifican con un encoder propio que, segun el autor, decodifica entre un 8% y un 10% mas rapido que las de unsloth con menor divergencia KL en sesiones de agente y contexto largo.

## Capacidades

- Generacion de texto conversacional multi-turno, con modo de razonamiento (thinking) activado por defecto.
- Soporte de tool calling y function calling mediante plantillas Jinja (`--jinja`).
- Razonamiento multi-paso y uso en flujos de agente, con transcripciones de tool-call evaluadas explicitamente en las mediciones de cuantizacion.
- Prediccion multi-token (MTP) disponible en el fichero, activable como drafting en llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con modo de razonamiento y tool calling, lo que permite integrar consultas a sistemas internos (pedidos, estado de cuenta) mediante function calling con la plantilla Jinja de llama.cpp.
- Agentes de codigo en local: con ~3B parametros activos por token, la inferencia es viable en GPU de consumo y permite ejecutar bucles de edicion de codigo con tool calling sin depender de APIs externas.
- Pipelines de CI/CD con asistente de revision: el modelo puede analizar diffs y ejecutar herramientas (linters, tests) mediante function calling, aprovechando que las cuantizaciones AP-Q4_K_XL-fast reducen la latencia de decodificacion.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las variantes `-noPLE` + tabla PLE reducen la descarga a 17,97-21,51 GiB, lo que permite cargar el modelo en equipos con 24 GB de VRAM usando Q3_K_XL-fast o Q4_K_XL-fast.
- Servidor de inferencia self-hosted con llama-server: el modelo es compatible con endpoints de llama.cpp (`endpoints_compatible`), por lo que puede exponerse como API compatible con OpenAI en infraestructura propia.
- Evaluacion de cuantizaciones en investigacion: el repositorio publica mediciones de KL y coincidencia de token top frente a una referencia de 8 bits, lo que sirve como banco de pruebas para estudiar el impacto de la cuantizacion en modelos MoE con tablas n-gram.
- Razonamiento con contexto largo: los ejemplos oficiales usan `-c 32768` con flash attention (`-fa on`), adecuado para tareas de resumen de documentos extensos o analisis de repositorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye mediciones de fidelidad de cuantizacion frente a una referencia de 8 bits:

| Texto | AP-Q5_K_M (KL) | AP-Q4_K_XL (KL) | unsloth UD-Q4_K_XL (KL) |
|---|---:|---:|---:|
| Texto reservado | 0,0250 | 0,0364 | 0,0391 |
| Codigo | 0,0080 | 0,0127 | 0,0130 |
| Transcripciones de tool-call | 0,1133 | 0,1258 | 0,1466 |
| Web | 0,0167 | 0,0256 | 0,0278 |
| Fuera de dominio | 0,0206 | 0,0330 | 0,0346 |
| Coincidencia de token top (reservado) | 92,8% | 91,7% | no disponible |
| Fichero de pesos sin tabla PLE | 27,3 GB | 23,1 GB | ~24,7 GB |

El autor aclara que la fila de tool-call esta dominada por las definiciones de herramientas del system prompt; excluyendolas, AP-Q4_K_XL obtiene 0,0707 y AP-Q5_K_M 0,0659, en linea con el resto de textos. Para AP-Q6_K se publica una comparativa parcial frente a unsloth UD-Q6_K_XL, pero el fragmento disponible no incluye los valores numericos.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~18 GiB (AP-Q3_K_XL-fast con tabla PLE) y ~56 GiB (Q8_0 completo en dos ficheros); las variantes Q4_K_XL-fast y Q4_K_XL-noPLE rondan 21-23 GiB de pesos mas la tabla PLE de 20,27 GiB si se carga en Q8_0.
- GPU recomendadas: A100 40/80 GB, H100, L40S para Q8_0 y Q6_K; RTX 4090 (24 GB) o RTX 3090 para Q3_K_XL-fast y Q4_K_XL-fast con la tabla PLE en cuantizacion reducida.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con las variantes `-fast` y la tabla PLE; el fichero Q8_0 completo (55,86 GiB) no cabe en una unica GPU de 48 GB.
- Opciones de despliegue: llama.cpp upstream v1.1.1 o superior (`llama-server`), con flags `--jinja -ngl 999 -fa on -c 32768`; soporte de `--ple` para cargar la tabla n-gram por separado. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: el autor reporta aproximadamente un 8% mas de velocidad de decodificacion en las variantes `-fast` frente a UD-Q4_K_XL de unsloth, y entre un 8% y un 10% frente a UD-Q3_K_XL; no se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AP-GGUF (este) | 35,9B / ~3B | No disponible (ejemplos con 32K) | Apache 2.0 | GGUF | Cuantizaciones AP propias, tabla PLE separada, variantes fast |
| Qwen4-35B-A3B (base) | 35,9B / ~3B | No disponible | Apache 2.0 | Safetensors (BF16) | Modelo original de Qwen; referencia de las cuantizaciones |
| Cuantizaciones UD de unsloth para Qwen4-35B-A3B | 35,9B / ~3B | No disponible | Apache 2.0 (heredada) | GGUF | Comparadas en la model card: mayor KL y ficheros de pesos mas grandes que AP-Q4_K_XL |

No se dispone de datos de otros modelos MoE comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; el modo de razonamiento activado por defecto no elimina este riesgo.
- Limitaciones de contexto o idioma: la longitud de contexto no esta declarada en la ficha; los ejemplos usan 32.768 tokens. Los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y de la tabla PLE.
- Caveats para produccion: requiere llama.cpp v1.1.1 o superior (v1.1.0 y anteriores no reconocen Qwen4); los ficheros Q8_0 y AP-Q6_K superan el limite de 50 GB de Hugging Face y se dividen en dos partes que deben descargarse completas; el uso de `-noPLE` exige cargar la tabla PLE con `--ple` o los resultados no seran equivalentes; la capa MTP se ignora salvo que se active el drafting; las mediciones de KL y velocidad son del autor y no han sido replicadas de forma independiente en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://www.agention.ai/

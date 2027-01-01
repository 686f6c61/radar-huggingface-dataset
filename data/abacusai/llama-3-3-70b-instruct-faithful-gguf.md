# abacusai/Llama-3.3-70B-Instruct-Faithful-GGUF

## Resumen

Smaug-Llama-3.3-70B-Instruct-Faithful-GGUF es la version cuantizada en formato GGUF del modelo abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful, publicado por Abacus.AI. Se trata de una adaptacion de meta-llama/Llama-3.3-70B-Instruct a la que se ha fusionado en los pesos un DIAL (Dynamic Inference-Time Activation Levels), un fichero de niveles de activacion que modifica el comportamiento del modelo sin necesidad de fine-tuning, adaptadores ni system prompt.

El objetivo principal del modelo es reducir la tasa de alucinacion: segun la model card, la tasa de alucinacion medida con HHEM sobre el conjunto publico de Vectara pasa del 2,49 % al 0,50 %. El repositorio ofrece cinco niveles de cuantizacion (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0) junto con una importance matrix, pensados para ejecutarse en llama.cpp, Ollama y LM Studio.

El modelo tiene 70.553.706.560 parametros en los metadatos del Hub, es de tipo denso, solo texto, y su repo ocupa 263,3 GB repartidos entre los distintos ficheros GGUF. Es relevante ahora porque demuestra un mecanismo de control de comportamiento a nivel de pesos (DIAL) aplicable sobre un modelo de 70B ya existente y distribuible en cuantizaciones de consumo como IQ4_XS (37,90 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.3 70B denso) con DIAL fusionado en los pesos |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (los comandos de ejemplo usan `-c 32768` y la tabla de memoria se calcula a 32K) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (mas fichero `imatrix.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | llama3.3 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es meta-llama/Llama-3.3-70B-Instruct, un transformer denso de 70B de parametros. Sobre el se ha aplicado la tecnica DIAL (Dynamic Inference-Time Activation Levels) de Abacus.AI: un fichero de niveles de activacion que se fusiona en los pesos y cambia el comportamiento del modelo sin fine-tune, sin adapter y sin system prompt. El resultado es el modelo abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful, que despues se ha cuantizado a GGUF.

Los ficheros GGUF se construyeron con llama.cpp b12969 a partir de los pesos bf16 del repositorio principal, utilizando una importance matrix (`imatrix.gguf`, incluida en el repo) para la cuantizacion. La model card indica que el modelo es solo texto y que los numeros de la portada (HHEM 2,49 % → 0,50 %) se midieron sobre los pesos bf16 del repositorio principal, no sobre los ficheros GGUF, y con decodificacion greedy. No se especifican en la informacion disponible datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) ni detalles adicionales de la arquitectura interna del Llama 3.3 70B.

## Capacidades

- Generacion de texto conversacional (pipeline: text-generation, tag: conversational).
- Modo instruct: el nombre indica `Instruct`, orientado a seguir instrucciones.
- Reduccion de alucinacion mediante DIAL, segun la metrica HHEM sobre Vectara (2,49 % → 0,50 % en los pesos bf16).
- Soporte de tool calling: la model card indica que cada fichero GGUF fue probado con "chat and a tool call".
- Compatible con plantillas de chat Jinja (`--jinja` en llama-server).
- Solo texto: la model card declara explicitamente que el modelo es text only.
- Capacidades multilingues: no disponible.
- No se menciona modo de razonamiento ni etiquetas think en la informacion proporcionada.

## Casos de uso

- Generacion aumentada por recuperacion (RAG) con control de alucinacion: el motivo de ser del modelo es reducir la tasa de alucinacion (HHEM 0,50 % frente a 2,49 % del base), lo que encaja en pipelines de preguntas sobre documentacion donde las respuestas deben ceñirse a las fuentes recuperadas.
- Asistente interno de texto con contexto largo: los comandos de ejemplo configuran 32.768 tokens de contexto (`-c 32768`), adecuado para conversaciones multi-turno o resumenes sobre documentos extensos en despliegues locales con llama.cpp u Ollama.
- Agentes con uso de herramientas: la model card confirma soporte de tool calling probado en cada fichero GGUF; se puede usar como ejecutor en flujos de function calling en llama-server.
- Despliegue en servidor on-premise: la licencia llama3.3 permite uso comercial con las condiciones del propietario; los GGUF de 37,90 GB (IQ4_XS) y 42,52 GB (Q4_K_M) permiten ejecutar un 70B en GPUs de 48 GB o 80 GB sin necesitar bf16 completo.
- Prototipado en LM Studio y Ollama: la model card indica compatibilidad con esta clase de entornos; `ollama run hf.co/abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful-GGUF:Q4_K_M` permite pruebas rapidas.
- Servicio de generacion determinista: la decodificacion greedy (`--temp 0`) es la configuracion con la que se reportaron los resultados; util en tareas reproducibles de extraccion o clasificacion de texto.

## Benchmarks y rendimiento

| Metrica | Smaug-Llama-3.3-70B-Instruct-Faithful (base) |
|---|---|
| Tasa de alucinacion HHEM (Vectara, set publico) | 0,50 % frente a 2,49 % del Llama-3.3-70B-Instruct de partida |

No se han publicado mas resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card tambien advierte que la metrica HHEM se midio sobre los pesos bf16 del repositorio principal, no sobre los ficheros GGUF, y con decodificacion greedy.

## Requisitos de hardware

Segun la tabla de la model card (un slot, contexto de 32.768 tokens, todas las capas en GPU, sin projector):

- IQ4_XS: fichero 37,90 GB, 46,8 GiB de memoria de GPU.
- Q4_K_M: fichero 42,52 GB, 51,0 GiB de memoria de GPU.
- Q5_K_M: fichero 49,95 GB, 57,8 GiB de memoria de GPU.
- Q6_K: fichero 57,89 GB, 65,1 GiB de memoria de GPU.
- Q8_0: fichero 74,98 GB, 80,8 GiB de memoria de GPU.
- `imatrix.gguf`: 0,05 GB, solo para la construccion de la cuantizacion.

GPUs recomendadas segun esas cifras: para IQ4_XS y Q4_K_M, GPU de 48 GB (p. ej. A6000/L40S) o superior; para Q5_K_M y Q6_K, GPU de 64-80 GB; para Q8_0, H100/A100 de 80 GB con margen ajustado (80,8 GiB supera ligeramente los 80 GiB, por lo que hara falta offload parcial o mas memoria). En consumer GPU de 24 GB no cabe ninguna de las cuantizaciones publicadas con todas las capas en GPU; no hay GGUF por debajo de IQ4_XS (37,90 GB) en este repositorio.

Opciones de despliegue indicadas en la model card: llama.cpp (`llama-server`, construido con b12969), Ollama y LM Studio. Endpoints compatibles: tag `endpoints_compatible`. No se reportan latencia ni throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Nota |
|---|---|---|---|---|---|
| Smaug-Llama-3.3-70B-Instruct-Faithful-GGUF | 70.553.706.560 | 32768 en los ejemplos; maximo no disponible | llama3.3 | GGUF, 5 cuantizaciones | DIAL fusionado, HHEM 0,50 % |
| abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful (bf16) | 70.553.706.560 | no disponible | llama3.3 | pesos bf16 del repo principal | Mismo modelo sin cuantizar |
| meta-llama/Llama-3.3-70B-Instruct | 70B (tamano no detallado) | no disponible | llama3.3 | Repo gated en Hugging Face | Base; HHEM 2,49 % segun la model card |

No hay en la informacion proporcionada comparaciones con otros modelos de 70B (Qwen, Mistral, etc.), por lo que se limita la comparativa al propio linaje del modelo.

## Limitaciones y advertencias

- Riesgo de alucinacion reducido pero no eliminado: la tasa reportada de HHEM es 0,50 %, no cero.
- Los resultados de HHEM se midieron sobre los pesos bf16 y con decodificacion greedy; las cuantizaciones pueden comportarse de forma ligeramente distinta, tal como advierte la propia model card.
- Solo texto: no procesa imagenes ni audio.
- Idiomas no disponibles en la informacion proporcionada; el soporte multilingue no se detalla.
- Licencia llama3.3: hay que revisar `LICENSE` y `NOTICE` del repositorio principal para las restricciones de uso comercial y las atribuciones exigidas.
- No se publica un GGUF del Llama-3.3-70B-Instruct original en este repositorio porque su repo esta gated; si se necesita la base sin DIAL, hay que obtenerla de su pagina.
- Tamano del repo: 263,3 GB; la descarga y el almacenamiento en disco requieren planificacion.
- Los tags de cuantizacion (IQ4_XS) dependen de llama.cpp reciente; versiones antiguas pueden no soportar todos los ficheros.
- No se dispone de datos de sesgos conocidos en la informacion proporcionada.

## Enlaces

- Repo GGUF en Hugging Face: https://huggingface.co/abacusai/Llama-3.3-70B-Instruct-Faithful-GGUF
- Modelo principal (bf16): https://huggingface.co/abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful
- Blog de lanzamiento de DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Coleccion de modelos DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Abacus.AI: https://abacus.ai
- Modelo base propietario: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct

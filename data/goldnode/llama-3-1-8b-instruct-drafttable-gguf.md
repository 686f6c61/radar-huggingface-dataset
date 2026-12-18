# goldnode/Llama-3.1-8B-Instruct-DraftTable-GGUF

## Resumen

`goldnode/Llama-3.1-8B-Instruct-DraftTable-GGUF` es un repositorio de cuantizaciones GGUF de `meta-llama/Llama-3.1-8B-Instruct` (8.030.261.312 parametros) publicadas por el usuario goldnode, acompanadas de una "draft table" (`draft-table.tdt`, 59 MB) que permite acelerar la generacion en el runtime tensrun. El modelo base es el transformer denso de 8B de Meta con 128K tokens de contexto, ajustado para instrucciones; este repositorio no modifica los pesos, solo los cuantiza a cuatro formatos (IQ4_XS, Q4_K_M, Q6_K y Q8_0) y anade la tabla de borradores como fichero aparte o embebida en los metadatos.

La innovacion principal es la draft table: una tabla aprendida de las respuestas del propio modelo a 2.752 peticiones variadas que lista, para secuencias de 2 a 8 tokens, el token que el modelo escribio con mas frecuencia a continuacion. Durante la inferencia en tensrun, el runtime propone los siguientes tokens a partir de la tabla y el modelo los verifica en una sola pasada, manteniendo solo los que acepta; el resultado es una decodificacion especulativa sin segundo modelo y sin VRAM adicional. El autor reporta ganancias de 1,24x a 1,26x en velocidad de generacion sobre una RTX de la serie 50 con 16 GB.

Es relevante porque demuestra una via de aceleracion de inferencia que no requiere un modelo draft separado ni cambios en los pesos, y porque publica mediciones de calidad (KLD, perplexity, coincidencia de top token) frente a los pesos BF16 originales, algo poco habitual en repositorios de cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1, decoder-only) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (safetensors solo en el modelo base original) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B Instruct, un transformer decoder-only denso de 8.030.261.312 parametros. Este repositorio no entrena ni ajusta el modelo: parte de los pesos originales en BF16 (commit `0e9e39f249a16976918f6564b8830bc894c89659` de `meta-llama/Llama-3.1-8B-Instruct`), los convierte con `convert_hf_to_gguf.py` y genera cada cuantizacion con `llama-quantize`. IQ4_XS y Q4_K_M se redondearon con una importance matrix generada por `llama-imatrix` sobre 200 fragmentos de 512 tokens de WikiText-103 (primeros 600 KB, sha256 `3d71e859502ec3c3dbc7139fec169857a555addc156e7dfd3828627ecd6c26ac`); Q6_K y Q8_0 se generaron sin matriz. La matriz pondera como de fuerte usa el modelo cada entrada de cada matriz de pesos en ese texto, pero no ajusta ningun peso a los datos.

La innovacion tecnica es la draft table: un fichero de 59 MB con numeros de token y conteos (sin pesos) aprendido de las respuestas greedy del modelo (maximo 256 tokens cada una) a 2.752 peticiones variadas (explicaciones, how-tos, codigo, comparativas, consejo, redaccion). Para cada racha de 2 a 8 tokens almacena el token siguiente mas frecuente. En tensrun, el runtime propone tokens desde la tabla y el modelo los verifica en una pasada, de modo que cada token aceptado sigue siendo la eleccion del modelo. La tabla incluye una huella del tokenizador para validarse contra cada fichero GGUF. El autor distingue dos modos: la tabla fija incluida en el repo y una tabla opcional aprendida de los chats del usuario, que solo se guarda si se activa explicitamente (`--learn`).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento, codigo y matematicas heredados de Llama 3.1 8B Instruct.
- Soporte de tool calling y function calling, segun las capacidades del modelo base.
- Capacidades multilingues del modelo base, aunque el repositorio no declara lista de idiomas.
- Decodificacion especulativa mediante draft table en tensrun (1,24x-1,26x en generacion libre; 1,10x en prompts con texto de referencia).
- Compatible con endpoints estilo OpenAI (`endpoints_compatible` en los tags del Hub).
- Carga en cualquier runtime GGUF (llama.cpp, Ollama, LM Studio); los runtimes que no conocen la tabla la ignoran y cargan los pesos sin cambios.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con IQ4_XS (4,45 GB) o Q4_K_M (4,92 GB) cabe en tarjetas de 8-16 GB y la draft table acelera respuestas en patrones familiares como explicaciones paso a paso o codigo.
- Generacion de codigo en pipelines de desarrollo: el modelo base soporta instrucciones y tool calling; la tabla rinde mas en codigo segun el autor, lo que reduce latencia en autocompletado o generacion de funciones.
- Despliegue en servidor con llama.cpp u Ollama: los ficheros son GGUF estandar y se cargan sin tensrun; util cuando se quiere una cuantizacion de calidad medida (KLD 0,0196 en Q4_K_M frente a BF16) sin depender de la tabla.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio publica KLD, perplexity y coincidencia de top token, y la tabla permite reproducir el experimento sin segundo modelo ni VRAM extra.
- Prototipado de agentes multi-paso: el modelo base admite razonamiento encadenado y llamadas a herramientas; las cuantizaciones Q6_K (6,60 GB) o Q8_0 (8,54 GB) reducen la perdida de calidad (KLD 0,0035 y 0,0006) cuando se necesita fidelidad alta.
- Resumen y reescritura de documentos: el autor mide 1,07x en reescritura y 1,01x en documentos con la tabla; el modelo base maneja contexto largo, aunque la ganancia de la tabla es menor cuando la respuesta copia texto del prompt.
- Inferencia en equipos sin GPU dedicada: las cuantizaciones de 4-5 GB pueden ejecutarse en CPU con llama.cpp; la tabla solo aplica en tensrun.

## Benchmarks y rendimiento

Calidad de las cuantizaciones frente a los pesos BF16 originales (perplexity 7,500 sobre 100 fragmentos de 512 tokens de WikiText-2 test, sha256 `bbf94c53a05abe9ee670d3b6343608095822c85e26de37c70b24fc571964574a`):

| Fichero | Tamano | Bits por peso | Mean KLD | Coincidencia top token | Perplexity |
|---|---:|---:|---:|---:|---:|
| IQ4_XS | 4,45 GB | 4,43 | 0,0250 | 92,3% | 7,698 |
| Q4_K_M | 4,92 GB | 4,90 | 0,0196 | 93,4% | 7,696 |
| Q6_K | 6,60 GB | 6,57 | 0,0035 | 97,1% | 7,535 |
| Q8_0 | 8,54 GB | 8,50 | 0,0006 | 98,6% | 7,506 |

Velocidad con tensrun en una RTX de la serie 50 con 16 GB, sobre 84 preguntas individuales no usadas para construir la tabla:

| Cuantizacion | Sin tabla (tok/s) | Con tabla (tok/s) | Ganancia |
|---|---:|---:|---:|
| IQ4_XS | 95,3 | 120,3 | 1,26x |
| Q4_K_M | 86,5 | 107,0 | 1,24x |
| Q6_K | 66,2 | 82,9 | 1,25x |
| Q8_0 | 52,0 | 64,4 | 1,24x |

Sobre 120 peticiones con texto de referencia (system prompt y pregunta, seguimiento sobre la respuesta del modelo, reescritura, documento): 1,10x en IQ4_XS; 1,19x con system prompt y pregunta, 1,08x en seguimiento, 1,07x en reescritura y 1,01x en documento.

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas overhead de contexto; IQ4_XS 4,45 GB, Q4_K_M 4,92 GB, Q6_K 6,60 GB, Q8_0 8,54 GB.
- Cabe en GPU de consumo de 8 GB (IQ4_XS y Q4_K_M con contexto moderado) y de 12-16 GB (cualquiera de las cuatro, con margen para contexto largo).
- GPU recomendadas: RTX 4090, RTX serie 50 de 16 GB (medicion del autor), A100/H100 para despliegue en servidor; no hay datos especificos para estas ultimas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime GGUF; tensrun para aprovechar la draft table (`tensrun pull -m goldnode/Llama-3.1-8B-Instruct-DraftTable-GGUF:IQ4_XS`).
- Throughput medido: 52,0 a 120,3 tokens/s segun cuantizacion y uso de tabla en RTX serie 50 de 16 GB.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Este repo (Llama 3.1 8B Instruct cuantizado) | 8,03B | No disponible (base: 128K) | llama3.1 | GGUF, 4 cuantizaciones + draft table |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K | llama3.1 | Safetensors BF16 (original) |
| Cuantizaciones GGUF comunitarias de Llama 3.1 8B Instruct (p. ej. bartowski) | 8,03B | 128K | llama3.1 | GGUF, sin draft table ni metricas KLD publicadas en esta ficha |

La diferencia frente a otras cuantizaciones GGUF del mismo modelo base es la inclusion de la draft table y la publicacion de metricas de calidad (KLD, coincidencia de top token, perplexity) frente a BF16; los pesos cuantizados son mezclas estandar de llama.cpp. No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con otros modelos de 8B.

## Limitaciones y advertencias

- La draft table solo aporta en tensrun; en llama.cpp, Ollama o LM Studio se ignora y la velocidad es la de la cuantizacion sin aceleracion.
- La ganancia de la tabla es menor cuando la respuesta copia texto del prompt (1,01x en documentos) y en escritura creativa, segun el autor.
- La tabla fija se aprendio de 2.752 peticiones concretas; puede no reflejar el dominio de uso del usuario. La tabla personalizada solo se guarda si se activa `--learn`.
- Riesgo de alucinacion y sesgos heredados de Llama 3.1 8B Instruct; el repositorio no publica evaluaciones de sesgo ni de seguridad.
- La licencia llama3.1 impone condiciones de uso comercial y de redistribucion (politica de uso aceptable de Meta); hay que revisarla antes de produccion.
- Las cuantizaciones de 4 bits (IQ4_XS, Q4_K_M) degradan la distribucion de salida (KLD 0,0250 y 0,0196; coincidencia top token 92,3% y 93,4%); para tareas sensibles conviene Q6_K o Q8_0.
- El repositorio no declara idiomas soportados ni longitud de contexto verificada para estas cuantizaciones.
- El autor advierte que la tabla contiene numeros de token y conteos, no pesos, y que la tabla aprendida de chats solo se almacena con consentimiento explicito.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/Llama-3.1-8B-Instruct-DraftTable-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Runtime tensrun: https://github.com/goldnode/tensrun

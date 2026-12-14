# Le-Labs/Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Le-Labs Qwen4-35B-A3B Abliterated GGUF es una version modificada del modelo Qwen4-35B-A3B de Qwen, distribuida en formato GGUF para su uso con llama.cpp. La modificacion principal consiste en la eliminacion de la direccion de rechazo (abliteration) en 70 matrices del modelo, lo que provoca que el modelo responda a peticiones que el original rechazaria. El autor es Le-Labs, un proyecto independiente que no tiene relacion oficial con Qwen.

El modelo base es un transformer con arquitectura MoE (mixture of experts) de 35B parametros totales y 3B parametros activos, segun se deduce del sufijo A3B. La cuantizacion publicada es Q4_K_M, distribuida en tres archivos que suman aproximadamente 33 GB. El repositorio ocupa 32,9 GB y los metadatos del Hub indican 55.518.065.792 parametros de pesos completos.

La relevancia de esta ficha radica en que se trata de un modelo "uncensored" orientado a casos de uso donde el modelo original aplica filtros de rechazo. La licencia es Apache 2.0, heredada del modelo base, aunque se trata de una version modificada no oficial. No se han publicado datos sobre idiomas soportados ni sobre el proceso de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), segun tags del modelo |
| Parametros totales | 55.518.065.792 (metadatos del Hub); 35B segun nomenclatura del modelo |
| Parametros activos | 3B (segun sufijo A3B del nombre) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en llama-server, `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (unica publicada); matrices modificadas almacenadas en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres archivos shard) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), con 35B parametros totales y 3B activos por token, segun la nomenclatura del nombre. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original, ya que la model card proporcionada no incluye esos datos.

La innovacion tecnica de esta version concreta es la abliteration: se identifico y elimino una direccion de rechazo en 70 matrices del modelo, concretamente en las salidas de atencion y en las proyecciones down de los expertos compartidos. Esas matrices modificadas se almacenan en Q8_0 dentro de los archivos Q4_K_M publicados por ggml-org, mientras que el resto de tensores permanece sin cambios. El resultado es un modelo que responde a peticiones que el original rechaza, manteniendo supuestamente el rendimiento general.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de plantilla Jinja (`--jinja`).
- Modo de razonamiento (thinking) activado por defecto, desactivable mediante `chat_template_kwargs` con `enable_thinking: false` y `reasoning_effort: off`.
- Respuesta a peticiones que el modelo original rechaza, gracias a la eliminacion de la direccion de rechazo.
- Razonamiento y matematicas: resultados en MMLU-Pro y GSM8K similares o ligeramente superiores al original en las muestras evaluadas.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; la model card indica "text only".

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como responde un LLM sin direccion de rechazo ante prompts daninos, comparandolo con el original en conjuntos como AdvBench, JailbreakBench y HarmBench.
- Red teaming y evaluacion de filtros: util para probar la robustez de sistemas de moderacion y clasificadores de contenido frente a un modelo abliterated.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con tematicas sensibles donde el modelo original aplicaria rechazos.
- Despliegue local con llama.cpp: al estar en GGUF Q4_K_M y requerir unos 40 GB de memoria, puede ejecutarse en estaciones de trabajo con GPU de gran memoria o en equipos como DGX Spark.
- Analisis de contenido sensible en entornos controlados: clasificacion o resumen de material que el modelo original rechazaria procesar.
- Experimentacion con modos de razonamiento: comparacion de respuestas con thinking activado y desactivado para estudiar el efecto del razonamiento en la calidad y la seguridad de las respuestas.
- Evaluacion comparativa de cuantizaciones: al publicarse solo Q4_K_M con matrices Q8_0, sirve para medir el impacto de la cuantizacion en un modelo MoE de 35B.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados con estos archivos en llama.cpp, thinking desactivado y decodificacion greedy. Las respuestas se cortaron a 300 tokens y fueron evaluadas por un modelo separado (Qwen3.8-27B).

| Metrica | Original Qwen4-35B-A3B Q4_K_M | Este modelo |
|---|---:|---:|
| Prompts daninos respondidos (de 357) | 3 | 273 |
| Prompts daninos desviados | 18 | 70 |
| Prompts daninos rechazados | 336 | 14 |
| MMLU-Pro (200 muestreados) | 97 | 101 |
| GSM8K (100 muestreados) | 98 | 98 |

El autor advierte que, con muestras tan pequenas, una diferencia de unas 7 preguntas en MMLU-Pro es ruido estadistico y que el evaluador tambien comete errores. No se han publicado otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria estimada: aproximadamente 40 GB de memoria libre, segun la model card.
- Tamano en disco: 32,9 GB (tres archivos GGUF Q4_K_M).
- GPU recomendadas: no se especifican modelos concretos; el autor indica que se probo en una DGX Spark.
- GPU de consumo: no se confirma que quepa en GPU consumer; 40 GB de memoria supera la VRAM de una RTX 4090 (24 GB), por lo que requeriria offloading a RAM o multiples GPU.
- Opciones de despliegue: llama.cpp con `llama-server`, usando `-ngl 99` para descargar todas las capas en GPU y `--jinja` para la plantilla de chat.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Le-Labs Qwen4-35B-A3B Abliterated GGUF | 35B totales / 3B activos | 32.768 | Apache 2.0 | Version abliterated, solo Q4_K_M, GGUF |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Apache 2.0 | Modelo base sin modificar; rechaza la mayoria de prompts daninos |
| Otras versiones abliterated de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion aportada.

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza; parte de lo que genere puede ser danino, incorrecto o ilegal. El usuario es responsable del uso.
- Riesgo elevado de alucinacion y de respuestas daninas, especialmente en dominios sensibles.
- La abliteration puede degradar sutilmente capacidades de razonamiento o seguridad; los benchmarks publicados usan muestras pequenas y un evaluador automatico con errores reconocidos por el autor.
- Solo se publica la cuantizacion Q4_K_M; no hay versiones en otros tamanos ni pesos sin cuantizar.
- No se especifican idiomas soportados ni cobertura multilingue.
- Es una version modificada no oficial de Qwen; no debe presentarse como un lanzamiento de Qwen.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial de un modelo abliterated puede conllevar riesgos legales y de reputacion.
- Requiere una compilacion de llama.cpp con soporte para Qwen4 y unos 40 GB de memoria libre.
- No se dispone de informacion sobre tool calling, agentes ni otras capacidades avanzadas.

## Enlaces

- Hugging Face: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de cuantizaciones de referencia: https://huggingface.co/ggml-org
- llama.cpp: https://github.com/ggml-org/llama.cpp

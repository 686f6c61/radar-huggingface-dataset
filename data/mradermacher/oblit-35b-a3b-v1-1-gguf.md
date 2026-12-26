# mradermacher/Oblit-35B-A3B-v1.1-GGUF

## Resumen

Oblit-35B-A3B-v1.1-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Oblit-35B-A3B-v1.1, publicada por el usuario mradermacher a partir de los pesos originales de oblitai. El modelo base es una variante derivada de Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) y soporte para multi-token prediction (MTP). Sus etiquetas indican que se trata de una version "abliterated" y "decensored", es decir, con las capas de rechazo eliminadas o debilitadas respecto al modelo original.

El modelo activa aproximadamente 3.000 millones de parametros por token sobre un total de mas de 55.000 millones segun los metadatos del Hub, lo que lo situa en una franja de inferencia eficiente con huella de memoria correspondiente a su tamano total. El repositorio ofrece cuantizaciones estaticas desde Q2_K hasta Q8_0, ademas de ficheros mmproj para uso multimodal, y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que permite desplegar localmente un modelo de gran tamano con arquitectura MoE y funcionamiento "uncensored" sobre hardware de consumo mediante llama.cpp, Ollama u otros runtimes compatibles con GGUF. Es un modelo orientado a conversacion en ingles, con cerca de 3.200 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y multi-token prediction (MTP) |
| Parametros totales | 55.518.065.792 (metadatos del Hub; nombre comercial 35B) |
| Parametros activos | no disponible (el nombre indica A3B, sin dato oficial en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; variantes imatrix en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; ficheros mmproj (Q8_0 y f16) para multimodal |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer con mezcla de expertos, etiquetada como qwen4 y moe en el Hub. Los parametros totales ascienden a 55.518.065.792, mientras que la nomenclatura "A3B" indica que unos 3.000 millones se activan por token, aunque este extremo no se confirma en los datos disponibles. Incluye soporte de multi-token prediction (MTP), etiqueta presente tanto en el modelo como en la model card, y dispone de ficheros mmproj, lo que sugiere capacidades multimodales.

Las etiquetas "abliterated", "uncensored", "decensored" y "heretic" indican que el modelo ha sido modificado para eliminar o debilitar los mecanismos de rechazo del modelo parental. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. Las cuantizaciones ofrecidas son estaticas (heredadas del proceso de conversion desde Hugging Face), y existe un repositorio independiente de cuantizaciones con weighted/imatrix.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational), con fine-tuning orientado a dialogos.
- Razonamiento y resolucion de problemas de forma generalista, derivado de Qwen4-35B-A3B.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16), normalmente asociados a entrada de imagen.
- Multi-token prediction (MTP), orientado a acelerar la generacion.
- Soporte de inferencia en runtime local via GGUF (llama.cpp, Ollama y compatibles).
- Comportamiento "uncensored": mayor propension a responder a peticiones que el modelo parental rechazaria.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible figura en el Hub.
- Sin datos sobre tool calling, function calling, uso de agentes ni cadena de pensamiento (etiquetas think).

## Casos de uso

- Inferencia local en estaciones de trabajo: cuantizaciones Q4_K_S o Q4_K_M de 34,8-36,1 GB les permiten ejecutarse en GPUs de 48 GB o en configuraciones con RAM del sistema, sirviendo como asistente general personal o de desarrollo sin conexion.
- Entornos de investigacion sobre seguridad y alineacion: el caracter abliterated permite estudiar respuestas del modelo cuando se eliminan las capas de rechazo, comparandolas con el modelo parental Qwen4-35B-A3B.
- Generacion de ficcion y contenido creativo sin filtros: el modelo responde a peticiones que otros modelos censuran, util para guiones, narrativa o prototipado creativo.
- Evaluacion de cuantizaciones: el repositorio aporta 11 tipos de cuantizacion para medir el equilibrio entre tasa de bits, calidad (via perplejidad) y latencia en un mismo modelo.
- Asistentes conversacionales en ingles: el pipeline conversational y el idioma en lo hacen adecuado para chatbots en ingles desplegados en local o en entornos de empresa con requisitos de privacidad.
- Prototipado multimodal: los ficheros mmproj permiten probar entradas de imagen junto al texto cuando el runtime empleado (llama.cpp) lo soporta, util para experimentos de captura de documentos o descripcion de imagenes.
- Despliegue en entornos de pruebas sin censura: validacion de pipelines que necesiten un modelo que no bloquee determinadas consultas, manteniendo el control del hardware y de los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 25,3 GB (Q2_K) y 59,5 GB (Q8_0) solo para los pesos; sumar margen para el contexto y la cache KV. Las cuantizaciones recomendadas por el autor (Q4_K_S y Q4_K_M) ocupan 34,8 y 36,1 GB respectivamente.
- GPU recomendadas: GPUs de 48 GB o mas para cuantizaciones Q4-Q5 en una sola tarjeta; H100 80 GB y A100 80 GB para Q6_K y Q8_0. En GPUs de 24 GB es inviable cargar un Q4 completo en VRAM, aunque cabe en configuraciones hibridas GPU+CPU.
- Cableado en consumer GPU: no cabe integramente en GPUs de consumo de 24 GB (RTX 4090, 3090) salvo con cuantizaciones muy agresivas (Q2_K de 25,3 GB) y no deja espacio para el contexto; es necesario usar offloading a RAM.
- Opciones de despliegue: llama.cpp (motor de referencia para GGUF), Ollama, LM Studio, text-generation-webui, KoboldCpp y cualquier runtime compatible con GGUF. Los ficheros mmproj solo se usan en runtimes que soportan multimodal.
- Latencia y throughput: no disponibles en la informacion proporcionada. La arquitectura MoE con activacion parcial sugiere un rendimiento por token mas cercano a un modelo de 3B activos que a uno de 35B, aunque no se aportan cifras oficiales.
- Existen multitud de cuantizaciones: los ficheros Q8_0 pueden dividirse en partes para descarga, como ocurre en piezas multi-parte de modelos grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| Oblit-35B-A3B-v1.1-GGUF | 55.518.065.792 totales (nombre 35B) | no disponible | Apache 2.0 | GGUF en Hub (mradermacher), cuantizaciones imatrix en repo aparte | Abliterated/uncensored, MTP, mmproj |
| Qwen4-35B-A3B | 35B (nombre) | no disponible | Apache 2.0 | Pesos oficiales en Hugging Face | Modelo parental; version con censura |
| LLaMA 3.1 70B (GGUF) | 70B | 128k | Licencia comunitaria de Meta | GGUF comunitario | No MoE; requiere mas VRAM |
| Mixtral 8x7B (GGUF) | 46,7B totales / 12,9B activos | 32k | Apache 2.0 | GGUF comunitario | MoE de generacion anterior |

Los datos de contexto y de parametros activos de ObliT no estan disponibles en la informacion; las cifras de los modelos comparados deben verificarse contra sus respectivas fichas.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de los mecanismos de rechazo aumenta el riesgo de generar contenido sensible, ilegal o danino, y puede degradar el rendimiento general en tareas de seguridad y moderacion.
- Riesgo de alucinacion: como modelo generativo en conversacion, puede fabricar hechos, citas y referencias; no hay datos de benchmarks que cuantifiquen este riesgo.
- Idioma: soporte declarado solo en ingles; el rendimiento en castellano no esta evaluado y puede ser deficiente.
- Contexto: la longitud maxima de contexto no esta documentada; no conviene asumir ventanas largas sin verificar la configuracion del runtime.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base desciende de Qwen4 y el enlace de licencia apunta al fichero LICENSE de Qwen/Qwen4-35B-A3B; revisar las condiciones de la licencia Qwen antes de un despliegue comercial.
- Requisitos muy elevados: el modelo completo necesita, como minimo, 25,3 GB (Q2_K) y recomendablemente 35-40 GB para cuantizaciones de calidad aceptable; no es apto para GPU consumer de 24 GB.
- Calidad de cuantizaciones: Q2_K y Q3_K_M estan marcados por el autor como de calidad inferior; para uso serio conviene Q4_K_M o superior.
- Datos incompletos: no hay model card tecnica del modelo base en la informacion, ni datos de entrenamiento, benchmarks ni longitud de contexto.
- Cuantizacion: al ser una cuantizacion de terceros, la calidad depende del proceso de conversion y puede divergir del modelo original en casos extremos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Oblit-35B-A3B-v1.1-GGUF
- Modelo base: https://huggingface.co/oblitai/Oblit-35B-A3B-v1.1
- Modelo parental (Qwen4-35B-A3B) y licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Oblit-35B-A3B-v1.1-i1-GGUF
- Visor y lista de descargas: https://hf.tst.eu/model#Oblit-35B-A3B-v1.1-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Sitio del autor (nethype): https://www.nethype.de/

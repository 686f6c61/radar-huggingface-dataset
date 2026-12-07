# kunthawat/swift-qwen3.8-27b-mixed-iq3-gguf

## Resumen

Swift Qwen3.8-27B Mixed IQ3 MTP GGUF es una cuantizacion GGUF personalizada del fine-tune Swift-Qwen3.8-27B, desarrollado por UkisAI sobre la base de Qwen. El autor de esta publicacion, kunthawat, ha realizado la conversion y una cuantizacion mixta por tensor del checkpoint BF16 original, manteniendo los pesos MTP (multi-token prediction) nativos y un codificador de vision F16 independiente. El objetivo declarado es el despliegue de un asistente local y agente sobre una unica GPU RTX 5060 Ti de 16 GB mediante llama.cpp y un cliente compatible con OpenAI.

La relevancia del modelo reside en su perfil de memoria: los dos ficheros GGUF suman 11,048 GiB en disco, lo que permite ejecutar un modelo de clase 27B con vision, razonamiento y contexto de hasta 110.000 tokens en hardware de consumo. La cuantizacion mixta asigna tipos distintos a cada tensor (desde F32 e IQ4_XS hasta IQ1_M) siguiendo el esquema UD-IQ3_XXS publicado por Unsloth, con 866 tensores en total.

El fine-tune Swift, heredado del checkpoint base, penaliza los tokens marcadores de razonamiento para producir cadenas de pensamiento mas cortas, lo que reduce el coste de inferencia en tareas de agente. Esta publicacion no introduce un nuevo fine-tune: solo aporta la conversion y la asignacion de cuantizacion, ademas de una plantilla de chat propia (Qwen-Sharp v22.5.0) y un perfil de ejecucion documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion, vision encoder y cabezas MTP (multi-token prediction); clase Qwen3 |
| Parametros totales | Clase 27B (el campo safetensors del repo indica 460.730.096, correspondiente al proyector de vision, no al modelo de lenguaje) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 110.000 tokens en el perfil del autor; 100.000 usados en el benchmark GPQA |
| Tipos de cuantizacion | Mixta por tensor: F32 (360), Q8_0 (98), IQ3_S (106), IQ3_XXS (120), IQ4_XS (45), IQ2_S (35), IQ2_XXS (24), IQ2_XS (12), Q4_K (26), Q6_K (6), Q5_K (7), Q3_K (6), Q2_K (10), IQ1_S (8), IQ1_M (3); 866 tensores en total |
| Idiomas soportados | No disponible |
| Licencia | swift-open-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp); fichero principal de 10,934.860.032 bytes y proyector de vision F16 de 927.606.976 bytes |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint Qwen de clase 27B sobre el que UkisAI aplico un fine-tune (Swift) que penaliza los tokens marcadores de razonamiento para acortar las cadenas de pensamiento. El checkpoint resultante se fusiono y se publico en BF16; esta version es una conversion directa de ese BF16, no una recuantizacion de un GGUF IQ3 previo. La cuantizacion se realizo con una matriz de importancia publicada por Unsloth, aunque los pesos de Unsloth no se fusionaron en Swift. La asignacion de tipos por tensor se modelo sobre el layout UD-IQ3_XXS de Unsloth y se verifico contra la referencia sin discrepancias de nombre, forma o tipo.

La arquitectura incluye 15 tensores MTP heredados del checkpoint Swift, que permiten decodificacion especulativa con un borrador interno; el autor reporta una tasa de aceptacion media del 75,02% con longitud de borrador 2. El componente de vision es el encoder y proyector oficial de Swift, sin modificar, servido como fichero `mmproj` F16 separado. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (etiquetas think), con presupuesto de razonamiento ajustable en tiempo de ejecucion.
- Razonamiento cientifico y de opcion multiple: evaluado en GPQA Diamond con cinco semillas.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de vision F16 incluido.
- Decodificacion especulativa nativa mediante cabezas MTP, con aceptacion media del 75,02% en el benchmark del autor.
- Conversacion multi-turno con contexto largo (hasta 110.000 tokens en el perfil documentado).
- Compatibilidad con clientes OpenAI-compatible (el autor cita Hermes) y con llama.cpp.
- Plantilla de chat propia (Qwen-Sharp v22.5.0) con comportamiento configurable de preservacion del razonamiento historico (`preserve_thinking`).
- Soporte de tool calling y agentes: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente personal local en una RTX 5060 Ti de 16 GB: el perfil del autor (contexto de 110.000 tokens, una ranura de generacion, caches KV Q4_0 y MTP) esta disenado para uso diario continuado en una sola GPU de consumo.
- Trabajo de agente con contexto largo: la ventana de 110.000 tokens permite mantener historiales extensos de herramientas y documentos sin truncar, adecuado para tareas multi-paso con seguimiento de estado.
- Asistencia visual: el proyector F16 permite describir imagenes, interpretar capturas de pantalla o revisar disenos, casos que el autor cita como uso personal en marketing y desarrollo web.
- Razonamiento cientifico y educativo: con un 70,20% de precision flexible en GPQA Diamond, es util para resolver preguntas de nivel posgrado con verificacion humana posterior.
- Generacion de codigo asistida en local: el contexto largo y la velocidad de 49,87 tokens/s permiten iterar sobre ficheros y repositorios medianos sin salir del equipo.
- Prototipado de pipelines con API compatible con OpenAI: al integrarse en llama.cpp con cliente OpenAI-compatible, sirve para probar flujos de agente antes de migrar a infraestructura mayor.
- Evaluacion de cuantizaciones: el repositorio incluye resultados por semilla y sumas SHA256, lo que lo hace util como referencia reproducible para comparar perfiles de cuantizacion mixta.

## Benchmarks y rendimiento

Evaluacion del propio GGUF en GPQA Diamond (198 preguntas, 5 semillas, 990 intentos) sobre una RTX 5060 Ti de 16 GB, septiembre de 2026:

| Semilla | Correctas flexibles | Precision flexible | Correctas estrictas | Precision estricta |
|---|---:|---:|---:|---:|
| 0 | 145/198 | 73,23% | 31/198 | 15,66% |
| 1 | 139/198 | 70,20% | 38/198 | 19,19% |
| 2 | 131/198 | 66,16% | 30/198 | 15,15% |
| 3 | 138/198 | 69,70% | 35/198 | 17,68% |
| 4 | 142/198 | 71,72% | 28/198 | 14,14% |
| **Agregado** | **695/990** | **70,20%** | **162/990** | **16,36%** |

| Metrica de despliegue | Resultado (5 semillas) |
|---|---:|
| Velocidad media de generacion | 49,87 tokens/s |
| Velocidad media de procesamiento de prompt | 415,20 tokens/s |
| Tokens de razonamiento medios por pregunta | 3.660,56 |
| Tiempo medio por peticion | 85,49 s |
| Aceptacion media de MTP | 75,02% |
| Pico observado de memoria GPU | 13.759 MiB / 13,44 GiB |

Configuracion del benchmark: llama.cpp 0.4.1-dev build 11026 (commit `b49650adb`), contexto 100.000, limite de salida 16.384, razonamiento en modo auto con presupuesto 12.288 y razonamiento preservado, longitud de borrador MTP 2, KV Q4_0 principal y de borrador, batch 512 / ubatch 256. La gran diferencia entre filtro flexible y estricto refleja sensibilidad al formato de respuesta; el autor advierte que no debe ocultarse reportando solo la mejor semilla. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los dos GGUF ocupan 11,048 GiB en disco; el pico medido en el benchmark de texto fue de 13,44 GiB con contexto de 100.000 tokens. La cache KV, la vision, la ejecucion del borrador y los buffers de trabajo anaden memoria adicional.
- GPU objetivo declarada: una RTX 5060 Ti de 16 GB, que es el hardware en el que se midieron todos los resultados.
- Cabe en GPU de consumo de 16 GB con el perfil del autor; con contextos menores o caches KV mas agresivas podria caber en GPUs de 12 GB, aunque no esta verificado en la informacion disponible.
- Opciones de despliegue: llama.cpp (version usada en el benchmark) con cliente compatible con OpenAI; se incluye un lanzador opcional para Windows (`Run-Swift-Mixed-IQ3.ps1`). No se mencionan vLLM, TGI ni Ollama.
- Rendimiento medido: 49,87 tokens/s de generacion y 415,20 tokens/s de procesamiento de prompt en la RTX 5060 Ti con la configuracion indicada.
- La barra lateral automatica de Hugging Face muestra "0.5B / clip" para este repositorio; corresponde al proyector de vision, no al modelo de lenguaje. Debe seleccionarse el fichero principal por su nombre completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Swift Qwen3.8-27B Mixed IQ3 MTP (esta ficha) | Clase 27B | Hasta 110.000 | Mixta IQ3 por tensor, 11,048 GiB | swift-open-license-1.0 | 1x RTX 5060 Ti 16 GB |
| Swift-Qwen3.8-27b (base, BF16) | Clase 27B | No disponible | BF16 | No disponible | Multi-GPU |
| Modelos Qwen3 de clase 27B en GGUF estandar | Clase 27B | No disponible | IQ3_XXS uniforme | Segun modelo Qwen de origen | GPU de 16-24 GB |

No se dispone de resultados de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- La precision estricta en GPQA Diamond es muy baja (16,36% agregado) frente a la flexible (70,20%): el modelo es sensible al formato de respuesta y requiere extraccion robusta en produccion.
- El benchmark se realizo con una unica configuracion de llama.cpp y una sola GPU; los valores de velocidad y memoria no son garantia para otras cargas, prompts largos, imagenes u otros procesos en la GPU.
- El fine-tune Swift acorta el razonamiento penalizando marcadores; esto puede reducir la profundidad de analisis en tareas que requieran cadenas de pensamiento largas.
- La licencia swift-open-license-1.0 esta etiquetada como "other"; deben revisarse sus terminos antes de cualquier uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo.
- El repositorio muestra un recuento de parametros en safetensors (460.730.096) que corresponde al proyector de vision, lo que puede inducir a error al seleccionar el fichero de descarga.
- El modelo base es un fine-tune de terceros sobre Qwen; la calidad final depende del checkpoint Swift original, no verificado de forma independiente en esta ficha.
- La plantilla de chat es parte del perfil de servicio: cambiar `preserve_thinking` o los ajustes de muestreo altera los resultados y rompe la comparabilidad con los benchmarks publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kunthawat/swift-qwen3.8-27b-mixed-iq3-gguf
- Modelo base (fine-tune Swift): https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Layout de cuantizacion de referencia (Unsloth UD-IQ3_XXS): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada

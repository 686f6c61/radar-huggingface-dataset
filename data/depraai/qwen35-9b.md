# DepraAI/qwen35-9b

## Resumen

DepraAI/qwen35-9b es un espejo (mirror) del modelo Qwen3.5-9B en formato GGUF, publicado por el usuario DepraAI para que la aplicacion BekAI pueda descargarlo. No se trata de un modelo entrenado por este autor: el repositorio contiene una copia byte a byte del fichero `Qwen3.5-9B-Q4_K_M.gguf` procedente de unsloth/Qwen3.5-9B-GGUF, con los mismos hashes SHA256 que el original.

El modelo subyacente es Qwen3.5-9B, con 8.953.803.264 parametros segun los metadatos del Hub, cuantizado en Q4_K_M (5,68 GB) y con licencia Apache 2.0. La relevancia de este repositorio es acotada: sirve como punto de descarga alternativo o espejo para un cliente concreto, no como fuente canonica de documentacion tecnica del modelo.

La informacion disponible sobre arquitectura, entrenamiento, capacidades y benchmarks es muy limitada, ya que la model card del espejo solo documenta la procedencia y las comprobaciones de integridad del fichero. Para evaluar el modelo en profundidad debe consultarse el repositorio original de unsloth y la documentacion oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B; detalles no incluidos en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo en la documentacion proporcionada. Por el identificador y el origen del fichero (unsloth/Qwen3.5-9B-GGUF) se trata de un modelo de la familia Qwen3.5 de 9B parametros, pero no se detallan en la informacion disponible ni el tipo de transformer, ni si emplea mezcla de expertos, ni innovaciones como atencion lineal o decodificacion especulativa.

Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO). La model card del espejo unicamente indica que los ficheros no han sido modificados respecto al original y que los SHA256 coinciden, lo que se ha verificado para el fichero Q4_K_M con hash `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8` y tamano de 5.680.522.464 bytes.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del Hub indica uso orientado a dialogo.
- Cuantizacion GGUF: compatible con motores de inferencia que consumen este formato (llama.cpp, Ollama, LM Studio, entre otros).
- Imatrix: la etiqueta `imatrix` sugiere que la cuantizacion se ha generado con matrices de importancia, lo que suele mejorar la calidad respecto a cuantizaciones sin calibracion.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el repositorio es apto para despliegue mediante los endpoints gestionados del Hub.
- Razonamiento, codigo, matematicas, tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: el fichero GGUF Q4_K_M de 5,68 GB puede cargarse en llama.cpp u Ollama para prototipos de asistente conversacional sin depender de la nube.
- Integracion en la aplicacion BekAI: el proposito declarado del repositorio es servir como fuente de descarga para ese cliente, por lo que el caso de uso principal es el aprovisionamiento de modelos dentro de esa aplicacion.
- Espejo de disponibilidad: si el repositorio original unsloth/Qwen3.5-9B-GGUF no estuviera accesible, este espejo permite recuperar el mismo fichero verificando el SHA256 documentado.
- Evaluacion rapida de modelos de ~9B en formato cuantizado: util para comparar calidad y latencia frente a otros GGUF de tamano similar antes de comprometerse con un despliegue mayor.
- Inferencia en entornos sin GPU dedicada: al ser GGUF Q4_K_M, puede ejecutarse en CPU con llama.cpp para tareas de generacion de texto de baja concurrencia.
- Servicio de chat interno con endpoints compatibles: la etiqueta `endpoints_compatible` permite desplegarlo mediante la infraestructura de endpoints del Hub para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB con la cuantizacion Q4_K_M de 5,68 GB, incluyendo overhead de contexto y cache KV (estimacion orientativa; no confirmada en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPU de consumo con 8 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en principio en tarjetas con 8 GB o mas de VRAM, aunque no se ha verificado en la documentacion disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y endpoints compatibles del Hub (segun las etiquetas del repositorio). vLLM y TGI no estan confirmados para este fichero GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DepraAI/qwen35-9b (este repo) | 8,95 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Espejo de unsloth/Qwen3.5-9B-GGUF |
| unsloth/Qwen3.5-9B-GGUF | 8,95 B | no disponible | Apache 2.0 | GGUF (varias cuantizaciones) | Fuente original del fichero |
| Otros modelos Qwen3.5 de 9B | 8,95 B | no disponible | Apache 2.0 | safetensors / GGUF | Repositorios oficiales de Qwen; no verificados en la informacion disponible |

La comparativa se limita a la relacion espejo-original, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio espejo: no es la fuente canonica; la documentacion tecnica y las actualizaciones deben consultarse en unsloth/Qwen3.5-9B-GGUF o en los repositorios oficiales de Qwen.
- Sin datos de benchmarks ni de evaluacion de calidad en la informacion disponible, por lo que no es posible valorar su rendimiento frente a alternativas.
- Sin informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados; deben asumirse los riesgos habituales de un modelo de lenguaje de 9B.
- Solo se publica una cuantizacion (Q4_K_M); no hay versiones en safetensors ni cuantizaciones de mayor o menor precision en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los terminos del proyecto Qwen y verificar la licencia del modelo base en su fuente original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- La model card esta redactada en turco y no documenta el comportamiento del modelo, solo la integridad de los ficheros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DepraAI/qwen35-9b
- Fuente original del fichero GGUF: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Fichero concreto en el origen: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/blob/3885219b6810b007914f3a7950a8d1b469d598a5/Qwen3.5-9B-Q4_K_M.gguf

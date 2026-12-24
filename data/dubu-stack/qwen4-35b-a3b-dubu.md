# dubu-stack/Qwen4-35B-A3B-DUBU

## Resumen

Qwen4-35B-A3B-DUBU es una version cuantizada en formato nativo `.dubu` del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario dubu-stack el 19 de diciembre de 2026. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun se deduce de la nomenclatura `35B-A3B`. La cuantizacion esta orientada a perfiles de memoria concretos: 20 GB y 42 GB, con tamanos de descarga de 40,66 GB y 59,08 GB respectivamente.

El modelo no introduce innovaciones de arquitectura propias: es una conversion del checkpoint upstream de Qwen fijado en la revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`, empaquetado para el runtime Dubu. Su relevancia radica en que permite ejecutar un modelo MoE de 35B con ventana de contexto de 32.768 tokens en hardware con VRAM limitada, gracias a la activacion de solo 3B parametros por token y al offloading de la tabla de embeddings a SSD activado por defecto (`ssd.offload=on`).

La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial y redistribucion manteniendo los avisos de atribucion y modificacion. El repositorio ocupa 99,7 GB en total, incluyendo ambos perfiles de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun nomenclatura del modelo base |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones), segun nomenclatura `A3B` |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo `--ctx 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Dos perfiles nativos `.dubu`: `20gb` (objetivo de memoria 20 GB, descarga 40,66 GB) y `42gb` (objetivo 42 GB, descarga 59,08 GB) |
| Idiomas soportados | No disponibles (no declarados en la model card ni en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.dubu` (formato nativo del runtime Dubu); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen4-35B-A3B: un transformer con capas de mezcla de expertos (MoE) en las que cada token activa aproximadamente 3.000 millones de parametros de un total de 35.000 millones. Esta relacion de activacion (aproximadamente el 8,6 % de los parametros) es lo que hace viable la inferencia en perfiles de memoria de 20 GB y 42 GB, frente a lo que requeriria un modelo denso del mismo tamano. El runtime Dubu guarda la tabla de embeddings en SSD por defecto, lo que reduce la huella en memoria a costa de latencia en el acceso a embeddings.

No se dispone de informacion sobre el entrenamiento del modelo base en la documentacion proporcionada: numero de tokens, composicion del corpus, uso de RLHF o DPO, o innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.) no aparecen en la model card ni en los resultados de busqueda. La unica informacion de procedencia es que los pesos se cuantizaron contra la revision `b6299df6` de Dubu y el checkpoint upstream fijado en el commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`. La conversión no anade capas ni modifica la topologia del modelo, solo reempaqueta los pesos en el formato `.dubu`.

## Capacidades

- Generacion de texto autoregresiva en la ventana configurada de 32.768 tokens.
- Razonamiento y generacion de codigo por herencia del modelo base Qwen4 (capacidades detalladas del base no documentadas en la card).
- Completado de codigo mediante el endpoint `/v1/completions` en crudo. La model card advierte explicitamente que el modelo puede anteponer comentarios o cabeceras antes del cuerpo de la funcion, por lo que hay que revisar el inicio de la respuesta antes de insertar el codigo en un fichero.
- Compatibilidad con la API estilo OpenAI del runtime Dubu (`/v1/completions`), lo que habilita integracion con clientes que hablen ese protocolo.
- Gestion de contexto de 32.768 tokens con cache KV en dtype `q8` (configuracion de ejemplo `--kv-dtype q8`).
- Soporte de tool calling, agentes, vision o audio: no documentado en la informacion disponible.

## Casos de uso

- **Autocompletado de codigo en editor local**: el perfil de 20 GB permite ejecutar el modelo en una maquina con SSD rapido y VRAM moderada, sirviendo `/v1/completions` a un plugin de editor. Apropiado por la ventana de 32K tokens, que cubre el contexto de un fichero completo y ficheros vecinos; requiere cachear la respuesta para evitar que el modelo anteponga cabeceras antes del cuerpo de la funcion.
- **Asistente de codigo en CI/CD**: el modelo puede invocarse desde un job que llame al endpoint local para generar pruebas unitarias o resumenes de diff. La licencia Apache 2.0 permite su uso en pipelines comerciales sin restricciones adicionales.
- **Servidor de inferencia en una sola GPU de gama alta**: el perfil de 42 GB encaja en una A100 de 80 GB o en dos RTX 4090 (48 GB combinados), con ventana de 32K y KV en `q8`. Adecuado para equipos que quieren servir un MoE de 35B sin cluster.
- **Prototipado de agentes con API compatible OpenAI**: al exponer los endpoints del runtime Dubu, permite apuntar frameworks de agentes que hablen el protocolo OpenAI y sustituir el backend por un modelo local sin cambiar el codigo del cliente.
- **Procesado por lotes de documentos largos**: la ventana de 32K y la activacion de solo 3B por token hacen viable procesar articulos, contratos o logs extensos en lotes sobre una unica maquina, con menor coste por token que un modelo denso de 35B.
- **Entorno de investigacion en local**: investigadores que quieran evaluar el comportamiento de un MoE de 35B con cuantizacion agresiva sin depender de APIs externas ni de presupuesto para GPU de datacenter pueden usarlo como banco de pruebas, verificando los checksums SHA-256 publicados para ambos perfiles.
- **Redistribucion como base de un modelo ajustado**: al ser Apache 2.0, se puede continuar el fine-tuning partiendo de los pesos y redistribuir derivados, siempre que se conserven los avisos de atribucion y de modificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La etiqueta `eval-results` aparece en los metadatos de Hugging Face, pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni de ningun otro benchmark en la model card ni en los resultados de busqueda.

## Requisitos de hardware

- **Perfil `20gb`**: objetivo de memoria de 20 GB, descarga de 40,66 GB. Cabe en una RTX 4090 (24 GB), una A6000 (48 GB) o una A100 de 40 GB. Con offloading de embeddings a SSD, la VRAM util queda determinada por la cache KV (`--kv-dtype q8` a 32K añade varios GB).
- **Perfil `42gb`**: objetivo de memoria de 42 GB, descarga de 59,08 GB. Requiere una A100 de 80 GB, una H100 o dos RTX 4090 en paralelo. No cabe en una consumer GPU unica.
- **Almacenamiento**: el repositorio completo son 99,7 GB; la model card recomienda situar el fichero de modelo en un SSD. El offloading de la tabla de embeddings a SSD esta activado por defecto (`ssd.offload=on`).
- **Despliegue**: runtime `dubu` (`dubu pull` y `dubu serve`), con API compatible OpenAI. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ya que los pesos se distribuyen solo en formato `.dubu`.
- **Revisiones**: la model card fija la revision `dbf32c0ec053edcfc7b2cace23cf2ccf8a662780` para el pull, con checksums SHA-256 publicados por perfil.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No disponibles datos comparativos: la informacion proporcionada no incluye metricas del modelo ni de alternativas de la misma categoria. A titulo estructural, los perfiles comparables serian otros MoE de 30-40B con unos 3B activos cuantizados a 20-42 GB, pero no se dispone de cifras para realizar una comparativa rigurosa.

| Modelo | Parametros tot./act. | Contexto | Formato | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DUBU | 35B / 3B | 32.768 en ejemplo | `.dubu` | Apache 2.0 | No disponibles |
| Qwen4-35B-A3B (base) | 35B / 3B | No disponible | safetensors (upstream) | Apache 2.0 | No disponibles en esta ficha |
| Alternativas de 30-40B MoE | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Sesgos**: no documentados en la model card. Al heredar el modelo base, los sesgos del checkpoint upstream estan presentes, pero no se identifican riesgos concretos en la informacion disponible.
- **Alucinacion**: no hay evaluacion publicada de tasas de alucinacion. La cuantizacion agresiva a 20 GB puede degradar la calidad respecto al checkpoint upstream, y la model card no reporta el impacto de la cuantizacion.
- **Comportamiento en completado de codigo**: la propia card advierte que el modelo puede insertar comentarios o cabeceras antes del cuerpo de la funcion; hay que revisar el inicio de la respuesta antes de escribir en un fichero.
- **Idiomas**: no declarados. No se puede asumir soporte de castellano ni de idiomas distintos del que use el modelo base sin verificacion previa.
- **Formato propietario**: los pesos solo existen en `.dubu`, lo que ata el despliegue al runtime Dubu. No hay ni safetensors cuantizados ni GGUF, por lo que no se pueden usar con vLLM, llama.cpp ni Ollama sin una conversion no documentada.
- **Dependencia de SSD**: el offloading de embeddings a SSD esta activado por defecto; el rendimiento dependera de la latencia y el ancho de banda del SSD, y el tamano de almacenamiento necesario es de decenas de GB.
- **Licencia**: Apache 2.0 permite uso comercial, pero obliga a conservar avisos de atribucion y de modificacion al redistribuir los pesos o derivados.
- **Contexto nativo**: la card solo muestra ejemplos con `--ctx 32768`; no confirma que el contexto nativo del modelo sea mayor ni menor, ni el efecto del KV en `q8` sobre la calidad.
- **Madurez del repo**: 0 descargas y 0 likes, creado hace cinco dias. No hay garantia de soporte ni de reproducibilidad del runtime `b6299df6` a medio plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dubu-stack/Qwen4-35B-A3B-DUBU
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision fijada del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/LICENSE
- Checksums del repositorio: fichero `SHA256SUMS` en el repositorio de Hugging Face

Los resultados de busqueda web sobre "DuBu" corresponden a entidades sin relacion con este modelo (un jugador de Dota 2, un canal de YouTube, un sitio de KPOP, un estudio de fotos y un restaurante) y se han descartado como fuentes.

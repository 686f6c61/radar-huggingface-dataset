# dubu-stack/DeepSeek-V4.1-Flash-1214-DUBU

## Resumen

DeepSeek-V4.1-Flash-1214-DUBU es una cuantizacion nativa en formato `.dubu` del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario `dubu-stack` el 19 de diciembre de 2026. El repositorio no contiene los pesos originales en safetensors, sino artefactos preparados especificamente para el runtime Dubu, con un tamano total de 409,9 GB repartidos en particiones por rango para servicio en paralelo de tensores entre dos nodos.

La propuesta tecnica se centra en un perfil concreto, `200gb-2node`, que distribuye los pesos en dos ficheros `rank0-of-2.dubu` y `rank1-of-2.dubu` y anade una tabla FP8 independiente para los modulos Engram, con descarga desde SSD activada por defecto (`ssd.offload=on`). El despliegue se realiza con el CLI `dubu` en modo `cluster.mode=tp` con transporte `usb4-rdma` y `world_size=2`, lo que indica una orientacion a estaciones de trabajo conectadas por USB4 con memoria agregada.

La relevancia de esta publicacion es acotada pero util: permite ejecutar un modelo de la familia DeepSeek V4.1 Flash en un entorno de dos nodos con un formato de pesos pensado para inferencia en disco, algo que la model card senala explicitamente que `llama.cpp` no puede replicar porque no descarga a SSD la tabla Engram FP8 separada. El modelo no tiene descargas ni likes en el momento de la consulta y su evaluacion de benchmarks esta declarada como en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo (`--ctx 32768`) |
| Tipos de cuantizacion | Formato nativo `.dubu` (perfil `200gb-2node`); tabla Engram en FP8; KV cache cuantizada a q8 en el ejemplo de arranque |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.dubu` (particionado por rango: `rank0-of-2.dubu`, `rank1-of-2.dubu`) y tabla separada `engram.dubu` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de parametros, el volumen de tokens de entrenamiento ni las tecnicas de alineacion empleadas en el modelo base DeepSeek-V4.1-Flash-1214. La model card de esta publicacion no describe esos aspectos y se limita a documentar el proceso de cuantizacion y el procedimiento de servicio.

El unico detalle tecnico explicito es la presencia de modulos denominados Engram con una tabla FP8 independiente del resto de pesos, que el runtime Dubu puede descargar a SSD (`ssd.offload=on` por defecto). El reparto se hace en paralelismo tensorial con dos rangos (`cluster.mode=tp`, `cluster.world_size=2`) y comunicacion mediante `usb4-rdma`. El arranque de ejemplo activa el modo razonamiento (`--reasoning`) y cuantiza la cache KV a 8 bits (`--kv-dtype q8`). El repositorio incluye `manifest.json`, `SHA256SUMS` y `benchmarks.json` como artefactos de verificacion.

## Capacidades

- Generacion de texto y modo razonamiento: la bandera `--reasoning` del CLI Dubu habilita el modo de razonamiento extendido del modelo.
- Tratamiento de contexto largo moderado: la configuracion documentada usa 32.768 tokens de ventana, con cache KV cuantizada a 8 bits para reducir memoria.
- Inferencia distribuida en dos nodos: soporte de paralelismo tensorial con `rank0`/`rank1` y bootstrap de red entre maquinas.
- Descarga en disco de componentes: la tabla Engram FP8 puede residir en SSD en lugar de en memoria.
- Capacidades adicionales (codigo, matematicas, vision, tool calling, agentes, multilingue): no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de un modelo de gran tamano en dos estaciones de trabajo: el perfil `200gb-2node` reparte los pesos entre dos nodos conectados por USB4 y permite servir el modelo sin recurrir a infraestructura de centro de datos.
- Prototipado con contexto de 32.768 tokens: util para tareas de analisis de documentos o conversaciones largas en un entorno de desarrollo controlado.
- Evaluacion de cuantizacion: el repositorio publica checksums y un `benchmarks.json`, lo que permite auditar la integridad de los pesos y comparar el rendimiento del formato `.dubu` frente a alternativas.
- Experimentacion con descarga a disco de tablas de embeddings: la tabla Engram FP8 offload permite estudiar el compromiso entre latencia y memoria en modelos de gran tamano.
- Uso en modo razonamiento para tareas de analisis: la flag `--reasoning` esta pensada para tareas que se benefician de cadena de pensamiento, aunque no se detalla el rendimiento resultante.
- Despliegue de investigacion en entornos aislados: al publicarse bajo licencia MIT, puede integrarse sin restricciones comerciales en prototipos internos, siempre que se respete la atribucion correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara que la evaluacion unificada de seis tareas con `lm-eval` sobre el commit `c47a49e` de `dubu`, con razonamiento activado, esta "en progreso" y se publicara cuando termine. Tambien se indica que no existe una linea base equivalente en `llama.cpp` de dos nodos porque esa herramienta no descarga a SSD la tabla Engram FP8.

## Requisitos de hardware

- VRAM estimada: no disponible con exactitud; el perfil se denomina `200gb-2node` y el repositorio ocupa 409,9 GB, por lo que el conjunto de pesos supera ampliamente la memoria de una GPU de consumo.
- GPU recomendadas: no disponibles; la arquitectura de despliegue documentada es de dos nodos con paralelismo tensorial y transporte `usb4-rdma`, sin mencionarse modelos concretos de GPU.
- GPU de consumo: no hay evidencia en la informacion proporcionada de que el modelo quepa en una GPU consumer; el reparto en dos nodos y la descarga a SSD de la tabla Engram apuntan a un perfil de memoria muy superior.
- Opciones de despliegue: el unico runtime documentado es `dubu` (comandos `dubu pull` y `dubu serve`/`cluster worker`). La model card indica explicitamente que `llama.cpp` no sirve como alternativa equivalente por no soportar la descarga a SSD de la tabla Engram FP8. No se mencionan vLLM, TGI, Ollama ni otras.
- Latencia y throughput: no disponibles; el repositorio incluye `benchmarks.json` pero no se han publicado los datos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| dubu-stack/DeepSeek-V4.1-Flash-1214-DUBU | no disponible | 32.768 en la configuracion de ejemplo | `.dubu`, dos particiones por rango | MIT | Cuantizacion nativa para runtime Dubu en dos nodos |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva (relacion `quantized`) |
| Ejecucion en `llama.cpp` del mismo modelo base | no disponible | no disponible | GGUF | no disponible | Descartada por el autor al no soportar offload SSD de la tabla Engram FP8 |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime Dubu: los pesos no estan en safetensors ni GGUF, por lo que no son utilizables en vLLM, llama.cpp, TGI ni Ollama sin una conversion adicional de la que no hay documentacion.
- Requisitos de red y topologia: el arranque exige dos nodos con `usb4-rdma` y un bootstrap `<HEAD_IP>:42100`; no se documenta soporte para otros transportes.
- Contexto limitado a 32.768 tokens en el ejemplo, muy inferior a las ventanas de cientos de miles de tokens habituales en modelos de frontera.
- Sin evaluacion publicada: la model card indica que los benchmarks con `lm-eval` estan en curso, por lo que no existe evidencia de calidad frente al modelo base.
- Sin version de comparacion en `llama.cpp`: el autor senala que no hay linea base equivalente, lo que dificulta cuantificar la perdida por cuantizacion.
- Sesgos y alucinaciones: no se documenta nada en la model card; al ser una cuantizacion del modelo base, los sesgos heredados son desconocidos en esta ficha.
- Idiomas soportados: no disponibles; no se especifica cobertura multilingue.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, lo que supone un riesgo de falta de mantenimiento y de soporte de la comunidad.
- Licencia MIT: permite uso comercial y modificaciones, pero sin garantia; conviene verificar tambien la licencia del modelo base antes de cualquier uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dubu-stack/DeepSeek-V4.1-Flash-1214-DUBU
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214

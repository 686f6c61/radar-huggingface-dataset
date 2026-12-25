# dubu-stack/Hy4.1-flash-DUBU

## Resumen

Hy4.1-flash-DUBU es una redistribucion cuantizada en formato nativo `.dubu` del modelo ascendente `tencent/Hy4.1-flash-INT4`, publicada por el usuario `dubu-stack` para su ejecucion en el motor de inferencia Dubu. El modelo esta pensado para despliegue en un unico nodo, con tablas Engram Q8_0 descargadas a SSD mediante el parametro `ssd.offload=auto`, activado por defecto en la version de motor `999a81e`.

Se distribuye un perfil de cuantizacion etiquetado como `84gb`, que combina los pesos del modelo con las tablas Engram en Q8_0. El repositorio ocupa 154,7 GB en total, por lo que la huella incluye tambien ficheros auxiliares, manifiestos y sumas de verificacion. Al estar derivado de un modelo ya cuantizado en INT4, el modelo hereda las limitaciones y el regimen de licencia del original de Tencent.

Su relevancia es acotada: se trata de un artefacto de distribucion para un runtime concreto (Dubu), con cero descargas y cero likes en el momento de la consulta, y sin resultados de benchmarks publicados todavia. Resulta util unicamente para usuarios de ese motor que necesiten servir el modelo en un solo nodo con offload a disco, no como una alternativa generalista de descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (valor usado en el comando de ejemplo del autor; no confirmado como maximo del modelo) |
| Tipos de cuantizacion | INT4 en el modelo ascendente; perfil `84gb` en formato `.dubu`; tablas Engram en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (`tencent-hy-1.0`, etiqueta `license: other`) |
| Formato de pesos | `.dubu` (formato nativo del motor Dubu) |

Datos adicionales del repositorio: modelo base `tencent/Hy4.1-flash-INT4`, revision `511b3709fccd1889fbc2f5abb8b957fbdbaf1872`; tamano del repo 154,7 GB; creado el 2026-12-25 y actualizado el mismo dia; pipeline no disponible.

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la documentacion proporcionada. El unico detalle tecnico explícito es la presencia de tablas Engram cuantizadas en Q8_0 que el motor Dubu puede descargar a SSD, lo que sugiere un componente de memoria o recuperacion de conocimiento externo a los pesos principales, pero el autor no describe su funcionamiento interno ni su integracion con el transformer.

Tampoco hay datos sobre el entrenamiento: numero de tokens, composicion del dataset, fases de ajuste (RLHF, DPO u otras) o innovaciones tecnicas. El modelo es una derivacion cuantizada de un artefacto INT4 ya existente, por lo que el trabajo del autor se limita a la conversion al formato `.dubu`, la generacion de las tablas Engram y la publicacion de sumas SHA256 para verificar la integridad de los ficheros.

## Capacidades

- Generacion de texto como capacidad base, inferida del comando de servicio `dubu serve` con longitud de contexto de 32768 tokens.
- Modo razonamiento activable mediante el flag `--reasoning` en el comando de ejemplo del autor.
- Soporte de cache KV cuantizada en Q8, configurable con `--kv-dtype q8`.
- Descarga automatica de tablas Engram a SSD mediante `ssd.offload=auto`, pensado para reducir la presion de memoria en el nodo.
- No hay informacion sobre soporte de tool calling, uso de agentes, capacidades multilingues, vision, audio ni otras modalidades.

## Casos de uso

- Servicio de inferencia en un unico nodo: el perfil `84gb` permite cargar pesos y tablas Engram en una maquina con espacio de disco suficiente, y el offload Q8_0 reduce el requisito de VRAM a cambio de latencia en los accesos a las tablas.
- Despliegue con contexto largo: la configuracion de ejemplo usa 32768 tokens de ventana, adecuada para tareas de resumen de documentos extensos o analisis de conversaciones largas siempre que la memoria disponible lo permita.
- Integracion en pipelines con modo razonamiento: el flag `--reasoning` habilita el modo de razonamiento del modelo para tareas de matematicas o logica donde se requiere una cadena intermedia antes de la respuesta final.
- Evaluacion y validacion de artefactos cuantizados: los ficheros `SHA256SUMS`, `manifest.json` y `benchmarks.json` permiten verificar la integridad de los pesos y reproducir la configuracion exacta en un entorno controlado.
- Reproduccion de entornos de desarrollo con Dubu: el modelo sirve como ejemplo de uso del flujo `dubu pull` y `dubu serve`, util para equipos que quieran adoptar el motor con un modelo ya empaquetado.
- Despliegue experimental en entornos con memoria limitada: la combinacion de cuantizacion INT4 y offload a SSD permite arrancar el modelo en hardware donde no cabria una version en FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las pruebas unificadas de `lm-eval` sobre seis tareas, con razonamiento activado y la version de motor `999a81e`, estan en curso y se publicaran cuando esten completas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El perfil declarado es `84gb`, que corresponde al tamano de los pesos `.dubu` de ese perfil; con las tablas Engram en SSD y cache KV en Q8, la VRAM efectiva sera inferior a ese valor, pero el autor no la cuantifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el perfil de 84 GB y el offload a SSD apuntan a hardware de servidor o multi-GPU.
- Almacenamiento: el repositorio ocupa 154,7 GB, por lo que se necesita espacio en disco equivalente, mas el espacio adicional de las tablas Engram descargadas.
- Opciones de despliegue: exclusivamente el motor Dubu (`dubu pull` y `dubu serve`, commit `999a81e`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ni compatibilidad con GGUF o safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy4.1-flash-DUBU | no disponible | 32768 tokens (configuracion de ejemplo) | `.dubu` | Tencent Hy 1.0 | Cuantizado por `dubu-stack`, 154,7 GB, solo motor Dubu |
| tencent/Hy4.1-flash-INT4 | no disponible | no disponible | no disponible | Tencent Hy 1.0 | Modelo ascendente oficial de Tencent |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No hay datos para establecer comparacion |

No se dispone de informacion sobre modelos de la misma categoria (mismo tamano o misma tarea) para construir una comparativa cuantitativa.

## Limitaciones y advertencias

- Dependencia total del motor Dubu: los pesos en formato `.dubu` no son compatibles con vLLM, llama.cpp, TGI ni transformers sin una conversion que el autor no documenta.
- Benchmarks no publicados: no existe ninguna medicion de calidad que permita evaluar si la cuantizacion INT4 y el perfil `84gb` degradan el rendimiento respecto al modelo ascendente.
- Arquitectura y parametros desconocidos: no se puede estimar el coste de inferencia ni comparar el modelo con otras alternativas sin conocer el numero de parametros y el tipo de modelo.
- Idiomas no declarados: no hay informacion sobre que idiomas soporta ni sobre su calidad en castellano.
- Licencia con clausulas comerciales: la Tencent Hy License 1.0 incluye terminos especificos en la seccion 10 para despliegues grandes de tipo Model-as-a-Service; conviene revisarlos antes de ofrecer el modelo como servicio.
- Riesgo de alucinacion y sesgos: no documentado por el autor.
- Estado del artefacto: cero descargas y cero likes, publicado el mismo dia de la consulta; no hay evidencia de uso ni comunidad que lo valide.
- Longitud de contexto: los 32768 tokens provienen del comando de ejemplo y no de una especificacion formal del modelo; el maximo real no esta confirmado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dubu-stack/Hy4.1-flash-DUBU
- Modelo ascendente: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Ficheros de verificacion citados en el repo: `SHA256SUMS`, `manifest.json`, `benchmarks.json`
- Licencia: fichero `LICENSE` del repositorio (Tencent Hy License, Version 1.0)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.

# Chungulus/Qwen4-35B-A3B-IQ4_NL-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) desarrollado por Alibaba Qwen, publicado bajo licencia Apache 2.0. La ficha que nos ocupa no es el modelo original, sino una cuantización GGUF en formato IQ4_NL realizada por el usuario Chungulus a partir de los pesos oficiales, pensada para su ejecución local con llama.cpp. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que explica la nomenclatura "A3B".

El interés de esta publicacion reside en que permite desplegar un modelo de razonamiento y vision de gran tamano en hardware de consumo gracias a la cuantizacion de 4 bits, manteniendo el embedding n-gram original de Qwen4 en un fichero separado (denominado `ple`) para poder ubicarlo de forma independiente en disco. El repositorio ocupa 32,6 GB y se distribuye en cuatro shards GGUF mas el fichero de embedding y un proyector multimodal `mmproj` en F16.

Cabe senalar que los metadatos de safetensors del repositorio declaran 20.480.458.752 parametros totales, una cifra inferior a los 35.000 millones que sugiere el nombre del modelo; esta discrepancia no queda aclarada en la informacion disponible y conviene verificarla antes de planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (texto e imagen) |
| Parametros totales | 35B segun nomenclatura del modelo; 20.480.458.752 segun safetensors del repo |
| Parametros activos | Aproximadamente 3B (indicado por el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (4 bits, non-linear); proyector multimodal en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4 shards) + fichero de embedding n-gram separado + mmproj F16 |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con activacion dispersa (unos 3.000 millones de parametros activos sobre 35.000 millones totales) y capacidades multimodales de entrada imagen-texto, segun el `pipeline_tag` image-text-to-text. La cuantizacion IQ4_NL se genero directamente desde los pesos oficiales con llama.cpp (commit 59b7165), verificando codificaciones de tensores, estructura de ficheros y digests SHA-256.

Un detalle tecnico relevante es la inclusion del embedding n-gram original de Qwen4 en un fichero GGUF independiente (`ple-Qwen4-35B-A3B-IQ4_NL.gguf`), lo que permite colocarlo en otro dispositivo o directorio y cargarlo con el flag `--shard`. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento general, con modo de razonamiento conmutable mediante el flag `--reasoning off` en llama-cli.
- Procesamiento de imagenes en combinacion con texto (image-text-to-text) mediante el proyector `mmproj-Qwen4-35B-A3B-F16.gguf`.
- Ejecucion local en CPU/GPU a traves de llama.cpp con cuantizacion de 4 bits.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona un flag de razonamiento, pero no se detalla su comportamiento ni el formato de las etiquetas think.

## Casos de uso

- Inferencia local de un MoE de gran tamano en estaciones de trabajo con una sola GPU de 24 GB: la cuantizacion IQ4_NL reduce el peso a unos 32,6 GB, y la activacion dispersa de aproximadamente 3B parametros mantiene un coste computacional por token bajo, adecuado para prototipado sin infraestructura en la nube.
- Analisis de documentos con imagenes: gracias al proyector multimodal se pueden pasar capturas, diagramas o fotografias junto a una pregunta de texto, util para extraccion de informacion de informes escaneados o interfaces.
- Asistente de razonamiento con modo thinking conmutable: el flag `--reasoning off` permite alternar entre respuestas directas y cadenas de razonamiento, util para tareas de matematicas o logica donde se quiere controlar el coste de tokens.
- Despliegue en entornos air-gapped: al ser un GGUF autocontenido con licencia Apache 2.0, puede ejecutarse en maquinas sin conexion, algo relevante en sectores con requisitos de confidencialidad.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar este repo como referencia IQ4_NL frente a otras cuantizaciones del mismo modelo base para medir la degradacion de calidad.
- Generacion de codigo asistida en local: aunque no se documenta soporte explicito de tool calling, el modelo puede integrarse en editores o scripts mediante llama-cli o la API de llama.cpp para autocompletado y explicacion de fragmentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al menos 24 GB para cargar los 32,6 GB del repo en una GPU con offloading parcial; con offload completo a GPU se requieren aproximadamente 34-36 GB considerando overhead.
- El fichero de embedding n-gram separado puede ubicarse en disco o en otra GPU gracias al flag `--shard`, lo que reduce la presion sobre la GPU principal.
- GPU recomendadas: A100 40/80 GB, H100, RTX 6000 Ada (48 GB) para carga completa; RTX 4090 (24 GB) solo con offloading parcial a RAM.
- Cabe en GPU de consumo (RTX 3090/4090 de 24 GB) unicamente con offload parcial; el rendimiento dependera del ancho de banda de la RAM del sistema.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad de formato GGUF, potencialmente Ollama o LM Studio si soportan el esquema de shards y embedding separado.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este repo, IQ4_NL) | 35B (20,48B en safetensors) | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (original) | 35B | ~3B | no disponible | Apache 2.0 | safetensors |
| Otras cuantizaciones del mismo base | 35B | ~3B | no disponible | Apache 2.0 | GGUF (Q4_K_M, Q5_K_M, etc.) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ4_NL de 4 bits introduce perdida de precision respecto a los pesos originales; no se han publicado evaluaciones de la degradacion en este repo.
- Existe una discrepancia entre los 35B del nombre y los 20,48B declarados en safetensors; conviene verificar el conteo real de parametros antes de dimensionar hardware.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma; se desconoce la longitud de contexto soportada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del proceso de cuantizacion.
- El uso comercial esta permitido por la licencia Apache 2.0, pero debe conservarse el aviso de licencia y atribucion correspondiente.
- El esquema de carga requiere pasar explicitamente el fichero de embedding con `--shard`; omitirlo puede provocar errores o degradacion silenciosa.
- Para entrada de imagen es imprescindible cargar el `mmproj` en F16, lo que anade VRAM adicional no cuantificada en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-IQ4_NL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision concreta del modelo base citada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Revision de llama.cpp usada: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523

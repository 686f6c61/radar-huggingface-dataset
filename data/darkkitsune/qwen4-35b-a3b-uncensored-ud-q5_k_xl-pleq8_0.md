# DarkKitsune/Qwen4-35B-A3B-Uncensored-UD-Q5_K_XL-PLEQ8_0

## Resumen

Esta ficha describe una cuantizacion GGUF del modelo Qwen4-35B-A3B-Uncensored, publicada por el usuario DarkKitsune bajo licencia Apache 2.0. Se trata de una variante "abliterated" (sin los mecanismos de rechazo del modelo original) del modelo base de Qwen, convertida a formato GGUF para su uso con llama.cpp. El autor ha aplicado una cuantizacion UD-Q5_K_XL con una tabla PLE (per-layer token embedding) en Q8_0, calibrada con una imatrix propia calculada sobre el modelo abliterated.

El modelo base declarado es master-is-six/Qwen4-35B-A3B-Uncensored, una version sin censura del Qwen4-35B-A3B, un modelo de arquitectura MoE con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. El repositorio de safetensors reporta 56.376.690.560 parametros totales, un dato que no coincide con la denominacion "35B" del nombre, probablemente porque incluye la gran tabla de embeddings por capa (PLE) de 20.480 millones de valores.

La relevancia de esta publicacion radica en su enfoque tecnico: el autor documenta con detalle la sustitucion del cabezal MTP (multi-token prediction) por uno copiado bit a bit del modelo oficial de Unsloth, la eleccion de Q5 en lugar de Q4 por la alta resistencia a la cuantizacion del modelo, y la posibilidad de intercambiar la tabla PLE en tiempo de carga. Es una ficha orientada a desarrolladores que necesitan ejecutar localmente un modelo MoE de contexto largo sin las restricciones de rechazo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, con cabezal MTP y tabla PLE por capa |
| Parametros totales | 56.376.690.560 (segun safetensors); denominacion comercial 35B-A3B |
| Parametros activos | aproximadamente 3B por token (segun el nombre A3B) |
| Longitud de contexto | 1.048.576 tokens entrenados; limite practico segun KV cache disponible |
| Tipos de cuantizacion | GGUF UD-Q5_K_XL; tabla PLE en Q8_0; cabezal MTP en Q6_K |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en 2 shards |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), en el que solo una fraccion de los parametros se activa por token (aproximadamente 3B de los 35B declarados). Incluye un cabezal MTP (multi-token prediction) destinado a decodificacion especulativa, asi como una tabla de embeddings por capa (PLE) de gran tamano (20.480 millones de valores) que ocupa un shard completo del GGUF. El contexto de entrenamiento declarado es de 1.048.576 tokens.

La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante "abliterated" implica que se ha eliminado o atenuado el comportamiento de rechazo del modelo original, aunque el autor advierte que el resultado es "ligeramente sin censura" y que el modelo puede seguir mostrando advertencias o requerir persuasion adicional en ciertos temas. La imatrix empleada para la cuantizacion se calculo sobre una mezcla de texto wiki/web, negocios, matematicas y tokens reales extraidos de trabajo agéntico de contexto largo con modelos Qwen3.6-35B-A3B y Qwen3.8-Flash-Next, incluyendo razonamiento completo y tokens especiales.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y codificacion de contexto largo, segun la model card.
- Soporte de tool calling y function calling (etiqueta "tool-use").
- Capacidades agénticas y de razonamiento multi-paso (etiqueta "agentic").
- Roleplay estructurado (estructura RP mencionada por el autor).
- Capacidades multilingues limitadas a ingles y chino.
- Modo de razonamiento con etiquetas think (heredado del modelo base, no confirmado explicitamente en la model card).
- Cabezal MTP para decodificacion especulativa (aceptacion de draft no probada en esta cuantizacion).

## Casos de uso

- Asistencia de codigo en local: el modelo puede integrarse en un servidor llama.cpp para autocompletar y revisar codigo en un entorno sin conexion, aprovechando su contexto de hasta 1M tokens para analizar repositorios completos.
- Agentes autonómos con tool calling: al soportar function calling y razonamiento multi-paso, puede orquestar llamadas a APIs y herramientas en pipelines de automatizacion, con la ventaja de ejecutarse en hardware propio.
- Analisis de documentos extensos: con una ventana de 1M tokens, es adecuado para resumir o extraer informacion de libros, expedientes o bases de codigo que no caben en modelos de contexto corto.
- Roleplay y generacion creativa sin restricciones: la variante abliterated reduce los rechazos, lo que lo hace util para escritura creativa y roleplay estructurado donde el modelo original seria restrictivo.
- Procesamiento de texto en ingles y chino: util para traduccion, resumen o clasificacion bilingue en entornos donde solo se necesitan esos dos idiomas.
- Despliegue en estaciones de trabajo con GPU consumer: al ser una cuantizacion Q5_K_XL de un MoE con pocos parametros activos, puede ejecutarse en GPUs de gama alta para prototipado e investigacion.
- Experimentacion con decodificacion especulativa: el cabezal MTP incluido permite probar tecnicas de aceleracion en llama.cpp, aunque la aceptacion del draft no esta validada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 49,6 GB en total (27,84 GB el shard 1 con 911 tensores y 21,75 GB el shard 2 con la tabla PLE en Q8_0). Para cargar ambos shards se necesitan al menos unos 50 GB de VRAM o RAM, mas el KV cache adicional para el contexto deseado.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para contexto largo. Una RTX 4090 (24GB) no puede alojar el modelo completo en VRAM; requeriria offloading a RAM del sistema.
- GPU consumer: cabe parcialmente en RTX 3090/4090 con offloading, pero el rendimiento se vera limitado por el ancho de banda de la RAM. No es viable en GPUs de 8-16GB sin offloading agresivo.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) es el soporte oficial; compatible con `--jinja` para usar la plantilla de chat embebida. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El autor no proporciona mediciones. La presencia del cabezal MTP sugiere potencial de aceleracion mediante decodificacion especulativa, pero no se ha validado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-UD-Q5_K_XL (esta ficha) | 35B totales / ~3B activos | 1.048.576 | Apache 2.0 | GGUF | Abliterated, PLE Q8_0, MTP grafted |
| master-is-six/Qwen4-35B-A3B-Uncensored | 35B totales / ~3B activos | 1.048.576 | Apache 2.0 | safetensors | Modelo base sin cuantizar, sin cabezal MTP en el export |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q5_K_XL) | 35B totales / ~3B activos | 1.048.576 | Apache 2.0 | GGUF | Version oficial de Unsloth, no abliterated, con imatrix original |
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos | 1.048.576 | Apache 2.0 | safetensors | Modelo original con rechazos, referencia de capacidades |

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos puede degradar capacidades y aumentar la probabilidad de generar contenido inapropiado; el autor lo etiqueta como "not-for-all-audiences".
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede inventar hechos, especialmente en contextos largos.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- La cuantizacion Q5_K_XL introduce perdida de precision respecto al modelo en safetensors; el autor advierte que Qwen4-35B-A3B es especialmente sensible a cuantizaciones bajas (3-bit y 4-bit).
- El cabezal MTP fue copiado del modelo oficial de Unsloth y su aceptacion de draft en esta variante abliterated no esta probada; si el motor usa su propio drafter, estos tensores quedan sin uso.
- El export de safetensors del modelo base carece del bloque MTP (`blk.40.*`) aunque la config lo declare; sin el injerto, llama.cpp no carga el archivo. Esta cuantizacion corrige esa inconsistencia, pero es un caveat para quien intente convertir el modelo base por su cuenta.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo abliterated puede incumplir politicas de plataformas o normativas locales; el usuario asume la responsabilidad.
- El contexto de 1M tokens es teorico; en la practica esta limitado por la VRAM/RAM disponible para el KV cache.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del funcionamiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DarkKitsune/Qwen4-35B-A3B-Uncensored-UD-Q5_K_XL-PLEQ8_0
- Modelo base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored
- Modelo oficial de referencia (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp

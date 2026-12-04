# Chungulus/Qwen4-35B-A3B-Q5_K_M-GGUF

## Resumen

Chungulus/Qwen4-35B-A3B-Q5_K_M-GGUF es una cuantizacion GGUF en formato Q5_K_M del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el equipo Qwen (Alibaba). El repositorio lo publica el usuario Chungulus y su unico proposito es ofrecer una version comprimida y lista para inferencia local mediante llama.cpp del modelo original, no un modelo nuevo. El pipeline declarado es image-text-to-text, por lo que conserva la capacidad de procesar imagenes ademas de texto.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros en el nombre comercial, aunque el recuento real de parametros en safetensors asciende a 20.480.458.752 (unos 20,5 mil millones), lo que sugiere que el nombre "35B-A3B" hace referencia a una configuracion MoE con aproximadamente 3 mil millones de parametros activos por token y un total nominal distinto del recuento almacenado. La cuantizacion Q5_K_M reduce el peso en disco a un repositorio de 41,3 GB distribuido en cuatro shards, mas archivos separados para el embedding n-gram y el proyector multimodal.

La relevancia de esta ficha es practica: permite ejecutar un modelo multimodal de gran tamano en hardware de consumo o en servidores con VRAM moderada, manteniendo la licencia Apache 2.0 del original. Es una opcion interesante para desarrolladores que quieren desplegar inferencia local con soporte de imagen sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal image-text-to-text |
| Parametros totales | 20.480.458.752 (segun safetensors del modelo base) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (este repo); el modelo base admite otras, no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4 shards Q5_K_M, embedding n-gram en archivo aparte, mmproj F16) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos (MoE), segun indica la nomenclatura "A3B" (aproximadamente 3 mil millones de parametros activos). Incorpora un embedding n-gram propio de Qwen4 que en esta cuantizacion se almacena en un archivo separado (`ple-Qwen4-35B-A3B-Q5_1.gguf`) para permitir su colocacion independiente en disco. El pipeline image-text-to-text implica un proyector multimodal (`mmproj-Qwen4-35B-A3B-F16.gguf`) que conecta un codificador visual con el decodificador de lenguaje.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card de esta cuantizacion no aporta detalles de entrenamiento; solo documenta el proceso de conversion con llama.cpp (commit 59b7165) y la verificacion de codificaciones de tensores, estructura de archivos y digests SHA-256. La innovacion tecnica destacable de esta publicacion es la separacion del embedding n-gram en su propio archivo GGUF, lo que facilita la gestion de memoria y el almacenamiento en disco.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4.
- Procesamiento de imagenes: el pipeline image-text-to-text y el archivo mmproj permiten entrada multimodal (imagen + texto).
- Soporte de modo razonamiento: la model card menciona el flag `--reasoning off`, lo que indica que el modelo puede activar un modo de razonamiento con etiquetas think.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio): vision confirmada por el pipeline y el proyector mmproj; audio no disponible.

## Casos de uso

- Inferencia local de un modelo multimodal: usar llama-cli o llama-server con los cuatro shards Q5_K_M y el mmproj F16 para consultar imagenes y texto sin conexion a la nube, gracias a que el formato GGUF esta optimizado para CPU y GPU de consumo.
- Prototipado de asistentes visuales: integrar el modelo en una aplicacion que reciba capturas de pantalla o fotos y genere descripciones o respuestas, usando el flag `--image` documentado en la model card.
- Despliegue en estaciones de trabajo con VRAM limitada: la cuantizacion Q5_K_M reduce el peso a 41,3 GB en disco, lo que permite cargar el modelo en GPUs de 24-48 GB o repartir capas entre CPU y GPU con llama.cpp.
- Evaluacion comparativa de cuantizaciones: servir como referencia Q5_K_M para medir la perdida de calidad frente a Q8 o F16 en tareas de vision y lenguaje, usando el mismo prompt y las mismas imagenes.
- Investigacion en eficiencia de MoE: analizar el comportamiento de los parametros activos (~3B) frente al total almacenado, midiendo latencia y throughput con llama-bench en distintas configuraciones de offload.
- Generacion de documentacion tecnica a partir de diagramas: introducir una imagen de arquitectura o un esquema y pedir al modelo una explicacion textual, aprovechando la combinacion de vision y generacion de texto en un solo paso.
- Automatizacion de accesibilidad: describir imagenes para lectores de pantalla en entornos sin conectividad, ejecutando el modelo en local con llama-server y una API compatible con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 41,3 GB en Q5_K_M; se necesita al menos esa cantidad de memoria sumando VRAM y RAM si se hace offload parcial. Para carga completa en GPU se recomienda 48 GB o mas.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB para carga completa. En GPUs de 24 GB (RTX 4090, RTX 3090) es necesario repartir capas con CPU.
- Cabe en consumer GPU: parcialmente; en RTX 4090 (24 GB) solo con offload de capas a RAM del sistema, lo que reduce el throughput.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extension cualquier frontend compatible con GGUF como Ollama o LM Studio si aceptan el formato de shards y el archivo mmproj separado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 20,48B reales | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Chungulus/Qwen4-35B-A3B-Q5_K_M-GGUF | 20,48B reales | no disponible | Apache 2.0 | GGUF Q5_K_M | Esta ficha; cuantizacion para llama.cpp |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | 20,48B reales | no disponible | Apache 2.0 | GGUF (Q4, Q8, etc.) | No verificadas en la informacion disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q5_K_M introduce perdida de precision frente al modelo en safetensors; el impacto exacto en calidad no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su correcto funcionamiento.
- El recuento real de parametros (20,48B) no coincide con el nombre comercial "35B"; conviene verificar la configuracion MoE antes de dimensionar hardware.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni limitaciones de idioma del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card y el archivo LICENSE del modelo base para confirmar obligaciones de atribucion.
- El uso del modo razonamiento requiere el flag `--reasoning off` o su equivalente; ignorarlo puede alterar el formato de salida en produccion.
- La separacion del embedding n-gram en un archivo aparte exige pasar `--shard` correctamente; un uso incorrecto provoca fallos de carga.
- No hay garantias de soporte ni mantenimiento por parte del autor de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Q5_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base usada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523

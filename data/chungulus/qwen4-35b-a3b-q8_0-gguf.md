# Chungulus/Qwen4-35B-A3B-Q8_0-GGUF

## Resumen

Qwen4-35B-A3B-Q8_0-GGUF es una cuantización en formato GGUF, concreta­mente en Q8_0, del modelo multimodal Qwen/Qwen4-35B-A3B desarrollado por el equipo Qwen de Alibaba. La conversión la ha realizado el usuario Chungulus partiendo directamente de los pesos originales mediante llama.cpp, y está publicada bajo licencia Apache 2.0. El pipeline declarado es image-text-to-text, por lo que el modelo acepta tanto texto como imágenes como entrada.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros nominales y aproximadamente 20.480 millones de parámetros reales almacenados en safetensors, lo que sugiere que una parte relevante de la capacidad está en expertos no activos en cada token (A3B indica del orden de 3.000 millones de parámetros activos por token). Esta cuantización preserva el embedding n-gram original de Qwen4 en un fichero independiente (fichero `ple-*`) para permitir su colocación separada en disco.

La relevancia de esta ficha es doble: por un lado documenta una de las primeras cuantizaciones Q8_0 publicadas de la familia Qwen4 en formato GGUF, lo que permite ejecución local con llama.cpp; por otro, advierte de que el repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que debe tratarse como un artefacto reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal image-text-to-text (según tags del repo) |
| Parametros totales | 35B nominales (nombre del modelo); 20.480.458.752 parámetros reales en safetensors del modelo base |
| Parametros activos | A3B en el nombre, del orden de 3B activos por token (no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (esta publicación); el modelo base admite otros formatos no detallados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (6 shards `Qwen4-35B-A3B-Q8_0-0000X-of-00006.gguf`, fichero `ple-Qwen4-35B-A3B-Q8_0.gguf` y `mmproj-Qwen4-35B-A3B-F16.gguf` para visión) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su carácter MoE y multimodal (image-text-to-text). El nombre Qwen4-35B-A3B indica 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, patrón típico de los modelos MoE de la familia Qwen. El repositorio cuantizado conserva el embedding n-gram original de Qwen4 en un fichero separado (`ple-Qwen4-35B-A3B-Q8_0.gguf`), lo que sugiere que el modelo base incorpora algún tipo de embedding n-gram o componente PLE (probablemente positional/language embedding) que el autor ha decidido aislar para permitir su colocación independiente en disco.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. La model card del repositorio cuantizado se limita a describir el proceso de conversión con llama.cpp (commit 59b7165), la verificación de codificaciones de tensores, estructura de ficheros y digests SHA-256, y remite a la model card del modelo base para detalles adicionales. No se documenta ninguna innovación técnica específica (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un LLM de la familia Qwen4, por lo que se espera capacidad de generación, razonamiento y respuesta a instrucciones, aunque no se detallan en la información disponible.
- Procesamiento de imágenes: el pipeline image-text-to-text y el fichero `mmproj-Qwen4-35B-A3B-F16.gguf` confirman soporte de entrada visual (image-text-to-text).
- Modo de razonamiento conmutable: el ejemplo de la model card usa `--reasoning off`, lo que indica que el modelo soporta un modo de razonamiento explícito activable o desactivable.
- Codigo y matematicas: no confirmado en la información disponible, aunque es esperable en un modelo Qwen4 de este tamaño.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Capacidades especiales: entrada de imagen vía `--mmproj` y `--image`; embedding n-gram separado en fichero propio.

## Casos de uso

- Inferencia local multimodal en estación de trabajo: cargar los seis shards Q8_0 junto con `mmproj-Qwen4-35B-A3B-F16.gguf` en llama.cpp para consultas sobre imágenes y texto sin depender de la nube, aprovechando el formato GGUF y la licencia Apache 2.0.
- Análisis de documentos escaneados: enviar una imagen de un documento junto con una pregunta en lenguaje natural para extraer información, resumir o responder preguntas sobre el contenido visual.
- Asistencia de razonamiento con modo conmutable: usar `--reasoning on` para tareas que requieran cadena de pensamiento y `--reasoning off` para respuestas directas de baja latencia, según el caso.
- Despliegue en servidores con GPU de gama alta: al ser Q8_0, requiere VRAM considerable; encaja en entornos con A100/H100 o múltiples RTX 4090 para servir peticiones image-text-to-text.
- Evaluación comparativa de cuantizaciones: servir como referencia Q8_0 (casi sin pérdida) frente a cuantizaciones menores del mismo modelo base para medir degradación en tareas multimodales.
- Integración en pipelines de investigación: al conservar el embedding n-gram en un fichero aparte, permite experimentar con la colocación de componentes en disco (por ejemplo, en sistemas con almacenamiento rápido y VRAM limitada).
- Prototipado de asistentes visuales: construir demos de descripción de imágenes, VQA o captioning con llama.cpp y el fichero mmproj F16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,0 GB en total; en Q8_0 los pesos rondan los 20.480 millones de parámetros × ~1 byte/parámetro más overhead, por lo que se necesita del orden de 22-25 GB solo para pesos, más KV cache, el fichero mmproj F16 y el embedding n-gram separado; en la práctica, un despliegue completo requiere bastante más que esos 25 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2× RTX 4090 de 24 GB) para cubrir pesos, caché y componentes auxiliares.
- ¿Cabe en GPU consumer? No de forma holgada en una única GPU de 24 GB; podría intentarse con offloading parcial a RAM/CPU en llama.cpp, con la penalización de latencia correspondiente.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) es el soporte nativo de este GGUF; también puede usarse a través de bindings de llama.cpp. No se confirma soporte en vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q8_0-GGUF (este) | 35B nominales / ~20,5B reales | no disponible | GGUF Q8_0 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales / ~20,5B reales | no disponible | safetensors | Apache 2.0 | Hugging Face (oficial) |
| Otras cuantizaciones del mismo base | 35B nominales | no disponible | GGUF (otros Q) | Apache 2.0 | no disponible en la información |

No se dispone de datos de benchmarks ni de modelos comparables de otras familias en la información proporcionada; la comparativa se limita al modelo base y a las variantes de cuantización del mismo.

## Limitaciones y advertencias

- Repositorio sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; conviene verificar los SHA-256 publicados antes de usarlo en producción.
- Cuantización Q8_0: aunque es prácticamente sin pérdida frente a los pesos originales, no es idéntica al modelo base; pueden aparecer diferencias menores en tareas sensibles.
- Requisitos de VRAM elevados: el tamaño del repo (60 GB) y el número de parámetros (~20,5B reales) implican que no es un modelo para GPU consumer de gama media.
- Idiomas no declarados: la model card no especifica qué idiomas soporta; no asumir cobertura multilingüe amplia sin verificación.
- Contexto no documentado: se desconoce la longitud máxima de contexto; planificar las aplicaciones sin asumir ventanas largas.
- Riesgo de alucinación: inherente a los LLM; no se documentan mitigaciones específicas en la información disponible.
- Sesgos: no documentados en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero `LICENSE` y la model card del modelo base por si hay condiciones adicionales.
- Componentes auxiliares obligatorios: el fichero `ple-*` (embedding n-gram) y el `mmproj-*` (visión) deben cargarse junto con los shards; omitirlos puede degradar o romper la inferencia.
- Fecha de creación futura (2026-12-04): dato anómalo que sugiere que el repositorio es muy reciente o que la fecha de metadatos no es fiable; tratarlo con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Q8_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión concreta del modelo base citada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523

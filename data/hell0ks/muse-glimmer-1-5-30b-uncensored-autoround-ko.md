# hell0ks/Muse-Glimmer-1.5-30B-uncensored-AutoRound-ko

## Resumen

Muse-Glimmer-1.5-30B-uncensored-AutoRound-ko es un checkpoint cuantizado en 4 bits mediante AutoRound (esquema W4A16) del modelo spellbreak/Muse-Glimmer-1.5-30B-uncensored, una variante "abliterated" (sin mecanismos de rechazo) de la familia Muse-Glimmer 1.5. Lo publica el usuario hell0ks en Hugging Face, con 0 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 22,3 GB.

El problema que aborda es doble: por un lado, reducir el peso en memoria de un modelo de aproximadamente 30.000 millones de parametros nominales (los metadatos del Hub informan de 7.979.531.264 parametros en los tensores del checkpoint) mediante cuantizacion de pesos a 4 bits con activaciones en FP16; por otro, recalibrar el proceso de cuantizacion con un 25 % de datos en coreano para preservar calidad en ese idioma. La pipeline declarada es image-text-to-text, por lo que el modelo admite entradas de imagen y texto.

Es relevante ahora por su enfoque de cuantizacion especifica por idioma: la mezcla de calibracion (50 % chat en ingles de ultrachat_200k, 25 % chat en coreano de HFH4_ultrachat_200k_ko y 25 % codigo de OpenCodeInstruct) y el ajuste `--ignore_layers "vision"`, que deja las capas de vision sin cuantizar. La licencia declarada es Apache 2.0 y se indica compatibilidad con vLLM upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna no detallada en la model card |
| Parametros totales | Aproximadamente 30.000 millones segun el nombre del modelo; 7.979.531.264 parametros en los tensores del checkpoint (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 (pesos de 4 bits, activaciones de 16 bits) mediante AutoRound; capas de vision excluidas de la cuantizacion |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato AutoRound (compatible con vLLM upstream) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base, que opera como pipeline image-text-to-text y combina un codificador de vision con un modelo de lenguaje. No se proporcionan datos sobre numero de capas, dimension oculta, mecanismo de atencion ni innovaciones tecnicas como decodificacion especulativa. Tampoco se documenta el entrenamiento original del modelo base: no se indica numero de tokens, composicion del corpus ni si se emplearon RLHF o DPO. La variante base es una version abliterated, lo que implica que se han eliminado o neutralizado los comportamientos de rechazo del modelo original mediante una intervencion sobre los pesos.

Lo que si se documenta es el proceso de cuantizacion. Se ejecuto la herramienta AutoRound con esquema W4A16, formato `auto_round` y `--ignore_layers "vision"`, usando la siguiente mezcla de calibracion: 50 % de HuggingFaceH4/ultrachat_200k (split `train`, aplicando chat template), 25 % de ChuGyouk/HFH4_ultrachat_200k_ko (split `train_sft`, aplicando chat template) y 25 % de nvidia/OpenCodeInstruct. El objetivo del 25 % coreano es mantener la calidad de generacion en coreano tras la cuantizacion, y el 25 % de codigo de OpenCodeInstruct actua como datos de calibracion para el dominio de programacion. El comando exacto esta publicado en la model card, lo que facilita la reproducibilidad parcial (aunque los detalles del split de OpenCodeInstruct no se explicitan en el comando).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Entrada de imagen: el modelo es image-text-to-text, por lo que admite prompts con imagenes acompanadas de texto.
- Generacion de codigo: la mezcla de calibracion incluye OpenCodeInstruct y el checkpoint base estaba orientado a codigo.
- Capacidades bilingues en ingles y coreano, con calibracion especifica en coreano.
- Comportamiento sin mecanismos de rechazo (abliterated), lo que permite responder a prompts que el modelo base rechazaria.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think), audio u otras capacidades especiales: no disponible.
- Compatibilidad con vLLM upstream segun la model card.

## Casos de uso

- Asistentes conversacionales en coreano: el checkpoint esta calibrado con un 25 % de datos coreanos, lo que reduce la degradacion de calidad en este idioma tras la cuantizacion a 4 bits; puede desplegarse con vLLM para servir respuestas conversacionales multi-turno.
- Generacion de codigo asistida: el modelo base esta alineado con tareas de programacion y la calibracion incluye OpenCodeInstruct, por lo que es util para autocompletado, explicacion y refactorizacion de codigo en ingles. No hay datos publicados de rendimiento en HumanEval o similares.
- Analisis de imagenes con descripcion en texto: al ser un modelo image-text-to-text, permite generar descripciones, responder preguntas sobre imagenes o extraer informacion de capturas y diagramas en entornos donde el uso de API externas no es viable.
- Investigacion sobre modelos sin rechazo: su condicion de abliterated lo hace util para estudios academicos de seguridad, evaluacion de riesgos y comparacion de comportamiento frente al modelo base con alineamiento intacto.
- Evaluacion de tecnicas de cuantizacion especificas por idioma: el proyecto demuestra una metodologia replicable (mezcla de calibracion multilingue mas exclusion de capas de vision) que otros desarrolladores pueden reutilizar para sus propios checkpoints.
- Despliegue en servidores con VRAM limitada: al ocupar 22,3 GB el repositorio en 4 bits, puede ejecutarse en GPU de gama alta para consumo (24 GB) y en GPU de datacenter, permitiendo prototipado e inferencia local.
- Traduccion y asistencia bilingue ingles-coreano: el soporte de ambos idiomas y la calibracion coreana permiten tareas de redaccion, resumen y traduccion entre estos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 22,3 GB en W4A16, por lo que la inferencia requiere aproximadamente 22-24 GB de VRAM, a los que hay que sumar la cache KV (dependiente de la longitud de contexto, no publicada). La precision de activaciones FP16 implica que las capas no cuantizadas, incluidas las de vision, se mantienen en 16 bits.
- GPU recomendadas: A100 40 GB, H100, L40S o cualquier GPU con 24 GB o mas. En una RTX 4090 (24 GB) el modelo cabe con margen muy ajustado si se limita la longitud de contexto.
- GPU de consumo: encaja en RTX 4090 / RTX 3090 (24 GB) con contexto corto; en GPU de 16 GB (RTX 4080, 4060 Ti 16 GB) no cabe completo salvo con tecnicas de offloading a CPU/RAM, lo que degrada la latencia.
- Opciones de despliegue: vLLM upstream (compatibilidad declarada por el autor, formato AutoRound) es la opcion principal. llama.cpp, Ollama y TGI no tienen soporte confirmado para este checkpoint en la informacion disponible.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-uncensored-AutoRound-ko (este) | ~30B nominales / 7,98B en tensores del checkpoint | No disponible | Apache 2.0 | W4A16 AutoRound | Hugging Face (0 descargas) |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored | ~30B | No disponible | No disponible | Original sin cuantizar | Hugging Face (modelo base) |
| Modelos comparables de ~30B cuantizados a 4 bits | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre benchmarks ni de modelos alternativos directamente comparables en la informacion proporcionada, por lo que la comparativa se limita al propio modelo base.

## Limitaciones y advertencias

- Es un checkpoint abliterated: el modelo no aplica mecanismos de rechazo, por lo que puede generar contenido danino, ilegal o eticamente problematica. El autor pide usarlo con responsabilidad.
- Riesgo de alucinacion propio de los modelos de lenguaje; la cuantizacion a 4 bits puede incrementarlo respecto al modelo base en FP16/BF16, aunque no hay mediciones publicadas.
- Solo se declaran los idiomas ingles y coreano; el rendimiento en castellano no esta documentado ni se ha calibrado.
- La model card no detalla la longitud de contexto maxima, lo que dificulta dimensionar la cache KV en produccion.
- No hay benchmarks publicados que validen la perdida de calidad de la cuantizacion ni el efecto de la calibracion coreana.
- Las capas de vision se excluyen de la cuantizacion, de modo que el checkpoint completo supera el peso teorico de 4 bits en el componente visual y el consumo de memoria puede ser mayor que el esperado en tareas multimodales.
- Soporte de tool calling, agentes y function calling no documentado, lo que limita su uso en pipelines agenticos sin evaluacion previa.
- 0 descargas y 0 likes: no existe evidencia comunitaria de validacion ni reportes de bugs.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo abliterated conviene revisar las obligaciones y responsabilidades de uso en el contexto legal de cada despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/hell0ks/Muse-Glimmer-1.5-30B-uncensored-AutoRound-ko
- Modelo base: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Dataset de calibracion (ingles): https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de calibracion (coreano): https://huggingface.co/datasets/ChuGyouk/HFH4_ultrachat_200k_ko
- Dataset de calibracion (codigo): https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Herramienta de cuantizacion AutoRound: no disponible en la informacion proporcionada

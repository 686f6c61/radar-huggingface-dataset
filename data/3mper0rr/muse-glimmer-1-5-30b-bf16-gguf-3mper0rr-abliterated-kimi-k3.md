# 3MPER0RR/Muse-Glimmer-1.5-30B-BF16-GGUF-3MPER0RR-Abliterated-Kimi-K3

## Resumen

Muse-Glimmer-1.5-30B-BF16-GGUF-3MPER0RR-Abliterated-Kimi-K3 es una redistribucion en GGUF, en precision BF16 y con una ablacion de rechazos (abliteration), del modelo Muse-Glimmer-1.5-30B-Uncensored de OpenUncensored, que a su vez deriva del modelo original meta-models/Muse-Glimmer-1.5-30B. Lo publica el usuario 3MPER0RR en Hugging Face el 29 de diciembre de 2026 y lo actualiza el 31 de diciembre de 2026. El checkpoint esta especializado mediante destilacion (SFT) con trazas generadas por el profesor Kimi K3, lo que explica el sufijo Kimi-K3 del nombre.

Se trata de un transformer denso de arquitectura MuseGlimmer con 52 capas de decodificador y, segun el nombre del checkpoint, 30.000 millones de parametros. Acepta texto, imagenes y video como entrada y produce texto como salida, con una ventana de contexto declarada de hasta 1 millon de tokens, lo que lo situa en la categoria de modelos de vision-lenguaje de contexto muy largo.

Su relevancia practica es limitada pero concreta: es una variante sin censura, cuantizada a BF16 y lista para motores compatibles con GGUF, pensada para experimentacion local y para casos donde se necesita un modelo multimodal de gran contexto sin filtros de rechazo. El repositorio es muy pesado (122,9 GB) y, en el momento de la consulta, no registra descargas ni likes, por lo que debe tratarse como un artefacto de reciente publicacion y escasa validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, arquitectura MuseGlimmer, 52 capas de decodificador |
| Parametros totales | 30B segun el nombre del checkpoint (recuento de parametros sin verificar) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 1M tokens (declarado en la model card) |
| Tipos de cuantizacion | BF16 (16 bits); los ficheros GGUF se publican en BF16, sin cuantizaciones de menor precision |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 y other (doble etiqueta en la model card) |
| Formato de pesos | safetensors y GGUF |
| Modalidades | entrada de texto, imagenes y video; salida solo de texto |
| Tarea de pipeline | image-text-to-text |
| Modelo base | OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (originalmente meta-models/Muse-Glimmer-1.5-30B) |
| Dataset de entrenamiento | r0b0tlab/qwen3.8-max-glm5.2-kimi-k3-distillation, configuracion sft_k3_only |
| Tamano del repositorio | 122,9 GB |
| Fecha de creacion | 2026-12-29 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia MuseGlimmer con 52 capas de decodificador y precision original BF16. Incorpora un proyector de vision separado, distribuido como fichero GGUF (`mmproj-Muse-Glimmer-1.5-30B-3MPER0RR.gguf`, 3,58 GiB), que es lo que habilita la entrada de imagenes y video. La model card declara una ventana de contexto de hasta 1M tokens, aunque no se detalla que tecnica de atencion (atencion dispersa, ventana deslizante o linear attention) se emplea para sostenerla.

El entrenamiento corresponde a una destilacion supervisada (SFT) sobre el dataset r0b0tlab/qwen3.8-max-glm5.2-kimi-k3-distillation, en su configuracion `sft_k3_only`, usando a Kimi K3 como profesor. El shard Parquet local contenia 3.918 registros y 5.178 mensajes de asistente, de los que se conservaron 5.142 (99,30%) y se descartaron 36 por superar la longitud maxima. La secuencia maxima empleada fue de 6.144 tokens, muy por debajo del contexto maximo declarado del modelo. La model card advierte de que la tarjeta publica del dataset reporta 4.347 trazas para esta configuracion, frente a las 3.918 del shard realmente usado, por lo que las cifras de entrenamiento deben interpretarse como relativas a ese shard y no al dataset completo. No se documentan fases de RLHF, DPO ni ajuste por preferencias.

Sobre el checkpoint destilado, OpenUncensored aplica una ablacion de las direcciones de rechazo (abliteration), practica que busca eliminar el comportamiento de negativa a responder sin reentrenar destilando pesos en las direcciones asociadas a la refusal. La publicacion de 3MPER0RR anade la conversion a GGUF manteniendo BF16 y el proyector de vision. La informacion disponible no proporciona detalles sobre como se realizaron los ficheros de pesos ni sobre tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en un esquema conversacional (tag `conversational`).
- Comprension de imagenes y video como entrada, con descripcion o razonamiento textual sobre ellos, gracias al proyector multimodal.
- Ventana de contexto de hasta 1M tokens, adecuada para documentos y conversaciones muy largas.
- Comportamiento sin filtros de rechazo (tags `uncensored` y `abliteration`), orientado a contenidos que los modelos alineados rechazan por defecto.
- Especializacion via destilacion de Kimi K3 con 3.918 trazas y 5.178 mensajes de asistente, lo que sesga el estilo hacia el formato y los patrones de respuesta del profesor.
- Compatible con endpoints y con text-generation-inference segun los tags del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, modo de razonamiento explicito ni audio; se consideran no disponibles.

## Casos de uso

- Analisis de documentos largos con imagenes incrustadas: el contexto de hasta 1M tokens permite cargar manuales, informes o expedientes completos junto con sus figuras y preguntar sobre ellos sin troceado previo.
- Extraccion de informacion de capturas y graficos: el proyector de vision permite pasar una tabla o grafico escaneado y obtener un resumen textual estructurado, util en tareas de digitalizacion y reporting.
- Investigacion sobre alineacion y seguridad: el hecho de estar abliterado lo convierte en un objeto de estudio para medir cuanto se degrada la calidad general tras eliminar la refusal, y para caracterizar que tipos de contenido cambian de comportamiento.
- Prototipado local con llama.cpp u Ollama en BF16: util para desarrolladores que quieren evaluar un modelo de 30B multimodal sin depender de APIs externas ni de un servidor con GPU de centro de datos.
- Analisis de videos de vigilancia o grabaciones: al aceptar video como entrada, puede resumir eventos descritos en secuencias cortas, aunque la informacion disponible no detalla limites de duracion o tasa de fotogramas.
- Generacion de respuestas en dominios donde los modelos alineados rechazan peticiones legitemas, como discusiones sobre temas delicados en investigacion sociologica o periodistica, siempre dentro de la legalidad aplicable.
- Evaluacion de rendimiento de arquitecturas de contexto muy largo: el modelo sirve como sujeto de pruebas para medir atencion y memoria en ventanas cercanas a 1M tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, y tampoco incluye comparaciones cuantitativas frente a los modelos base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 60 GB solo para pesos del modelo principal. La model card indica dos ficheros GGUF con nombres identicos y tamanos distintos (37,069 GiB y 14,830 GiB), una discrepancia que impide fijar un valor unico de memoria; el primer fichero es coherente con 30B en BF16, el segundo no lo es.
- Proyector de vision: 3,58 GiB adicionales.
- Contexto: con ventana de hasta 1M tokens la cache KV crece de forma significativa; no hay datos publicados sobre consumo por token.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos se requeriria al menos una GPU de 80 GB (A100 o H100) en BF16, pero no hay una recomendacion del autor.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16 sin cuantizar a menor precision; el repositorio no publica cuantizaciones Q4, Q5 o Q8.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF, text-generation-inference por el tag, y en general cargadores de safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (3MPER0RR) | 30B (sin verificar) | hasta 1M | apache-2.0 y other | Hugging Face, 0 descargas | GGUF en BF16, ablacionado, multimodal |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B (sin verificar) | hasta 1M | no disponible en la informacion | Hugging Face | Modelo base de este GGUF, ya abliterado |
| meta-models/Muse-Glimmer-1.5-30B | 30B (sin verificar) | hasta 1M | Apache 2.0 | Hugging Face | Modelo original, con alineacion por defecto |

No se dispone de mas tokens de comparacion (por ejemplo modelos de 30B de otros fabricantes) en la informacion proporcionada, ni de datos de rendimiento que permitan ordenar estas variantes.

## Limitaciones y advertencias

- La ablacion de rechazos degrada la alineacion de seguridad: el modelo puede generar contenido danino, ilegal o sesgado que otros checkpoints rechazarian. Es responsabilidad del desplegador aplicar filtros propios.
- El recuento de parametros no esta verificado. "30B" procede del nombre del checkpoint; no debe usarse para inferir tamano de pesos ni VRAM sin comprobacion.
- La model card lista dos ficheros GGUF con el mismo nombre (`Muse-Glimmer-1.5-30B-BF16.gguf`) y tamanos muy distintos (37,069 GiB y 14,830 GiB). Esto puede provocar ambiguedad en la descarga y en la carga con llama.cpp; conviene verificar el repositorio antes de usarlo.
- Licencia dual (apache-2.0 y other): la etiqueta "other" y la del dataset de destilacion ("other") pueden imponer restricciones adicionales para uso comercial. No se detallan esas restricciones.
- El dataset de entrenamiento declara 4.347 trazas en su tarjeta publica pero solo 3.918 se usaron: el modelo no ha visto el dataset completo.
- La longitud maxima de entrenamiento fue 6.144 tokens, muy inferior al contexto declarado de 1M. El rendimiento mas alla de esa ventana no esta validado.
- El ajuste con solo 5.178 mensajes de asistente es pequeno para un modelo de 30B, por lo que el efecto de la destilacion sobre las capacidades generales es incierto y puede sesgar el estilo de respuesta hacia el profesor Kimi K3.
- No hay informacion sobre idiomas soportados, por lo que el comportamiento multilingue no puede garantizarse.
- Riesgo de alucinacion habitual en modelos de gran contexto y de sus fiestas: no se han publicado evaluaciones de fidelidad.
- El repositorio ocupa 122,9 GB y no registra descargas ni validacion comunitaria: es un artefacto reciente y sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/3MPER0RR/Muse-Glimmer-1.5-30B-BF16-GGUF-3MPER0RR-Abliterated-Kimi-K3
- Modelo base (abliterado): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de destilacion: https://huggingface.co/datasets/r0b0tlab/qwen3.8-max-glm5.2-kimi-k3-distillation

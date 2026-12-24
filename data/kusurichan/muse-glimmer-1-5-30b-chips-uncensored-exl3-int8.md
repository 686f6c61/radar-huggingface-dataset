# kusurichan/Muse-Glimmer-1.5-30B-CHiPS-Uncensored-EXL3-INT8

## Resumen

Muse-Glimmer-1.5-30B-CHiPS-Uncensored-EXL3-INT8 es una cuantizacion del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario kusurichan en Hugging Face. El autor parte de un backbone de texto "CHiPS Abliterated" (reconstruccion local derivada de un GGUF BF16) y lo reempaqueta como una placa EXL3-INT8 para el runtime shelf, conservando el encoder de vision y el indexer de atencion dispersa QSA del modelo donor.

Segun la model card, la placa esta generada pero la validacion de respuestas de imagen, la ejecucion de QSA y las pruebas de velocidad estan pendientes ("これから行います"). El bitrate objetivo es de 3.25 bpw, con cabezas y lm_head en BF16 e `embed_tokens` en `int8_w32`. El repositorio ocupa 15.9 GB, con un total_size declarado de 15.919.235.388 bytes repartidos en tres shards mas un sidecar de QSA.

Su relevancia ahora es limitada y experimental: se trata de un artefacto cuantizado de una unica publicacion, con 0 descargas y 0 likes, pensado para el ecosistema shelf y con la advertencia de que el proceso de abliteration reduce el comportamiento de seguridad del modelo base. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion dispersa QSA (indexer en sidecar) y encoder de vision; detalles exactos del backbone no disponibles |
| Parametros totales | 30B segun el nombre del modelo (sin verificar); `lm_head.weight` con forma `[202112, 6656]` |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; la model card solo menciona soporte de "long context" y QSA |
| Tipos de cuantizacion | EXL3-INT8 (`quant_method: exl3`, version 1.5.0), bitrate objetivo 3.25 bpw; head/lm_head en BF16 (`head_bits = 16`); embed_tokens en `int8_w32`; vision en 6 bits (`vision_bits = 6`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (indexado en `model.safetensors.index.json`, 3 shards) + sidecar `model-qsa-indexer.safetensors` en BF16 |

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B, es un modelo multimodal image-text-to-text con atencion dispersa QSA, segun los tags de la publicacion. Esta placa mantiene el texto del backbone abliterado (627 tensores, origen CHiPS Abliterated), compila 809 tensores de vision del donor a entradas EXL3, y separa el indexer QSA en un fichero sidecar en BF16 con 39 tensores distribuidos en 13 capas: `[3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51]`. El indexer no se incluye en el indice principal de pesos.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base fue entrenado con RLHF o DPO. La calibracion de la cuantizacion EXL3 usa `rows = 250` y `cols = 2048`. La "abliteration" es una tecnica de modificacion de pesos para eliminar comportamientos de rechazo; en este caso el texto proviene de un fichero GGUF BF16 reconstruido localmente por el autor, no del checkpoint original de meta-models.

## Capacidades

- Generacion de texto conversacional en formato multilenguaje de chat (pipeline image-text-to-text).
- Procesamiento de imagenes junto con texto (entrada imagen-texto, salida texto), con el encoder de vision cuantizado a 6 bits.
- Atencion dispersa QSA para contexto largo, siempre que la ejecucion con el indexer sidecar funcione correctamente.
- Presunta integracion con tool calling y razonamiento multi-paso heredada del modelo base, no verificada en esta placa.
- Comportamiento "uncensored" por la abliteration del backbone de texto: se reduce el rechazo a peticiones, con implicaciones de seguridad.
- No se documentan capacidades de audio ni de thinking mode explicito.

## Casos de uso

- Prototipado de pipelines de vision-lenguaje sobre el runtime shelf: permite cargar un modelo de 30B en formato EXL3-INT8 con encoder de vision incluido y probar entradas image-text-to-text antes de evaluar la calidad final.
- Investigacion sobre cuantizacion extrema a 3.25 bpw: util para medir la degradacion de un modelo multimodal con cabezas en BF16, vision en 6 bits y QSA en sidecar BF16 frente a la variante BF16.
- Experimentos de contexto largo: si el indexer QSA se ejecuta correctamente, sirve para probar tareas de recuperacion sobre documentos extensos combinadas con imagenes.
- Analisis de seguridad y red-teaming: al ser una placa abliterated, permite estudiar como cambia el comportamiento de rechazo tras la modificacion de pesos en un modelo multimodal.
- Entornos con VRAM limitada que requieren un modelo de vision-lenguaje grande: el formato de 3.25 bpw reduce la huella respecto a BF16, aunque las cifras reales de VRAM no estan verificadas.
- Evaluacion de compatibilidad de runtimes: como artefacto de prueba para validar la carga de shards safetensors EXL3 y sidecars QSA en shelves de Muse Glimmer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las pruebas de aceptacion de respuesta a imagen, ejecucion de QSA y velocidad estan pendientes.

## Requisitos de hardware

- VRAM estimada: no disponible como dato verificado. El repositorio ocupa 15.9 GB (total_size 15.919.235.388 bytes), por lo que la carga bruta de pesos ronda ese orden de magnitud, sin contar cachés KV ni buffers de activacion; la model card advierte que no se debe inferir el tamano de pesos ni la VRAM a partir del recuento sin verificar de parametros.
- GPU recomendadas: no disponible. No hay datos de ejecucion publicados para este motor concreto.
- GPU consumer: no confirmado. Con pesos en el entorno de 15.9 GB, encajaria teoricamente en GPUs de 24 GB o mas, pero no existe validacion del autor.
- Opciones de despliegue: el formato EXL3-INT8 apunta al runtime shelf de Muse Glimmer, segun la model card. No se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; las pruebas de velocidad no se han realizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-CHiPS-Uncensored-EXL3-INT8 | 30B (sin verificar) | no disponible | safetensors EXL3-INT8 + sidecar QSA | Apache 2.0 | HF, 0 descargas, 0 likes |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B (sin verificar) | no disponible | safetensors BF16 (presumible) | no disponible en la informacion | Modelo base referenciado |
| Muse-Glimmer-1.5-30B-CHiPS-Abliterated-BF16.gguf | 30B (sin verificar) | no disponible | GGUF BF16 | no disponible en la informacion | Origen local citado por el autor |

No hay datos de rendimiento (benchmarks, latencia, calidad de cuantizacion) para realizar una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La placa esta generada pero no validada: no hay pruebas de respuestas con imagen, ejecucion de QSA ni velocidad.
- El proceso de abliteration reduce los comportamientos de seguridad del modelo base; la model card recomienda añadir guardas en la aplicacion.
- El backbone de texto proviene de una reconstruccion local en GGUF BF16, no del checkpoint original de HF: puede haber diferencias respecto al modelo donor.
- Los ficheros auxiliares (`README.md`, `GETTING_STARTED.md`) contienen informacion del modelo donor y no necesariamente coinciden con esta placa.
- La cuantizacion a 3.25 bpw puede degradar la precision numerica y la calidad generativa; no hay mediciones publicadas.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinacion especificos.
- La licencia Apache 2.0 permite uso comercial, pero el origen abliterado y la falta de validacion hacen desaconsejable su uso en produccion sin evaluacion propia.
- El recuento de parametros no esta verificado; la propia informacion advierte de no inferir tamano de pesos ni VRAM a partir de el.
- Uso experimental para el ecosistema shelf: la compatibilidad con otros runtimes no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kusurichan/Muse-Glimmer-1.5-30B-CHiPS-Uncensored-EXL3-INT8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.

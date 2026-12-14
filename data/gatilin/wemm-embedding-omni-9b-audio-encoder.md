# gatilin/wemm-embedding-omni-9b-audio-encoder

## Resumen

WeMM-Embedding-Omni-9B audio encoder es un componente extraido de forma no oficial del modelo multimodal Tencent WeMM-Embedding-Omni-9B, publicado por el usuario gatilin en Hugging Face. No se trata de un modelo completo, sino de un subconjunto de pesos que corresponde exclusivamente al codificador de audio del modelo original: la torre de 32 capas derivada de Whisper, el Q-Former, los tokens de consulta aprendibles y la proyeccion de audio. El resto del modelo (language model, codificador de vision y pipeline de embedding multimodal) no esta incluido.

El interes de esta publicacion es acotado pero concreto: permite reutilizar el frontend de audio de un modelo omni de 9B sin cargar el resto de la arquitectura, algo util para experimentar con embeddings de audio o para integrar el codificador en pipelines propios. La extraccion conserva los 545 tensores `model.audio.*` con sus nombres y valores originales, y se ha validado parcialmente en CPU con bfloat16.

Conviene subrayar que no es una release oficial de Tencent, que el repositorio no tiene descargas ni likes, y que la validacion realizada por el autor es solo parcial (no ejecuta las 32 capas del encoder ni evalua calidad de audio). Los pesos suman aproximadamente 1.078 millones de parametros y el repositorio ocupa 2.2 GB. La licencia declarada es Apache-2.0, sujeta a los avisos de terceros del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio derivado de Whisper (32 capas) + Q-Former + proyeccion de audio |
| Parametros totales | 1.078.789.640 (solo el componente de audio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el smoke test usa bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (sujeta a LICENSE y avisos de terceros del upstream) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente reproduce la rama de audio del modelo Tencent WeMM-Embedding-Omni-9B. Segun la model card, incluye el encoder de 32 capas derivado de Whisper, un Q-Former, tokens de consulta aprendibles y una proyeccion de audio. El preprocesado esperado es el de un extractor compatible con Whisper: 128 bins mel y entrada a 16 kHz. Los ficheros de `native/` contienen la implementacion upstream, mientras que `component.py` anade shims de compatibilidad para dos helpers de mascara de atencion eliminados en Transformers 5; las mascaras de cabeza no por defecto no estan soportadas por ese shim.

No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovacion tecnica del Q-Former mas alla de su presencia. La procedencia se documenta en `extraction.json` y `tensor_mapping.json`: los metadatos de shards del espejo WeChat-Vision ModelScope coinciden con el SHA-256 y el tamano de los shards oficiales de Hugging Face, aunque el shard original completo no se descargo ni se hasheo de forma independiente.

## Capacidades

- Extraccion de representaciones de audio a partir de senales de 16 kHz con 128 bins mel.
- Codificacion mediante un encoder de 32 capas derivado de Whisper.
- Agregacion de caracteristicas mediante Q-Former con tokens de consulta aprendibles.
- Proyeccion a un espacio de embedding compatible con el modelo omni original.
- Carga estricta de los 545 tensores `model.audio.*` en la implementacion nativa.
- No incluye generacion de texto, razonamiento, codigo, matematicas ni vision.
- No incluye tool calling ni capacidades de agente.
- No se documentan capacidades multilingues especificas.
- No dispone de modo thinking ni de salida de audio.

## Casos de uso

- Investigacion sobre embeddings de audio: permite obtener representaciones del frontend de audio de WeMM sin cargar el language model ni el codificador de vision, reduciendo el consumo de memoria en experimentos de retrieval o clasificacion.
- Prototipado de pipelines de audio a texto: se puede emparejar este codificador con un LLM propio para construir un sistema de transcripcion o descripcion de audio, sustituyendo la parte del modelo original que no se ha extraido.
- Analisis de similitud entre clips: usar los embeddings proyectados para tareas de busqueda por similitud o clustering de audio en un corpus propio.
- Integracion en sistemas de moderacion de audio: el codificador puede alimentar clasificadores posteriores para detectar contenido sensible en grabaciones, siempre que se valide la calidad del componente de forma independiente.
- Estudio de arquitecturas multimodales: sirve como referencia para analizar como se conecta un encoder Whisper con un Q-Former y una proyeccion dentro de un modelo omni de 9B.
- Reproduccion de experimentos academicos: al conservar nombres y valores de los tensores, facilita comparaciones con el modelo upstream en tareas de evaluacion de embeddings de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion descrita es un smoke test en CPU con bfloat16 sobre un WAV corto de 16 kHz, que procesa las dos capas convolucionales, las embeddings de posicion, la primera capa del encoder sobre 16 tokens, el Q-Former sobre cinco tokens resultantes y la proyeccion. El autor indica que las salidas fueron finitas, pero no se ejecutan las 32 capas del encoder, ni el flujo completo de audio, ni la cabeza de embedding multimodal, ni se evalua la calidad del habla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 1.078 millones de parametros, en bfloat16 los pesos ocupan aproximadamente 2.2 GB, a los que hay que sumar activaciones y buffers del encoder.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, una GPU consumer con 8 GB o mas deberia poder alojar los pesos en bfloat16, aunque no se ha verificado.
- Cabe en GPU consumer: probablemente si, en funcion del lote y de la longitud de audio, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: la model card solo documenta la carga mediante `component.py` y `load_audio('.')` con `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gatilin/wemm-embedding-omni-9b-audio-encoder | 1.078 M (solo audio) | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| tencent/WeMM-Embedding-Omni-9B | 9B (modelo completo) | no disponible | no disponible | Hugging Face (oficial) |
| Whisper (familia) | variable (tiny a large) | no disponible | MIT (segun variante) | Hugging Face y OpenAI |

La comparacion con Whisper es solo orientativa por la base arquitectonica del encoder; no se dispone de datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo completo: carece de language model, codificador de vision y pipeline de embedding multimodal, por lo que no puede usarse como sustituto del modelo original.
- Es una exportacion no oficial; no cuenta con el respaldo de Tencent.
- La validacion es parcial: no se ejecutan las 32 capas del encoder, el flujo completo de audio ni la cabeza de embedding, y no se evalua la calidad del habla.
- El shim de compatibilidad solo se ha probado en el alcance descrito y no soporta mascaras de cabeza no por defecto.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma del componente.
- El shard original completo no se descargo ni se hasheo de forma independiente; la verificacion se basa en metadatos del espejo ModelScope.
- La licencia Apache-2.0 esta sujeta a la LICENSE y a los avisos de terceros del upstream, que conviene revisar antes de un uso comercial.
- No hay descargas ni likes registrados, lo que reduce la evidencia de uso en produccion.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar un despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatilin/wemm-embedding-omni-9b-audio-encoder
- Modelo base oficial: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Revision upstream referenciada: `3a0bb3ad6f99e43d7174fc5b7326e6bb8c43c64a`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.

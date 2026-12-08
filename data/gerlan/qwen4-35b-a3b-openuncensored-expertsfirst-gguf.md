# Gerlan/Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF

## Resumen

Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF es una cuantizacion GGUF de precision mixta, publicada por el usuario Gerlan, del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored. Se trata de un modelo de mezcla de expertos (MoE) de la familia Qwen4 con 55.518.065.792 parametros totales segun los pesos en safetensors del modelo base, de los cuales solo un subconjunto se activa por token (la nomenclatura A3B sugiere unos 3.000 millones de parametros activos). El pipeline declarado es image-text-to-text, por lo que incorpora un proyector de vision.

El objetivo de esta publicacion no es ofrecer un modelo nuevo, sino un empaquetado concreto para inferencia local en hardware modesto: un equipo con RTX 3060 de 12 GB de VRAM y 32 GB de RAM. Para ello aplica una estrategia de "experts-first" que separa los tensores de los expertos enrutados en los dos primeros shards (12,07 GB) y deja la tabla de embeddings por capa (11,52 GB) en un tercer shard, de modo que el runtime pueda mantener en GPU la parte critica y descargar a host el resto.

La relevancia es doble: por un lado demuestra que un MoE de ~55.000 millones de parametros puede ejecutarse en una GPU de consumo con cuantizaciones agresivas (IQ2_XS, IQ2_S, IQ4_NL) y comparticion de memoria host; por otro, se apoya en un runtime poco habitual, RustingStrata, y en una receta de cuantizacion reproducible documentada con benchmarks locales. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), pipeline image-text-to-text con proyector de vision |
| Parametros totales | 55.518.065.792 (safetensors del modelo base) |
| Parametros activos | aproximadamente 3.000 millones (denominacion A3B; no confirmado en la model card) |
| Longitud de contexto | 65.536 tokens de capacidad en el preset de referencia (configurado, no limite maximo del modelo) |
| Tipos de cuantizacion | IQ2_XS (gate y up de expertos enrutados), IQ2_S (down de expertos enrutados), IQ4_NL (tabla de embeddings), Q8_0 (proyector de vision y cache KV) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards numerados mas un fichero separado para el proyector de vision) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de la familia Qwen4, con 40 capas MoE segun la model card. La publicacion de Gerlan no entrena ni afina el modelo: parte del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored (licencia Apache 2.0) y aplica una cuantizacion mixta. De los 890 tensores del modelo, 78 fueron editados en el fork upstream y se cuantizaron desde los pesos BF16 de dicho fork; los 804 restantes reutilizan las cargas cuantizadas del build ExpertsFirst original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion tecnica principal es el empaquetado "experts-first": los tensores de los expertos enrutados se aislan en los dos primeros shards (75 y 45 tensores respectivamente, 12,07 GB en total) para que el runtime los cargue en la arena de GPU, mientras que la tabla de embeddings por capa (11,52 GB en IQ4_NL) queda en un tercer shard. El runtime RustingStrata habilita la comparticion de memoria host para las 40 capas MoE, lo que permite que un MoE de este tamano funcione en 12 GB de VRAM. El proyector de vision se distribuye como fichero Q8_0 independiente de 614 MB.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational" del repositorio.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), mediante el proyector de vision Q8_0.
- Razonamiento con modo de pensamiento desactivable: la model card menciona generacion "with reasoning disabled", lo que implica soporte de etiquetas think en el modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Variante "uncensored": el checkpoint upstream elimina o relaja los filtros de rechazo del modelo original, segun la denominacion del repositorio.

## Casos de uso

- Inferencia local en GPU de consumo: el empaquetado esta disenado explicitamente para una RTX 3060 de 12 GB con 32 GB de RAM, lo que permite ejecutar un MoE de ~55.000 millones de parametros en un equipo de sobremesa sin GPU de datacenter. Adecuado para prototipado e investigacion en local.
- Procesamiento de documentos con imagenes: al incluir proyector de vision, puede emplearse para extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en un flujo image-text-to-text.
- Conversacion multi-turno con contexto largo: el preset de referencia configura 65.536 tokens de capacidad de contexto, suficiente para mantener conversaciones extensas o analizar documentos largos en una sola sesion.
- Evaluacion de modelos sin censura: util para investigadores que necesitan estudiar el comportamiento de un modelo sin los filtros de rechazo del checkpoint original, comparando respuestas frente a la version censurada.
- Pruebas de cuantizacion extrema: sirve como banco de pruebas para medir la degradacion de calidad de IQ2_XS e IQ2_S en un MoE grande, con datos de benchmark locales publicados (50,03 tokens/s en frio, 65,32 tokens/s en caliente).
- Despliegue con API compatible OpenAI: el preset de RustingStrata expone un endpoint en http://127.0.0.1:18787/v1, lo que permite integrarlo en herramientas que hablan el protocolo de la API de OpenAI sin cambios de codigo.
- Experimentacion con runtimes alternativos: caso de uso para desarrolladores interesados en RustingStrata como alternativa a llama.cpp u Ollama, con instrucciones de instalacion y un preset reproducible.

## Benchmarks y rendimiento

La model card publica un benchmark local de velocidad de decodificacion, no de calidad. Entorno: Windows 11 Pro, Intel Core i7-9700F, 32 GB de RAM, RTX 3060 de 12 GB, RustingStrata v1.5.1, contexto de 65.536 tokens, cache KV en Q8, una peticion simultanea, 4 hilos y host share 2. Prompt de 32.744 tokens, generacion de 256 tokens con razonamiento desactivado.

| Cache de prompt | Ejecuciones | Tokens/s de decodificacion | Tiempo hasta el primer token |
|---|---:|---:|---:|
| Frio | 1 | 50,03 | 34,78 s |
| Caliente | 3 | 65,32 (mediana) | 0,197 s (mediana) |

Las muestras en caliente fueron 58,99, 65,32 y 67,47 tokens/s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12 GB es suficiente para los dos primeros shards (12,07 GB) con comparticion de memoria host activada; el tercer shard (11,52 GB) y el proyector de vision (614 MB) se gestionan fuera de la arena de GPU.
- RAM del sistema: 32 GB segun el equipo de referencia; imprescindible para alojar los tensores descargados a host.
- GPU recomendadas: RTX 3060 de 12 GB es el objetivo minimo documentado. GPUs con mas VRAM (RTX 4090, A100, H100) permitirian mantener mas shards en GPU y reducir la dependencia de host share, aunque no se han publicado mediciones en esas configuraciones.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB con el preset documentado.
- Opciones de despliegue: RustingStrata 1.6.1 o superior (runtime de referencia, con el preset strata.toml incluido). No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput: 50,03 tokens/s en frio y 65,32 tokens/s en caliente con el hardware de referencia; tiempo hasta el primer token de 34,78 s en frio y 0,197 s con cache de prompt.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OpenUncensored-ExpertsFirst (este) | 55.518.065.792 | 65.536 configurados en el preset | Apache 2.0 | GGUF IQ2 mixto | Optimizado para RTX 3060 de 12 GB; runtime RustingStrata |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 55.518.065.792 | no disponible | Apache 2.0 | safetensors/BF16 | Checkpoint de origen sin cuantizar; requiere mucha mas VRAM |
| Build ExpertsFirst original | 55.518.065.792 | no disponible | Apache 2.0 | GGUF IQ2 mixto | Mismo empaquetado sin el fork OpenUncensored (804 tensores reutilizados) |

No se dispone de datos de benchmarks de calidad para establecer una comparacion de rendimiento con alternativas de la misma categoria. La comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion IQ2_XS e IQ2_S es muy agresiva (2 bits por peso en los expertos enrutados); es previsible una degradacion de calidad frente al checkpoint BF16, aunque no se han publicado mediciones.
- El modelo es una variante "uncensored": puede generar contenido que el modelo original rechazaria. No es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no evaluado en la informacion disponible; inherente a los modelos de lenguaje de gran tamano.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingue sin evaluacion.
- Dependencia de un runtime especifico (RustingStrata) y de un preset concreto; la compatibilidad con otras herramientas de inferencia no esta documentada.
- El benchmark de velocidad se ejecuto con un limite de CPU del 60 por ciento mediante Windows Job Object y con razonamiento desactivado; los numeros no son directamente extrapolables a otros entornos.
- La model card indica que el modelo base tiene 35B en el nombre pero los safetensors declaran 55.518.065.792 parametros totales; conviene verificar la discrepancia antes de dimensionar el despliegue.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la naturaleza "uncensored" puede implicar obligaciones adicionales segun la jurisdiccion y el caso de uso.
- El repositorio no tiene likes y registra 1.291 descargas en el momento de la consulta; se trata de una publicacion reciente (diciembre de 2026) sin validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gerlan/Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF
- Checkpoint base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision concreta del checkpoint base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Release RustingStrata 1.6.1: https://github.com/RustingStudio/RustingStrata/releases/tag/v1.6.1
- PR de correccion CUDA para Windows: https://github.com/RustingStudio/RustingStrata/pull/227

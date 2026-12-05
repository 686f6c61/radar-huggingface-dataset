# gerlanss/Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF

## Resumen

Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF es una cuantizacion GGUF de precision mixta de un checkpoint Qwen4-35B-A3B "uncensored" (sin filtros de rechazo), publicada por el usuario gerlanss bajo el preset ExpertsFirst de su runtime RustingStrata. El modelo base es OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante afinada del Qwen4-35B-A3B original que elimina los comportamientos de rechazo. Se trata de un modelo de mezcla de expertos (MoE) con 55.518.065.792 parametros totales segun los safetensors del checkpoint base, aunque la nomenclatura del nombre hace referencia a 35B-A3B (35.000 millones totales, 3.000 millones activos por token).

La publicacion esta disenada especificamente para inferencia local en hardware modesto: el autor documenta una ejecucion funcional en una RTX 3060 de 12 GB de VRAM con 32 GB de RAM de sistema en Windows 11. Para lograrlo, aplica cuantizaciones agresivas (IQ2_XS e IQ2_S) a las proyecciones de los expertos enrutados, mientras mantiene el resto de pesos y la tabla de embeddings en precisiones mayores (IQ4_NL). El resultado son tres shards que suman 23,59 GB, mas un proyector de vision separado de 614 MB en Q8_0.

La relevancia de esta ficha es doble: por un lado documenta un caso real de empaquetado MoE orientado a VRAM limitada; por otro, advierte de que el modelo depende de un runtime propietario (RustingStrata) con un parche especifico de CUDA host-share, lo que limita su portabilidad frente a llama.cpp u Ollama. La licencia declarada es Apache 2.0, heredada del checkpoint fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; 40 capas MoE segun la model card; soporte de vision mediante proyector separado |
| Parametros totales | 55.518.065.792 (safetensors del checkpoint base); la nomenclatura del nombre indica 35B-A3B |
| Parametros activos | No disponible con precision; el nombre sugiere ~3.000 millones activos por token |
| Longitud de contexto | 65.536 tokens de capacidad en el preset documentado (Q8 KV cache) |
| Tipos de cuantizacion | IQ2_XS (gate y up de expertos enrutados), IQ2_S (down de expertos), IQ4_NL (tabla de embeddings por capa), Q8_0 (proyector de vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards + 1 fichero de proyector de vision) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 40 capas MoE, segun se detalla en la model card al describir el host share aplicado a todas ellas. La publicacion no incluye informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el afinado "uncensored" empleo RLHF, DPO u otra tecnica; esos datos corresponden al checkpoint base OpenUncensored/Qwen4-35B-A3B-Uncensored, que no se detalla en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento sino en el empaquetado: el preset ExpertsFirst separa los tensores de los expertos enrutados en los dos primeros shards (75 tensores en el shard 1, 45 mas el resto de pesos en el shard 2) y aisla la tabla de embeddings por capa (11,52 GB) en un tercer shard en IQ4_NL. Las proyecciones gate y up de los expertos usan IQ2_XS y las down usan IQ2_S, mientras que los 78 tensores editados por el fork se cuantizaron desde BF16 y los 804 tensores sin cambios reutilizan el payload cuantizado del build ExpertsFirst original. El runtime RustingStrata aplica host share (memoria de sistema como extension de VRAM) en las 40 capas MoE, lo que permite cargar los dos primeros shards (12,07 GB) en la arena local de una GPU de 12 GB.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de razonamiento desactivable (el benchmark se ejecuto con reasoning disabled).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante un proyector de vision separado en Q8_0.
- Mezcla de expertos con enrutamiento por token en 40 capas, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano total.
- Comportamiento "uncensored": el checkpoint base elimina los rechazos por contenido, orientado a casos de uso sin filtros.
- Compatibilidad con endpoints estilo OpenAI (`/v1`) a traves del servidor RustingStrata.
- Soporte de prompt caching: en el benchmark, las repeticiones en caliente reutilizaron 32.739 de 32.744 tokens del prompt.
- Capacidades multilingues: no disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de gama media: el caso documentado es una RTX 3060 de 12 GB con 32 GB de RAM, ejecutando el modelo completo con host share. Adecuado para desarrolladores que quieren probar un MoE grande sin GPU de datacenter.
- Prototipado de asistentes conversacionales sin filtros: el checkpoint uncensored permite construir dialogos multi-turno sobre temas que los modelos alineados rechazan, con 65.536 tokens de contexto.
- Procesamiento de documentos largos con imagen: el pipeline image-text-to-text y el contexto de 65.536 tokens permiten analizar capturas, diagramas o paginas escaneadas junto a texto extenso en una sola peticion.
- Evaluacion de tecnicas de cuantizacion MoE: la separacion por precisiones (IQ2_XS, IQ2_S, IQ4_NL, Q8_0) sirve como banco de pruebas para medir el impacto de cuantizar expertos a 2 bits manteniendo embeddings a 4 bits.
- Despliegue de un endpoint local compatible con OpenAI: el servidor RustingStrata expone `http://127.0.0.1:18787/v1`, lo que permite conectar clientes existentes sin adaptadores.
- Investigacion sobre alineacion y censura: comparar las respuestas de esta variante uncensored frente al Qwen4-35B-A3B original en tareas sensibles, con fines de analisis de sesgos y filtros.
- Generacion asistida con cache de prompt: con tiempos de primer token de 0,197 s en caliente frente a 34,78 s en frio, es viable en flujos interactivos que reutilizan un contexto fijo largo.

## Benchmarks y rendimiento

Los unicos datos publicados son los del benchmark local del autor, no benchmarks academicos. Entorno: Windows 11 Pro, Intel Core i7-9700F, 32 GB RAM, RTX 3060 12 GB, RustingStrata v1.5.1, contexto de 65.536 tokens, KV cache Q8, una peticion simultanea, 4 hilos, host share 2, MTP desactivado. Prompt de 32.744 tokens, generacion de 256 tokens.

| Cache de prompt | Ejecuciones | Tokens/s de decodificacion | Tiempo al primer token |
|---|---:|---:|---:|
| Frio | 1 | 50,03 | 34,78 s |
| Caliente | 3 | 65,32 (mediana) | 0,197 s (mediana) |

Muestras en caliente en orden: 58,99, 65,32 y 67,47 tokens/s. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el preset esta disenado para 12 GB de VRAM; los dos primeros shards suman 12,07 GB y se cargan en la arena local, con host share en las 40 capas MoE para el resto.
- RAM de sistema: 32 GB documentados como suficientes en la configuracion de prueba; la tabla de embeddings de 11,52 GB y el host share consumen memoria de sistema.
- GPU: RTX 3060 12 GB verificada. No hay datos publicados para A100, H100 o RTX 4090 con este preset.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con 32 GB de RAM; no se documenta en GPUs con menos VRAM.
- Despliegue: exclusivamente mediante RustingStrata (build parcheado con el fix de CUDA host-share, instalador de Windows o ZIP portable). No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Almacenamiento: 23,59 GB de shards mas 614 MB del proyector de vision.
- Latencia y throughput: 50,03 tokens/s en frio y 65,32 tokens/s en caliente en la configuracion indicada; primer token de 0,197 s con cache.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el checkpoint base es OpenUncensored/Qwen4-35B-A3B-Uncensored (Apache 2.0), del que esta publicacion es una cuantizacion; no se dispone de sus metricas.

## Limitaciones y advertencias

- Dependencia de un runtime no estandar: requiere RustingStrata con un parche especifico de CUDA host-share; no hay evidencia de funcionamiento en llama.cpp, Ollama o vLLM.
- Portabilidad limitada a Windows: el instalador y el ZIP documentados son para Windows; no se detalla soporte en Linux o macOS.
- Cuantizacion agresiva de expertos a 2 bits (IQ2_XS e IQ2_S): es previsible una perdida de calidad frente al checkpoint BF16, aunque el autor no publica comparativas de perplexity.
- Modelo uncensored: el checkpoint base elimina los rechazos, lo que implica riesgo de generar contenido danino, ilegal o sesgado sin salvaguardas. No apto para produccion orientada al publico sin moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; los modelos MoE cuantizados a 2 bits pueden degradar el razonamiento.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingue.
- Contexto: los 65.536 tokens son la capacidad configurada del preset, no necesariamente el maximo nativo del modelo base.
- Rendimiento medido con una sola peticion simultanea y 4 hilos: el throughput en concurrencia no esta documentado.
- Licencia Apache 2.0 heredada del checkpoint fuente, pero la publicacion no aclara si el afinado uncensored anade restricciones adicionales; conviene revisar el NOTICE del repo.
- Descargas y likes a cero en el momento de la consulta: ecosistema minimo, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gerlanss/Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF
- Checkpoint base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision del checkpoint fuente: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- Runtime RustingStrata (instalador Windows y ZIP portable): https://github.com/gerlanss/RustingStrata/releases/tag/windows-host-share-1.5.2.1
- Repositorio RustingStrata: https://github.com/RustingStudio/RustingStrata

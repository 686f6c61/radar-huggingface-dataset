# gerlanss/Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-IQ2-Mixed-GGUF

## Resumen

Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-IQ2-Mixed-GGUF es una cuantizacion GGUF de precision mixta publicada por el usuario gerlanss sobre el checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez derivado de la familia Qwen4 en su variante MoE de 35B con aproximadamente 3B de parametros activos. El objetivo es claro: hacer viable la inferencia local de un modelo de mezcla de expertos de gran tamano en una GPU de consumo con 12 GB de VRAM (RTX 3060) apoyandose en RAM del sistema, mediante un empaquetado denominado ExpertsFirst y el runtime RustingStrata.

El artefacto no es un modelo nuevo ni un fine-tuning desde cero, sino una receta de cuantizacion agresiva (IQ2_XS, IQ2_S e IQ4_NL) combinada con una disposicion de shards optimizada para cargar primero los tensores de expertos enrutados y liberar el resto de pesos a memoria anfitriona. El repositorio pesa 24,2 GB y el paquete principal ocupa 23,59 GB, con un proyector de vision separado de 614 MB en Q8_0, lo que confirma que el pipeline es image-text-to-text.

Su relevancia actual es practica: demuestra que un MoE de ~55,5 mil millones de parametros totales (dato real de safetensors) puede ejecutarse con decodificacion de decenas de tokens por segundo en hardware modesto, a costa de una perdida de calidad notable por la cuantizacion a 2 bits de los expertos y de un ecosistema de herramientas poco extendido (RustingStrata en lugar de llama.cpp o vLLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 40 capas MoE segun la model card |
| Parametros totales | 55.518.065.792 (~55,5B) |
| Parametros activos | ~3B (denominacion A3B del nombre del modelo) |
| Longitud de contexto | 65.536 tokens (capacidad configurada en el preset de referencia) |
| Tipos de cuantizacion | IQ2_XS (gate y up de expertos enrutados), IQ2_S (down de expertos), IQ4_NL (tabla de embeddings por capa), Q8_0 (proyector de vision), cache KV en Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards + proyector de vision separado) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 40 capas MoE, segun se describe en la model card del paquete. La variante A3B implica que, aunque el total de parametros ronda los 55,5B, solo una fraccion pequena (del orden de 3B) se activa por token, lo que reduce el coste computacional de la decodificacion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponderia al checkpoint original de Qwen4 y al fork OpenUncensored, y no se incluye en la informacion disponible.

La innovacion tecnica de este paquete es el empaquetado ExpertsFirst: los shards 1 y 2 (12,07 GB en total) agrupan primero los tensores de expertos enrutados (75 y 45 tensores respectivamente) y el shard 3 contiene la tabla de embeddings por capa de 11,52 GB en IQ4_NL. Esta separacion permite al runtime cargar los expertos en la arena de GPU y mantener el resto en memoria anfitriona, con host share habilitado para las 40 capas MoE. Los 78 tensores modificados en el fork upstream se cuantizaron desde pesos BF16, mientras que los 804 tensores sin cambios reutilizan las cargas cuantizadas del build ExpertsFirst original.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta conversational del repositorio.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de vision Q8_0 de 614 MB.
- Razonamiento y modo de pensamiento: la model card menciona ejecucion con reasoning deshabilitado en los benchmarks, lo que implica que el modelo soporta un modo de razonamiento activable.
- Generacion de codigo y matematicas: capacidad heredada del modelo base Qwen4, no verificada de forma independiente en este paquete.
- Contenido sin censura: el fork OpenUncensored elimina los filtros de rechazo del checkpoint original, orientado a investigacion sobre alineamiento y seguridad.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el caso de diseno principal. Un investigador con una RTX 3060 de 12 GB y 32 GB de RAM puede servir el modelo con contexto de 65.536 tokens y obtener entre 50 y 65 tokens por segundo en decodificacion, suficiente para prototipado y experimentacion sin depender de la nube.
- Investigacion sobre alineamiento y seguridad: al tratarse de una variante sin censura, es util para estudiar comportamientos de rechazo, sesgos residuales y eficacia de tecnicas de moderacion externas sobre un modelo base de gran tamano.
- Procesamiento de documentos con imagen: el proyector de vision permite extraer informacion de capturas, formularios escaneados o diagramas combinados con texto largo, aprovechando la ventana de 65.536 tokens para documentos extensos.
- Evaluacion de tecnicas de cuantizacion extrema: el paquete mezcla IQ2_XS, IQ2_S e IQ4_NL en funcion de la sensibilidad de cada tensor, lo que lo convierte en un banco de pruebas para medir la degradacion de calidad a 2 bits en arquitecturas MoE.
- Desarrollo de pipelines offline y entornos air-gapped: al ejecutarse con un binario local y pesos descargables, encaja en escenarios sin conectividad donde no se puede recurrir a APIs externas.
- Generacion de texto asistida por razonamiento en local: con el modo de razonamiento activado, puede emplearse para tareas de analisis y sintesis que requieran cadenas de pensamiento, aceptando la penalizacion de latencia adicional.
- Reproduccion de benchmarks de hardware: el repositorio incluye benchmark.json con hash del ejecutable y mediciones por ejecucion, util para comparar configuraciones de host share, hilos y cache KV.

## Benchmarks y rendimiento

Los unicos datos publicados son los del benchmark local del autor, ejecutado en Windows 11 Pro con Intel Core i7-9700F, 32 GB de RAM y RTX 3060 de 12 GB, usando RustingStrata v1.5.1, contexto de 65.536 tokens, cache KV en Q8, una peticion simultanea, 4 hilos, host share 2 y MTP deshabilitado. Cada ejecucion uso un prompt de texto de 32.744 tokens y genero 256 tokens con razonamiento deshabilitado.

| Cache de prompt | Ejecuciones | Decodificacion (tokens/s) | Tiempo hasta el primer token |
|---|---:|---:|---:|
| Frio | 1 | 50,03 | 34,78 s |
| Caliente | 3 | 65,32 (mediana) | 0,197 s (mediana) |

Las muestras individuales en caliente fueron 58,99, 65,32 y 67,47 tokens/s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB son suficientes para los shards de expertos (12,07 GB) con host share activado; el resto de pesos reside en RAM del sistema.
- RAM del sistema: 32 GB es la configuracion de referencia; se recomienda ese minimo para mantener la tabla de embeddings de 11,52 GB y el resto de tensores en memoria anfitriona.
- GPU recomendadas: RTX 3060 de 12 GB es el objetivo declarado; GPUs con mas VRAM (RTX 4090, A100, H100) permitirian cargar mas tensores en dispositivo y reducir la dependencia de host share, aunque no hay mediciones publicadas para esas configuraciones.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB con 32 GB de RAM, segun el benchmark del autor.
- Opciones de despliegue: RustingStrata 1.6.1 o superior (runtime de referencia, con binario Windows x86_64 y preset strata.toml). No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput: 50,03 tokens/s en frio y 65,32 tokens/s en caliente con cache de prompt; tiempo hasta el primer token de 34,78 s en frio y 0,197 s en caliente con 32.739 tokens reutilizados.
- API: el preset expone un endpoint compatible con OpenAI en http://127.0.0.1:18787/v1.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---:|---|---|---|
| Este paquete (Qwen4-35B-A3B OpenUncensored ExpertsFirst IQ2) | ~55,5B | ~3B | 65.536 | Apache 2.0 | GGUF | Cuantizacion mixta IQ2/IQ4, runtime RustingStrata |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (checkpoint fuente) | ~55,5B | ~3B | no disponible | Apache 2.0 | safetensors/BF16 | Sin cuantizar; requiere mucha mas VRAM/RAM |
| Qwen4-35B-A3B (modelo base original) | ~55,5B | ~3B | no disponible | no disponible | no disponible | Con censura y alineamiento originales |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: los expertos enrutados se cuantizan a IQ2_XS e IQ2_S, niveles muy agresivos que degradan la coherencia, el razonamiento y la fidelidad factual respecto al checkpoint BF16.
- Modelo sin censura: el fork OpenUncensored elimina los filtros de rechazo, por lo que puede generar contenido danino, ilegal o sesgado; requiere moderacion externa en cualquier despliegue con usuarios.
- Riesgo de alucinacion: agravado por la cuantizacion a 2 bits y por la falta de benchmarks de calidad publicados que permitan acotar la magnitud del deterioro.
- Idiomas: no se especifican los idiomas soportados; no se puede asumir un rendimiento multilingue equivalente al del modelo base.
- Ecosistema limitado: depende de RustingStrata, un runtime poco extendido con binario principal para Windows x86_64; el soporte en Linux, macOS u otros backends no esta documentado.
- Requisito de RAM: aunque cabe en 12 GB de VRAM, necesita 32 GB de RAM del sistema y host share activado en las 40 capas MoE, lo que introduce latencia adicional y dependencia del ancho de banda PCIe.
- Reproducibilidad: el benchmark se ejecuto con una version parcheada del runtime (v1.5.1 con fix de Windows), no con la version estable publicada.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo sin censura ni sobre el cumplimiento normativo en jurisdicciones concretas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gerlanss/Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-IQ2-Mixed-GGUF
- Checkpoint fuente: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision concreta del checkpoint fuente: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Release RustingStrata 1.6.1: https://github.com/RustingStudio/RustingStrata/releases/tag/v1.6.1
- Pull request con fix CUDA en Windows: https://github.com/RustingStudio/RustingStrata/pull/227

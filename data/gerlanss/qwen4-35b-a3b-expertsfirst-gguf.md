# gerlanss/Qwen4-35B-A3B-ExpertsFirst-GGUF

## Resumen

Qwen4-35B-A3B-ExpertsFirst-GGUF es una cuantización experimental en formato GGUF del checkpoint Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de tipo image-text-to-text publicado por Alibaba Qwen. La versión que nos ocupa la firma el usuario gerlanss (Gerlan) bajo el paraguas de su empaquetado "ExpertsFirst", que reorganiza los tensores cuantizados por rol (expertos enrutados en los primeros shards, resto de pesos y tabla de embeddings después) para permitir inferencia local en hardware modesto.

El objetivo declarado es ejecutar el modelo en una RTX 3060 de 12 GB de VRAM con 32 GB de RAM de sistema, algo imposible con los pesos originales en bf16. Para ello se aplica una cuantización mixta de precisión muy agresiva (IQ2_XS en proyecciones gate y up de los expertos, IQ2_S en down, IQ4_NL en la tabla de embeddings) guiada por una importance matrix local, y se separa el proyector de visión en un fichero Q8_0 independiente de 614 MB.

El resultado es un paquete de unos 23,59 GB repartido en tres shards más el proyector, pensado para el runtime RustingStrata (no para llama.cpp estándar) y con un preset que habilita host share en las 40 capas MoE. Es relevante ahora porque demuestra una vía práctica de servir un MoE multimodal de gran tamaño en GPU de consumo, a costa de una pérdida de calidad no cuantificada por el autor y de una dependencia fuerte de un runtime poco extendido.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal image-text-to-text, transformer con 40 capas MoE |
| Parametros totales | 55.518.065.792 (55,5 mil millones, según safetensors del modelo base) |
| Parametros activos | 3B (según el sufijo A3B del nombre; no verificado en la información disponible) |
| Longitud de contexto | 65.536 tokens de capacidad en el preset de referencia |
| Tipos de cuantizacion | Mixta: IQ2_XS (gate/up de expertos enrutados), IQ2_S (down de expertos), IQ4_NL (tabla de embeddings), Q8_0 (proyector de visión), caché KV Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards + proyector de visión separado) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas MoE, según se desprende del preset de inferencia que habilita host share "para las 40 capas MoE". La nomenclatura A3B indica aproximadamente 3 mil millones de parámetros activos por token, aunque el autor de la cuantización no detalla la configuración exacta de expertos (número total, tamaño de cada experto, política de enrutamiento). El checkpoint incluye un proyector de visión, lo que confirma su naturaleza multimodal image-text-to-text.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del checkpoint original de Qwen, que no se incluye en la información proporcionada. La innovación técnica de esta ficha no está en el entrenamiento sino en el empaquetado: cuantización guiada por importance matrix local, repackaging de tensores por rol ("ExpertsFirst") y un preset para el runtime RustingStrata que combina memoria de GPU y host mediante host share y un límite de CPU del 60 % vía Job Object de Windows.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de razonamiento desactivable (el benchmark se ejecutó con reasoning disabled).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de visión Q8_0 incluido como fichero aparte.
- Capacidad de contexto largo: el preset configura 65.536 tokens y el benchmark usa un prompt de 32.744 tokens.
- Reutilización de caché de prompt (prompt caching) con reuso de hasta 32.739 tokens en ejecuciones en caliente.
- Inferencia MoE con offload parcial a memoria de host en las 40 capas MoE.
- Soporte de decodificación especulativa MTP en el runtime, aunque desactivada en el preset de referencia.
- Servidor compatible con API estilo OpenAI en http://127.0.0.1:18786/v1 al lanzarse con el preset.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE multimodal en una RTX 3060 de 12 GB: el paquete está dimensionado explícitamente para ese perfil (12 GB VRAM + 32 GB RAM), de modo que un desarrollador individual puede servir el modelo en su estación de trabajo sin GPU de datacenter.
- Procesamiento de documentos largos con imagen y texto: con 65.536 tokens de contexto y un prompt de referencia de 32.744 tokens, encaja en tareas de análisis de informes, contratos o expedientes que combinan páginas escaneadas y texto.
- Asistente conversacional con caché de prompt: la reutilización de 32.739 tokens reduce el time to first token de 34,58 s en frío a 0,201 s en caliente, lo que hace viable un chat multi-turno sobre un mismo documento largo.
- Prototipado y evaluación de modelos MoE multimodales: al ser una cuantización IQ2 mixta, sirve para explorar el comportamiento del modelo base antes de comprometer hardware mayor, aceptando la pérdida de calidad asociada.
- Despliegue de un endpoint compatible con la API de OpenAI en local: el preset expone /v1 en el puerto 18786, lo que permite conectar clientes y frameworks existentes sin adaptadores propios.
- Experimentación con cuantización extrema: el empaquetado ExpertsFirst y la importance matrix local son un caso de estudio reproducible para quienes investigan técnicas de compresión de MoE.
- Automatización de tareas por lotes en Windows: con 59,36 tokens/s de decodificación en caliente y ejecución de una petición a la vez, es adecuado para pipelines nocturnos de generación sobre lotes de prompts largos.

## Benchmarks y rendimiento

El autor publica un benchmark local de inferencia (no de calidad). Entorno: Windows 11 Pro, Intel Core i7-9700F, 32 GB RAM, RTX 3060 12 GB, RustingStrata v1.5.1 con parche de Windows, contexto 65.536, caché KV Q8, una petición simultánea, 4 hilos, host share 2, MTP desactivado. Prompt de 32.744 tokens, 256 tokens generados, razonamiento desactivado.

| Caché de prompt | Ejecuciones | Tokens/s de decodificación | Time to first token |
|---|---:|---:|---:|
| Frío | 1 | 50,33 | 34,58 s |
| Caliente | 3 | 59,36 (mediana) | 0,201 s (mediana) |

Muestras en caliente en orden de ejecución: 63,81, 58,42 y 59,36 tokens/s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB en el perfil objetivo declarado; los dos primeros shards suman 12,07 GB y se cargan en la arena de GPU, con el resto en memoria de host.
- RAM de sistema: 32 GB en el equipo de referencia; el shard de embeddings IQ4_NL ocupa 11,52 GB y el proyector de visión 614 MB adicionales.
- GPU recomendadas: RTX 3060 12 GB como mínimo validado por el autor. Para GPU de mayor VRAM (RTX 4090 24 GB, A100, H100) no hay datos publicados; presumiblemente permitirían reducir el host share, pero no está verificado.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, con offload de las 40 capas MoE a memoria de host.
- Opciones de despliegue: RustingStrata 1.6.1 o superior (runtime de referencia, con el preset strata.toml y el binario rustingstrata-windows-x86_64.exe). No se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI; el repackaging ExpertsFirst y el host share son específicos de RustingStrata.
- Latencia y throughput: 50,33 tokens/s en frío y 59,36 tokens/s de mediana en caliente; TTFT de 34,58 s en frío y 0,201 s en caliente con reutilización de caché.
- Almacenamiento: repositorio de 24,2 GB; descarga de los tres shards numerados junto con el proyector y el preset, conservando los nombres publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ExpertsFirst-GGUF (esta ficha) | 55,5B totales / ~3B activos | 65.536 (preset) | 59,36 tok/s en caliente, TTFT 0,201 s (RTX 3060) | Apache 2.0 | GGUF en HF, runtime RustingStrata |
| Qwen/Qwen4-35B-A3B (checkpoint original) | 55,5B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | Pesos originales en HF |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantización IQ2_XS/IQ2_S en los expertos es extremadamente agresiva; el autor no publica ninguna evaluación de degradación de calidad frente al checkpoint original, por lo que la pérdida de precisión es desconocida y potencialmente significativa.
- El paquete depende de un runtime concreto, RustingStrata, y de un preset propietario; no hay evidencia de que funcione en llama.cpp, Ollama, vLLM u otros motores habituales.
- El benchmark se ejecutó en Windows 11 con un parche específico de host share CUDA; el comportamiento en Linux o con otras versiones del runtime no está documentado.
- Una sola petición simultánea, 4 hilos y host share 2 configuran un throughput limitado; no hay datos de concurrencia ni de escalado multi-usuario.
- El modelo base es multimodal, pero el proyector de visión se distribuye como fichero separado y el preset activa STRATA_VISION_CPU=1, lo que sugiere procesamiento de visión en CPU y latencias adicionales no medidas.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad ni de tasas de alucinación para esta cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingüe sin datos del checkpoint original.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE y la atribución exigida a Gerlan y a RustingStrata (Vasyl Trefilov) antes de redistribuir.
- El modelo se distribuye como versión experimental v0.1; no hay garantías de mantenimiento ni de compatibilidad futura con el runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gerlanss/Qwen4-35B-A3B-ExpertsFirst-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint fuente concreto: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Release RustingStrata 1.6.1: https://github.com/RustingStudio/RustingStrata/releases/tag/v1.6.1
- PR del parche de host share CUDA en Windows: https://github.com/RustingStudio/RustingStrata/pull/227

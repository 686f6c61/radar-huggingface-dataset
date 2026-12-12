# gerlanss/Qwen4-35B-A3B-ExpertsFirst-GGUF

## Resumen

Qwen4-35B-A3B-ExpertsFirst-GGUF es una cuantización experimental en formato GGUF del checkpoint Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal con capacidad image-text-to-text. La publica el usuario gerlanss (Gerlan) bajo licencia Apache 2.0, y su objetivo declarado es permitir la inferencia local de un modelo de gran tamaño en hardware de consumo: concretamente, una RTX 3060 de 12 GB de VRAM junto con 32 GB de RAM de sistema.

El interés de esta ficha no está en el modelo base, sino en el empaquetado "ExpertsFirst": los tensores cuantizados se reorganizan por rol en tres shards (expertos enrutados, resto de pesos y tabla de embeddings por capas), de modo que el runtime puede cargar primero las partes críticas en VRAM y delegar el resto a memoria host. El autor reporta un tamaño total de 23,59 GB y un reparto de precisión mixta (IQ2_XS para proyecciones gate/up, IQ2_S para down, IQ4_NL para embeddings y Q8_0 para el proyector de visión).

La relevancia es doble: por un lado demuestra técnicas de cuantización extrema (2 bits) aplicadas a un MoE multimodal; por otro, depende de un runtime específico (RustingStrata) y de un preset propio, lo que limita su portabilidad frente a llama.cpp u Ollama. Los datos de rendimiento publicados son de un único equipo y con un solo prompt, por lo que deben tomarse como orientativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal (image-text-to-text); número de capas MoE: 40 |
| Parametros totales | 55.518.065.792 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | 65.536 tokens de capacidad en el preset publicado |
| Tipos de cuantizacion | Mixta: IQ2_XS (gate/up de expertos enrutados), IQ2_S (down), IQ4_NL (tabla de embeddings), Q8_0 (proyector de visión y caché KV) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards + proyector de visión separado de 614 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas MoE y un total de 55.518.065.792 parámetros según los safetensors del checkpoint original. La nomenclatura "A3B" indica, por convención de la familia Qwen, aproximadamente 3.000 millones de parámetros activos por token, aunque este dato no se confirma explícitamente en la información disponible. El pipeline declarado es image-text-to-text, lo que implica un proyector de visión que en esta cuantización se distribuye como archivo separado en Q8_0.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si hubo fases de RLHF o DPO en el modelo original. La contribución de esta ficha es exclusivamente de cuantización y empaquetado: el autor aplica una importance matrix local para calcular los factores de escala, cuantiza los tensores a precisión mixta y los reordena por rol en tres shards. Las proyecciones gate y up de los expertos enrutados usan IQ2_XS; las proyecciones down, IQ2_S; la tabla de embeddings por capas (11,52 GB) se mantiene en IQ4_NL para preservar calidad en la entrada. El runtime RustingStrata habilita host share en las 40 capas MoE, lo que permite que parte de los pesos resida en RAM del sistema.

## Capacidades

- Generación de texto conversacional y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de visión incluido en Q8_0.
- Modo de razonamiento desactivable: el benchmark publicado se ejecutó con reasoning deshabilitado, lo que indica que el modelo base soporta un modo de pensamiento explícito.
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta cuantización.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles; el autor no declara lista de idiomas.
- Caché de prompt reutilizable: el runtime permite reutilizar tokens de prompt entre peticiones (warm cache), lo que acelera conversaciones multi-turno con prefijos estables.

## Casos de uso

- Inferencia local en estación de trabajo con GPU de consumo: el caso principal. Con una RTX 3060 de 12 GB y 32 GB de RAM, el preset carga los dos primeros shards (12,07 GB) en VRAM y delega el resto a memoria host, permitiendo ejecutar un modelo de 55,5B parámetros totales donde un GGUF convencional no cabría.
- Asistentes conversacionales con contexto largo: la ventana de 65.536 tokens y la caché KV en Q8 permiten mantener conversaciones multi-turno extensas; el benchmark muestra reutilización de 32.739 tokens de prompt con un time-to-first-token de 0,201 s en caliente.
- Procesamiento de documentos con imagen y texto: al incluir proyector de visión, puede emplearse para tareas de image-text-to-text como descripción de capturas, extracción de información de formularios escaneados o preguntas sobre diagramas.
- Prototipado e investigación en cuantización extrema: útil para estudiar el impacto de IQ2_XS/IQ2_S en la calidad de un MoE multimodal, comparando contra el checkpoint original en fp16/bf16.
- Despliegue de bajo presupuesto en entornos Windows: el preset y el ejecutable oficial de RustingStrata permiten levantar una API compatible con OpenAI en http://127.0.0.1:18786/v1 sin necesidad de compilar forks ni instaladores adicionales.
- Evaluación comparativa de runtimes: sirve como banco de pruebas para medir throughput de decodificación (50,33 tok/s en frío, 59,36 tok/s en caliente) frente a otras soluciones de inferencia local.

## Benchmarks y rendimiento

El autor publica un benchmark local ejecutado en Windows 11 Pro con Intel Core i7-9700F, 32 GB de RAM y RTX 3060 de 12 GB, usando RustingStrata v1.5.1, contexto de 65.536 tokens, caché KV en Q8, una petición simultánea, 4 hilos, host share 2 y MTP deshabilitado. Cada ejecución usó un prompt de 32.744 tokens y generó 256 tokens con razonamiento desactivado.

| Modo de caché | Ejecuciones | Tokens/s de decodificación | Time to first token |
|---|---:|---:|---:|
| Frío (cold) | 1 | 50,33 | 34,58 s |
| Caliente (warm) | 3 | 59,36 (mediana) | 0,201 s (mediana) |

Las muestras de decodificación en caliente fueron 63,81, 58,42 y 59,36 tokens/s. No se publican resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: 12 GB son suficientes para los dos primeros shards (12,07 GB) según el autor; el tercer shard (embeddings de 11,52 GB) y el proyector de visión (614 MB) requieren RAM de sistema.
- RAM de sistema: 32 GB es el mínimo probado; el reparto host share 2 sobre 40 capas MoE implica una huella considerable en memoria principal.
- GPU recomendadas: RTX 3060 de 12 GB es el objetivo declarado. GPU con más VRAM (RTX 4090 de 24 GB, A100, H100) permitirían cargar más shards en dispositivo y reducir la dependencia de host share, aunque no se han publicado mediciones en esas configuraciones.
- ¿Cabe en GPU de consumo? Sí, en RTX 3060 de 12 GB con el preset y el runtime indicados; no se garantiza en GPUs con menos VRAM.
- Opciones de despliegue: RustingStrata 1.6.1 (runtime oficial, con fix de host share CUDA en Windows incluido desde 1.6.0). No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 50,33 tok/s en frío y 59,36 tok/s de mediana en caliente; TTFT de 34,58 s en frío y 0,201 s en caliente con caché de prompt.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de cuantizaciones alternativas en la información proporcionada, por lo que la comparativa se limita a aspectos estructurales.

| Modelo | Parámetros totales | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ExpertsFirst-GGUF (esta ficha) | 55,5B | 65.536 (preset) | GGUF mixto IQ2/IQ4/Q8 | Apache 2.0 | RustingStrata |
| Qwen/Qwen4-35B-A3B (base) | 55,5B | no disponible | safetensors | Apache 2.0 | transformers, vLLM, etc. |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | GGUF | Apache 2.0 | llama.cpp, Ollama, etc. |

## Limitaciones y advertencias

- Cuantización extrema: IQ2_XS e IQ2_S en las proyecciones de los expertos implican una pérdida de calidad no cuantificada por el autor; no se publican evaluaciones de perplejidad ni de benchmarks frente al checkpoint original.
- Dependencia de runtime: el preset está diseñado para RustingStrata y no se documenta compatibilidad con llama.cpp, Ollama, vLLM o TGI, lo que limita su portabilidad.
- Un solo equipo de referencia: todas las métricas provienen de una RTX 3060, un i7-9700F y Windows 11; el rendimiento en Linux, otras GPUs o con más VRAM no está medido.
- Contexto efectivo: aunque el preset declara 65.536 tokens de capacidad, el benchmark usa un prompt de 32.744 tokens; el comportamiento más allá de esa longitud no está validado.
- Idiomas: el autor no declara lista de idiomas soportados, por lo que no se puede garantizar calidad multilingüe.
- Sesgos y alucinaciones: no se documentan evaluaciones de sesgo ni tasas de alucinación para este empaquetado; al ser una cuantización de 2 bits, el riesgo de degradación en tareas de precisión (matemáticas, código) es plausible pero no medido.
- Tool calling y agentes: no confirmados en la información disponible; no debe asumirse su funcionamiento en producción sin validación.
- Licencia: Apache 2.0 permite uso comercial, pero el aviso de atribución (NOTICE) y los créditos a RustingStrata deben respetarse; conviene revisar los términos del runtime por separado.
- Madurez: versión v0.1 experimental, publicada en diciembre de 2026, con 0 likes y 1.642 descargas; no hay histórico de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gerlanss/Qwen4-35B-A3B-ExpertsFirst-GGUF
- Checkpoint base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión concreta del checkpoint base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Release 1.6.1 de RustingStrata: https://github.com/RustingStudio/RustingStrata/releases/tag/v1.6.1
- PR de fix host share CUDA en Windows: https://github.com/RustingStudio/RustingStrata/pull/227
- Apoyo al autor: https://ko-fi.com/otimitare

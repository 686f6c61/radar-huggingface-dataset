# halt95/Swift1.5-Qwen3.8-Flash-Next-W4A16-Merlin

## Resumen

Swift1.5-Qwen3.8-Flash-Next-W4A16-Merlin es una cuantizacion INT4 del modelo UkisAI Swift 1.5, un post-entrenamiento orientado a eficiencia de razonamiento sobre Qwen3.8-Flash-Next. Se trata de un modelo de mezcla de expertos (MoE) de 125 000 millones de parametros totales con aproximadamente 6000 millones de parametros activos por token, e incluye torre de vision. El checkpoint lo publica el usuario halt95 y esta empaquetado especificamente para el motor de inferencia Merlin 3.0.2.5, con pesos en formato compressed-tensors y safetensors.

La relevancia de esta ficha esta en su propuesta de despliegue: mantener el contexto completo de 262 144 tokens en cuatro GPU de consumo de 24 GB (RTX 3090), algo que el modelo en BF16 no permite. Lo consigue mediante cuantizacion W4A16 de los expertos enrutados con Intel AutoRound, INT8 en las proyecciones de las capas Gated DeltaNet y una tabla de embeddings N-gram de 51 000 millones de parametros en FP8 alojada en RAM del host.

El modelo esta pensado para inferencia con vLLM o con el motor propietario Merlin, con decodificacion especulativa mediante capa MTP y cache KV en FP8. La licencia es Swift Open License 1.0 combinada con Qwen Community License 1.0, y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con capas Gated DeltaNet y capas de atencion completa (QSA); incluye torre de vision y capa MTP para decodificacion especulativa |
| Parametros totales | 123 958 298 771 (aprox. 124 000 millones) |
| Parametros activos | Aprox. 6000 millones por token (6B) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | W4A16 (expertos enrutados INT4 g128 con AutoRound), INT8 por canal en proyecciones QKV/Z y salida de 36 de 48 capas Gated DeltaNet, FP8 en tabla N-gram, BF16 en capas de atencion completa, expertos compartidos, routers, embeddings, lm_head, normas, torre de vision y capas MTP restantes; cache KV en FP8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Swift Open License 1.0 y Qwen Community License 1.0 |
| Formato de pesos | safetensors con compressed-tensors; repositorio de 123,8 GB |

## Arquitectura y entrenamiento

La arquitectura combina mezcla de expertos con 512 expertos enrutados por capa (123 000 millones de parametros en total) y un diseno hibrido de capas: 36 de 48 capas usan Gated DeltaNet (atencion lineal con estado recurrente) y el resto son capas de atencion completa QSA. Esta mezcla reduce el coste de atencion en contextos largos, lo que explica que el modelo pueda sostener 262 144 tokens con cache KV en FP8 sobre 96 GiB de VRAM. Incorpora ademas una torre de vision para entrada image-text-to-text y una capa MTP (multi-token prediction) que actua como cabecera borrador para decodificacion especulativa.

El checkpoint es una cuantizacion, no un entrenamiento nuevo: parte de UkisAI Swift 1.5, que a su vez es un post-entrenamiento de Qwen3.8-Flash-Next orientado a eficiencia de razonamiento. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el esquema de cuantizacion mixta: expertos en INT4 con AutoRound, proyecciones lineales en INT8 y una tabla de embeddings N-gram de 51 000 millones de parametros en FP8 que se mantiene en RAM del host en lugar de VRAM, lo que libera memoria para el contexto.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables; los benchmarks publicados usan esfuerzo medio.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), con torre de vision integrada.
- Generacion de codigo y matematicas, heredada del modelo base Qwen3.8-Flash-Next.
- Decodificacion especulativa nativa mediante capa MTP, que acelera la generacion sin modelo borrador externo.
- Conversacion multi-turno con contexto muy largo (262K tokens), adecuada para documentos extensos o sesiones prolongadas.
- Soporte de tool calling y function calling a traves del servidor compatible con OpenAI que expone el motor Merlin; la model card no detalla el esquema exacto de herramientas.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- Despliegue optimizado para GPUs Ampere (sm86), en particular RTX 3090.

## Casos de uso

- Analisis de repositorios completos: con 262K tokens de contexto, el modelo puede ingerir varios ficheros de codigo y documentacion en una sola sesion para tareas de revision, refactorizacion o explicacion de arquitectura, sin trocear el material.
- Asistentes de documentacion tecnica con imagenes: al aceptar image-text-to-text, puede procesar diagramas de arquitectura, capturas de pantalla de errores o esquemas junto al texto y generar explicaciones o pasos de resolucion.
- Atencion al cliente con historial largo: sesiones de hasta 262K tokens permiten mantener conversaciones multi-turno muy extensas con contexto de productos, tickets previos y politicas sin perder informacion; el motor soporta ocho peticiones concurrentes de 16K con 688 tok/s agregados en 4x RTX 3090.
- Procesamiento por lotes de documentos largos en ingles: informes, contratos o articulos cientificos que superan la ventana de modelos de 32K o 128K; el prefill de 6 964 tok/s con prompts de 100K hace viable el procesamiento en serie.
- Prototipado de agentes con razonamiento: el modo de pensamiento con esfuerzo configurable y la capa MTP permiten construir agentes que planifican varios pasos y ejecutan herramientas, con latencia de decodificacion de unos 180 tok/s en una sola secuencia.
- Despliegue en laboratorios con hardware de consumo: investigadores con cuatro RTX 3090 pueden servir el modelo completo con contexto maximo, algo imposible con el modelo en BF16, lo que facilita experimentacion academica sin acceso a A100/H100.
- Evaluacion comparativa de cuantizaciones: el checkpoint sirve como referencia para medir la perdida de calidad de W4A16 con AutoRound frente al modelo base en tareas de razonamiento y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo incluye metricas de rendimiento de inferencia:

| Metrica | 4x RTX 3090 (24 GB) |
|---|---|
| Decodificacion, una secuencia (4K / 262K) | 180 / 182 tok/s |
| Decodificacion agregada, 8 peticiones concurrentes | 688 tok/s |
| Prefill con prompt de 100K | 6 964 tok/s |
| Contexto maximo | 262K |

Las cifras corresponden a modo de pensamiento activado con esfuerzo medio. La medicion de 8 peticiones concurrentes suma la decodificacion de ocho conversaciones de 16K tokens.

## Requisitos de hardware

- VRAM: el checkpoint ocupa aproximadamente 115 GiB en total, pero la tabla N-gram de 51 000 millones de parametros en FP8 reside en RAM del host, por lo que la VRAM necesaria para servir el modelo es notablemente menor. La configuracion validada es 4x RTX 3090 de 24 GB (96 GiB de VRAM) con contexto de 262K y tres sesiones simultaneas.
- RAM del host: 96 GiB, requeridos para mantener la tabla N-gram fuera de la GPU.
- Disco: unos 115 GiB para los pesos, mas el motor y las cache.
- GPU recomendadas: 4x RTX 3090 (probado); 4x RTX 4090 (en pruebas). El modelo esta optimizado para Ampere (sm86). No hay datos publicados para A100, H100 u otras GPU de datacenter.
- GPU de consumo: si, cuatro RTX 3090 o 4090 de 24 GB. No cabe en una sola GPU de consumo.
- Opciones de despliegue: motor Merlin 3.0.2.5 (recomendado, con script de instalacion que levanta un servidor compatible con OpenAI en 127.0.0.1:8000); la libreria declarada es vLLM. No se mencionan llama.cpp, Ollama ni TGI, y el formato compressed-tensors apunta a vLLM o Merlin, no a llama.cpp.
- Latencia y throughput: 180 tok/s en una secuencia, 688 tok/s con ocho concurrentes y 6 964 tok/s de prefill con 100K, segun la bench card del 2026-11-12.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift1.5-Qwen3.8-Flash-Next-W4A16-Merlin | 124B | 6B | 262K | Swift Open 1.0 + Qwen Community 1.0 | Hugging Face, requiere Merlin o vLLM |
| ukisai/Swift1.5-Qwen3.8-Flash-Next (base) | 125B | 6B | 262K | Swift Open 1.0 + Qwen Community 1.0 | Hugging Face, pesos sin cuantizar |
| halt95/Qwen3.8-Flash-Next-W4A16-Merlin (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.8-Flash-Next (original) | 125B | 6B | 262K | Qwen Community License 1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la unica diferencia documentada es el esquema de cuantizacion y el motor de inferencia soportado.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la cuantizacion INT4 de los expertos, que puede introducir degradacion de calidad respecto al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen esa perdida.
- La licencia es una combinacion de Swift Open License 1.0 y Qwen Community License 1.0; es necesario revisar ambas antes de cualquier uso comercial, ya que la Qwen Community License impone condiciones adicionales.
- Dependencia fuerte del motor Merlin 3.0.2.5: el checkpoint esta empaquetado para esa version concreta y no se garantiza su funcionamiento en otras versiones o en vLLM generico sin adaptaciones.
- Requiere 96 GiB de RAM de host ademas de las cuatro GPU; un host con menos memoria no podra cargar la tabla N-gram.
- El contexto de 262K con tres sesiones simultaneas solo esta validado en 4x RTX 3090; en 4x RTX 4090 las pruebas estan en curso.
- El modelo base es un post-entrenamiento de terceros (UkisAI) sobre Qwen3.8-Flash-Next; la model card no documenta el dataset de post-entrenamiento ni posibles sesgos heredados.
- El repositorio tiene pocas descargas (247) y likes (5), lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halt95/Swift1.5-Qwen3.8-Flash-Next-W4A16-Merlin
- Modelo base (UkisAI Swift 1.5): https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Modelo base de la cuantizacion (Qwen3.8-Flash-Next W4A16 Merlin): https://huggingface.co/halt95/Qwen3.8-Flash-Next-W4A16-Merlin
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/models/swift1.5/benchmarks/2026-11-12/BENCH-CARD.md
- Changelog de Merlin: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/merlin/hardware-matrix.md
- Cuantizacion AutoRound de referencia: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- Cuantizacion NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen3.8-Flash-Next-NVFP4

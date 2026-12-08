# b-la56irt-7-82/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de mezcla de expertos (MoE) de 35 000 millones de parametros totales con solo 3000 millones activos por token, lo que lo situa en la categoria de modelos ultra-dispersos orientados a inferencia eficiente. El repositorio analizado es una cuantizacion GGUF realizada por el usuario b-la56irt-7-82 a partir del modelo base Qwen/Qwen4-35B-A3B, publicada con el formato Dynamic v3.1 de Unsloth.

La relevancia del modelo radica en su arquitectura hibrida que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), lo que permite una ventana de contexto nativa de 1 048 576 tokens con una huella de cache drasticamente reducida. Ademas, incorpora embeddings n-gram (bigramas y trigramas) que mejoran la calidad sin coste adicional de computo, y una capa MTP (multi-token prediction) para decodificacion especulativa.

Esta ficha se centra en la version cuantizada GGUF, que anade complejidades propias: el repositorio ocupa 743,7 GB (contiene multiples niveles de cuantizacion) y requiere herramientas especificas como Unsloth Desktop o llama.cpp para su ejecucion, incluyendo la posibilidad de descargar los embeddings n-gram a SSD para reducir el consumo de RAM/VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention (atencion dispersa), con MoE y encoder de vision |
| Parametros totales | 35B en el LM (56 376 690 560 en safetensors, incluyendo embeddings n-gram y MTP) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1 048 576 tokens nativo |
| Tipos de cuantizacion | GGUF Dynamic v3.1 de Unsloth (multiples niveles, incluido 3-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizacion); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura de Qwen4-35B-A3B se organiza en 40 capas con un layout hibrido: 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, con dimension de cabeza 256 y RoPE de 64 dimensiones; su indexador es MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos (8 enrutados + 1 compartido) con dimension intermedia de 512, y el residual con compuerta tiene 4 ramas con rango de cuello de botella 256.

El modelo incorpora 10 millones de embeddings n-gram (bigramas y trigramas) en la capa 2, que mejoran la calidad sin incrementar el computo ni la memoria del acelerador. La capa MTP (1 capa, entrenada con multiples pasos) habilita decodificacion especulativa opcional integrada en cada cuantizacion. La dimension oculta es 2048 y el vocabulario de 248 320 tokens (con padding). El entrenamiento consta de pre-entrenamiento y post-entrenamiento, aunque no se detalla la composicion del dataset ni si se aplico RLHF o DPO. La model card indica que los resultados de benchmarks estan pendientes de finalizacion.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto extremadamente largo (1M tokens).
- Comprension de imagenes gracias al encoder de vision (pipeline image-text-to-text).
- Capacidades de codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas con multiples pasos e interacciones.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso en todos los niveles de esfuerzo.
- Soporte de decodificacion especulativa mediante MTP para acelerar la inferencia.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en el repositorio).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar contratos, informes o bases de codigo de hasta 1M tokens en una sola pasada, sin necesidad de fragmentacion ni recuperacion externa, gracias a su ventana nativa y a la atencion dispersa que reduce el coste de cache.
- Desarrollo frontend asistido: genera componentes de interfaz y logica de aplicacion a partir de descripciones o capturas de pantalla, aprovechando el encoder de vision y las capacidades de codigo destacadas en la model card.
- Agentes de automatizacion de conocimiento: tareas de investigacion y sintesis que requieren decenas de pasos encadenados, donde la eficiencia de tokens y el razonamiento conciso reducen el coste total por tarea.
- Despliegue local en estaciones de trabajo: la cuantizacion 3-bit con offload de embeddings n-gram a SSD permite ejecutar el modelo con 18 GB de RAM, adecuado para entornos sin GPU de datacenter.
- Prototipado de asistentes multimodales: combinacion de entrada de imagen y texto para tareas de descripcion, extraccion de informacion visual o respuesta a preguntas sobre documentos escaneados.
- Generacion de codigo en pipelines de CI/CD: integrable mediante llama.cpp o Unsloth Desktop para tareas de revision, generacion de tests o refactorizacion, con la ventaja de que el modelo es local y la licencia Apache 2.0 permite uso comercial.
- Procesamiento de historiales conversacionales largos: atencion al cliente con memoria de contexto muy extendida, manteniendo coherencia en conversaciones de cientos de miles de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de Qwen4-35B-A3B "se estan finalizando y se actualizaran en esta seccion".

## Requisitos de hardware

- VRAM/RAM estimada: la cuantizacion 3-bit GGUF puede ejecutarse con 18 GB de RAM gracias al offload de los embeddings n-gram a SSD mediante Unsloth Desktop. El repositorio completo ocupa 743,7 GB por contener multiples niveles de cuantizacion.
- GPU recomendadas: no especificadas en la informacion disponible. Dado el tamano de 35B totales y 3B activos, las cuantizaciones bajas son viables en GPUs de consumo con suficiente VRAM; las cuantizaciones altas requieren GPUs de datacenter (A100, H100) o configuraciones multi-GPU.
- GPU de consumo: si, segun la model card el modo 3-bit con offload a SSD cabe en 18 GB de RAM, lo que lo hace viable en equipos consumer, aunque el rendimiento dependera del ancho de banda del SSD.
- Opciones de despliegue: Unsloth Desktop (recomendado por el autor de la cuantizacion) y llama.cpp. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput: no disponibles. La capa MTP opcional esta integrada en cada cuantizacion para acelerar la inferencia mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este repo, GGUF) | 35B (+20B n-gram +2B MTP) | 3B | 1 048 576 | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (modelo base) | 35B (+20B n-gram +2B MTP) | 3B | 1 048 576 | Apache 2.0 | safetensors |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones de modelos alternativos de la misma categoria en la informacion proporcionada. La model card menciona Qwen4-Max como el modelo insignia de la serie, disenado para aplicaciones agenticas de largo horizonte, pero sin detallar sus especificaciones.

## Limitaciones y advertencias

- Los benchmarks oficiales aun no se han publicado, por lo que no es posible validar el rendimiento real frente a la competencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una cuantizacion de terceros sin validacion comunitaria.
- El repositorio ocupa 743,7 GB, lo que exige planificar el almacenamiento antes de descargar; conviene descargar solo el archivo de cuantizacion deseado.
- La ejecucion con offload de embeddings n-gram a SSD depende de Unsloth Desktop; en llama.cpp puro puede requerir configuracion manual y el rendimiento dependera del ancho de banda del disco.
- No se declaran los idiomas soportados, por lo que el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad para esta version.
- Sesgos conocidos: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantizacion deben citarse adecuadamente; verificar los terminos del modelo base Qwen/Qwen4-35B-A3B.
- La etiqueta `unsloth` y el formato Dynamic v3.1 implican que la cuantizacion puede diferir del modelo base en precision; validar en el caso de uso concreto antes de produccion.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/b-la56irt-7-82/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guia de ejecucion de Qwen4-35B-A3B (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guia de GGUFs Dynamic v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guia de MTP y decodificacion especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Guia de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Aplicacion Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth

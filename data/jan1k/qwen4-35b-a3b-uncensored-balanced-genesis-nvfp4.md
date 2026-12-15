# jan1k/Qwen4-35B-A3B-Uncensored-Balanced-Genesis-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-Balanced-Genesis-NVFP4 es una recuantizacion comunitaria en formato GGUF de precision mixta NVFP4 del modelo LuffyTheFox/Qwen4-35B-A3B-Uncensored-Balanced-Genesis-GGUF, subida por el usuario jan1k. El modelo subyacente es una derivacion de Qwen4-35B-A3B (arquitectura MoE con 35B de parametros totales y 3B activos, segun la nomenclatura), en una variante "uncensored" y "balanced" que ademas incorpora reparaciones numericas del proyecto Genesis. La cadena de procedencia es HauhauCS Balanced, seguida de la reparacion Genesis de LuffyTheFox y, por ultimo, esta recuantizacion NVFP4.

El artefacto esta orientado a despliegue en llama.cpp con soporte para NVFP4 y tensores de escala F32 asociados, y conserva intactos los tipos originales de las matrices de atencion, DeltaNet/SSM, indexer, embedding, router y expertos compartidos. Solo las 119 matrices de expertos enrutados de las capas 0-39 se convierten a NVFP4, con la excepcion de `blk.39.ffn_down_exps.weight`, que se mantiene en F16 como proteccion frente al colapso. El modelo tiene capacidad multimodal (image-text-to-text) gracias a un proyector de vision F16 incluido en el repositorio.

Es relevante porque representa un ejemplo de cuantizacion agresiva (aproximadamente 6,32 bits por peso, 44,52 GB) de un modelo MoE de gran tamano con vision, pero el propio autor advierte de que es un artefacto experimental y no probado en generacion ni en calidad. Su uso en produccion no esta recomendado frente a la release original K_P de LuffyTheFox.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (con DeltaNet/SSM, indexer, hyper-connection, PLE/engram y bloque MTP) |
| Parametros totales | 56.376.721.024 (metadatos del Hub); nomenclatura 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B; no disponible el detalle exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 mixto (~6,32 BPW), F16 (excepcion y proyector de vision), Q8_0 (bloque MTP), F32 (router, norm y escalas), BF16 (proyecciones indexer) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo transformer con mezcla de expertos (MoE) y elementos hibridos: incluye capas DeltaNet/SSM, un indexer, hyper-connection, PLE/engram y un bloque MTP (multi-token prediction). La nomenclatura 35B-A3B indica 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, aunque los metadatos del Hub reportan 56.376.721.024 parametros de pesos completos, lo que sugiere que la cifra de metadatos incluye tensores adicionales o no corresponde exactamente a la nomenclatura comercial. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica mas destacable de este artefacto concreto es la receta de cuantizacion: una conversion directa en un paso de Q8_K_P a NVFP4 sin intermedio F16 ni imatrix, limitada a las 119 matrices de expertos enrutados de las capas 0-39, con `blk.39.ffn_down_exps.weight` preservada en F16 como excepcion anti-colapso. El resto de tensores (atencion, DeltaNet/SSM, indexer, hyper-connection, PLE/engram, embedding, output, router, norm y expertos compartidos) se copian byte a byte desde el GGUF fuente, de modo que las reparaciones numericas de Genesis se conservan sin perdida adicional. El bloque MTP se mantiene en Q8_0 y se anaden tensores `.scale` F32 asociados a cada tensor NVFP4. La validacion estructural reporta 1031 tensores de salida (912 fuente mas 119 escalas) con `errors=0`, pero no se ha realizado validacion de generacion, perplejidad ni calidad.

## Capacidades

- Generacion de texto conversacional en ingles, chino y multilingue.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4-35B-A3B; no verificadas en este artefacto).
- Capacidad multimodal image-text-to-text mediante el proyector de vision F16 incluido.
- Soporte de prediccion multi-token (bloque MTP) para decodificacion acelerada.
- Variante "uncensored": el modelo base ha sido ajustado para reducir rechazos, lo que implica capacidades de generacion sin filtros de contenido.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion experimental de cuantizacion NVFP4: el artefacto sirve para medir el impacto de la recuantizacion NVFP4 sobre un MoE de gran tamano en llama.cpp, comparando perplejidad y calidad frente al Q8_K_P original. Es adecuado porque el autor documenta la receta exacta y los checksums para reproducibilidad.
- Investigacion sobre modelos "uncensored": permite estudiar el comportamiento de variantes sin filtros de contenido en tareas de generacion abierta, con la advertencia de que la calidad no esta validada.
- Prototipado multimodal en local: el proyector de vision F16 permite probar tareas image-text-to-text (descripcion de imagenes, VQA) en entornos con llama.cpp y GPU con soporte NVFP4, aunque sin garantias de calidad.
- Desarrollo de pipelines de inferencia con MoE disperso: la arquitectura 35B-A3B con 3B activos permite experimentar con tecnicas de enrutamiento de expertos y decodificacion especulativa via MTP en un entorno de investigacion.
- Pruebas de compatibilidad de llama.cpp: el artefacto incluye tensores de escala F32 y metadatos UINT64 que sirven para validar el soporte de NVFP4 en builds recientes de llama.cpp.
- Generacion de codigo y texto multilingue en entornos de baja censura: para casos donde se requiera contenido sin restricciones editoriales, siempre que se asuma el riesgo de calidad no verificada y se apliquen controles propios.
- Benchmarking de hardware: util para medir throughput y latencia de NVFP4 en GPUs Ampere o superiores, aunque el autor indica que el rendimiento en Ampere no esta medido para este artefacto exacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 44,52 GB (44.517.026.240 bytes) mas 899 MB del proyector de vision F16, por lo que se necesita al menos ~46 GB de VRAM para cargar el modelo completo en GPU, o mas si se usa contexto largo (no disponible).
- GPU recomendadas: no disponible de forma explicita; por el soporte NVFP4 se orienta a GPUs con esa capacidad (serie Blackwell) y el autor menciona que el rendimiento en Ampere no esta medido.
- Cabe en consumer GPU: no en GPUs consumer convencionales de 24 GB; requeriria GPUs de 48 GB o superiores (A6000, RTX 6000 Ada, H100, B200) o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp con build actual que soporte Qwen4/qwen4exp y tensores de escala NVFP4; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| jan1k/Qwen4-35B-A3B-Uncensored-Balanced-Genesis-NVFP4 | 56,4B totales / 3B activos (nomenclatura) | no disponible | GGUF NVFP4 mixto | apache-2.0 | Experimental, no probado en generacion |
| LuffyTheFox/Qwen4-35B-A3B-Uncensored-Balanced-Genesis-GGUF | 35B-A3B | no disponible | GGUF (Q8_K_P) | apache-2.0 | Release recomendada por el autor |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | 35B-A3B | no disponible | GGUF | no disponible | Release firmada con manifiesto |

La comparativa se limita a la cadena de procedencia directa porque no se dispone de datos de modelos externos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto experimental y no probado: el autor indica explicitamente que no se ha validado la generacion, la perplejidad ni la calidad en llama.cpp. No debe usarse en produccion frente a la release original K_P de LuffyTheFox.
- Sin garantia ni firma: es un artefacto comunitario de jan1k, no cubierto por la firma ni la garantia de las releases upstream.
- Riesgo de colapso de cuantizacion: la receta NVFP4 es agresiva (~6,32 BPW) y solo protege `blk.39.ffn_down_exps.weight` en F16; el resto de expertos enrutados pueden degradarse.
- Contenido sin filtros: la variante "uncensored" reduce los rechazos del modelo, lo que implica riesgos legales y eticos en aplicaciones publicas; se requiere moderacion externa.
- Idiomas limitados: solo en, zh y multilingue generico; el rendimiento en castellano no esta verificado.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide planificar tareas de contexto largo.
- Sesgos y alucinacion: no hay informacion sobre sesgos conocidos ni tasas de alucinacion; al ser una variante sin filtros, el riesgo de alucinacion y de contenido problematico puede ser mayor.
- Licencia apache-2.0 heredada, pero el modelo base "uncensored" puede tener restricciones adicionales no documentadas en esta ficha.
- Compatibilidad de hardware: el rendimiento en Ampere y otras arquitecturas no esta medido para este artefacto exacto.

## Enlaces

- Hugging Face: https://huggingface.co/jan1k/Qwen4-35B-A3B-Uncensored-Balanced-Genesis-NVFP4
- Modelo base (GGUF): https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Uncensored-Balanced-Genesis-GGUF
- Modelo upstream (HauhauCS Balanced): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced

# heykorshun/multilingual-e5-large-mlx-int8

## Resumen

multilingual-e5-large-mlx-int8 es una versión cuantizada a 8 bits del modelo de embeddings de frases intfloat/multilingual-e5-large, empaquetada específicamente para MLX Swift y orientada a inferencia en dispositivo (on-device) sobre Apple Silicon. Lo publica el usuario heykorshun y no introduce ningún cambio arquitectónico ni de entrenamiento: se limita a aplicar cuantización afín de 8 bits con tamaño de grupo 64 sobre las capas `Linear` y `Embedding` del encoder XLM-RoBERTa original, reduciendo el peso de 2,2 GB en fp32 a 0,63 GB.

El modelo base, desarrollado por Microsoft Research (Wang et al., 2024), es un encoder XLM-RoBERTa de 24 capas que produce embeddings densos de 1024 dimensiones para búsqueda semántica y recuperación multilingüe en torno a 100 idiomas. Sigue la convención E5: los textos deben prefijarse con `query: ` o `passage: `, aplicar mean pooling sobre el último estado oculto y normalizar L2.

Su relevancia práctica reside en que permite ejecutar recuperación semántica multilingüe completamente local en Macs y dispositivos Apple, sin depender de servicios en la nube, manteniendo según el autor resultados idénticos byte a byte a los del modelo fp32 en su benchmark interno. No es un checkpoint de Transformers: requiere un cargador MLX Swift que reconstruya el `BertModel` de `MLXEmbedders` y aplique la cuantización antes de cargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer), solo encoder, mean pooling |
| Parametros totales | 157.701.024 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base admite 512 tokens) |
| Tipos de cuantizacion | 8 bits afín, group size 64, capas `Linear` y `Embedding` |
| Idiomas soportados | multilingue (el autor indica 100 idiomas; lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX Swift), mas `quantization.json`, `config.json` y ficheros de tokenizer |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base intfloat/multilingual-e5-large: un encoder XLM-RoBERTa de tipo transformer bidireccional que genera representaciones de 1024 dimensiones. No hay cambios en la topología ni en los pesos entrenados; la única transformación es la cuantización afín de 8 bits con grupo de 64 aplicada en memoria mediante `MLXNN.quantize` sobre las capas `Linear` y `Embedding`, guardando los parámetros cuantizados (`weight`, `scales`, `biases`) sin modificarlos.

El entrenamiento del modelo original (no reproducido aquí) consistió en un preentrenamiento multilingüe seguido de ajuste con pares texto-texto débilmente supervisados y datos supervisados de alta calidad, según el paper de Wang et al. (2024). Esta versión no añade RLHF, DPO ni fine-tuning adicional. La innovación técnica del repositorio es puramente de despliegue: un fichero `quantization.json` que actúa como marcador para que el cargador aplique el esquema de cuantización antes de inyectar los pesos, y la verificación de equivalencia funcional frente a fp32 en un benchmark de vinculación de ítems con cuatro packs multilingües.

## Capacidades

- Generación de embeddings de frases de 1024 dimensiones para similitud semántica y recuperación.
- Búsqueda semántica y recuperación de documentos multilingüe (aproximadamente 100 idiomas según el autor).
- Vinculación de ítems y deduplicación semántica entre textos.
- Similitud entre frases y clustering de embeddings.
- Convención E5 con prefijos `query: ` y `passage: ` para asimetría consulta-documento.
- Inferencia completamente local en Apple Silicon mediante MLX Swift.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No tiene visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica local en notas y documentos personales: indexar pasajes con prefijo `passage: ` y consultar con `query: `, ejecutando todo el pipeline en un Mac sin enviar datos a terceros.
- Recuperación aumentada (RAG) en aplicaciones macOS/iOS: usar los embeddings como primera etapa de recuperación sobre una base vectorial local antes de pasar los fragmentos a un LLM generativo.
- Búsqueda multilingüe en corpus mixtos: consultar en un idioma y recuperar documentos en otro gracias a la alineación multilingüe del modelo base.
- Deduplicación y agrupación de tickets o correos: calcular similitud coseno entre embeddings para detectar duplicados y agrupar incidencias por tema.
- Recomendación de contenido relacionado: generar embeddings de artículos o productos y recuperar los vecinos más próximos para secciones de "relacionado".
- Clasificación y etiquetado semántico ligero: usar los embeddings como features para clasificadores simples (kNN, regresión logística) en aplicaciones de escritorio.
- Procesamiento de actas parlamentarias o transcripciones de reuniones: el autor cita un benchmark con packs multilingües de este tipo, adecuado para búsqueda sobre documentos largos fragmentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible. El autor únicamente reporta una verificación cualitativa: en un benchmark interno de vinculación de ítems con cuatro packs multilingües (inglés, checo y un conjunto parlamentario multilingüe), los resultados con los pesos de 8 bits fueron idénticos byte a byte a los obtenidos con los pesos fp32 originales.

| Metrica | Resultado |
|---|---|
| Equivalencia frente a fp32 (benchmark interno de vinculación de ítems) | idéntica byte a byte |
| Tamano de pesos | 0,63 GB (frente a ~2,2 GB en fp32) |
| MTEB / benchmarks publicos | no disponible |

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 0,6-1 GB para los pesos en 8 bits, más overhead de activaciones y tokenizer; holgado en cualquier Mac con Apple Silicon.
- GPU recomendadas: cualquier chip Apple Silicon (M1 o posterior); no aplica a GPU NVIDIA porque el formato es MLX Swift.
- Cabe en GPU de consumo: sí, en todos los Mac con Apple Silicon; no es ejecutable en GPU NVIDIA ni AMD mediante este repositorio.
- Opciones de despliegue: MLX Swift con `MLXEmbedders` (requiere reconstruir el `BertModel`, aplicar `quantize` con groupSize 64 y 8 bits antes de cargar pesos); para otros entornos debe usarse el repositorio original con Transformers o sentence-transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| multilingual-e5-large-mlx-int8 (este) | 157,7 M | no disponible (base: 512) | ~100 | MIT | safetensors MLX Swift 8 bits |
| intfloat/multilingual-e5-large | ~560 M (modelo base completo; el recuento de este repo refleja solo los tensores cuantizados) | 512 | ~100 | MIT | safetensors fp32 |
| intfloat/multilingual-e5-base | no disponible en la informacion | 512 | ~100 | MIT | safetensors |
| BAAI/bge-m3 | no disponible en la informacion | 8192 | multilingue | MIT | safetensors |

La comparación de rendimiento entre estos modelos no está disponible en la información proporcionada. La diferencia clave de este repositorio frente al original es el tamaño (0,63 GB frente a ~2,2 GB) y el ecosistema de ejecución (MLX Swift frente a Transformers).

## Limitaciones y advertencias

- No es un checkpoint de Transformers ni de sentence-transformers: esas librerías no pueden cargarlo; hay que usar el repositorio original para esos entornos.
- Requiere aplicar la cuantización en el modelo antes de cargar los pesos; un cargador que ignore `quantization.json` fallará o producirá resultados incorrectos.
- Es un encoder de embeddings: no genera texto, no razona y no soporta agentes ni tool calling.
- La verificación de equivalencia con fp32 es interna del autor y sobre un benchmark propio; no hay evaluación independiente publicada.
- Riesgo de degradación en dominios o idiomas poco representados en el corpus de entrenamiento del modelo base; la lista exacta de idiomas no está disponible.
- La ventana de contexto efectiva está limitada por el modelo base (512 tokens según la documentación pública de E5), lo que obliga a fragmentar documentos largos.
- Uso comercial permitido por licencia MIT, pero conviene revisar las condiciones del modelo base y citar a los autores originales (Wang et al., 2024).
- Repositorio con muy poca tracción (39 descargas, 0 likes) y sin mantenimiento comunitario demostrado; para producción conviene validar el pipeline de carga propio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/heykorshun/multilingual-e5-large-mlx-int8
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Paper de referencia (Wang et al., Multilingual E5 Text Embeddings, 2024): no disponible en la información proporcionada
- Documentación de MLX Swift: no disponible en la información proporcionada

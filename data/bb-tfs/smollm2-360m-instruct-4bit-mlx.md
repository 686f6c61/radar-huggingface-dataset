# bb-tfs/SmolLM2-360M-Instruct-4bit-mlx

## Resumen

SmolLM2-360M-Instruct-4bit-mlx es una versión cuantizada a 4 bits del modelo SmolLM2-360M-Instruct de HuggingFaceTB, publicada por el usuario bb-tfs en formato MLX para su ejecución en hardware de Apple (chips de la serie M). El modelo original es un transformer decoder-only de 361.821.120 parámetros, afinado para instrucciones y conversación, con licencia Apache 2.0 y soporte exclusivo del inglés.

La relevancia de esta variante radica en su huella reducida: el repositorio ocupa aproximadamente 0,7 GB, lo que permite ejecutar generación de texto en un portátil o Mac de escritorio mediante MLX sin necesidad de GPU dedicada. Al estar publicado por un autor tercero a partir del modelo oficial, no debe considerarse una referencia canónica de SmolLM2; para datos de entrenamiento, contexto o benchmarks conviene consultar la model card original de HuggingFaceTB, que no forma parte de la información disponible aquí.

La información disponible sobre esta ficha es escasa: se conocen los metadatos del Hub y los tags del repositorio, pero no se documentan ni la longitud de contexto, ni la composición del dataset, ni resultados de evaluación de esta cuantización concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama/SmolLM2), con cuantización MLX de 4 bits |
| Parametros totales | 361.821.120 (según metadatos del Hub; cifra correspondiente al modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (formato MLX); el repositorio incluye además artefactos con tags onnx y transformers.js según la model card |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería MLX); se citan tags onnx y transformers.js sin detalle adicional |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantización a 4 bits realizada con MLX de un modelo de la familia SmolLM2, un transformer decoder-only denso de 361,8 millones de parámetros afinado para instrucciones (sufijo Instruct). El origen es el checkpoint HuggingFaceTB/SmolLM2-360M-Instruct, sobre el que bb-tfs aplica la cuantización; no se documentan en la información disponible cambios estructurales propios más allá del proceso de cuantización.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni otras innovaciones técnicas (decodificación especulativa, atención lineal, etc.) del modelo base o de esta variante. Tampoco se documenta la receta de calibración empleada para cuantizar a 4 bits, lo que impide evaluar la degradación esperable frente al checkpoint en fp16 o bf16.

## Capacidades

- Generación de texto en inglés: completado y continuación a partir de un prompt.
- Conversación e instrucciones: el modelo base está afinado como Instruct, aunque esta variante cuantizada no documenta ajustes específicos.
- Razonamiento y código o matemáticas: capacidades no documentadas en la información disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según el campo `language` del modelo.
- Capacidades especiales: etiquetas think no mencionadas; sin visión, audio ni modo de razonamiento extendido documentados.
- Ejecución local en Apple Silicon mediante la librería MLX.

## Casos de uso

- Prototipado offline en Mac: ejecutar un asistente conversacional básico con MLX en un MacBook con chip de la serie M, aprovechando la cuantización a 4 bits y el tamaño de 0,7 GB del repositorio para no requerir GPU externa.
- Pruebas de integración de MLX en un pipeline: validar que el formato safetensors+MLX carga correctamente en un entorno de desarrollo antes de mover un proyecto a modelos mayores.
- Generación de texto corto en aplicaciones edge: completado de prompts y respuestas breves en inglés dentro de herramientas de escritorio, donde el coste de un modelo de 360 M parámetros es aceptable.
- Experimentos académicos de cuantización: servir como punto de comparación frente al checkpoint original de SmolLM2-360M-Instruct para medir la pérdida de calidad introducida por la cuantización a 4 bits.
- Base para fine-tuning ligero: usar el modelo como inicialización barata en tareas de clasificación o generación de texto en inglés con hardware consumer.
- Evaluación de portabilidad entre runtimes: los tags onnx y transformers.js permiten explorar exportaciones alternativas del mismo modelo en entornos JavaScript o de inferencia ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,7 GB, por lo que la huella de inferencia en 4 bits es del orden de cientos de megabytes; no se publican cifras exactas de memoria en tiempo de ejecución.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (M1, M2, M3, M4 en sus variantes); no se documenta soporte ni rendimiento en A100, H100 o RTX 4090.
- Compatibilidad con GPU consumer: cabe con holgura en cualquier Mac con Apple Silicon; para GPUs NVIDIA/AMD habría que recurrir a los tags onnx o transformers.js, sin datos de rendimiento disponibles.
- Opciones de despliegue: librería MLX (principal); según los tags del repositorio, también se contempla ONNX y transformers.js. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bb-tfs/SmolLM2-360M-Instruct-4bit-mlx | 361.821.120 | No disponible | Safetensors MLX (4 bits) | Apache 2.0 | Repositorio con 0 descargas y 0 likes en la información disponible |
| HuggingFaceTB/SmolLM2-360M-Instruct | 361.821.120 | No disponible en esta información | Safetensors (precisión completa) | Apache 2.0 | Modelo base oficial de referencia |
| Otras cuantizaciones de SmolLM2-360M (GGUF, ONNX) | ~360 M | No disponible | GGUF / ONNX | Apache 2.0 | No documentadas en esta información |

No se dispone de datos de rendimiento que permitan comparar calidad entre esta cuantización y el modelo base u otras variantes.

## Limitaciones y advertencias

- Modelo de 360 M parámetros: capacidad limitada para razonamiento complejo, matemáticas o código; no hay benchmarks que confirmen su nivel en estas tareas.
- Cuantización a 4 bits: introduce degradación no documentada frente al checkpoint original; no se publica receta de calibración ni evaluación de la pérdida.
- Solo inglés: el campo `language` del modelo se limita a `en`; las respuestas en castellano serán de calidad reducida.
- Riesgo de alucinación: propio de modelos pequeños afinados para conversación, sin datos de evaluación publicados que lo cuantifiquen.
- Licencia Apache 2.0: permite uso comercial, pero conserve el aviso de licencia y atribución al modelo base HuggingFaceTB/SmolLM2-360M-Instruct.
- Repositorio de autor tercero: 0 descargas y 0 likes en la información disponible; no hay validación externa de la integridad de los pesos cuantizados.
- Sin documentación de longitud de contexto: no se puede planificar una ventana concreta para casos de uso que dependan de contexto largo.
- Tags heterogéneos (mlx, onnx, transformers.js) sin implicar que todos los formatos estén efectivamente presentes o verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bb-tfs/SmolLM2-360M-Instruct-4bit-mlx
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.

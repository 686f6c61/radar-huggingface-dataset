# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Archive

## Resumen

Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Archive es un archivo público de cuantizaciones GGUF del modelo Qwen3.8-Flash-Next, publicado por el usuario GCSA-AiLab sobre el checkpoint base Qwen/Qwen3.8-Flash-Next. Se trata de una variante modificada con Abliterix para ajustar el comportamiento de rechazo (refusal) y exportada a formato GGUF para su uso con llama.cpp. El repositorio actúa como índice: no contiene un único modelo, sino un conjunto de versiones (Q4_K_M, Q6_K y Q8_0, con sidecars MTP opcionales) que ocupan 475 GB en total.

El modelo subyacente es un transformer multimodal de mezcla de expertos (MoE) de 48 capas con 125B parámetros en la columna vertebral lingüística, de los que se activan 6B por token; a ello se suman 51B de embeddings de n-gramas y 4B en un componente de predicción multi-token (MTP). Su contexto nativo es de 262.144 tokens, ampliable a 1.000.000 con YaRN, y acepta texto, imágenes y vídeo como entrada para producir texto, código o peticiones de tool calling.

Su relevancia actual es doble: por un lado, es una de las primeras exportaciones GGUF públicas de la arquitectura experimental Qwen3.8-Flash-Next (previa a Qwen4); por otro, permite ejecutar un modelo de este tamaño en llama.cpp con cuantizaciones de 110,946 GiB en adelante, algo inédito en un MoE de 125B activos a 6B. Como contrapartida, el export carece de proyector de visión separado, por lo que solo admite texto y código, y la modificación Abliterix no cuenta con evaluaciones de capacidades publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 48 capas (sparse attention); backbone lingüístico de 125B con 6B activos por token, más 51B en embeddings de n-gramas y 4B en MTP |
| Parametros totales | 176.943.899.520 según metadatos del Hub |
| Parametros activos | 6B (backbone lingüístico) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | GGUF Q4_K_M (110,946 GiB), Q6_K (156,105 GiB), Q8_0 (175,281 GiB); sidecars MTP opcionales en las mismas precisiones |
| Idiomas soportados | Multilingüe (la model card no detalla la lista) |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es una mezcla de expertos de 48 capas con atención dispersa (sparse attention) que selecciona pasajes relevantes en bloques pequeños para reducir el coste de procesar entradas largas. El backbone lingüístico tiene 125B parámetros con 6B activos por token, complementado por un componente de 51B dedicado a embeddings de n-gramas y otro de 4B para predicción multi-token (MTP). El conjunto suma aproximadamente 177B parámetros, coherente con el recuento de metadatos del Hub. La model card describe el modelo como experimental y como anticipo de la arquitectura de Qwen4.

El checkpoint original está en FP8 y el ajuste de razonamiento es configurable. La variante publicada aquí aplica Abliterix para modificar el comportamiento de rechazo, aunque la documentación no publica tasas de rechazo comparables ni puntuaciones de capacidades generales. Los datos sobre número de tokens de entrenamiento, composición del dataset y uso de RLHF/DPO no están disponibles en la información proporcionada. Tampoco hay información sobre innovaciones de entrenamiento adicionales más allá del mecanismo MTP y la atención dispersa descritos para el modelo base.

## Capacidades

- Generación de texto y código, con capacidad de analizar código a través de múltiples documentos.
- Razonamiento con esfuerzo ajustable (reasoning effort configurable).
- Interpretación de gráficas, vídeos e imágenes en el modelo base (la model card advierte que este export GGUF carece de proyector de visión, por lo que las capacidades multimodales no están operativas en esta variante).
- Tool calling y peticiones de llamada a funciones como salida estructurada.
- Predicción multi-token (MTP) opcional mediante sidecars, útil para decodificación especulativa.
- Atención dispersa para manejar entradas de contexto largo (262.144 tokens nativos, 1.000.000 con YaRN).
- Multilingüismo declarado en los metadatos, aunque sin detalle de idiomas concretos.

## Casos de uso

- Auditoría de código en bases grandes: el contexto nativo de 262.144 tokens permite cargar varios ficheros y contratos de API a la vez y pedir comparaciones de sitios de llamada, parámetros obsoletos y tests a añadir, como sugiere el ejemplo de la propia model card.
- Asistente de migración y refactorización en CI/CD: el modelo puede generar parches y secuencias de tool calling para ejecutar linters o tests, integrándose como un paso previo a la validación automática en un pipeline.
- Análisis documental extenso: con YaRN y hasta 1.000.000 de tokens, resulta viable resumir y buscar contradicciones en expedientes compuestos por decenas de informes.
- Despliegue local en estaciones de trabajo con llama.cpp: la cuantización Q4_K_M de 110,946 GiB permite ejecutar un MoE de 125B en hardware con varios aceleradores, algo que otras familias de este tamaño no ofrecen en GGUF.
- Generación asistida en entornos con requisitos de refusals mínimos: la variante Abliterix está pensada para aplicaciones donde las respuestas de rechazo suponen fricción, como clasificación técnica o redacción de contenido, aunque sin garantías de rendimiento medidas.
- Investigación sobre decodificación especulativa: los sidecars MTP permiten estudiar el impacto de la predicción multi-token en latencia y throughput con llama.cpp.
- Servicio conversacional multi-turno con contexto largo: la ventana de contexto permite mantener hilos extensos de atención técnica o soporte interno sin truncamiento agresivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las puntuaciones oficiales solo se aplican al modelo sin modificar y no reporta métricas de capacidad para las versiones Abliterix.

## Requisitos de hardware

- Tamaño de los pesos en disco: 110,946 GiB (Q4_K_M), 156,105 GiB (Q6_K) y 175,281 GiB (Q8_0); el uso de memoria depende del runtime y de la longitud de contexto.
- VRAM estimada: aproximadamente 111 GiB para Q4_K_M más KV cache, superior a 156 GiB para Q6_K y en torno a 175 GiB para Q8_0, sin contar los sidecars MTP.
- No cabe en GPU de consumo (RTX 4090 con 24 GB, 3090 con 24 GB) ni en GPUs profesionales de un solo módulo salvo con múltiples nodos o configuraciones de memoria compartida (CPU offload).
- Configuraciones razonables: 2×80 GB (A100/H100) insuficientes para Q4_K_M completo con contexto largo; 4×80 GB es el mínimo práctico para Q4_K_M; 8×H100 de 80 GB para Q8_0.
- Opciones de despliegue: llama.cpp con compilación que soporte `qwen4exp`; el soporte de MTP requiere `draft-mtp`. No consta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles; se espera que el modo MTP mejore la latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos por token | Contexto | Licencia | Formato principal |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next FP8 (base oficial) | ~177B | 6B | 262.144 (1M con YaRN) | qwen-community-license-1.0 | Safetensors (FP8) |
| Qwen3.8-Flash-Next Abliterated GGUF (este repo) | ~177B | 6B | 262.144 (1M con YaRN) | qwen-community-license-1.0 | GGUF (Q4/Q6/Q8) |
| Qwen3.8-Flash-Next Abliterated MLX | No disponible | 6B | 262.144 | qwen-community-license-1.0 | MLX |
| Alternativas abiertas del mismo orden | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a las variantes del mismo modelo documentadas en el repositorio; no hay datos suficientes para contrastarlo con modelos de otras familias del mismo rango.

## Limitaciones y advertencias

- Las cuantizaciones GGUF de este archivo no incluyen proyector de visión, por lo que las capacidades de imagen y vídeo del modelo base no están disponibles en esta variante.
- La modificación Abliterix altera el comportamiento de rechazo; la model card declara que no se han medido tasas de rechazo ni capacidades generales sobre la variante, por lo que el rendimiento real en tareas sensibles es desconocido.
- No hay benchmarks publicados para la versión modificada; las puntuaciones oficiales del modelo base no son extrapolables.
- Riesgo de alucinación no evaluado; la documentación no aporta evaluaciones al respecto.
- El repositorio es un archivo de 475 GB; descargar el conjunto completo resulta desaconsejable. Hay que descargar únicamente la precisión fijada con `hf download` (se recomienda `--dry-run`).
- La licencia qwen-community-license-1.0 es una licencia "other" distinta de las licencias permisivas habituales: es obligatorio revisar sus términos antes de usar el modelo comercialmente.
- Requiere builds de llama.cpp específicas con soporte `qwen4exp` y, para MTP, `draft-mtp`; no consta compatibilidad con Otros runtimes.
- La documentación no detalla sesgos, idiomas concretos ni datos de entrenamiento, lo que dificulta evaluar el comportamiento multilingüe o de dominio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Archive
- Versión Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q4_K_M
- Versión Q6_K: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q6_K
- Versión Q8_0: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q8_0
- MTP Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q4_K_M
- MTP Q6_K: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q6_K
- MTP Q8_0: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q8_0
- Documentación (inglés): https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Archive/blob/main/docs/en.md
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Configuración oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/config.json
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Notas técnicas GGUF: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive/blob/main/docs/technical-en.md#files
- Notas técnicas MLX: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/technical-en.md#mlx-quantization

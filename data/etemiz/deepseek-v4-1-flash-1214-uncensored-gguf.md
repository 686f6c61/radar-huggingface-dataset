# etemiz/DeepSeek-V4.1-Flash-1214-uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-uncensored-GGUF es un repositorio de cuantizaciones GGUF del modelo `benthecarman/DeepSeek-V4.1-Flash-1214-uncensored`, una variante "uncensored" (abliterated) de DeepSeek-V4.1-Flash-1214. El repositorio lo publica el usuario `etemiz` y ofrece seis ficheros GGUF con asignación de tipos de tensor al estilo Unsloth (UD-Q4_K_XL, UD-Q2_K_XL, UD-IQ2_XXS y UD-IQ1_M), generados a partir de un GGUF sin pérdida de 699 GB producido con `llama.cpp` master.

El modelo base tiene 748.494.643.824 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de razonamiento de gran escala (del orden de 700B). El pipeline declarado es `image-text-to-text`, por lo que el modelo base es multimodal (texto e imagen), y la cuantización conserva esa capacidad al mantener la arquitectura completa en GGUF. La licencia declarada es MIT.

Su relevancia práctica es que permite ejecutar un modelo de ~748B parámetros en infraestructura local o privada mediante `llama.cpp`/Ollama, con opciones que van desde ~250 GB (UD-IQ1_M) hasta ~507 GB (UD-Q4_K_XL repartido en tres shards). El repositorio acumula 160.254 descargas, lo que indica un uso extendido pese a tener solo 2 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia DeepSeek; detalles específicos no disponibles en la información proporcionada) |
| Parametros totales | 748.494.643.824 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL, UD-Q2_K_XL, UD-IQ2_XXS, UD-IQ1_M (asignaciones de tensor al estilo Unsloth con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (1.043 tensores por fichero; sharding en 3 partes para UD-Q4_K_XL) |

Detalle de los ficheros publicados:

| Fichero | Tamano | Notas |
|---|---:|---|
| `DeepSeek-V4.1-Flash-1214-uncensored-UD-Q4_K_XL-00001-of-00003.gguf` | 247,64 GB | Shard 1/3 |
| `DeepSeek-V4.1-Flash-1214-uncensored-UD-Q4_K_XL-00002-of-00003.gguf` | 249,38 GB | Shard 2/3 |
| `DeepSeek-V4.1-Flash-1214-uncensored-UD-Q4_K_XL-00003-of-00003.gguf` | 9,83 GB | Shard 3/3 |
| `DeepSeek-V4.1-Flash-1214-uncensored-UD-Q2_K_XL.gguf` | 334,79 GB | Fichero único |
| `DeepSeek-V4.1-Flash-1214-uncensored-UD-IQ2_XXS.gguf` | 300,48 GB | Fichero único |
| `DeepSeek-V4.1-Flash-1214-uncensored-UD-IQ1_M.gguf` | 250,40 GB | Fichero único |

## Arquitectura y entrenamiento

La model card del repositorio no describe la arquitectura interna del modelo base más allá de las asignaciones de tipos de tensor. Los datos disponibles indican que el GGUF contiene 1.043 tensores y que las asignaciones de cuantización distinguen explícitamente entre "routed expert tensors" (120 tensores), "dense/Engram tensors" y "small tensors" (571 tensores en F32). La presencia de tensores de expertos enrutados sugiere una arquitectura con mezcla de expertos (MoE), y la mención de "Engram/PLE table" indica una tabla de embeddings o de memoria asociativa embebida en el GGUF (cuantizada en Q8_0 o Q5_K según la variante).

Las asignaciones de tipos de tensor replican las de `unsloth/DeepSeek-V4.1-Flash-1214-GGUF`:

- UD-Q4_K_XL: 120 tensores de expertos enrutados nativos MXFP4, 352 tensores densos/Engram en Q8_0, 571 tensores pequeños en F32.
- UD-Q2_K_XL: 120 tensores de expertos en IQ2/IQ3/MXFP4, 217 en Q8_0, 107 en Q6_K, 1 en Q5_K (Engram), 571 en F32.
- UD-IQ1_M: 120 tensores de expertos en IQ1_S/IQ2_XXS/IQ2_XS/IQ2_S, 203 en Q6_K, 82 en Q8_0, 39 en Q5_K, 27 en BF16, 1 en IQ4_NL, 571 en F32.
- UD-IQ2_XXS: 120 tensores de expertos en IQ2_S/IQ2_XXS/IQ1_S/IQ3_XXS/IQ2_XS/Q2_K, 217 en Q8_0, 68 en Q6_K, 40 en Q5_K, 27 en BF16, 571 en F32.

La cuantización se realizó con la matriz de importancia `imatrix_unsloth.gguf`, excluyendo las entradas de `attn_output_a` por una discrepancia de forma en la matriz publicada. El GGUF de partida (sin pérdida, 699 GB) se produjo con `llama.cpp` master. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO). La variante "uncensored/abliterated" indica que se ha aplicado un proceso de abliteración para eliminar mecanismos de rechazo, pero no se detalla el procedimiento.

## Capacidades

- Generación de texto y conversación multirrondo (tag `conversational`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento y matemáticas: el nombre "Flash-1214" y la familia DeepSeek apuntan a un modelo orientado a razonamiento, aunque no hay detalles verificables en la información proporcionada.
- Función de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).
- Comportamiento sin censura (abliterated): el modelo está diseñado para no rechazar solicitudes por políticas de contenido, lo que afecta a su perfil de seguridad.
- Etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada en entornos con requisitos de privacidad: al ejecutarse en local mediante `llama.cpp`, el modelo permite gestionar conversaciones multirrondo sin enviar datos a terceros. La ventana de contexto no está documentada, por lo que debe validarse antes de desplegar.
- Análisis de documentos con imágenes: el pipeline `image-text-to-text` permite extraer información de capturas, diagramas o documentos escaneados combinados con preguntas en texto, útil en flujos de digitalización interna.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, es útil para estudiar cómo la eliminación de mecanismos de rechazo afecta a la calidad y a los sesgos del modelo, comparándolo con el modelo base.
- Generación de código en pipelines internos: los modelos de la familia DeepSeek tienen buen desempeño en código; la cuantización GGUF permite integrarlo en herramientas de desarrollo locales, aunque el tamaño exige infraestructura de servidor.
- Prototipado de asistentes multimodales en equipos con GPUs de gran memoria: la variante UD-IQ1_M (~250 GB) permite probar el modelo en nodos con 4-8 GPUs de 80 GB, antes de decidir si escalar a la versión Q4.
- Evaluación de cuantizaciones: el repositorio ofrece cuatro niveles de cuantización con asignaciones de tensor documentadas, lo que permite medir la degradación de calidad entre IQ1_M y Q4_K_XL en tareas concretas.
- Fine-tuning o destilación sobre datos propios: al ser un GGUF, no es directamente entrenable, pero puede servir como referencia de comportamiento o para generar datos sintéticos en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero más el overhead de contexto y KV cache. Orientativamente: ~250 GB para UD-IQ1_M, ~300 GB para UD-IQ2_XXS, ~335 GB para UD-Q2_K_XL y ~507 GB para UD-Q4_K_XL (tres shards).
- GPUs recomendadas: nodos multi-GPU con 80 GB por tarjeta (A100 80GB, H100 80GB, H200). Para UD-IQ1_M se necesitan al menos 4 GPUs de 80 GB; para UD-Q4_K_XL, al menos 7-8 GPUs de 80 GB.
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090 24 GB, RTX 3090 24 GB) ni en configuraciones de 2-4 tarjetas consumer. Requiere servidor.
- Opciones de despliegue: `llama.cpp` (los ficheros están producidos con su máster), Ollama (si soporta el formato GGUF y el tamaño), y servidores compatibles con GGUF. vLLM y TGI no consumen GGUF directamente; requerirían convertir a safetensors o usar el modelo base.
- Latencia y throughput estimados: no disponible. Con 748B parámetros, incluso en cuantización IQ1, el throughput será bajo (del orden de pocos tokens por segundo por GPU) y la latencia alta; no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-uncensored-GGUF (este) | 748,5B | no disponible | MIT | GGUF (4 cuantizaciones) | Variante abliterated, multimodal |
| `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` | no disponible | no disponible | no disponible | GGUF | Fuente de las asignaciones de tensor; no abliterated |
| `benthecarman/DeepSeek-V4.1-Flash-1214-uncensored` | no disponible | no disponible | no disponible | safetensors (probable) | Modelo base en precisión completa |
| DeepSeek-V3 (referencia de familia) | 671B (37B activos) | 128K | MIT | safetensors, GGUF | MoE; datos de la familia DeepSeek, no de este repositorio |

La comparativa con modelos de la misma categoría (700B+) se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto para comparar con alternativas como Llama 3.1 405B o Qwen2.5 72B (esta última de menor tamaño). No disponible información adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no hay documentación sobre sesgos en la información proporcionada. Al ser una variante abliterated, es esperable una reducción de los mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, ofensivo o ilegal.
- Riesgo de alucinación: no cuantificado en la información disponible. En modelos de este tamaño y con cuantizaciones agresivas (IQ1_M, IQ2_XXS), la degradación de calidad puede aumentar el riesgo de alucinación.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; deben validarse empíricamente antes de usarlo en producción.
- Restricciones de licencia: la licencia declarada es MIT, que permite uso comercial, pero el modelo base y la variante abliterated pueden tener condiciones adicionales no reflejadas en el repositorio. Verificar la licencia del modelo base `benthecarman/DeepSeek-V4.1-Flash-1214-uncensored` antes de uso comercial.
- Caveats de producción: el tamaño del repositorio (1.392,5 GB) y de cada fichero (250-507 GB) exige infraestructura de servidor; no es viable en estaciones de trabajo convencionales. La cuantización IQ1_M pierde calidad de forma notable frente a Q4_K_XL. La exclusión de `attn_output_a` de la imatrix puede afectar ligeramente a la calidad de la cuantización. El modelo está pensado para investigación y evaluación; su uso en producción con contenido sensible requiere filtros adicionales.
- El pipeline declarado es `image-text-to-text`, pero no se documenta qué resolución de imagen ni qué modalidades exactas soporta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/etemiz/DeepSeek-V4.1-Flash-1214-uncensored-GGUF
- Modelo base: https://huggingface.co/benthecarman/DeepSeek-V4.1-Flash-1214-uncensored
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Repositorio `llama.cpp`: no se proporciona enlace en la información disponible.

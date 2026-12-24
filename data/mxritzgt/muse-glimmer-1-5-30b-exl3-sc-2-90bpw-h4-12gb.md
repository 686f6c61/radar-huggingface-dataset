# mxritzgt/Muse-Glimmer-1.5-30B-EXL3-SC-2.90bpw-H4-12GB

## Resumen

Muse Glimmer 1.5 30B EXL3-SC 2.90bpw H4 es una cuantización comunitaria del modelo de texto Muse Glimmer 1.5 30B de meta-models, publicada por el usuario de Hugging Face mxritzgt bajo el formato EXL3 (ExLlamaV3) con cuantización selectiva de precisión mixta. El objetivo declarado es ejecutar el modelo completo en una única GPU de 12 GB de VRAM (probado en una RTX 4070 Ti) manteniendo una ventana de contexto de 262.144 tokens, con las proyecciones de atención global en mayor precisión (claves y valores a 8 bits) para preservar el rendimiento en contexto largo.

El repositorio ocupa aproximadamente 14,0 GB e incluye los embeddings de entrada en BF16 en CPU, la torre de visión en 6 bits y el tokenizador. El checkpoint ocupa espacio en disco por encima de la huella de inferencia necesaria: los pesos de texto residentes en GPU, excluyendo embeddings de entrada, suman 9,13 GiB. Se trata de un artefacto de pesos, sin reentrenamiento ni modelo draft separado, orientado a generación de texto, código y llamadas a herramientas.

Su relevancia es práctica: permite ejecutar un modelo de 30.000 millones de parámetros con contexto muy largo en hardware de consumo de gama media-alta, un equilibrio que los checkpoints en BF16 no alcanzan ni en GPUs de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención global y ventana deslizante (52 capas de lenguaje), torre de visión opcional |
| Parametros totales | 30B (nombre del modelo); 6.971.685.248 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (probado); 262.144 en pruebas de texto |
| Tipos de cuantizacion | EXL3-SC (cuantizacion selectiva), 2,90 bpw medios (2,8976 bpw antes de escalas, 2,9018 con sobrecarga); H4 en cabeza de salida; proyecciones K/V globales a 8 bits; embeddings de entrada en BF16 en CPU; torre de visión en 6 bits |
| Idiomas soportados | no disponible (el autor reporta evaluaciones en ingles y codigo, pero no lista oficialmente) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 capas de lenguaje con un patrón híbrido de atención: las capas 3, 7, ..., 51 (indexadas desde cero) atienden al contexto completo, mientras que el resto (39 capas) usa ventana deslizante. Sobre ese esquema, el autor aplica una asignación de pesos denominada G4-KV8: las proyecciones de query, gate y output de las capas de atención global se cuantizan a 4 bits, las proyecciones de clave y valor a 8 bits, los 39 bloques de ventana deslizante y todos los MLP mantienen precisión mixta de la asignación original, y la cabeza de salida es H4 (4 bits). El punto de partida fue una asignación H4 de 2,85 bpw, a la que se añadieron 143,61 MiB extra dedicados a las 13 capas que atienden al contexto completo.

La fuente de los pesos es el checkpoint original en BF16 de meta-models/Muse-Glimmer-1.5-30B. Esta release únicamente cambia la precisión y el formato de almacenamiento: no incluye ajuste fino ni modelo draft independiente. El autor documenta que la decodificación especulativa en el código de ejemplo se basa en propuestas de n-gramas (parámetro `num_draft_tokens`), no en un modelo separado. El runtime almacena caché K/V a 4 bits (K4V4), pese a que las proyecciones K/V pesadas estén a 8 bits: la precisión de las proyecciones es de pesos, no de caché.

## Capacidades

- Generación de texto conversacional y de razonamiento, con soporte de nivel de esfuerzo de razonamiento en la plantilla de chat (`reasoning_effort`, con valor máximo `xhigh` en el ejemplo del autor).
- Generación de código: el autor reporta una concordancia del 90,12 % en top-1 respecto a BF16 en posiciones de ingles y codigo.
- Llamadas a herramientas (tool calling), declarado en las etiquetas del repositorio.
- Ventana de contexto extensa de 262.144 tokens para texto, utilizada en las pruebas de memoria.
- Capacidad multimodal mediante torre de visión incluida en el repositorio en 6 bits, aunque no evaluada y no cargada en el perfil de 12 GB.
- Multilingüe según la evaluación del autor («All languages + code» con un 89,45 % de concordancia top-1), aunque no se enumeran los idiomas.
- Modo de razonamiento con etiquetas think en la plantilla de chat.

## Casos de uso

- Chat conversacional de contexto largo en un PC de sobremesa: con 262.144 tokens de ventana, el modelo puede mantener conversaciones o procesar documentos extensos en una GPU de 12 GB, sin trocear el historial ni recurrir a recuperación externa.
- Análisis de repositorios de código: la ventana de 262K tokens permite cargar varios ficheros fuente de un proyecto mediano-grande y hacer preguntas sobre él en una sola pasada; el modelo está optimizado para código según la evaluación del autor.
- Asistentes con tool calling: las etiquetas del modelo declaran soporte de llamadas a herramientas, por lo que puede integrarse en flujos donde el modelo decide invocar APIs o funciones locales.
- Generación de código asistida en entornos con GPU limitada: la concordancia del 90,12 % en top-1 con BF16 en ingles y codigo indica que la pérdida por cuantización es acotada, lo que resulta aceptable para autocompletado y generación de funciones en máquinas de 12 GB.
- Razonamiento con presupuesto controlado: la plantilla de chat admite `reasoning_effort`, de modo que aplicaciones sensibles a latencia pueden reducir el esfuerzo de razonamiento y las que prioricen calidad aumentarlo.
- Procesamiento de documentos largos: contratos, informes técnicos o expedientes de cientos de miles de tokens pueden procesarse en una sola llamada, con 4-bit K/V en caché para ajustar el presupuesto de memoria.
- Prototipado e investigación con GPUs de consumo: sirve para experimentar con un modelo de 30B en hardware modesto (RTX 4070 Ti y similares) antes de escalar a un despliegue mayor.

## Benchmarks y rendimiento

Concordancia con BF16 nativo (modelo cuantizado frente a BF16, evaluado en A100 80 GB):

| Conjunto | Posiciones evaluadas | Top-1 | BF16 en top-5 |
|---|---:|---:|---:|
| Ingles + codigo | 151.490 | 90,12 % | 99,34 % |
| Solo ingles | 135.114 | 90,29 % | 99,45 % |
| Todos los idiomas + codigo | 167.866 | 89,45 % | 99,28 % |

Otras métricas publicadas por el autor:

| Metrica | Resultado |
|---|---:|
| GPQA Diamond (subconjunto fijo de 100 preguntas) | 91/100 (BF16: 91/100) |
| Velocidad mediana de decodificacion (3 prompts cortos, sin draft, RTX 4070 Ti) | 38,5 tokens/s |
| Pesos de texto en GPU, sin embeddings de entrada | 9,13 GiB |
| Cache K4V4 y estados de ventana deslizante, una secuencia | 1.033,5 MiB |

Los datos de GPQA corresponden al subconjunto fijo de 100 preguntas seleccionado por el autor, no al conjunto completo; la comparación directa con otras publicaciones debe hacerse con cautela.

## Requisitos de hardware

- VRAM estimada: 9,13 GiB de pesos de texto en GPU en el perfil usado, más 1.033,5 MiB de caché K4V4 y estados de ventana deslizante para una secuencia con 262K tokens. El pico de PyTorch reportado durante la prueba de prompt largo fue de 10,24 GiB asignados, sin contar el driver CUDA ni el escritorio; en una instantánea de CUDA en Windows solo quedaban 243 MiB libres.
- Entorno validado: GPU de 12 GB (RTX 4070 Ti), Windows, ExLlamaV3 1.7.4, PyTorch 2.11.0+cu128, una única secuencia de texto, ventana de 262.144 tokens. Máquina de prueba con unos 11 GiB libres antes de cargar.
- Embeddings de entrada: BF16 en memoria de sistema (CPU), no en GPU.
- Torre de visión: incluida en el repositorio en 6 bits, pero debe dejarse descargada en el perfil de 12 GB.
- Opciones de despliegue: exclusivamente ExLlamaV3 (librería declarada `exllamav3`). El autor proporciona un ejemplo Python con `Config.from_directory`, `Cache` con `layer_type=CacheLayer_quant`, K y V a 4 bits, `max_batch_size=1`, `max_chunk_size=512` y un tamaño recurrente de caché de 512 MiB. Variables de entorno recomendadas antes de importar PyTorch/ExLlamaV3: `EXL3_LOAD_ARENA=0`, `EXL3_INT8_SLICE_N=2048`, `EXL3_QC_STAGING=0` y, en Windows, `PYTORCH_CUDA_ALLOC_CONF=backend:cudaMallocAsync`.
- Decodificación especulativa por n-gramas: opcional (`num_draft_tokens=4` en el ejemplo), con 0,914 MiB de página de caché física adicional para mantener el presupuesto lógico de 262K tokens.
- Throughput: 38,5 tokens/s de mediana en decodificación con tres prompts cortos sin draft en una RTX 4070 Ti. No se publica throughput para lotes mayores ni para GPU de centro de datos.
- Recomendación de uso: para 262K tokens reales el margen en 12 GB es muy estrecho (los 243 MiB libres reportados); conviene cerrar aplicaciones gráficas y usar una sola ranura y `max_chunk_size` de 512.

## Comparativa con modelos similares

No se ha publicado en la información proporcionada una comparación formal con otros modelos de 30B o con otras cuantizaciones del mismo modelo base. Los datos disponibles permiten contrastar únicamente esta cuantización con el checkpoint BF16 de origen:

| Aspecto | Esta cuantización (EXL3-SC, 2,90 bpw) | Muse Glimmer 1.5 30B BF16 |
|---|---|---|
| Peso en GPU (texto) | 9,13 GiB | No disponible en la información |
| Ventana de contexto probada | 262.144 tokens en RTX 4070 Ti de 12 GB | No disponible en la información; evaluado en A100 80 GB |
| GPQA Diamond (100 preguntas fijas) | 91/100 | 91/100 |
| Concordancia top-1 con BF16 (ingles + codigo) | 90,12 % | Referencia (100 %) |
| Licencia | apache-2.0 | apache-2.0 (según el repositorio derivado; no verificado en la ficha del base) |

Para comparar con alternativas de la misma categoría (otros modelos de ~30B cuantizados), no hay datos de benchmarks en la información disponible.

## Limitaciones y advertencias

- La evaluación de concordancia con BF16 se hizo con conjuntos y número de posiciones elegidos por el autor, no con benchmarks estandarizados completos; la cifra de top-1 del 90,12 % no equivale a una caída de calidad del 10 % en tareas reales, pero tampoco es directamente comparable con métricas de terceros.
- GPQA Diamond se evalúa sobre un subconjunto fijo de 100 preguntas, no el conjunto completo, por lo que no debe compararse con puntuaciones publicadas sobre el set íntegro.
- El rendimiento en contexto largo a 262K tokens está verificado en términos de memoria, no de calidad de recuperación de información lejana; no hay evaluación tipo «needle in a haystack».
- La cuantización es agresiva (2,90 bpw medios, 4 bits en proyecciones Q/gate/output y cabeza de salida); es esperable degradación en tareas sensibles a precisión más allá de las métricas reportadas, por ejemplo razonamiento matemático fino o idiomas de bajos recursos.
- Con 12 GB de VRAM el margen es mínimo (243 MiB libres observados en una instantánea durante generación un Windows); cualquier aplicación en segundo plano o carga gráfica puede provocar fallos de memoria.
- La torre de visión no está evaluada y no debe cargarse en el perfil de 12 GB; su calidad en tareas multimodales es desconocida.
- Restriciones de licencia: el repositorio declara `apache-2.0`, pero debe verificarse la licencia y las condiciones de uso del modelo base meta-models/Muse-Glimmer-1.5-30B antes de un uso comercial en producción.
- Compatibilidad: el artefacto requiere ExLlamaV3; no es utilizable con vLLM, llama.cpp, Ollama ni TGI sin conversión previa. Existen variables de entorno que deben fijarse antes de importar PyTorch/ExLlamaV3 para reproducir la configuración de memoria.
- El modelo base tiene riesgos estándar de alucinación y sesgos sociales; no se publican evaluaciones de sesgo ni de seguridad en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: la cuantización no tiene validación por parte de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mxritzgt/Muse-Glimmer-1.5-30B-EXL3-SC-2.90bpw-H4-12GB
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint BF16 de origen (arquitectura de ficheros): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- ExLlamaV3 (releases): https://github.com/turboderp-org/exllamav3/releases/tag/v1.7.4
- Configuración de cuantización en el repositorio: https://huggingface.co/mxritzgt/Muse-Glimmer-1.5-30B-EXL3-SC-2.90bpw-H4-12GB/blob/main/quantization_config.json

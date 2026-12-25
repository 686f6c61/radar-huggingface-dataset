# ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF

## Resumen

Muse-Glimmer-1.5-30B (GSQ-RCO GGUF) es una familia de cuantizaciones GGUF no uniformes del modelo multimodal denso Muse-Glimmer-1.5-30B, producidas por el Deep Algorithms and Systems Lab (DASLab) del Institute of Science and Technology Austria (ISTA). Se distribuyen cuatro builds de precisión mixta —IQ2_XS (2,50 bpw), IQ2_S (2,75 bpw), IQ3_XXS (3,00 bpw) e IQ3_S (3,24 bpw)— que asignan un tipo de cuantización distinto a cada matriz de proyección del modelo de lenguaje.

El modelo base es un transformer causal denso de 29,6B parámetros con un codificador de percepción de aproximadamente 1,8B parámetros para imagen y vídeo, ventana de contexto superior a 1M de tokens y 52 capas con atención deslizante y global alternadas. La cuantización IQ3_XXS alcanza el 99,7% de la media de tareas del modelo base (93,66 frente a 93,93) según las curvas publicadas por el autor.

La relevancia práctica es que los builds de 2,50-3,24 bpw reducen el peso en GPU a 8,30-10,75 GB, manteniendo la calidad del modelo base dentro del ruido estadístico. Esto permite desplegar un modelo multimodal de 30B con contexto de más de 1M de tokens en tarjetas de consumo de 12-16 GB, con soporte de decodificación especulativa mediante un draft model DFlash-2 separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso multimodal (52 capas; patrón de 3 capas de atención deslizante con ventana 2048 y RoPE + 1 capa de atención global sin codificación posicional; atención con puerta, 32 cabezas de consulta y 2 cabezas clave-valor; SwiGLU de ancho 19.968) |
| Parametros totales | 29,6B (modelo de lenguaje) + ~1,8B (codificador de percepción); 27.854.794.240 parámetros según metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Superior a 1M de tokens |
| Tipos de cuantizacion | IQ2_XS (2,50 bpw), IQ2_S (2,75 bpw), IQ3_XXS (3,00 bpw) e IQ3_S (3,24 bpw); asignación por tensor mediante GSQ + RCO; embedding en BF16; proyector de visión en BF16 o Q8_0; draft model Q4_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Detalle de ficheros publicados:

| Fichero | bpw | En GPU | Embedding | Tamano | Notas |
|---|---|---|---|---|---|
| `Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS.gguf` | 2,50 | 8,30 GB | 2,69 GB | 10,99 GB | El más pequeño |
| `Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_S.gguf` | 2,75 | 9,12 GB | 2,69 GB | 11,81 GB | |
| `Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS.gguf` | 3,00 | 9,94 GB | 2,69 GB | 12,63 GB | |
| `Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_S.gguf` | 3,24 | 10,75 GB | 2,69 GB | 13,44 GB | El más grande |
| `mmproj-Muse-Glimmer-1.5-30B-BF16.gguf` | No aplica | 3,85 GB | No aplica | 3,85 GB | Proyector de visión, válido para todos los builds |
| `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf` | No aplica | 2,06 GB | No aplica | 2,06 GB | Proyector de visión en Q8_0 |
| `dflash-Muse-Glimmer-1.5-30B-Q4_K.gguf` | No aplica | 1,88 GB | No aplica | 1,88 GB | Draft DFlash-2 para decodificación especulativa |

El bpw se calcula como media de todos los tensores del modelo de lenguaje excepto el token embedding (26,51B pesos). La columna «En GPU» corresponde a lo que llama.cpp coloca en VRAM con `-ngl 99`; el embedding, al mantenerse en BF16, llama.cpp lo deja en memoria del sistema y no consume VRAM.

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 29,6B parámetros con un codificador de percepción de aproximadamente 1,8B parámetros para entradas de imagen y vídeo. Consta de 52 capas que repiten un patrón de tres capas de atención de ventana deslizante (ventana de 2048, con RoPE) seguidas de una capa de atención global sin codificación posicional. Todas las capas emplean atención con puerta, 32 cabezas de consulta y 2 cabezas clave-valor, y una red feed-forward SwiGLU de ancho 19.968. La ventana de contexto supera 1M de tokens.

La cuantización no es un proceso de redondeo uniforme. Cada uno de los 313 matrices de proyección del modelo de lenguaje (proyecciones query, gate y output de atención, las tres proyecciones feed-forward de cada capa y la cabeza de salida) recibe un tipo de cuantización independiente. El procedimiento combina dos métodos desarrollados en DASLab:

- **GSQ (Gumbel-Softmax Quantization, arXiv:2604.18556)**: cuantización escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación de Gumbel-Softmax. Cierra buena parte de la brecha entre cuantización escalar y vectorial en el rango de 2 a 3 bits, manteniendo formatos escalares desplegables como GGUF.
- **RCO (Riemannian Constrained Optimization, arXiv:2605.00649)**: asignación de uno de K tipos de cuantización a cada uno de N tensores bajo un presupuesto de tamaño total. Reformula la restricción de presupuesto como una variedad riemanniana suave en el espacio de logits, lo que permite optimizar por gradiente directamente sobre la pérdida de tarea con cumplimiento exacto del presupuesto y sin hiperparámetros específicos de la restricción.

No se han publicado en la información disponible detalles sobre el dataset de entrenamiento del modelo base, los tokens totales, la composición de datos, ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto en modo conversacional (`pipeline_tag: image-text-to-text`).
- Comprensión de imagen y vídeo mediante el codificador de percepción y el proyector `mmproj` publicado por separado.
- Contexto extenso: ventana superior a 1M de tokens, adecuada para documentos largos, extracción sobre corpus masivos y conversaciones multi-turno con memoria amplia.
- Razonamiento y matemáticas: las curvas del autor evalúan AIME25 y GPQA-Diamond, indicando capacidad de razonamiento avanzado y conocimiento científico de nivel de posgrado.
- Generación de código: evaluado en LiveCodeBench v6.
- Decodificación especulativa mediante el draft model DFlash-2 (`dflash-Muse-Glimmer-1.5-30B-Q4_K.gguf`), separado de los pesos principales.
- Despliegue compatible con llama.cpp en formato GGUF con tokens de chat; los metadatos del Hub marcan `endpoints_compatible`.
- Soporte de tool calling y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- **Despliegue local de un modelo multimodal de 30B en GPU de consumo**: con el build IQ2_XS (8,30 GB en GPU) más el proyector de visión Q8_0 (2,06 GB), el conjunto cabe en tarjetas de 12-16 GB como la RTX 4090 o la RTX 4080, permitiendo asistencia visual local sin servidores externos.
- **Análisis de documentos extensos y corpus largos**: la ventana de más de 1M de tokens permite procesar libros completos, expedientes o bases de código en una sola pasada, sin troceado agresivo ni pérdida de referencias cruzadas entre secciones.
- **Atención al cliente multimodal con conversaciones multi-turno**: el modelo acepta imagen y texto simultáneamente y mantiene contexto amplio, útil para triaje de incidencias con capturas de pantalla, comprobantes o fotos de producto en un único hilo.
- **Razonamiento científico y matemático asistido**: según las evaluaciones del autor (AIME25 y GPQA-Diamond), el modelo conserva casi toda la calidad del base en cuantización de 3 bits (IQ3_XXS alcanza el 99,7% de la media de tareas), adecuado para relatoría interna de problemas y verificaciones de física o química.
- **Asistencia de código en pipelines de CI/CD**: evaluado en LiveCodeBench v6 y desplegable mediante llama.cpp con API compatible con OpenAI, se puede integrar como servicio de revisión de parches, explicación de diff o generación de pruebas unitarias.
- **Inferencia con latencia reducida en entornos con presupuesto de memoria**: la combinación de cuantización de bajo bpw y el draft model DFlash-2 para decodificación especulativa está pensada para maximizar tokens por segundo cuando la memoria disponible es el cuello de botella.
- **Investigación en compresión de modelos**: los builds GSQ-RCO sirven como material reproducible de los papers de cuantización escalar no uniforme, permitiendo comparar asignaciones por tensor y efectos de precisión sin reentrenar.

## Benchmarks y rendimiento

La información disponible solo muestra de forma explícita un resultado de la media de tareas y las gráficas de comparación, sin tabla numérica completa por benchmark. Los datos citados son:

| Modelo | AIME25 | GPQA-Diamond | LiveCodeBench v6 | Media de tareas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base) | Publicado solo en gráfica | Publicado solo en gráfica | Publicado solo en gráfica | 93,93 |
| GSQ-RCO IQ3_XXS (3,00 bpw) | Publicado solo en gráfica | Publicado solo en gráfica | Publicado solo en gráfica | 93,66 (99,7% del base) |
| GSQ-RCO IQ3_S (3,24 bpw) | Publicado solo en gráfica | Publicado solo en gráfica | Publicado solo en gráfica | 98,8% del base |

No se especifican en la información proporcionada las cifras exactas de IQ2_XS e IQ2_S. Los resultados por benchmark se publican únicamente como gráfica (`assets/plots/Muse-Glimmer-1.5-30B-benchmarks_bars.png`) y no como tabla numérica accesible. El autor señala que la diferencia entre IQ3_XXS e IQ3_S está dentro del ruido: una respuesta de AIME25 vale 0,21 puntos sobre 16 muestras y las desviaciones estándar por muestra son de 1,3 a 2,9 puntos en AIME25 y de 0,5 a 1,5 puntos en GPQA-Diamond.

## Requisitos de hardware

- **VRAM estimada**: 8,30 GB (IQ2_XS), 9,12 GB (IQ2_S), 9,94 GB (IQ3_XXS) y 10,75 GB (IQ3_S) en GPU con `-ngl 99`. El token embedding (2,69 GB, BF16) queda en memoria del sistema y no ocupa VRAM. Hay que sumar el proyector de visión si se usa entrada de imagen (3,85 GB en BF16 o 2,06 GB en Q8_0) y, si se activa decodificación especulativa, el draft model (1,88 GB).
- **Presupuesto total de memoria**: para la configuración multimodal completa con IQ2_XS y proyector Q8_0 se necesitarían del orden de 8,30 + 2,06 GB en GPU; con IQ3_S y proyector BF16, del orden de 10,75 + 3,85 GB.
- **GPU recomendadas**: tarjetas de consumo de 12-16 GB (RTX 4080, RTX 4090, RTX 5070 Ti) para los builds IQ2_XS e IQ2_S; 16 GB GAX/24 GB si se añade el proyector de visión en BF16 o el draft model. Para servidores, A100 40/80 GB, H100 y L40S permiten ejecutar la configuración multimodal completa y trabajar con contexto de 1M de tokens. No se han publicado pruebas concretas por modelo de GPU en la información disponible.
- **Opciones de despliegue**: llama.cpp es el runtime de referencia (los tamaños «En GPU» se calculan con llama.cpp y `-ngl 99`). El repositorio es GGUF estándar, por lo que otros runtimes con soporte GGUF y de atención con puerta pueden cargarlo; la compatibilidad específica con Ollama, vLLM o TGI no está documentada en la información disponible.
- **Latencia y throughput**: no disponibles. No se publican cifras de tokens por segundo ni de latencia; únicamente se indica que el draft model DFlash-2 está pensado para decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base, BF16) | 29,6B + 1,8B | >1M tokens | 93,93 media de tareas (referencia) | Apache 2.0 | Peso base en BF16; requiere ~60 GB |
| Muse-Glimmer-1.5-30B GSQ-RCO IQ2_XS | 29,6B + 1,8B | >1M tokens | No disponible en tabla; gráfica publicada | Apache 2.0 | 10,99 GB totales, 8,30 GB en GPU |
| Muse-Glimmer-1.5-30B GSQ-RCO IQ3_XXS | 29,6B + 1,8B | >1M tokens | 93,66 (99,7% del base) | Apache 2.0 | 12,63 GB totales, 9,94 GB en GPU |
| Muse-Glimmer-1.5-30B GSQ-RCO IQ3_S | 29,6B + 1,8B | >1M tokens | 98,8% del base | Apache 2.0 | 13,44 GB totales, 10,75 GB en GPU |

No se dispone de datos sobre cuantizaciones uniformes estándar (por ejemplo, Q4_K_M) del mismo modelo base para comparar dentro de la información proporcionada.

## Limitaciones y advertencias

- **Sesgos**: no disponible; no se documentan en la información proporcionada sesgos conocidos del modelo base ni del proceso de cuantización.
- **Riesgo de alucinación**: no cuantificado; el comportamiento a 2-3 bits puede degradarse de forma distinta según la tarea. Las curvas muestran una caída mayor en los builds de menor bpw, aunque no se detallan números por benchmark.
- **Idiomas**: la idoneidad multilingüe no está documentada; el Hub no declara lista de idiomas. No se recomienda asumir cobertura sólida fuera del inglés sin validación propia.
- **Licencia y uso comercial**: Apache 2.0 en el repositorio de cuantización; hay que verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` antes de uso comercial.
- **Dependencia del runtime**: los tamaños de VRAM indicados asumen el comportamiento de llama.cpp; con otros motores, la gestión del embedding y la atención con puerta puede variar.
- **Draft model y proyector separados**: el uso de imagen o vídeo requiere cargar el fichero `mmproj` correspondiente; la decodificación especulativa requiere cargar además `dflash-Muse-Glimmer-1.5-30B-Q4_K.gguf`. Sin ellos, las capacidades multimodales o especulativas no están disponibles.
- **Contexto de 1M tokens**: no se documenta el consumo real de KV cache ni el rendimiento a esa longitud; el coste de memoria crecerá de forma adicional al peso del modelo.
- **Validación de calidad**: las cifras por benchmark solo existen como gráfica; cualquier decisión de despliegue debería validarse con evaluaciones propias sobre el dominio objetivo.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF)
- [Modelo base: Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Paper GSQ (arXiv:2604.18556)](https://arxiv.org/abs/2604.18556)
- [Paper RCO (arXiv:2605.00649)](https://arxiv.org/abs/2605.00649)
- [Código GSQ](https://github.com/IST-DASLab/GSQ)
- [Código RCO](https://github.com/IST-DASLab/RCO)
- [Organización DASLab en GitHub](https://github.com/IST-DASLab)

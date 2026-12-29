# cyttic/exp45-vit-pinkas-ft-k3p-p3-old-seed44

## Resumen

`cyttic/exp45-vit-pinkas-ft-k3p-p3-old-seed44` es un modelo de vision para reconocimiento de texto manuscrito histórico (lectura de líneas en documentos Pinkas) desarrollado por el usuario cyttic. Se basa en un Vision Transformer (ViT) con cabecera CTC, ajustado a partir del checkpoint `cyttic/exp45-vit-pinkas-pre-k3p-p3` con semilla 44 sobre 83 líneas reales del dataset Pinkas correspondientes a 3 páginas de adaptación.

El modelo resuelve el problema de transcripción automática de manuscritos históricos del corpus Pinkas (registros comunitarios judíos), un caso de HTR (*handwritten text recognition*) con tipografía y escritura altamente variables. Es relevante porque el autor publica métricas concretas de generalización (CER 0,2101 y WER 0,6445 sobre 3 páginas de desarrollo, 108 líneas) junto con el dataset de predicciones y el log de entrenamiento, lo que permite evaluar la reproducibilidad de un ajuste fino con muy pocos datos (83 líneas) y aumento de datos activado.

El checkpoint ocupa 0,4 GB en el Hub y contiene 88.496.664 parámetros según los metadatos, con licencia MIT para el modelo. No se especifican idiomas soportados, pipeline de inferencia ni documentación sobre arquitectura interna más allá de la referencia "vit CTC reader".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC, según la model card ("vit CTC reader"); número de capas y dimensión no disponibles |
| Parametros totales | 88.496.664 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión sobre imágenes de línea; no aplica ventana de tokens textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precisión de entrenamiento; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un "vit CTC reader": un Vision Transformer que procesa imágenes de líneas manuscritas y emite secuencias de caracteres mediante una cabecera Connectionist Temporal Classification (CTC), lo que evita la necesidad de alineaciones carácter a carácter durante el entrenamiento. No se detallan el número de bloques, la resolución de entrada, el vocabulario de salida ni el preentrenamiento del backbone ViT.

El ajuste fino parte del checkpoint `cyttic/exp45-vit-pinkas-pre-k3p-p3` (run `ft_k3p_P3_old_s44`, semilla 44) y emplea 83 líneas reales del dataset Pinkas distribuidas en 3 páginas de adaptación, con aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py`. Los datos provienen del *The Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). La evaluación en desarrollo se realizó sobre 3 páginas (108 líneas) con contraste estirado y decodificación greedy, obteniendo CER 0,2101 y WER 0,6445. No se menciona uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre documentos históricos del corpus Pinkas.
- Transcripción de secuencias mediante decodificación CTC greedily, tal como se emplea en la evaluación de desarrollo.
- Tolerancia a variabilidad de escritura y contraste gracias al aumento de datos durante el ajuste fino y al preprocesado de contraste estirado en evaluación.
- Ajuste fino con conjuntos de datos muy pequeños (83 líneas de entrenamiento en este run).
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la entrada de imagen.
- No consta capacidad multilingüe documentada ni modo de razonamiento (*thinking*).

## Casos de uso

- Digitalización de archivos comunitarios históricos: el modelo transcribe líneas de registros Pinkas para acelerar la catalogación de manuscritos, aprovechando su ajuste específico sobre el dominio (CER 0,2101 en desarrollo).
- Preanotación para revisión humana en proyectos de humanidades digitales: las predicciones línea a línea sirven como borrador inicial que un paleógrafo corrige, reduciendo el coste frente a transcripción manual.
- Control de calidad de pipelines HTR: como modelo con métricas y predicciones publicadas (`dev_predictions.tsv`), permite comparar el efecto de cambios en preprocesado (por ejemplo, contraste estirado) sobre el mismo conjunto de 3 páginas.
- Investigación en aprendizaje con pocos datos: el run documenta el ajuste con 83 líneas y semilla fija, útil como línea base reproducible para experimentos de aumento de datos (`pinkas_augment.py`).
- Segmentación y transcripción en lote de escaneos de colecciones privadas con escritura similar: la cabecera CTC permite transcribir líneas sin requerir alineaciones manuales previas.
- Integración en flujos de indexación y búsqueda: las transcripciones generadas alimentan índices de texto para búsqueda sobre documentos históricos, aun con la tasa de error actual que exige validación posterior.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0,2101 | 3 páginas de desarrollo, 108 líneas | Contraste estirado, decodificación greedy |
| WER | 0,6445 | 3 páginas de desarrollo, 108 líneas | Contraste estirado, decodificación greedy |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros benchmarks estándar no aplican a esta tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 88,5 M de parámetros en FP32 el peso ronda los 0,35 GB, por lo que la inferencia línea a línea cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia, aunque no hay mediciones publicadas.
- Cabe en GPU de consumo: sí, por tamaño del checkpoint (0,4 GB en el Hub); no hay validación documentada sobre modelos concretos como RTX 4090 o RTX 3060.
- Opciones de despliegue: no disponible; los pesos están en safetensors y no se proporciona código de inferencia ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de la misma categoría (HTR de líneas Pinkas con ViT+CTC de ~88 M de parámetros). El propio autor referencia el modelo base `cyttic/exp45-vit-pinkas-pre-k3p-p3` como punto de partida del ajuste fino.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp45-vit-pinkas-ft-k3p-p3-old-seed44 | 88.496.664 | no aplica (imagen) | CER 0,2101 / WER 0,6445 en dev (108 líneas) | MIT | Hugging Face |
| cyttic/exp45-vit-pinkas-pre-k3p-p3 | no disponible | no aplica (imagen) | no disponible | no disponible | Hugging Face (referenciado) |
| Otros HTR (Kraken, Transkribus, TrOCR) | no disponible | no aplica | no disponible | no disponible | no comparado en la información |

## Limitaciones y advertencias

- El tamaño del conjunto de evaluación es muy pequeño (3 páginas, 108 líneas), por lo que CER y WER tienen alta incertidumbre y pueden no generalizar a otras páginas o escribanos.
- WER de 0,6445 indica que aproximadamente 2 de cada 3 palabras contienen errores; no es apto para transcripción automática sin revisión humana.
- El ajuste fino se realizó con solo 83 líneas reales; hay riesgo de sobreajuste a las 3 páginas de adaptación.
- No se documentan sesgos, idiomas soportados ni vocabulario de caracteres; se desconoce su comportamiento fuera del dominio Pinkas.
- Licencia MIT para los pesos, pero los datos de entrenamiento (The Pinkas Dataset) están bajo CC-BY-4.0, lo que requiere atribución si se redistribuye el dataset.
- No se proporciona código de inferencia, preprocesado ni pipeline; el usuario debe reconstruir el flujo (incluido el contraste estirado) a partir de los archivos publicados.
- Riesgo de alucinación de caracteres: la decodificación CTC greedily puede emitir secuencias plausibles pero incorrectas en zonas de bajo contraste o escritura degradada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-k3p-p3-old-seed44
- Checkpoint base referenciado: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-k3p-p3
- The Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; enlace directo no disponible en la información proporcionada.

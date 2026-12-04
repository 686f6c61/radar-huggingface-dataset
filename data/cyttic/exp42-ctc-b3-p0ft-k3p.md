# cyttic/exp42-ctc-b3-p0ft-k3p

## Resumen

exp42-ctc-b3-p0ft-k3p es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita hebrea histórica, concretamente en las páginas del *Pinkas* (registros comunitarios judíos de la Edad Moderna). Lo desarrolla el autor identificado como `cyttic` y se publica bajo licencia MIT. Se trata de un modelo CTC (*Connectionist Temporal Classification*) construido sobre un backbone ViT (Vision Transformer) y afinado a partir de un checkpoint previo del mismo autor (`cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`), con solo 83 líneas reales de 3 páginas adaptadas del corpus Pinkas.

El modelo pertenece a una familia de experimentos (prefijo `exp42`, run `b3_k3_s42`) orientados a leer líneas manuscritas y transcribirlas. Su relevancia es acotada: es un artefacto de investigación con un conjunto de validación muy reducido (108 líneas de 3 páginas) y un rendimiento modesto (CER 0,4516; WER 0,9479), por lo que debe entenderse como un paso intermedio en una línea de trabajo, no como un sistema listo para producción.

Con 87,3 millones de parámetros y un peso en repositorio de 0,3 GB, es un modelo ligero que cabe holgadamente en cualquier GPU de consumo. No se dispone de información sobre longitud de contexto, idiomas soportados ni pipeline declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con cabecera CTC para reconocimiento de líneas manuscritas |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (por el corpus, hebreo histórico manuscrito) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline declarado | no disponible |
| Tamano del repositorio | 0,3 GB |
| Checkpoint base | `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` |
| Semilla de entrenamiento | 42 |

## Arquitectura y entrenamiento

El modelo sigue un esquema de reconocimiento de texto en imagen basado en un backbone ViT que procesa la imagen de una línea manuscrita y una cabecera CTC que decodifica la secuencia de caracteres sin necesidad de alineación explícita. La arquitectura concreta del ViT (número de capas, dimensión oculta, resolución de entrada, tamaño de parche) no está documentada en la información disponible. El entrenamiento parte de un finetune del checkpoint `exp39-ctc-human10bi-hhdgeom-llmgen-50k`, lo que sugiere una cadena de ajustes sucesivos sobre datos sintéticos y reales.

El ajuste fino se realizó sobre 83 líneas reales extraídas de 3 páginas adaptadas del corpus Pinkas, con semilla 42 y bajo el identificador de run `b3_k3_s42`. La validación se hizo sobre 3 páginas (108 líneas) con imágenes sometidas a *contrast-stretching* y decodificación greedy. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá del corpus Pinkas, ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo CTC de OCR). El corpus Pinkas procede de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019), publicado bajo CC-BY-4.0.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de escritura hebrea histórica (corpus Pinkas).
- Transcripción a nivel de carácter y de palabra mediante decodificación CTC greedy.
- Procesamiento de imágenes con preprocesado de contraste (*contrast-stretching*) aplicado en validación.
- Adaptación a dominio mediante finetune sobre pocas líneas reales (83 líneas en este run).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del dominio del corpus.
- No se documenta modo de razonamiento (*thinking*), visión general, audio ni otras capacidades especiales.

## Casos de uso

- Digitalización de archivos comunitarios judíos: el modelo puede transcribir líneas manuscritas de páginas Pinkas digitalizadas, sirviendo como primer paso en pipelines de indexación de archivos históricos, aunque con la precisión actual requeriría revisión humana.
- Investigación en HTR (Handwritten Text Recognition) histórica: útil como checkpoint base o punto de comparación en experimentos de reconocimiento de escritura hebrea manuscrita, dado su carácter de artefacto de investigación reproducible (semilla y run documentados).
- Generación de datos sintéticos etiquetados: al proceder de un linaje de finetune sobre datos generados por LLM (`llmgen`), puede emplearse para evaluar la transferencia de datos sintéticos a líneas reales.
- Prototipado de lectores CTC para líneas manuscritas: su tamaño (87 M de parámetros) permite iterar rápidamente en una GPU de consumo para probar preprocesados (contraste, binarización) antes de escalar a modelos mayores.
- Evaluación de robustez a variaciones de contraste: el uso de *contrast-stretching* en validación permite estudiar cómo afecta el preprocesado a la tasa de error en corpus históricos.
- Análisis cuantitativo de errores en OCR histórico: con las predicciones de validación (`dev_predictions.tsv`) incluidas en el repo, se puede analizar la distribución de errores carácter a carácter para guiar futuras anotaciones.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de validación del propio autor:

| Metrica | Conjunto | Resultado |
|---|---|---|
| CER (Character Error Rate) | 3 páginas dev, 108 líneas, greedy | 0,4516 |
| WER (Word Error Rate) | 3 páginas dev, 108 líneas, greedy | 0,9479 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable en un modelo de OCR especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (87 M de parámetros, ~0,35 GB en fp32; ~0,17 GB en fp16), más el coste de activaciones del ViT, que depende de la resolución de entrada no documentada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: no se documenta integración con vLLM, llama.cpp, Ollama o TGI; al ser un modelo ViT+CTC, requeriría un *wrapper* propio (por ejemplo, con PyTorch y `transformers` si la arquitectura es compatible, o código específico del autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de HTR hebreo histórico con los que establecer una comparación rigurosa de parámetros, contexto, rendimiento y licencia. Se indica, por tanto, "no disponible". Como referencia cualitativa, el propio checkpoint base `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` del mismo autor sería el punto de comparación natural, pero no se han facilitado sus métricas.

## Limitaciones y advertencias

- Rendimiento bajo en validación: CER de 0,4516 y WER de 0,9479 sobre solo 108 líneas implican que casi la mitad de los caracteres y la práctica totalidad de las palabras se transcriben con errores; no es apto para producción sin revisión humana intensiva.
- Conjunto de validación mínimo (3 páginas) y de un único dominio (Pinkas), por lo que la generalización a otros corpus, escribanos o épocas es desconocida.
- Riesgo elevado de sobreajuste a las 83 líneas de entrenamiento y a las características específicas de las 3 páginas adaptadas.
- Sesgos conocidos: no documentados, pero un corpus de una comunidad y periodo concretos puede introducir sesgos de dominio y de estilo caligráfico.
- Limitaciones de idioma: no se declaran idiomas soportados; el modelo está orientado al hebreo manuscrito histórico y no se espera que funcione en otros alfabetos.
- Licencia MIT: permite uso comercial y modificación, pero el corpus de origen (Pinkas Dataset) está bajo CC-BY-4.0, por lo que conviene verificar la atribución correspondiente al redistribuir datos derivados.
- Alucinación: en modelos CTC el riesgo se manifiesta como sustituciones, inserciones y omisiones de caracteres, no como texto inventado semánticamente, pero el efecto práctico es igualmente grave para transcripción.
- No se documenta el pipeline de Hugging Face ni el preprocesado exacto de inferencia, lo que dificulta la reproducibilidad fuera del entorno del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k3p
- Checkpoint base: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): https://zenodo.org (referencia citada en la model card; URL exacta no disponible en la información proporcionada)

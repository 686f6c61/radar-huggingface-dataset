# cyttic/exp42-ctc-b1-pinkasreal-k12p-seed43

## Resumen

exp42-ctc-b1-pinkasreal-k12p-seed43 es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una arquitectura Vision Transformer (ViT) con cabecera CTC, desarrollado por el autor cyttic dentro de un proyecto experimental denominado "Pinkas pilot" (experimento 42, ejecución b1_k12_s43). El modelo está entrenado para leer líneas de texto manuscrito del dataset Pinkas, un corpus de manuscritos hebreos históricos publicado en Zenodo en 2019 por Rabaev, Kurar Barakat y El-Sana bajo licencia CC-BY-4.0.

La variante concreta se ha afinado desde cero (finetune from scratch) con semilla 43 sobre 326 líneas reales del corpus Pinkas correspondientes a 12 páginas de adaptación. Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, se trata de un modelo compacto orientado a una tarea muy específica: la transcripción de líneas manuscritas, no un modelo generativo de propósito general.

Su relevancia es acotada y experimental: los resultados reportados en la propia model card son modestos (CER 0,4160 y WER 0,9334 sobre 3 páginas de desarrollo con 108 líneas, decodificación greedy y contraste estirado). Resulta útil como referencia para investigación en OCR de manuscritos históricos y como punto de partida reproducible (semilla fija) para experimentos comparativos, no como solución lista para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de líneas de texto |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión por línea, no de contexto textual) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito hebreo histórico; la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema clásico de OCR de líneas: un codificador ViT que procesa la imagen de la línea manuscrita y una cabecera de clasificación con pérdida CTC (Connectionist Temporal Classification), que permite alinear secuencias de caracteres sin segmentación explícita previa. La model card indica "vit CTC reader", es decir, un lector ViT-CTC, y especifica que el ajuste se realizó "from scratch", sin partir de un checkpoint previo de otro dominio.

El entrenamiento se llevó a cabo sobre 326 líneas reales del dataset Pinkas, extraídas de 12 páginas de adaptación, con semilla 43 para garantizar reproducibilidad. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de esas líneas, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el modelo es un ViT-CTC estándar aplicado a un corpus histórico concreto.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes del corpus Pinkas (manuscritos hebreos históricos).
- Transcripción de secuencias de caracteres mediante decodificación CTC (greedy en la evaluación reportada).
- Procesamiento de imágenes de líneas con preprocesado de contraste estirado (contrast-stretched), según la configuración de evaluación descrita.
- Entrenamiento reproducible con semilla fija (seed 43), útil para experimentos controlados.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.
- No se declaran capacidades multilingües más allá del dominio del corpus de entrenamiento.

## Casos de uso

- Investigación en OCR de manuscritos históricos: el modelo sirve como baseline reproducible (semilla 43, 326 líneas) para comparar arquitecturas ViT-CTC sobre el corpus Pinkas y medir mejoras en CER/WER.
- Reproducción de experimentos: al fijar la semilla y publicar el log de entrenamiento, permite replicar el run b1_k12_s43 y validar resultados de forma controlada.
- Estudio de preprocesado de imagen: la evaluación con contraste estirado y decodificación greedy permite analizar el impacto de estas decisiones en el reconocimiento de manuscritos.
- Docencia y formación: ejemplo compacto (87 M de parámetros, 0,3 GB) de pipeline OCR con ViT y CTC para cursos de visión por computador.
- Punto de partida para fine-tuning: al ser un modelo pequeño y con licencia MIT, puede ajustarse sobre otros corpus de líneas manuscritas con recursos limitados.
- Análisis de errores en transcripción histórica: los ficheros dev_predictions.tsv y results.json permiten inspeccionar fallos por línea y caracterizar patrones de error del modelo.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| CER (Character Error Rate) | 3 páginas de desarrollo, 108 líneas, contraste estirado, greedy | 0,4160 |
| WER (Word Error Rate) | 3 páginas de desarrollo, 108 líneas, contraste estirado, greedy | 0,9334 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni métricas adicionales sobre el conjunto de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 M de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 0,35 GB; en fp16 alrededor de 0,17 GB, más el coste de activaciones de las imágenes de entrada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es tan pequeño que no aprovecha hardware de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por línea.
- Opciones de despliegue: al ser un ViT-CTC con pesos safetensors, requiere cargar la arquitectura correspondiente (probablemente con transformers o código propio del autor); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (OCR de manuscritos históricos con ViT-CTC) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,4160 y WER de 0,9334 sobre el conjunto de desarrollo indican una tasa de error alta; no es apto para transcripción automática fiable sin revisión humana.
- Dominio muy restringido: entrenado únicamente con 326 líneas del corpus Pinkas; es probable que generalice mal a otros manuscritos, idiomas o estilos de escritura.
- Sin datos de sesgo: la model card no documenta sesgos conocidos, pero el corpus histórico puede reflejar particularidades de la escritura y del material original.
- Riesgo de alucinación de caracteres: en modelos CTC la salida puede contener sustituciones o inserciones plausibles pero incorrectas, especialmente con imágenes de bajo contraste.
- Licencia MIT: permite uso comercial, pero el corpus de entrenamiento (Pinkas, CC-BY-4.0) impone obligaciones de atribución que conviene revisar antes de redistribuir derivados.
- Sin soporte declarado de idiomas ni de contexto textual: no debe emplearse como modelo generativo ni de conversación.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad; tratar como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k12p-seed43
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la información disponible; referencia citada en la model card como *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0.

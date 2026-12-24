# cyttic/exp42-crnn-p0ft-k12p-seed44

## Resumen

`exp42-crnn-p0ft-k12p-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) desarrollado por el usuario `cyttic` en el marco del proyecto experimental exp42, orientado al reconocimiento de texto en manuscritos históricos del corpus Pinkas. Se trata de un modelo CRNN (Convolutional Recurrent Neural Network) con decodificación CTC, afinado a partir del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` con semilla 44 y 326 líneas reales procedentes de 12 páginas adaptadas del corpus Pinkas.

El modelo resuelve el problema de transcripción automática de líneas manuscritas en hebreo histórico, un dominio con gran variabilidad caligráfica y degradación documental. Su relevancia radica en el contexto de investigación en humanidades digitales: permite evaluar la transferencia de un modelo preentrenado con datos sintéticos (`llmgen`, `human10bi`, `hhdgeom`) a un pequeño conjunto de líneas reales, midiendo el impacto del ajuste fino en CER y WER.

Con 5.329.926 parámetros, es un modelo ligero que puede ejecutarse en CPU o en GPUs de consumo, lo que facilita su integración en pipelines de digitalización documental. El repositorio, de tamaño negligible (0.0 GB), incluye pesos en formato safetensors junto con artefactos de evaluación (`results.json`, `dev_predictions.tsv`) y el registro de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (Convolutional Recurrent Neural Network) con cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (dominio: manuscrito histórico hebreo del corpus Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de un lector CRNN para OCR de líneas: una columna de capas convolucionales extrae características visuales de la imagen de la línea manuscrita, seguida de una secuencia recurrente (habitualmente LSTM/GRU bidireccional) y una cabeza de clasificación con pérdida CTC para alinear secuencia de caracteres sin segmentación previa. Esta combinación es estándar en transcripción de manuscritos y adecuada para salidas de longitud variable.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, que combina datos generados con LLM (`llmgen`), datos humanos (`human10bi`) y transformaciones geométricas (`hhdgeom`). El ajuste fino (finetune) se realizó sobre 326 líneas reales de Pinkas extraídas de 12 páginas adaptadas, con semilla 44. La evaluación se hace sobre 3 páginas de desarrollo (108 líneas) con estirado de contraste y decodificación greedy, obteniendo CER 0.2157 y WER 0.6363. No se documenta en la información disponible el uso de RLHF, DPO ni innovaciones técnicas adicionales más allá del pipeline estándar CRNN+CTC.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (OCR/HWR) mediante decodificación CTC.
- Transcripción de manuscritos históricos del corpus Pinkas en hebreo (según el contexto del dataset citado).
- Evaluación reproducible con métricas CER (Character Error Rate) y WER (Word Error Rate).
- Inferencia sobre líneas preprocesadas con estirado de contraste (contrast-stretched), según la configuración de evaluación reportada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingües: no disponibles; el entrenamiento se circunscribe al dominio Pinkas.
- No dispone de modo de razonamiento (thinking mode), visión general ni audio.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo transcribe líneas de imágenes de página ya segmentadas, reduciendo el trabajo manual de indexación en archivos y bibliotecas con colecciones hebreas históricas.
- Investigación en humanidades digitales: permite medir el efecto de ajustes finos sobre pocas líneas reales frente a modelos preentrenados con datos sintéticos, útil para estudios de transferencia en OCR histórico.
- Pipeline de búsqueda en archivos: al generar transcripciones automáticas de líneas, se puede alimentar un índice de texto completo para consultas sobre documentos digitalizados.
- Evaluación comparativa de preprocesado: el modelo y los artefactos `dev_predictions.tsv` permiten reproducir experimentos de estirado de contraste, decodificación greedy y ajuste de umbrales en pipelines de OCR.
- Prototipado en entornos con recursos limitados: con ~5.3M de parámetros, puede desplegarse en CPU o en una GPU de consumo para experimentación rápida en laboratorios con presupuesto hardware reducido.
- Anotación asistida (human-in-the-loop): las transcripciones automáticas sirven como borradores que revisores humanos corrigen, acelerando la transcripción de colecciones pequeñas o medianas.
- Línea base para modelos más grandes: se puede usar como referencia reproducible (semilla 44) en comparaciones con modelos CRNN más grandes o con enfoques basados en transformers de visión.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy, contrast-stretched) | 0.2157 | Dev: 3 páginas, 108 líneas |
| WER (greedy, contrast-stretched) | 0.6363 | Dev: 3 páginas, 108 líneas |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es un modelo de lenguaje general sino un OCR de líneas manuscritas.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 5.329.926 parámetros en fp32 los pesos ocupan ~21 MB, por lo que el modelo cabe en cualquier GPU de consumo y en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (GTX 10xx en adelante, RTX 20/30/40) es suficiente. En entornos de servidor, A100/H100 no aportan ventaja significativa frente a una GPU pequeña salvo por paralelismo en lotes grandes.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM disponibles, y también en CPU.
- Opciones de despliegue: inferencia con PyTorch o safetensors; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplicables a un CRNN de OCR en la configuración habitual).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0ft-k12p-seed44 | 5.329.926 | CRNN + CTC | Línea de imagen | CC-BY-NC-SA-4.0 | Hugging Face (cyttic) |
| exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k | no disponible | CRNN + CTC (checkpoint base) | Línea de imagen | no disponible en la información | Hugging Face (cyttic) |

No se dispone de datos de benchmarks comparativos con otros modelos de OCR histórico en la información proporcionada; por tanto, no es posible establecer una comparativa cuantitativa con alternativas. Las dos filas anteriores corresponden al modelo base citado en la model card y al presente ajuste fino.

## Limitaciones y advertencias

- El ajuste fino se realizó con solo 326 líneas reales de 12 páginas; el riesgo de sobreajuste a ese subconjunto es alto y la generalización a otras páginas o colecciones no está verificada.
- El CER de 0.2157 y el WER de 0.6363 en desarrollo indican un rendimiento moderado: el 63.6% de palabras con error hace que las transcripciones requieran revisión humana en entornos de producción.
- La evaluación utiliza estirado de contraste y decodificación greedy; el rendimiento bajo otras condiciones de preprocesado o decodificación (beam search) no está documentado.
- Dominio muy restringido: manuscritos hebreos del corpus Pinkas; no se ha validado su uso en otros manuscritos, lenguas ni tipografías impresas.
- No hay información disponible sobre sesgos, composición detallada del conjunto de entrenamiento ni sobre las condiciones de recogida del corpus Pinkas.
- Riesgo de alucinación en sentido OCR: el decodificador CTC puede generar caracteres espurios o corregir visualmente hacia formas plausibles, especialmente en líneas muy degradadas.
- Licencia CC-BY-NC-SA-4.0: uso comercial prohibido, obligación de compartir bajo la misma licencia (ShareAlike) y de atribuir; cualquier producto derivado debe cumplir estas restricciones.
- El repositorio tiene 0 descargas y 0 likes: no existe evidencia pública de validación independiente ni de mantenimiento posterior a diciembre de 2026.
- No se documenta el formato de entrada exacto (dimensiones de imagen, normalización) más allá de la referencia al estirado de contraste usado en desarrollo.
- Los datos del corpus Pinkas citado proceden de Rabaev, Kurar Barakat, El-Sana (Zenodo, 2019, CC-BY-4.0); cualquier uso debe respetar tanto la licencia del dataset como la del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k12p-seed44
- Checkpoint base citado en la model card: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Zenodo, 2019, Rabaev, Kurar Barakat, El-Sana): referencia citada en la model card, sin URL directa en la información disponible.

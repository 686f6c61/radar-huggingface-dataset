# AbdullahHedeya/muaalem-model-w2v2bert-384

## Resumen

`muaalem-model-w2v2bert-384` es un modelo de clasificación fonética multinivel orientado al análisis de la recitación coránica (tajwid), desarrollado por AbdullahHedeya y publicado en Hugging Face. El modelo parte de un backbone acústico tipo wav2vec 2.0 (la nomenclatura "w2v2bert" sugiere una combinación de representaciones acústicas wav2vec 2.0 con capas de tipo BERT) y se entrena con una cabeza de clasificación multinivel CTC (`multi_level_ctc`) para predecir simultáneamente varias dimensiones fonéticas y de reglas de recitación.

El modelo tiene 54.779.787 parámetros totales y un repositorio de 2,6 GB en formato safetensors, lo que indica pesos en precisión completa o media (no cuantizados). La model card indica que fue entrenado "from scratch on the None dataset", es decir, sin que el autor documentara la composición del corpus, y los resultados reportados corresponden a una pérdida de validación de 0,0142 y una métrica agregada "Average Per" de 0,0036 al final de 12 épocas.

La relevancia actual del modelo es acotada y especializada: no es un modelo generativo de propósito general, sino un clasificador acústico-fonético para evaluar la pronunciación y la aplicación de reglas de tajwid en árabe coránico. Es útil para herramientas de enseñanza de recitación, corrección automática de pronunciación y sistemas de feedback fonético, pero su documentación es muy escasa y no declara licencia ni idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone acústico wav2vec 2.0 con capas tipo BERT y cabeza de clasificación multinivel CTC (`multi_level_ctc`) |
| Parámetros totales | 54.779.787 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo acústico; la ventana depende del extractor de features, no documentada) |
| Tipos de cuantización | no disponible (repo en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (por la naturaleza de las etiquetas, orientado a árabe coránico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura combina un frontend acústico basado en wav2vec 2.0, que procesa la señal de audio en bruto y produce representaciones latentes, con capas de tipo transformer/BERT que modelan el contexto, y una cabeza de clasificación multinivel CTC. La etiqueta `multi_level_ctc` indica que el modelo emite predicciones en paralelo para varias dimensiones fonéticas y de tajwid, no una única secuencia de fonemas. Las dimensiones reportadas en la evaluación son: Phonemes, Hams Or Jahr, Shidda Or Rakhawa, Tafkheem Or Taqeeq, Itbaq, Safeer, Qalqla, Tikraar, Tafashie, Istitala y Ghonna.

El entrenamiento se realizó con el `Trainer` de transformers (versión 5.9.0), PyTorch 2.12.0+cu130, Datasets 4.8.5 y Tokenizers 0.22.2. Los hiperparámetros declarados son: learning rate 5e-05, batch size de entrenamiento y evaluación de 16, semilla 42, optimizador AdamW (betas 0.9/0.999, epsilon 1e-08), scheduler constante con warmup del 20 %, y 12 épocas que corresponden a 145.572 pasos. No se documenta el número de tokens de audio, la composición del dataset, ni si hubo etapas de preentrenamiento adicionales o ajuste fino supervisado con alineamientos forzados. La model card indica explícitamente "trained from scratch on the None dataset", por lo que la procedencia de los datos no está disponible.

## Capacidades

- Clasificación fonética multinivel de audio: predice fonemas y atributos articulatorios (hams/jahr, shidda/rakhawa, tafkheem/taqeeq, itbaq, safeer, qalqla, tikraar, tafashie, istitala, ghonna) sobre señal de voz.
- Evaluación de reglas de tajwid: las dimensiones de salida corresponden a reglas clásicas de recitación coránica, lo que permite detectar errores de pronunciación.
- Procesamiento de audio en bruto: al derivar de wav2vec 2.0, trabaja directamente sobre la forma de onda sin necesidad de features acústicas manuales.
- Salida CTC alineada: la cabeza CTC permite obtener alineamientos temporales entre audio y etiquetas, útil para localizar el instante exacto de un error.
- No es un modelo generativo: no soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- Capacidades multilingües: no documentadas; el dominio de etiquetas es específico del árabe coránico.
- Capacidades especiales: no se declaran modos de pensamiento, visión ni audio generativo; la única modalidad de entrada es audio.

## Casos de uso

- Corrección automática de recitación coránica: el modelo analiza una grabación y devuelve, por fonema y por regla de tajwid, la probabilidad de acierto; un sistema de tutoría puede señalar al alumno en qué instante y con qué regla se ha producido el error.
- Herramientas de aprendizaje de tajwid: integrado en una aplicación móvil o web, permite práctica guiada con feedback inmediato sobre hams, qalqla, ghonna y el resto de atributos, sin necesidad de un profesor presente.
- Evaluación objetiva en academias de recitación: permite puntuar de forma automática y consistente a estudiantes, generando informes por dimensión fonética y detectando patrones de error recurrentes.
- Investigación en fonética árabe: las salidas multinivel y los alineamientos CTC sirven para estudiar la realización acústica de reglas de tajwid en corpus de recitadores, comparando escuelas y estilos.
- Control de calidad de corpus de audio coránico: el modelo puede filtrar o etiquetar grabaciones según su corrección fonética antes de usarlas en el entrenamiento de otros sistemas de ASR o TTS.
- Verificación en pipelines de transcripción: como módulo de post-proceso de un ASR árabe, permite validar que la transcripción respeta las reglas de pronunciación esperadas en pasajes coránicos.
- Sistemas de accesibilidad y lectura asistida: para usuarios con dificultades de pronunciación, el modelo puede ofrecer retroalimentación fonética específica sobre los puntos de articulación.

## Benchmarks y rendimiento

La model card no incluye resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros); el `model-index` está vacío. Los únicos datos publicados son las métricas de evaluación del propio autor sobre el conjunto de validación, expresadas como pérdida y como "Per" (probablemente tasa de error fonética, phoneme error rate, por dimensión):

| Métrica | Valor en validación (época 12) |
|---|---|
| Loss | 0,0142 |
| Per Phonemes | 0,0061 |
| Per Hams Or Jahr | 0,0035 |
| Per Shidda Or Rakhawa | 0,0056 |
| Per Tafkheem Or Taqeeq | 0,0031 |
| Per Itbaq | 0,0072 |
| Per Safeer | 0,0024 |
| Per Qalqla | 0,0021 |
| Per Tikraar | 0,0024 |
| Per Tafashie | 0,0018 |
| Per Istitala | 0,0018 |
| Per Ghonna | 0,0034 |
| Average Per | 0,0036 |

No se han publicado resultados de benchmarks en la información disponible. No hay comparación con modelos similares ni datos de evaluación sobre conjuntos independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: con 54,8 M de parámetros, los pesos en fp32 ocupan aproximadamente 219 MB; en fp16, unos 110 MB. El repositorio de 2,6 GB sugiere que incluye checkpoints intermedios u optimizador, no solo los pesos finales.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia; una RTX 3060, RTX 4060 o superior cubre el modelo con holgura. Para entrenamiento o ajuste fino, una RTX 4090 o A100 acelera considerablemente las 12 épocas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante) e incluso en CPU para inferencia de baja latencia en audio corto.
- Opciones de despliegue: transformers con PyTorch (ruta nativa, dado el uso de `multi_level_ctc`), exportación a ONNX para producción, y TorchScript. No hay pesos GGUF publicados, por lo que llama.cpp y Ollama no son aplicables directamente; vLLM y TGI están orientados a modelos generativos y no soportan esta cabeza de clasificación sin adaptación.
- Latencia y throughput estimados: no disponibles. Al procesar audio en bruto con wav2vec 2.0, la latencia escala con la duración del clip; clips de pocos segundos se procesan en decenas de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muaalem-model-w2v2bert-384 | 54,8 M | no disponible | Clasificación fonética y tajwid | no disponible | Hugging Face |
| Modelos ASR árabes basados en wav2vec 2.0 (p. ej. variantes de `wav2vec2-large-xlsr-53-arabic`) | 300 M aprox. | audio variable | Transcripción ASR | Apache 2.0 / MIT (según variante) | Hugging Face |
| Modelos de tajwid especializados publicados por la comunidad | variable | no disponible | Evaluación de recitación | variable | Hugging Face |

No se dispone de datos de rendimiento comparables ni de una evaluación cruzada con alternativas en la información proporcionada; la comparativa anterior es orientativa por categoría y no por resultados medidos.

## Limitaciones y advertencias

- Documentación muy incompleta: la model card indica "More information needed" en descripción, usos previstos, limitaciones y datos de entrenamiento; no se especifica el corpus, el número de horas de audio ni el proceso de etiquetado.
- Licencia no declarada: no se puede asumir uso comercial; es necesario contactar con el autor antes de integrarlo en un producto.
- Idiomas no declarados formalmente: aunque las etiquetas son específicas del árabe coránico, no se documenta el comportamiento con otras variedades de árabe o con acentos no vistos en entrenamiento.
- Riesgo de sobreajuste al dominio: las métricas de validación son muy bajas (Average Per de 0,0036), lo que puede reflejar un conjunto de validación poco diverso o filtrado; no hay evaluación en test independiente.
- Sesgos desconocidos: al no documentarse la composición del dataset, no se puede evaluar el sesgo por género de recitador, escuela de recitación, calidad de micrófono o ruido ambiental.
- Alucinación en sentido estricto no aplica (no es generativo), pero sí puede producir falsos positivos y falsos negativos en la detección de errores de pronunciación, especialmente en audio ruidoso o con recitadores atípicos.
- Dependencia de la versión de transformers: entrenado con Transformers 5.9.0, una versión muy reciente; puede requerir esa versión o superior para cargar la cabeza `multi_level_ctc` correctamente.
- Sin soporte declarado de tool calling ni de integración agéntica: no debe plantearse como sustituto de un LLM en pipelines conversacionales.
- Repositorio de 2,6 GB para 54,8 M de parámetros: incluye artefactos adicionales (probablemente checkpoints y logs de TensorBoard), lo que aumenta el coste de descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbdullahHedeya/muaalem-model-w2v2bert-384
- Perfil del autor en Hugging Face: https://huggingface.co/AbdullahHedeya
- Documentación de wav2vec 2.0 en transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
- Documentación de CTC en transformers: https://huggingface.co/docs/transformers/model_doc/ctc
- Paper original de wav2vec 2.0: https://arxiv.org/abs/2006.11477

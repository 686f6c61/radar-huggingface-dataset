# cyttic/exp42-crnn-p3ft-k12p

## Resumen

exp42-crnn-p3ft-k12p es un modelo de reconocimiento óptico de texto manuscrito (OCR/HWR) desarrollado por cyttic dentro de la serie experimental "exp42". Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, especializada en la lectura de líneas manuscritas del corpus Pinkas, un conjunto de documentos históricos hebreos. El modelo es un ajuste fino (fine-tuning) del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k`, entrenado con 326 líneas reales del Pinkas durante 12 páginas adaptadas.

Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea muy específica: la transcripción de texto manuscrito histórico. No es un modelo de lenguaje generativo ni un asistente conversacional; su función es exclusivamente la lectura de líneas de imagen a texto. Su relevancia radica en el nicho de digitalización de patrimonio documental, donde los modelos generalistas rinden mal por la caligrafía histórica y la falta de datos anotados.

La licencia MIT permite uso comercial sin restricciones, aunque el modelo se distribuye sin pipeline declarado y sin métricas de benchmarks estándar más allá de las reportadas en la model card (CER y WER sobre páginas de desarrollo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible (entrenado sobre corpus Pinkas, presumiblemente hebreo historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN, el esquema clasico para reconocimiento de texto en imagen: un extractor de caracteristicas convolucional seguido de capas recurrentes (LSTM/GRU, no especificado) y una cabeza de clasificacion con funcion de perdida CTC (Connectionist Temporal Classification). Este diseno permite alinear secuencias de imagen con secuencias de caracteres sin necesidad de segmentacion previa, lo que es adecuado para caligrafia manuscrita continua.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k` (preentrenado con datos generados por LLM, segun el nombre) y se ajusta con 326 lineas reales del corpus Pinkas correspondientes a 12 paginas adaptadas, con semilla 42. El corpus Pinkas procede del dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, CC-BY-4.0). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de aumento de datos mas alla del contraste estirado mencionado en la evaluacion.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea (OCR/HWR) sobre imagenes de documentos historicos.
- Decodificacion CTC greedy (la reportada en la model card) para convertir secuencias de caracteristicas en transcripciones.
- Especializacion en caligrafia del corpus Pinkas (documentos hebreos historicos).
- No dispone de generacion de texto libre, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el modelo esta entrenado sobre un unico corpus.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla de la lectura de imagen a texto.

## Casos de uso

- Digitalizacion de archivos historicos hebreos: el modelo transcribe lineas manuscritas del corpus Pinkas, permitiendo convertir imagenes de documentos en texto indexable para archivos y bibliotecas.
- Proyectos de patrimonio documental con presupuesto limitado: al tener solo 5,3 M de parametros, puede ejecutarse en CPU o GPU modesta, lo que lo hace viable para instituciones sin infraestructura de alto rendimiento.
- Preprocesado para pipelines de busqueda: las transcripciones generadas pueden alimentar motores de busqueda o bases de datos documentales sobre fondos historicos.
- Investigacion en HWR historico: sirve como punto de partida (fine-tuning) para otros corpus manuscritos con caligrafia similar, gracias a su licencia MIT y tamano reducido.
- Anotacion asistida: el modelo puede generar transcripciones preliminares que revisores humanos corrigen, reduciendo el coste de anotacion manual de nuevos corpus.
- Experimentacion academica en arquitecturas CRNN+CTC: su tamano compacto y su codigo de resultados (results.json, dev_predictions.tsv) lo hacen util como referencia reproducible en estudios comparativos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas sobre el conjunto de desarrollo (3 paginas, 108 lineas, con contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1675 |
| WER (Word Error Rate) | 0,5264 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es un LLM y esas metricas no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (5,3 M de parametros, aproximadamente 21 MB en fp32); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una GTX 1650 o superior ya ofrece margen de sobra.
- Cabe en GPU consumer: si, en practicamente todas, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el repo solo incluye safetensors; no se proporcionan scripts de inferencia ni integraciones con vLLM, llama.cpp, Ollama o TGI (estos frameworks estan orientados a LLMs y no aplican directamente a un CRNN). El despliegue requeriria cargar los pesos en PyTorch con la arquitectura correspondiente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se puede senalar que, por categoria, los modelos CRNN+CTC para HWR historico suelen compararse con arquitecturas basadas en transformers (p. ej., TrOCR) y con modelos comerciales de OCR (Google Cloud Vision, ABBYY), pero no se dispone de datos de rendimiento de este modelo frente a ellos en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-p3ft-k12p | 5,3 M | no aplica | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente sobre 326 lineas de 12 paginas del corpus Pinkas; su generalizacion a otros documentos, caligrafias o idiomas es muy limitada.
- El WER de 0,5264 sobre desarrollo indica que aproximadamente la mitad de las palabras se transcriben con algun error; no es apto para transcripcion automatica sin revision humana.
- Riesgo de alucinacion: como todo modelo CTC, puede producir caracteres o palabras plausibles pero incorrectos, especialmente en zonas de bajo contraste o caligrafia atipica.
- No se especifican sesgos conocidos, pero al entrenarse sobre un unico corpus historico, hereda las caracteristicas de ese material (estilo, epoca, escriba).
- Limitaciones de idioma: no se declaran idiomas soportados; el corpus Pinkas es de documentos hebreos historicos, por lo que el uso fuera de ese ambito no esta validado.
- Restricciones de licencia: la licencia MIT permite uso comercial sin restricciones para el modelo, pero el dataset Pinkas subyacente es CC-BY-4.0 y requiere atribucion.
- Caveat para produccion: el repo no incluye pipeline, scripts de inferencia ni documentacion de la arquitectura exacta; integrarlo en produccion exige reconstruir el codigo de carga y preprocesado.
- El modelo se creo y actualizo en diciembre de 2026 (fechas del repo) y no tiene descargas ni likes, por lo que no hay validacion externa de su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k12p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible; referencia bibliografica citada en la model card.

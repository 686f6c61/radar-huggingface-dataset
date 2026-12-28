# cyttic/exp42-crnn-p3augft-aug-letters12-f2k3p

## Resumen

`exp42-crnn-p3augft-aug-letters12-f2k3p` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con capa de salida CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte del proyecto experimental "exp42", orientado a la lectura automática de líneas manuscritas del corpus histórico *Pinkas* (registros comunitarios manuscritos en hebreo), desarrollado a partir del trabajo académico de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019).

El modelo se presenta como un *fine-tune* de la versión previa `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k`, entrenado con 83 líneas reales de 3 páginas de adaptación del corpus Pinkas y con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`, rotación A1, pliegue 2). El checkpoint cuenta con 5.329.926 parámetros en pesos safetensors y se distribuye bajo licencia MIT.

Su relevancia radica en que aborda un problema poco cubierto por los OCR comerciales: la transcripción de escritura manuscrita histórica en hebreo con datos escasos (*low-resource*). En desarrollo alcanza un CER de 0.1518 y un WER de 0.4950 sobre 108 líneas de 3 páginas (contraste estirado, decodificación greedy), lo que da una referencia cuantitativa honesta de su estado experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con salida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de reconocimiento de líneas de imagen, sin ventana de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a escritura manuscrita hebrea del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo con model.safetensors, results.json, dev_predictions.tsv y log de entrenamiento) |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN clásico para reconocimiento de texto en imagen: un extractor convolucional procesa la línea de imagen y una secuencia recurrente modela la dependencia temporal de los caracteres, con una capa CTC para alinear secuencias sin segmentación previa. No hay información pública sobre el número exacto de capas convolucionales, tipo de celda recurrente (LSTM, GRU) ni dimensionalidad de los estados ocultos.

El entrenamiento corresponde a una ejecución denominada `ceil_f2_s42`, semilla 42, con 83 líneas reales de Pinkas procedentes de 3 páginas de adaptación, tras un *fine-tune* desde `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k`. Se activó aumento de datos en tiempo de entrenamiento mediante rotación (A1, pliegue 2). Las páginas de *held-out* indicadas son pinkas:Page 112_2, 127_2, 131_1, 116_2, 105_2 y 113_1; el conjunto de desarrollo usado para las métricas son 3 páginas (108 líneas) con contraste estirado. No se documenta el uso de RLHF ni DPO (no aplica a un motor OCR supervisado por CTC).

## Capacidades

- Reconocimiento de líneas de texto manuscrito en imágenes del corpus Pinkas (hebreo histórico).
- Decodificación CTC *greedy* sobre la salida del modelo.
- Robusto a rotaciones leves gracias al aumento de datos A1.
- No soporta tool calling ni function calling.
- No es un modelo generativo conversacional ni soporta agentes o razonamiento multi-paso.
- Capacidades multilingües no documentadas; el entrenamiento se limita a las líneas del corpus Pinkas.
- No dispone de modo *thinking*, ni visión general, ni audio.

## Casos de uso

- Digitalización de archivos históricos comunitarios: el modelo transcribe líneas manuscritas del corpus Pinkas y permite alimentar bases de datos de genealogía o historia local con texto indexado, partiendo de recortes de línea segmentados manualmente.
- Preetiquetado en proyectos de humanidades digitales: se usa como primer paso de etiquetado automático para que revisores humanos corrijan transcripciones, reduciendo el esfuerzo frente a la transcripción manual completa.
- Investigación en OCR de bajo recurso: sirve como punto de partida para experimentos de *fine-tuning* con pocas líneas anotadas de nuevos manuscritos similares, dado que su tamaño (5,3 M de parámetros) permite reentrenamientos rápidos en GPU única.
- Extracción de nombres y fechas en registros manuscritos: aplicado a recortes de líneas de registros comunitarios, puede apoyar la localización de entidades en corpus históricos tras una etapa de corrección y postprocesado.
- Benchmark de referencia en aumentación de datos OCR: los resultados publicados (CER 0.1518 / WER 0.4950) permiten comparar el efecto de estrategias de aumento como la rotación A1 frente a otros modelos de la serie exp42.
- Integración en pipelines de archivo digital: el checkpoint en formato safetensors puede cargarse en un servicio Python de inferencia que reciba líneas de imagen y devuelva transcripciones, como componente de un flujo mayor de digitalización.
- Validación de metodologías de OCR con CTC: útil en docencia o investigación para estudiar cómo se comporta un CRNN entrenado con 83 líneas reales y aumento sintético.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1518 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0.4950 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para los 5,3 M de parámetros del modelo en sí; el grueso del consumo vendrá del preprocesado de imagen y de los tensores de secuencia.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.) y en Apple Silicon vía MPS.
- Opciones de despliegue: carga directa con PyTorch (`safetensors`), exportación a ONNX o TorchScript para servicios de inferencia. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos generativos de lenguaje, no aplicables directamente a este CRNN).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-letters12-f2k3p | 5,3 M | no aplica (OCR de línea) | CER 0.1518 / WER 0.4950 (dev Pinkas) | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k (modelo base) | no disponible | no aplica | no disponible | no disponible en la información | Hugging Face |
| OCR genéricos (Tesseract, TrOCR) | no disponible | no disponible | no disponible | variable | amplia |

No se dispone de más datos comparativos fiables en la información proporcionada; conviene consultar la serie exp42 del mismo autor para comparar variantes.

## Limitaciones y advertencias

- Estado experimental: el propio autor lo etiqueta como "pilot" (exp42) y el conjunto de entrenamiento de adaptación es de solo 83 líneas, por lo que la generalización a otras manos, páginas o estilos no está garantizada.
- Error alto en palabras: el WER de 0.4950 implica que aproximadamente la mitad de las palabras se transcriben incorrectamente en desarrollo; el modelo no es apto para producción sin revisión humana.
- Dependencia del preprocesado: las métricas se obtuvieron con contraste estirado y decodificación greedy; cambios en el recorte, la resolución o el umbral de contraste pueden degradar notablemente el resultado.
- Sesgo de dominio: entrenado exclusivamente con escritura manuscrita hebrea del corpus Pinkas; no debe usarse con otros idiomas, impresos o manuscritos de otra tradición sin reentrenamiento.
- Riesgo de alucinación en el sentido OCR: la decodificación CTC puede emitir caracteres espurios o suprimir trazos, especialmente en líneas degradadas; es necesario validar con métricas por muestra.
- Licencia MIT: permite uso comercial, pero el corpus Pinkas subyacente está bajo CC-BY-4.0, por lo que conviene revisar atribuciones si se redistribuyen datos derivados.
- Idiomas soportados no documentados explícitamente en la model card; asumir hebreo manuscrito como único dominio válido.
- Repo de 0,0 GB en el listado del Hub: descargar y verificar `model.safetensors` antes de integrarlo en un pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-letters12-f2k3p
- Modelo base citado: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.

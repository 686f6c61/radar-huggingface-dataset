# cyttic/exp42-crnn-p0ft-k6p-seed44

## Resumen
`cyttic/exp42-crnn-p0ft-k6p-seed44` es un modelo de reconocimiento de texto en imágenes (lector CTC) desarrollado por el usuario `cyttic` dentro de la serie de experimentos "exp42" (Pinkas pilot). Se trata de una red neuronal convolucional recurrente (CRNN) con salida CTC, especializada en la lectura de líneas manuscritas del corpus histórico Pinkas, y no un modelo de lenguaje generativo.

El checkpoint corresponde a la ejecución `crnn_p0ft_k6_s44`, un ajuste fino (finetune) a partir del modelo base `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` con semilla 44, entrenado con 136 líneas reales del corpus Pinkas repartidas en 6 páginas de adaptación. El interés es puramente de investigación: demuestra el proceso de adaptación de un lector CRNN preentrenado a un conjunto manuscrito histórico concreto y publica métricas de desarrollo verificables (CER 0,2714 y WER 0,7513 sobre 3 páginas y 108 líneas). Su relevancia actual es limitada fuera de ese nicho de reconocimiento de manuscritos históricos.

Por tamaño (aproximadamente 5,33 millones de parámetros), el modelo es muy ligero, pero su licencia CC-BY-NC-SA-4.0 restringe el uso comercial y lo hace poco apto para despliegues de producto sin acuerdo adicional. No se publican datos de arquitectura detallados, idiomas soportados ni benchmarks estándar en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/línea de texto, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El autor describe el modelo como un "crnn CTC reader", es decir, una red neuronal convolucional recurrente con decodificación CTC para lectura de líneas de texto en imagen. No se especifican en la información disponible el número exacto de capas convolucionales o recurrentes, el tipo de celda (LSTM/GRU), la resolución de entrada ni el vocabulario de salida.

El entrenamiento es un ajuste fino desde el modelo `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` con semilla 44, realizado sobre 136 líneas reales del corpus Pinkas procedentes de 6 páginas de adaptación. La evaluación se hace sobre 3 páginas de desarrollo (108 líneas) con contraste estirado y decodificación greedy. El modelo base parece haber sido preentrenado con datos que incluyen síntesis generada por LLM ("llmgen") y datos humanos ("human10bi"), aunque el detalle de la composición del dataset no está disponible. Los datos Pinkas provienen del conjunto *The Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0).

## Capacidades
- Reconocimiento de texto manuscrito en líneas de imagen mediante decodificación CTC.
- Generación de secuencias de caracteres para lectura de documentos históricos del tipo Pinkas.
- Evaluación reproducible mediante métricas CER y WER sobre páginas de desarrollo.
- No se reportan capacidades de tool calling, agentes, razonamiento multi-paso, visión de propósito general ni multilingüismo.
- No se documentan capacidades de generación de texto ni de conversación.

## Casos de uso
- Transcripción de manuscritos históricos del corpus Pinkas: el modelo lee líneas completas de imagen con decodificación CTC, adecuado para digitalización de registros comunitarios históricos.
- Investigación en reconocimiento de escritura manuscrita: sirve como checkpoint de partida para experimentos de domain adaptation comparando semillas y configuraciones (por ejemplo, `seed44` frente a otras).
- Benchmark de referencia para pipelines de OCR histórico: sus métricas de desarrollo (CER 0,2714, WER 0,7513) permiten medir mejoras al cambiar el preprocesado (contraste estirado) o la decodificación (greedy frente a beam search).
- Prototipado académico de lectura de líneas: el tamaño reducido (5,3 M de parámetros) permite iterar rápido en CPU o GPU de gama baja.
- Reproducción de experimentos: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita auditar y replicar los resultados.
- Estudio de licenciamiento de datos derivados: combinación de licencia del modelo (CC-BY-NC-SA-4.0) con la del corpus origen (CC-BY-4.0), útil para análisis de cumplimiento en proyectos de humanidades digitales.

## Benchmarks y rendimiento

| Conjunto | Paginas | Lineas | CER | WER | Decodificacion |
|---|---|---|---|---|---|
| Dev (contraste estirado) | 3 | 108 | 0,2714 | 0,7513 | greedy |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje generativo. Las únicas cifras reportadas son las de desarrollo del autor, sin comparación con modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 5,33 millones de parámetros en safetensors, el peso en fp32 rondaría los 21 MB, por lo que debería caber holgadamente en cualquier GPU consumidora, si bien esto es una estimación no confirmada por el autor.
- GPU recomendadas: no especificadas. Por tamaño, es probable que funcione en GPUs de gama baja tipo RTX 3060 o incluso en CPU, pero no hay datos oficiales.
- Despliegue: no se documentan herramientas compatibles (vLLM, llama.cpp, Ollama, TGI). Al ser un modelo CRNN/CTC, su integración habitual sería mediante PyTorch o ONNX, aunque no está confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables publicados en la misma información. A modo de referencia estructural, los lectores CRNN CTC clásicos de OCR histórico (por ejemplo, los empleados sobre territorio histórico como el conjunto Pinkas) suelen tener un tamaño similar (millones de parámetros), pero no se aportan mediante datos verificables en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/exp42-crnn-p0ft-k6p-seed44 | 5,33 M | no disponible | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Los datos de evaluación son muy reducidos (108 líneas de desarrollo), por lo que las métricas CER 0,2714 y WER 0,7513 tienen alta varianza y no deben extrapolarse a corpus más amplios.
- El modelo está ajustado a 136 líneas reales de 6 páginas de adaptación: es probable que generalice mal fuera de las características específicas de esas páginas (estilo, resolución, contraste).
- La licencia CC-BY-NC-SA-4.0 prohíbe el uso comercial y obliga a compartir bajo la misma licencia los derivados, lo cual limita su uso en productos.
- La licencia del corpus de origen (CC-BY-4.0) exige atribución en los resultados derivados.
- No se han documentado sesgos, riesgos de alucinación en el sentido generativo ni limitaciones idiomáticas, pero el modelo no es generativo y su alcance es exclusivamente de lectura visual.
- El modelo no ha sido evaluado en benchmarks estándar, y la versión publicada tiene 0 descargas y 0 likes, lo que sugiere ausencia de validación por la comunidad.
- No se garantiza compatibilidad con formatos de despliegue estándar (GGUF, vLLM), al ser un checkpoint PyTorch/safetensors de CRNN.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/cyttic/exp42-crnn-p0ft-k6p-seed44)
- [Modelo base en Hugging Face](https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k)
- [The Pinkas Dataset (Zenodo, 2019), Rabaev, Kurar Barakat, El-Sana](https://zenodo.org/records/3473697) (enlace de referencia citado en la model card; la URL exacta no figura en la información disponible)

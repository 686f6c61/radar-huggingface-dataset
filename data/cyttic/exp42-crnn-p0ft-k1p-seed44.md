# cyttic/exp42-crnn-p0ft-k1p-seed44

## Resumen

`exp42-crnn-p0ft-k1p-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) basado en una arquitectura CRNN (red convolucional recurrente) con decodificación CTC, desarrollado por el usuario `cyttic` dentro de la serie experimental `exp42`. El modelo se obtiene mediante fine-tuning desde el checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` con semilla 44 y un ajuste sobre 12 líneas reales del corpus Pinkas, a partir de una página de adaptación.

El modelo resuelve la transcripción de líneas manuscritas del conjunto de datos Pinkas (documentos históricos hebreos), un dominio de alta dificultad por la variabilidad caligráfica y la baja disponibilidad de datos etiquetados. Con 5,33 millones de parámetros, es un modelo compacto orientado a investigación y experimentación en OCR histórico, no a producción general.

Es relevante ahora como ejemplo reproducible de adaptación de bajo coste (few-shot fine-tuning) sobre un lector CTC preentrenado, publicado con artefactos de evaluación (`results.json`, `dev_predictions.tsv`, log de entrenamiento) que permiten auditar el rendimiento reportado en el conjunto de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por lineas, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre lineas manuscritas del corpus Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN estándar para reconocimiento de texto en imágenes: un extractor convolucional procesa la imagen de la línea manuscrita, una capa recurrente modela la secuencia de rasgos y una cabeza CTC produce la transcripción sin necesidad de segmentación explícita a nivel de carácter. El checkpoint parte del modelo `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, cuyo nombre sugiere un preentrenamiento con datos sintéticos generados por LLM y datos humanos bilingües, aunque la model card no detalla la composición exacta del dataset de preentrenamiento.

El ajuste se realizó con semilla 44 sobre 12 líneas reales del corpus Pinkas procedentes de una página de adaptación. La model card reporta evaluación en 3 páginas de desarrollo (108 líneas) con contraste estirado y decodificación greedy, obteniendo CER de 0,6232 y WER de 0,9981. No se documenta el número de tokens, épocas, tasa de aprendizaje ni si hubo aumento de datos en esta fase de fine-tuning.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imágenes escaneadas del corpus Pinkas.
- Decodificación CTC greedy sin modelo de lenguaje externo.
- Adaptación few-shot a un dominio específico mediante fine-tuning sobre pocas líneas etiquetadas.
- Entrada de imagen con preprocesado de contraste (contrast-stretched) según la evaluación reportada.
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües documentadas.

## Casos de uso

- Transcripción asistida de manuscritos históricos hebreos: el modelo puede procesar líneas del corpus Pinkas como paso inicial de un pipeline de digitalización, aunque el CER de 0,62 exige revisión humana posterior.
- Investigación en adaptación de dominio con pocos datos: sirve como referencia reproducible para estudiar cómo 12 líneas etiquetadas modifican el comportamiento de un lector CTC preentrenado.
- Punto de partida para fine-tuning adicional: el checkpoint puede inicializar experimentos con más páginas del corpus Pinkas o con otros corpus de escritura histórica.
- Evaluación comparativa de preprocesados: los artefactos `dev_predictions.tsv` y `results.json` permiten contrastar estrategias de realce de contraste o decodificación sobre las mismas 108 líneas.
- Prototipado de pipelines OCR históricos: integrable como módulo de reconocimiento de línea dentro de un sistema segmentación + reconocimiento, con el modelo como componente sustituible.
- Docencia y divulgación sobre OCR con CTC: el tamaño reducido (5,3 M de parámetros) y la licencia no comercial lo hacen adecuado para prácticas académicas sobre modelos secuenciales aplicados a visión.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,6232 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,9981 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los únicos datos de rendimiento proceden de la evaluación interna descrita en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 millones de parámetros en fp32 el peso ocupa aproximadamente 21 MB, por lo que la huella de memoria es mínima y está dominada por las activaciones de imagen.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no se requieren aceleradores de gama alta como A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo CRNN con pesos safetensors, requiere un runtime de PyTorch o similar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0ft-k1p-seed44 | 5,33 M | no disponible | CER 0,6232 / WER 0,9981 en dev Pinkas | CC-BY-NC-SA-4.0 | Hugging Face |
| cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |
| Alternativas OCR historico (p. ej. Kraken, Calamari) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (lectores CRNN/CTC para manuscritos históricos) más allá del checkpoint base del que deriva.

## Limitaciones y advertencias

- El WER de 0,9981 indica que la transcripción a nivel de palabra es prácticamente inutilizable sin corrección humana; el CER de 0,6232 implica más de un 60 % de errores a nivel de carácter.
- La evaluación se realizó sobre solo 3 páginas de desarrollo (108 líneas), una muestra pequeña que limita la fiabilidad estadística de las métricas.
- El fine-tuning empleó únicamente 12 líneas reales, lo que puede provocar sobreajuste a esas líneas y escasa generalización a otras páginas o dominios.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial, exige atribución y obliga a compartir derivados bajo la misma licencia (share-alike).
- El corpus Pinkas está bajo CC-BY-4.0; cualquier uso debe respetar también esa atribución.
- No se documentan idiomas soportados ni sesgos conocidos; el dominio aparente es hebreo manuscrito histórico.
- No hay información sobre cuantización, latencia o integración con servidores de inferencia, lo que dificulta su despliegue en producción.
- El modelo no incluye modelo de lenguaje para post-procesado, por lo que errores léxicos no se corrigen automáticamente.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k1p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card sin URL directa disponible.

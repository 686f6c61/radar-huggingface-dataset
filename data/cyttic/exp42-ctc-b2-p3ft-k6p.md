# cyttic/exp42-ctc-b2-p3ft-k6p

## Resumen

`cyttic/exp42-ctc-b2-p3ft-k6p` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en manuscritos históricos hebreos del corpus Pinkas. Lo desarrolla el usuario cyttic dentro de una serie experimental denominada exp42, y esta variante concreta (`b2_k6_s42`) es un ajuste fino (fine-tuning) del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k`, entrenado con semilla 42 sobre 136 líneas reales del Pinkas correspondientes a 6 páginas adaptadas.

El modelo emplea una arquitectura de tipo Vision Transformer (ViT) con cabeza CTC (Connectionist Temporal Classification) para transcripción de líneas de texto manuscrito sin necesidad de segmentación a nivel de carácter. Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto orientado a una tarea muy específica: leer líneas de manuscritos sefardíes del dataset Pinkas.

Su relevancia es acotada y experimental: se trata de un checkpoint de investigación con cero descargas y cero likes en el momento de la consulta, publicado bajo licencia MIT, cuyos resultados de validación (CER 0,3252 y WER 0,8354 en el conjunto de desarrollo) indican un rendimiento todavía limitado. No está pensado como modelo de propósito general ni como base para aplicaciones de producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de texto en imagen |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto autoregresivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea apunta a manuscritos hebreos del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de lectura de líneas de texto basado en un codificador ViT que procesa la imagen de la línea y una cabeza de decodificación CTC que produce la secuencia de caracteres sin alineación explícita. Esta combinación es habitual en OCR de manuscritos históricos porque evita la necesidad de anotaciones a nivel de carácter y tolera variabilidad en el espaciado y la caligrafía.

El entrenamiento parte del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k` y aplica un ajuste fino con semilla 42 sobre 136 líneas reales del corpus Pinkas distribuidas en 6 páginas adaptadas. El conjunto de desarrollo consta de 3 páginas y 108 líneas, evaluadas con imágenes con contraste estirado (contrast-stretched) y decodificación greedy. Los datos proceden del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). El repositorio incluye, además de los pesos, un `results.json`, un `dev_predictions.tsv` y el registro de entrenamiento (train log), lo que facilita la reproducibilidad del experimento.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas completas (OCR a nivel de línea).
- Transcripción de manuscritos hebreos del corpus Pinkas, incluyendo caligrafía sefardí histórica.
- Decodificación CTC greedy sin necesidad de segmentación previa por caracteres.
- Procesamiento robusto ante variaciones de contraste, gracias al preprocesado con estiramiento de contraste empleado en la evaluación.
- No dispone de soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multimodales más allá de la lectura de imagen a texto.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Digitalización de archivos históricos sefardíes: el modelo puede transcribir líneas de manuscritos del corpus Pinkas para alimentar bases de datos documentales, aunque requiere revisión humana dada su tasa de error actual.
- Investigación en OCR de manuscritos: sirve como punto de partida para experimentos de ajuste fino con arquitecturas ViT+CTC sobre otros corpus históricos.
- Reproducción de experimentos académicos: al incluir `results.json`, `dev_predictions.tsv` y el train log, permite replicar y comparar resultados en estudios de reconocimiento de escritura manuscrita.
- Evaluación de técnicas de preprocesado: el uso de contraste estirado en el conjunto de desarrollo lo hace útil para medir el impacto de mejoras de imagen en la precisión del OCR.
- Prototipado de pipelines de transcripción: puede integrarse en flujos de procesamiento por lotes de imágenes de líneas para generar transcripciones preliminares que después se corrigen manualmente.
- Docencia y formación: como ejemplo compacto (87 M de parámetros) de un modelo ViT+CTC aplicado a una tarea real de lectura de manuscritos.

## Benchmarks y rendimiento

Los únicos datos disponibles son los del conjunto de desarrollo indicados en la model card:

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Dev (3 páginas, 108 líneas, contraste estirado, greedy) | 0,3252 |
| WER | Dev (3 páginas, 108 líneas, contraste estirado, greedy) | 0,8354 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (87 M de parámetros), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o incluso una GPU integrada moderna son suficientes.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: al ser un modelo de visión con pesos safetensors, puede cargarse con PyTorch o la librería `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientadas a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-ctc-b2-p3ft-k6p | 87,3 M | no aplica | OCR de líneas manuscritas (Pinkas) | MIT | Hugging Face |
| cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k (modelo base) | no disponible | no aplica | OCR de líneas manuscritas (Pinkas) | no disponible | Hugging Face |
| TrOCR (Microsoft) | 334 M (base) / 558 M (large) | no aplica | OCR de texto impreso y manuscrito | MIT | Hugging Face |

La comparación con TrOCR es orientativa: se trata de una familia de modelos de OCR ampliamente utilizada, pero no se dispone de resultados comparativos directos con este checkpoint en el corpus Pinkas.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,3252 y WER de 0,8354 en el conjunto de desarrollo indican que aproximadamente un tercio de los caracteres y la mayoría de las palabras se transcriben incorrectamente; no es apto para producción sin revisión humana.
- Conjunto de evaluación muy reducido: solo 3 páginas y 108 líneas, lo que hace que las métricas tengan alta varianza y no sean representativas de otros corpus.
- Especialización extrema: entrenado exclusivamente sobre el corpus Pinkas; no se espera un buen rendimiento en otros manuscritos, idiomas o tipografías.
- Riesgo de sobreajuste: el ajuste fino se realizó sobre 136 líneas reales, un volumen muy pequeño.
- Idiomas soportados no documentados: aunque la tarea apunta al hebreo, la model card no especifica formalmente los idiomas cubiertos.
- Licencia MIT: permite uso comercial, pero el modelo base y los datos de entrenamiento (Pinkas Dataset, CC-BY-4.0) imponen sus propias condiciones de atribución que deben respetarse.
- Sin garantías de mantenimiento: cero descargas y cero likes en el momento de la consulta; es un experimento de investigación sin soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k6p
- Modelo base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3235759 (referencia indicada en la model card; no se proporciona URL directa)

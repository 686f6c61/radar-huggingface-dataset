# cyttic/exp42-crnn-p3augft-aug-k3p

## Resumen

`exp42-crnn-p3augft-aug-k3p` es un modelo CRNN (red neuronal convolucional recurrente) con cabecera CTC para reconocimiento de texto manuscrito (lectura OCR de línea completa), desarrollado por el usuario `cyttic` dentro de la campaña de experimentos "exp42" sobre el dataset Pinkas. El run identificado como `crnn_p3augft_aug_k3_s42` parte de un fine-tuning del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` con semilla 42 y 83 líneas reales de Pinkas procedentes de 3 páginas de adaptación.

El modelo resuelve la transcripción de líneas manuscritas históricas en hebreo del corpus Pinkas (libros de comunidad judía), un dominio con escritura cursiva y degradación variable. No es un modelo de lenguaje generativo: es un lector especializado de secuencia a texto con decodificación greedy y métricas CER/WER reportadas por el autor.

Su relevancia es acotada y experimental: se trata de un artefacto de investigación con 5.329.926 parámetros, licencia CC-BY-NC-SA-4.0 (no comercial) y cero descargas en el Hub, útil como referencia de pipelines de adaptación con augmentation para OCR histórico, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con cabecera CTC para reconocimiento de línea |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de secuencia de imagen, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrenado sobre líneas manuscritas del dataset Pinkas, en hebreo histórico) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura CRNN: un extractor convolucional procesa la imagen de la línea manuscrita y una capa recurrente modela la secuencia de características, seguida de una cabecera CTC que emite la transcripción sin necesidad de segmentación por carácter. El checkpoint es un fine-tuning de `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, con semilla 42 y 83 líneas reales de Pinkas extraídas de 3 páginas de adaptación.

El entrenamiento incluye augmentation en tiempo de entrenamiento implementada en `exp42_pinkas/pinkas_augment.py`. Los datos proceden del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0). No se documentan en la información disponible el número de tokens/pasos de entrenamiento, la composición completa del dataset ni el uso de técnicas de optimización como RLHF o DPO, que no aplican a un modelo CTC de reconocimiento.

## Capacidades

- Reconocimiento de texto manuscrito (OCR) a nivel de línea sobre imágenes de páginas Pinkas.
- Transcripción con decodificación greedy y cabecera CTC.
- Robustez parcial a variaciones de contraste: las páginas de desarrollo se evaluaron con contraste estirado.
- Capacidad de adaptación mediante fine-tuning con augmentation sobre un número reducido de líneas reales (83).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo conversacional.
- No dispone de capacidades multimodales más allá de la lectura de imagen de texto.
- No se documentan capacidades multilingües; el dominio es el hebreo manuscrito histórico del corpus Pinkas.

## Casos de uso

- Digitalización de archivos históricos: transcripción automática de líneas manuscritas de libros de comunidad (Pinkas) para proyectos de preservación documental, aprovechando que el modelo está ajustado específicamente a este corpus y estilo caligráfico.
- Etiquetado asistido de corpus históricos: generación de transcripciones preliminares que un paleógrafo revisa, reduciendo el coste manual en colecciones con caligrafía cursiva hebrea.
- Pipeline de adaptación a nuevas colecciones: el checkpoint sirve como inicialización para fine-tuning con pocas líneas reales (el run usó 83 líneas), útil cuando se dispone de un conjunto pequeño de páginas anotadas.
- Evaluación de técnicas de augmentation: referencia reproducible para medir el efecto de `pinkas_augment.py` sobre CER/WER en OCR de manuscritos.
- Investigación en reconocimiento de escritura histórica: línea base para comparar arquitecturas CRNN-CTC frente a enfoques transformer o modelos multimodal en el dataset Pinkas.
- Extracción de líneas para búsqueda documental: alimentar índices de texto sobre documentos escaneados donde la transcripción exacta no es crítica pero sí la recuperación aproximada.

## Benchmarks y rendimiento

Resultados reportados por el autor en las páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.1775 |
| WER (Word Error Rate) | 0.5534 |
| Conjunto de evaluación | 3 páginas de desarrollo, 108 líneas |
| Decodificacion | Greedy |
| Preprocesado | Contraste estirado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 millones de parámetros en safetensors (~21 MB en FP32) cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en consumer GPU (RTX 3060, RTX 4090, incluso iGPU) y en CPU para inferencia por lotes.
- Opciones de despliegue: no se documentan en la información disponible; al ser un checkpoint CRNN-CTC en safetensors, requiere el código de inferencia del autor o un pipeline propio, no es directamente compatible con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-k3p | 5,3 M | no aplica (OCR de línea) | CER 0.1775 / WER 0.5534 en dev | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas) |
| checkpoints previos de la serie exp42 (`exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Modelos OCR genéricos (Tesseract, TrOCR, etc.) | no disponible | no aplica | no disponible | varias | amplia |

No se dispone de datos comparativos adicionales en la información proporcionada; los modelos genéricos de OCR no están evaluados sobre el mismo split de desarrollo del dataset Pinkas en esta ficha.

## Limitaciones y advertencias

- Rendimiento limitado: un WER de 0.5534 implica que más de la mitad de las palabras se transcriben con errores; el modelo no es apto para producción sin revisión humana.
- Evaluación muy reducida: solo 3 páginas y 108 líneas de desarrollo, por lo que las métricas tienen alta varianza y no garantizan generalización.
- Dominio estrecho: ajustado sobre 83 líneas reales de Pinkas; probable degradación fuera de ese estilo caligráfico y de ese corpus.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y obliga a compartir bajo la misma licencia las obras derivadas; además exige atribución.
- Datos de entrenamiento del dataset Pinkas bajo CC-BY-4.0: revisar obligaciones de atribución al redistribuir.
- Riesgo de alucinación en el sentido de transcripciones incorrectas silenciosas: la decodificación CTC greedy no proporciona puntuaciones de confianza calibradas en la información disponible.
- Sin soporte multilingüe documentado ni pipeline declarado en el Hub; la integración requiere código propio.
- Modelo de investigación sin mantenimiento aparente (0 descargas, 0 likes, última actualización 2026-12-17).

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k3p
- Checkpoint base citado: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/ (referencia del autor; no se proporciona URL directa en la información disponible)

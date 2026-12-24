# cyttic/exp42-crnn-p3ft-pinkasadapt-seed44

## Resumen

`cyttic/exp42-crnn-p3ft-pinkasadapt-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR) especializado en líneas de texto del conjunto de datos Pinkas, un corpus de manuscritos hebreos históricos. Lo desarrolla el usuario `cyttic` como parte de una serie experimental denominada exp42, y corresponde a un ajuste fino (fine-tuning) de un modelo previo (`cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k`) con semilla 44 sobre 564 líneas reales procedentes de 18 páginas de adaptación.

El modelo emplea una arquitectura CRNN (red neuronal convolucional recurrente) con función de pérdida CTC para la lectura de líneas de texto, un diseño clásico en OCR de manuscritos que combina capas convolucionales para extracción de características visuales con capas recurrentes para modelar secuencias de caracteres. Con aproximadamente 5,33 millones de parámetros, es un modelo compacto orientado a la transcripción de manuscritos históricos en hebreo.

Su relevancia es acotada al ámbito de la investigación en humanidades digitales y transcripción de manuscritos históricos. No está pensado como modelo de propósito general ni dispone de pipeline publicado en el Hub, lo que indica un uso experimental dentro de una línea de trabajo concreta. La licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento por línea, no generativo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles en metadatos; el corpus de entrenamiento (Pinkas) es de manuscritos hebreos |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN estándar para OCR de líneas: capas convolucionales que extraen mapas de características de la imagen de entrada, seguidas de capas recurrentes que modelan la secuencia temporal y una capa final de clasificación por fotograma con pérdida CTC. El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y un registro de entrenamiento, además del propio peso.

El entrenamiento es un ajuste fino sobre el checkpoint previo `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k` con semilla 44, empleando 564 líneas reales de Pinkas extraídas de 18 páginas de adaptación. Los datos provienen del *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). La evaluación en el conjunto de desarrollo (3 páginas, 108 líneas, con estirado de contraste y decodificación greedy) reporta un CER de 0,1233 y un WER de 0,4221.

## Capacidades

- Reconocimiento óptico de texto manuscrito a nivel de línea (transcripción imagen a secuencia de caracteres).
- Decodificación CTC con política greedy.
- Adaptación específica a manuscritos hebreos del corpus Pinkas.
- Sin soporte de generación de texto libre, razonamiento ni instrucciones.
- Sin tool calling, function calling ni capacidad de agentes.
- Sin capacidades multimodales más allá de la entrada de imagen de línea.
- No dispone de modo de pensamiento ni salida de etiquetas think.

## Casos de uso

- Transcripción de manuscritos históricos hebreos: el modelo está entrenado y ajustado sobre líneas del Pinkas Dataset, por lo que su uso natural es la conversión de imágenes de líneas manuscritas en texto para proyectos de edición digital e investigación histórica.
- Digitalización de archivos en proyectos de humanidades digitales: al ser un modelo compacto (5,33 M de parámetros), puede ejecutarse en infraestructura modesta para procesar lotes de páginas de colecciones documentales en hebreo.
- Investigación comparativa en OCR de manuscritos: forma parte de la serie exp42 con checkpoints de semilla y configuración distintas, útil para estudiar variabilidad entre semillas y efectos del ajuste fino.
- Evaluación de estrategias de preprocesado: el propio autor evalúa con estirado de contraste, de modo que el modelo sirve como base para comparar pipelines de mejora de imagen en OCR histórico.
- Integración en pipelines de transcripción asistida: puede emplearse como paso automático inicial que, combinado con revisión humana, acelera la catalogación de colecciones ya segmentadas por líneas.
- Experimentación académica en reconocimiento de secuencias: el checkpoint permite reproducir y extender experimentos de fine-tuning sobre el dataset Pinkas con semillas controladas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (conjunto de desarrollo: 3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1233 |
| WER (Word Error Rate) | 0,4221 |

No se han publicado resultados de benchmarks en la informacion disponible más allá de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 5,33 millones de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 21 MB, más memoria activada para tensores de imagen y capas recurrentes.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU actual e incluso en CPU.
- Opciones de despliegue: carga directa desde safetensors con el código del autor; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no están orientados a modelos CRNN.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible: no se han proporcionado modelos comparables de la misma serie o categoría en la información disponible.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir derivados bajo la misma licencia.
- Restricción de dominio: el modelo está ajustado a líneas del corpus Pinkas (manuscritos hebreos históricos); su rendimiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación en el sentido de transcripciones incorrectas: con un WER de 0,4221 y un CER de 0,1233 en desarrollo, una parte considerable de las palabras transcritas será errónea, por lo que requiere revisión humana en producción.
- Sensibilidad al preprocesado: la evaluación indica contraste estirado, de modo que los resultados pueden degradarse con otras condiciones de imagen.
- Modelo experimental: pertenece a una serie (exp42) de propósito investigador, con 0 descargas y 0 likes en el Hub, sin pipeline declarado.
- Idiomas: los metadatos no declaran idiomas soportados; la evidencia del corpus apunta a hebreo, pero no hay garantía explícita.
- Sin tool calling, generación libre ni capacidad conversacional: no debe emplearse como LLM.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-pinkasadapt-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k
- Dataset de referencia: *The Pinkas Dataset*, Rabaev, Kurar Barakat, El-Sana, Zenodo 2019 (CC-BY-4.0). Enlace directo no disponible en la información proporcionada.

# cyttic/exp42-crnn-p3ft-f1k12p-seed44

## Resumen

exp42-crnn-p3ft-f1k12p-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, por sus siglas en inglés) desarrollado por el autor cyttic dentro de su proyecto experimental "exp42" (denominado "Pinkas pilot"). Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, especializada en la lectura de líneas de texto manuscrito hebreo del corpus histórico Pinkas. El modelo es un ajuste fino (fine-tune) del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k`, entrenado con 374 líneas reales del dataset Pinkas distribuidas en 12 páginas de adaptación.

Con aproximadamente 5,33 millones de parámetros, es un modelo compacto orientado a una tarea muy concreta: transcribir líneas de manuscritos históricos en hebreo. Su relevancia es acotada pero clara para el nicho de digitalización de patrimonio documental, donde los modelos genéricos de OCR rinden mal sobre escritura manuscrita histórica. El modelo reporta un CER de 0,1424 y un WER de 0,4636 sobre un conjunto de desarrollo de 3 páginas (108 líneas) con preprocesado de contraste estirado y decodificación voraz.

La información pública disponible es escasa: la model card es un registro técnico de experimento, no una ficha de producto, y no se detallan arquitectura exacta, composición del dataset de preentrenamiento ni idiomas soportados más allá del contexto inferido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN con CTC: una pila convolucional extrae características de la imagen de la línea de texto, una capa recurrente modela la secuencia y una cabeza CTC decodifica la transcripción sin necesidad de alineamiento carácter a carácter. Es el patrón estándar en HTR desde los trabajos de Shi et al. y se usa habitualmente en transcripción de manuscritos históricos.

El entrenamiento parte del checkpoint `exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k` y se ajusta con 374 líneas reales del dataset Pinkas repartidas en 12 páginas de adaptación. La model card indica que la aumentación en tiempo de entrenamiento está desactivada y que se usa un esquema de validación cruzada por rotación (A1, fold 1), con páginas retenidas explícitas (130_2, 115_1, 121_2, 130_1, 107_1, 122_1). La semilla es la 44. El dataset Pinkas proviene de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se especifican el número de tokens, la composición exacta del corpus de preentrenamiento ni si hubo ajuste por RLHF (improbable en un modelo de OCR).

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen, orientado a manuscritos históricos en hebreo del corpus Pinkas.
- Transcripción a nivel de línea con decodificación CTC (voraz en la evaluación reportada).
- Adaptación a dominio mediante fine-tuning sobre un conjunto reducido de páginas (12 páginas, 374 líneas).
- Evaluación con métricas CER y WER sobre conjunto de desarrollo con preprocesado de contraste estirado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.
- Capacidades multilingües: no documentadas; el entrenamiento se limita al corpus Pinkas.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo transcribe líneas del corpus Pinkas y puede integrarse en un pipeline de preservación documental para generar transcripciones asistidas de archivos históricos.
- Investigación en HTR: sirve como checkpoint de referencia para experimentos de adaptación de dominio con pocos datos (374 líneas), útil para comparar estrategias de fine-tuning y aumentación.
- Etiquetado asistido de corpus: las predicciones del modelo pueden usarse como preanotación para revisión humana, reduciendo el coste de transcripción manual en proyectos de humanidades digitales.
- Evaluación de preprocesado de imagen: al reportar resultados con contraste estirado, el modelo permite medir el impacto de técnicas de mejora de imagen en la precisión de transcripción.
- Reproducción de experimentos: con semilla fija (44) y páginas retenidas explícitas, es adecuado para replicar resultados y validar metodologías de validación cruzada en HTR.
- Prototipado de bajo coste: con 5,3 M de parámetros, puede desplegarse en entornos con recursos limitados para pruebas de concepto de transcripción de manuscritos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1424 | Dev: 3 páginas, 108 líneas, contraste estirado, decodificación voraz |
| WER | 0,4636 | Dev: 3 páginas, 108 líneas, contraste estirado, decodificación voraz |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 5,3 M de parámetros el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer, probablemente por debajo de 1 GB en fp32.
- GPU recomendadas: cualquier GPU moderna; una RTX 3060 o superior es más que suficiente. Para lotes grandes, una RTX 4090 o A100 no aportan ventaja significativa por el tamaño del modelo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM (estimación conservadora).
- Opciones de despliegue: no documentadas en la model card; al ser safetensors y arquitectura CRNN, requeriría un runtime personalizado (PyTorch) más que vLLM o llama.cpp, que están orientados a transformers generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de HTR ni con alternativas del mismo nicho, y no se dispone de datos de benchmarks de modelos comparables en el material consultado.

## Limitaciones y advertencias

- Entrenado sobre un corpus muy específico (Pinkas, manuscrito hebreo histórico); el rendimiento fuera de ese dominio es incierto y probablemente degradado.
- El conjunto de evaluación es pequeño (108 líneas, 3 páginas), por lo que las métricas reportadas tienen alta varianza y no deben extrapolarse sin cautela.
- El WER de 0,4636 indica que casi la mitad de las palabras presentan algún error; no es adecuado para transcripción automática sin revisión humana.
- No se documentan sesgos, pero al ser un modelo de OCR sobre un corpus histórico, puede heredar sesgos de estilo caligráfico y de las páginas de entrenamiento.
- Riesgo de alucinación: en CTC la decodificación no "inventa" texto libre, pero puede producir sustituciones y omisiones sistemáticas en caracteres ambiguos.
- Licencia MIT permite uso comercial, pero el dataset Pinkas tiene licencia CC-BY-4.0, lo que puede imponer obligaciones de atribución sobre los datos de entrenamiento.
- No hay información sobre cuantizaciones, formatos de despliegue ni soporte multilingüe; la integración en producción requeriría trabajo de ingeniería adicional.
- La model card es un registro de experimento, no una ficha de producto: no hay garantías de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f1k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k
- Dataset Pinkas (Zenodo, 2019): no disponible URL directa en la información proporcionada

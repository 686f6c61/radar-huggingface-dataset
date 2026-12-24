# cyttic/exp42-crnn-p3augft-aug-k3p-seed44

## Resumen

`exp42-crnn-p3augft-aug-k3p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` dentro de su «Pinkas pilot» (experimento 42, ejecución `crnn_p3augft_aug_k3_s44`). Está especializado en la lectura de líneas de texto manuscrito del corpus Pinkas (registros manuscritos históricos en hebreo) y se ha obtenido mediante ajuste fino del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` con la semilla 44.

El modelo tiene 5.329.926 parámetros en pesos completos y se distribuye en formato `safetensors` con licencia CC BY-NC-SA 4.0. Según la model card, se entrenó con 83 líneas reales del corpus Pinkas de 3 páginas de adaptación y con aumento de datos activado, alcanzando sobre el conjunto de desarrollo (3 páginas, 108 líneas, con estirado de contraste y decodificación greedy) un CER de 0,1724 y un WER de 0,5276.

Su relevancia radica en que aborda una tarea de nicho —la transcripción automática de documentos manuscritos históricos— donde los modelos generalistas de OCR tienen un rendimiento limitado. No obstante, el rendimiento reportado es todavía experimental y el modelo no tiene descargas ni valoraciones en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no basado en atención de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el corpus de entrenamiento es manuscrito histórico en hebreo) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red convolucional recurrente (CRNN) con decodificación CTC orientada a la lectura de líneas de texto manuscrito. Combina capas convolucionales para la extracción de características visuales con una capa recurrente para modelar la secuencia y una salida CTC que permite alinear transcripción y imagen sin segmentación explícita por carácter. Cuenta con 5.329.926 parámetros en pesos completos, un tamaño coherente con un modelo de OCR entrenado desde cero o ajustado para una tarea concreta.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` y aplica ajuste fino con la semilla 44 sobre 83 líneas reales del corpus Pinkas procedentes de 3 páginas de adaptación. El aumento de datos está activado (archivo `exp42_pinkas/pinkas_augment.py`). Los datos del corpus Pinkas provienen de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, pero no se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni el uso de técnicas de RLHF o DPO (no aplicables a un modelo discriminatorio de OCR).

## Capacidades

- Reconocimiento de texto manuscrito en líneas aisladas de documentos históricos del corpus Pinkas.
- Decodificación CTC con salida de transcripción por secuencia.
- Entrenado con aumento de datos, lo que aporta robustez a variaciones de escritura y estilo.
- Ajuste fino específico sobre un subconjunto de 83 líneas reales de 3 páginas de adaptación.
- No se ha documentado soporte de tool calling, función calling, agentes, visión general ni razonamiento multi-paso.
- Capacidades multilingües no disponibles; el dominio documentado es manuscrito histórico en hebreo.

## Casos de uso

- Transcripción de registros manuscritos históricos: el modelo puede leer líneas del corpus Pinkas para digitalizar fondos documentales, aprovechando su ajuste específico sobre ese dominio.
- Procesamiento por lotes de archivos judíos históricos: dado su tamaño reducido (5,3 M de parámetros), puede ejecutarse en CPU o GPU modestas dentro de un pipeline de digitalización masiva.
- Investigación en reconocimiento de escritura manuscrita histórica: sirve como referencia o punto de partida para experimentos de OCR sobre hebreo manuscrito y para comparar arquitecturas CRNN.
- Extracción de datos para humanidades digitales: la salida por líneas permite poblar bases de datos con transcripciones parciales que luego revisa un paleógrafo.
- Prototipado de sistemas de búsqueda en archivos: combinado con un paso de corrección ortográfica, puede alimentar índices de búsqueda sobre documentos históricos.
- Validación de pipelines de aumento de datos: incluye el script de aumento y los resultados de desarrollo, útil para reproducir y evaluar experimentos de data augmentation en OCR.
- Estimación rápida de calidad en nuevas páginas: con 108 líneas de desarrollo evaluadas (CER 0,1724, WER 0,5276), permite decidir si el modelo es suficiente antes de escalar la anotación.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen del conjunto de desarrollo del propio autor (3 páginas, 108 líneas, contraste estirado, decodificación greedy). No hay comparación con otros modelos en la información proporcionada.

| Metrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0,1724 | Dev (3 páginas, 108 líneas) | Contraste estirado, greedy |
| WER | 0,5276 | Dev (3 páginas, 108 líneas) | Contraste estirado, greedy |

No se han publicado resultados de benchmarks públicos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de OCR de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja dado el tamaño de 5,3 M de parámetros; en fp32 ronda los 21 MB de pesos, por lo que cabe sobradamente en cualquier GPU comercial.
- GPU recomendadas: no requiere GPU dedicada; funciona correctamente en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090, RTX 3060 o inferiores) es más que suficiente.
- Cabe en consumer GPU y en CPU: sí, sin problemas.
- Opciones de despliegue: al tratarse de un CRNN CTC con pesos `safetensors`, la inferencia se realiza con el código propio del autor; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de arquitectura).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada (no disponibles parámetros, contexto, rendimiento ni licencia de alternativas).

| Modelo | Parametros | Contexto | Rendimiento (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-k3p-seed44 | 5.329.926 | no disponible (OCR por líneas) | 0,1724 (dev propio) | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir igual y atribución; no es apta para productos comerciales sin permiso del autor.
- Rendimiento limitado: un WER de 0,5276 y un CER de 0,1724 sobre 108 líneas de desarrollo indican que la transcripción requiere revisión humana en la mayoría de los casos.
- Evaluación muy reducida: solo 3 páginas (108 líneas) de desarrollo, por lo que las métricas tienen alta incertidumbre y no garantizan generalización a otros documentos o estilos de escritura.
- Dominio restringido: entrenado sobre el corpus Pinkas (manuscrito histórico en hebreo); el comportamiento fuera de ese dominio no está documentado.
- Posible sobreajuste al ajuste fino: con solo 83 líneas reales de adaptación, el modelo puede degradarse ante variaciones de contraste, resolución o tipografía manuscrita.
- Sin soporte multilingüe documentado ni pipeline declarado en el Hub.
- Riesgo de alucinación en el sentido de sustituciones de caracteres/palabras en la decodificación CTC; no aplica el concepto de alucinación de modelos generativos.
- Sin descargas ni valoraciones en el Hub; el mantenimiento y soporte del autor no están garantizados.
- Los datos del corpus original tienen licencia CC-BY-4.0, pero el modelo derivado se distribuye bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k3p-seed44
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Corpus Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/ (referencia citada en la model card; enlace directo no disponible)

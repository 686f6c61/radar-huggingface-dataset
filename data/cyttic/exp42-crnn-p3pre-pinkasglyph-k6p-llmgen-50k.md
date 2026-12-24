# cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR/HTR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado por el usuario `cyttic` para leer glifos del conjunto histórico Pinkas. El identificador indica que se trata de un experimento de la serie `exp42` (run `crnn_p3pre_k6`), con semilla 42, preentrenamiento desde cero sobre un conjunto sintético propio (`cyttic/heb-pinkasglyph-k6p-llmgen-50k`) de 50 000 muestras generadas.

El modelo tiene 5 329 926 parámetros y se distribuye en formato `safetensors` con licencia CC-BY-NC-SA-4.0. Su relevancia es acotada: se trata de un artefacto de investigación de un piloto de OCR sobre manuscritos históricos, con métricas de validación todavía muy altas en error (CER 0,5297 y WER 0,9981 sobre 3 páginas y 108 líneas), lo que lo sitúa en una fase temprana de desarrollo y no en un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5 329 926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por imagen/línea, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a glifos del corpus Pinkas, escritura hebrea histórica) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC orientada a lectura de líneas de texto en imagen. Según la model card, el entrenamiento parte de cero (`pretrain from scratch`) con semilla 42 y utiliza como datos el conjunto sintético `cyttic/heb-pinkasglyph-k6p-llmgen-50k`, generado con un pipeline de LLM (`llmgen`) sobre glifos del corpus Pinkas. No se detallan el número de tokens, la composición exacta del dataset, ni si hubo etapas de ajuste fino con RLHF/DPO (no aplicable en un modelo de OCR).

Los datos reales de referencia proceden del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). El repositorio incluye, además de los pesos, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita la reproducibilidad del experimento.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de glifos del corpus Pinkas (escritura hebrea histórica).
- Salida de transcripción mediante decodificación CTC greedy.
- Preprocesado de imagen con estiramiento de contraste (`contrast-stretched`) según la model card.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni modo de pensamiento.
- Capacidades multilingües: no disponibles; el entrenamiento se limita a glifos del dominio Pinkas.

## Casos de uso

- Digitalización de registros históricos Pinkas: el modelo puede procesar líneas escaneadas de libros de comunidad judía históricos y producir transcripciones preliminares que después se revisan manualmente, dado el CER actual de 0,53.
- Investigación en HTR (handwritten text recognition): sirve como línea base reproducible (semilla 42, log de entrenamiento y predicciones de validación incluidos) para comparar arquitecturas CRNN frente a modelos transformer en este dominio.
- Generación de datos sintéticos para OCR: el conjunto `heb-pinkasglyph-k6p-llmgen-50k` y el modelo asociado pueden emplearse para estudiar el impacto del preentrenamiento sintético en la lectura de glifos reales.
- Etiquetado asistido con revisión humana: en un flujo de anotación, las predicciones del modelo pueden priorizar qué líneas requieren corrección manual, reduciendo el tiempo de anotación aunque la precisión sea baja.
- Pruebas de robustez a preprocesado: el modelo permite evaluar cómo afectan variaciones de contraste y segmentación de línea en el CER, al estar entrenado sobre un pipeline sintético concreto.
- Docencia y experimentación en OCR/CTC: por su tamaño reducido (5,3 M de parámetros) y su licencia no comercial, es adecuado para prácticas académicas de entrenamiento e inferencia de CRNN con CTC.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,5297 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,9981 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño de 5,3 M de parámetros (aproximadamente 21 MB en fp32).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo CRNN/CTC); el despliegue habitual sería mediante PyTorch o ONNX con un script de inferencia propio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k | 5,3 M | no aplica (OCR) | CER 0,5297 / WER 0,9981 en dev | CC-BY-NC-SA-4.0 | Hugging Face |
| Modelos HTR tipo Kraken (línea base) | no disponible | no aplica (OCR) | no disponible | no disponible | no disponible |
| TrOCR (Microsoft) | no disponible | no aplica (OCR) | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparativa cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Rendimiento muy bajo en el conjunto de validación: CER 0,5297 y WER 0,9981 sobre solo 3 páginas (108 líneas), lo que indica que el modelo aún no produce transcripciones utilizables sin revisión humana.
- Evaluación extremadamente limitada: la validación se realizó sobre un conjunto dev mínimo, por lo que las métricas tienen alta varianza y no son representativas.
- Sesgo de dominio: entrenado exclusivamente sobre glifos sintéticos del corpus Pinkas; el rendimiento fuera de ese dominio (otros manuscritos, otras escrituras, otras resoluciones) no está caracterizado.
- Riesgo de alucinación en OCR: la decodificación CTC puede producir secuencias plausibles pero incorrectas en líneas degradadas o mal segmentadas.
- Restricción de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; no es apta para productos comerciales sin permiso del autor.
- Sin documentación de cuantización ni de formatos de despliegue estándar (GGUF, ONNX), lo que complica su integración en pipelines de producción.
- Sin información sobre idiomas soportados ni sobre el vocabulario exacto de salida.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k
- Conjunto sintético asociado: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-k6p-llmgen-50k (referenciado en la model card; no verificado)
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card, sin URL directa en la información disponible.

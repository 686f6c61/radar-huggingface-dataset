# cyttic/exp42-crnn-real-aug-fixed100-f0k3p-seed44

## Resumen
`exp42-crnn-real-aug-fixed100-f0k3p-seed44` es un modelo experimental de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con cabeza CTC, desarrollado por el usuario `cyttic` dentro del proyecto piloto "Pinkas" (experimento 42). El modelo está entrenado desde cero sobre 108 líneas de texto real extraídas de tres páginas del corpus Pinkas, un conjunto de manuscritos históricos hebreos publicados en Zenodo en 2019.

Su relevancia es acotada: se trata de un checkpoint de investigación con fines de validación de pipeline (aumento de datos, partición de páginas, semilla fija) más que de un modelo de propósito general. Con 5.329.926 parámetros y un tamaño de repositorio que ronda los 0,0 GB, su interés radica en servir como referencia reproducible para experimentos de OCR sobre manuscritos, no como base para aplicaciones de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabeza CTC para OCR |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de visión para OCR) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre líneas del corpus Pinkas, manuscritos hebreos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura CRNN: un extractor convolucional de características seguido de una capa recurrente y una cabeza CTC (Connectionist Temporal Classification) para transcripción de secuencias de longitud variable. El entrenamiento se realizó desde cero (`finetune from scratch`) con semilla 44 sobre 108 líneas reales procedentes de tres páginas del corpus Pinkas. Se activó aumento de datos en tiempo de entrenamiento (`pinkas_augment.py`), con rotación "A1 rotation fold 0".

El régimen de entrenamiento es fijo: 100 épocas sin selección de modelo basada en el conjunto de desarrollo ("the dev pages chose nothing"), lo que indica que el checkpoint final es el de la última época. Las páginas retenidas para desarrollo son `Page 127_1`, `Page 122_2`, `Page 113_2`, `Page 121_1`, `Page 114_2` y `Page 116_1` del corpus Pinkas. No se documentan datos de RLHF, DPO ni técnicas de decodificación especulativa o atención lineal.

## Capacidades
- Reconocimiento de texto manuscrito sobre líneas de imagen (OCR de línea completa).
- Transcripción con alineamiento CTC, apta para secuencias de longitud variable.
- Entrenamiento y evaluación sobre manuscritos históricos en hebreo del corpus Pinkas.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión general.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el dominio es específico del corpus Pinkas.
- Capacidad especial: aumento de datos por rotación durante el entrenamiento (no en inferencia).

## Casos de uso
- Transcripción de líneas manuscritas del corpus Pinkas: el modelo está entrenado específicamente sobre 108 líneas reales de este corpus, por lo que es adecuado como línea base para comparar variantes de aumento de datos y particiones de páginas.
- Validación de pipelines de OCR histórico: sirve para verificar que el flujo de preprocesado (estiramiento de contraste, segmentación en líneas) y la métrica (CER/WER) funcionan de extremo a extremo antes de escalar a modelos mayores.
- Reproducibilidad experimental: al fijar semilla 44, 100 épocas y páginas de desarrollo concretas, permite replicar resultados y auditar el efecto del aumento de datos.
- Investigación en reconocimiento de escritura histórica: como checkpoint de referencia para estudiar el impacto de la rotación A1 en la tasa de error de caracteres.
- Docencia y prototipado de CRNN+CTC: con 5,3 millones de parámetros es un ejemplo manejable para explicar el funcionamiento de CTC y de la decodificación greedy.
- Evaluación comparativa de conjuntos de desarrollo: las páginas retenidas permiten medir generalización a páginas no vistas dentro del mismo corpus.

## Benchmarks y rendimiento
Los únicos resultados publicados en la model card son sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0.2519 |
| WER (dev) | 0.7010 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; por el tamaño (5,3 millones de parámetros) el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB de VRAM; no se especifican modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX o incluso en CPU.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no aplican a un CRNN de OCR); el despliegue requeriría el código de inferencia del proyecto `exp42_pinkas`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (CRNN+CTC para OCR de manuscritos históricos) ni sus métricas.

## Limitaciones y advertencias
- Entrenado sobre solo 108 líneas de 3 páginas: la generalización a otras páginas o manuscritos es muy limitada.
- CER de 0.2519 y WER de 0.7010 en desarrollo indican una precisión baja para uso productivo.
- El régimen de entrenamiento es fijo a 100 épocas sin selección por desarrollo, por lo que el checkpoint no está optimizado para el mejor rendimiento en dev.
- Sesgos conocidos: no documentados; el dominio es un corpus histórico concreto (Pinkas, manuscritos hebreos).
- Riesgo de alucinación: no aplica en el sentido de generación de lenguaje, pero sí existe riesgo de transcripciones erróneas en caracteres ambiguos.
- Restricciones de licencia: MIT para el modelo; el corpus Pinkas subyacente es CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que su uso debe respetar la atribución del dataset.
- Caveat para producción: es un checkpoint experimental de investigación; no se recomienda su uso en producción sin validación adicional.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f0k3p-seed44
- Corpus Pinkas (Zenodo 2019, CC-BY-4.0): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset* (referencia citada en la model card; no se proporciona URL directa en la información disponible).
- Ficheros del repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, train log.

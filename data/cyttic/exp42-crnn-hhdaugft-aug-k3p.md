# cyttic/exp42-crnn-hhdaugft-aug-k3p

## Resumen

`exp42-crnn-hhdaugft-aug-k3p` es un modelo de reconocimiento óptico de caracteres manuscrito (OCR) basado en una arquitectura CRNN (red convolucional recurrente) con decodificación CTC, desarrollado por el usuario `cyttic` dentro de la serie de experimentos «Pinkas pilot» (exp42). Corresponde a la ejecución `crnn_k3p_hhdaugft_aug_s42` (semilla 42) y se ha obtenido mediante fine-tuning del checkpoint previo `cyttic/optionb-crnn-hhdonly-aug-s42`. Su cometido concreto es la transcripción de líneas manuscritas del corpus Pinkas, un conjunto de manuscritos históricos en hebreo.

El modelo tiene 5.329.926 parámetros de pesos almacenados y un tamaño de repositorio de 0,0 GB (pesos en formato `safetensors`). Se ha entrenado con 83 líneas reales del corpus Pinkas procedentes de 3 páginas de adaptación, aplicando aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. El autor reporta sobre el conjunto de desarrollo (3 páginas, 108 líneas, con estirado de contraste y decodificación greedy) un CER de 0,1998 y un WER de 0,5823.

Es relevante en el contexto de la investigación en OCR de manuscritos históricos en escrituras no latinas, donde los modelos de este tamaño permiten experimentar con pipelines de aumento de datos y ajuste fino sobre corpus pequeños. No obstante, su licencia `cc-by-nc-sa-4.0` restringe explícitamente el uso comercial, y el alcance del entrenamiento (83 líneas reales) limita su generalización a otras colecciones documentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no autorregresivo) |
| Tipos de cuantizacion | no disponible; pesos en `safetensors` |
| Idiomas soportados | no disponible en metadatos; datos de entrenamiento en hebreo (corpus Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

La arquitectura declarada en la model card es un «CRNN CTC reader», es decir, una red convolucional recurrente con decodificación CTC. El autor no detalla el número de capas convolucionales, el tipo de capa recurrente (LSTM, GRU u otra), las dimensión de los canales ni el vocabulario de caracteres, por lo que esos datos deben considerarse no disponibles. El modelo se inicializa desde el checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` (semilla 42) y se ajusta finamente en una tarea de lectura de líneas.

El conjunto de entrenamiento utilizado en esta ejecución consta de 83 líneas reales del corpus Pinkas, correspondientes a 3 páginas de adaptación, con aumento de datos activado durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`). El autor no especifica el número de tokens, el esquema de optimización, la tasa de aprendizaje, las épocas ni si se aplicó algún tipo de regularización. No se menciona el uso de RLHF, DPO ni técnicas de refuerzo, algo esperable en un modelo discriminativo de OCR. Tampoco se describe ninguna innovación técnica adicional más allá del pipeline de aumento de datos. El corpus Pinkas se cita como procedente de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019, con licencia CC-BY-4.0.

## Capacidades

- Reconocimiento de texto manuscrito en líneas individuales del corpus Pinkas (escritura hebrea histórica).
- Decodificación CTC con estrategia greedy, según la evaluación reportada por el autor.
- Aumento de datos aplicado durante el entrenamiento, lo que puede aportar cierta robustez ante variaciones de contraste (la evaluación se realiza con «contrast-stretched»).
- Generación de predicciones a nivel de línea, exportables a un fichero `dev_predictions.tsv` incluido en el repositorio.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes, razonamiento multietapa, visión general, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponible; no se documenta cobertura de idiomas distinta del hebreo de los datos de entrenamiento.

## Casos de uso

- Digitalización de manuscritos hebreos históricos: el modelo puede emplearse como componente de un pipeline de transcripción de líneas en colecciones similares al corpus Pinkas, siempre que las imágenes se preprocesen con estirado de contraste como en la evaluación del autor.
- Investigación en OCR de escrituras de baja densidad de datos: con solo 83 líneas reales de ajuste fino, sirve como punto de partida reproducible (semilla 42, fichero de log incluido) para estudiar el efecto del aumento de datos en CRNN.
- Prototipado de líneas base en proyectos de humanidades digitales: un CRNN de 5,3 millones de parámetros puede ejecutarse en CPU o GPU de gama baja, lo que facilita validar rápido si la transcripción automática es viable antes de invertir en modelos mayores.
- Comparación experimental de estrategias de aumento de datos: el nombre del checkpoint (`crnn-hhdaugft-aug-k3p`) indica una variante concreta del pipeline `hhd` con aumento, útil para comparar contra otros checkpoints de la serie `cyttic`.
- Extracción de predicciones para revisión humana: la salida `dev_predictions.tsv` permite ordenar la revisión de líneas por confianza y priorizar la corrección manual en proyectos de transcripción asistida.
- Evaluación metodológica de métricas CER/WER en corpus pequeños: el modelo y los resultados de desarrollo publicados (CER 0,1998, WER 0,5823) sirven como referencia para calibrar expectativas al ajustar modelos CRNN sobre corpus de pocas páginas.

## Benchmarks y rendimiento

El autor reporta métricas de desarrollo (3 páginas, 108 líneas, con estirado de contraste y decodificación greedy). Se reproducen tal cual, sin datos comparativos de otros modelos en la información disponible:

| Metrica | Valor (dev, 108 lineas, greedy) |
|---|---|
| CER | 0,1998 |
| WER | 0,5823 |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a un modelo de OCR) ni comparaciones contra otros modelos de reconocimiento en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.329.926 parámetros, los pesos en FP32 ocupan aproximadamente 21 MB; en pesos de mayor precisión o con buffers intermedios de las capas recurrentes y convolucionales, la memoria requerida sigue estando en el orden de cientos de MB, aunque el autor no publica mediciones concretas (dato no disponible).
- GPU recomendadas: no disponible. Por tamaño, el modelo es apto para cualquier GPU moderna, incluidas tarjetas de gama de entrada; el rendimiento real dependerá del framework y del número de líneas por lote, no documentados.
- Cabe en GPU de consumo: sí, por el tamaño de parámetros; no se especifica una lista concreta de tarjetas validadas (no disponible).
- Opciones de despliegue: no disponible. El repositorio solo incluye `safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (tampoco son opciones habituales para CRNN-CTC, que suelen requerir un entorno de inferencia propio).
- Latencia y throughput: no disponibles; no se ha publicado ningún dato.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada (ni métricas ni versiones alternativas de la serie `cyttic` distintas de la citada como base). Comparativa: no disponible.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeño (83 líneas reales de 3 páginas), por lo que la generalización a otras páginas, autores o estilos caligráficos no está garantizada.
- Métricas de desarrollo modestas: CER 0,1998 y WER 0,5823 implican que aproximadamente una de cada cinco abreviaturas de carácter y más de la mitad de las palabras contienen errores; no es apto para transcripción sin revisión humana.
- El WER alto (0,58) en hebreo puede deberse en parte a la propia métrica sobre escrituras sin delimitación clara de palabras; debe interpretarse con cautela.
- Riesgo de alucinación: en modelos CTC no existe generación autorregresiva, pero sí riesgo de sustituciones sistemáticas y de salida vacía o degradada ante entradas fuera de distribución (bajo contraste, ruido, otras escrituras).
- Sesgo de dominio: entrenado únicamente con el corpus Pinkas (documentos hebreos históricos, Rabaev et al., Zenodo 2019); no hay validación en manuscritos latinos, impresos ni documentos contemporáneos.
- Idiomas: los metadatos del Hub no declaran idiomas soportados; el único uso documentado es hebreo manuscrito.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial, exige atribución y obliga a compartir bajo la misma licencia las obras derivadas; además, el corpus subyacente Pinkas tiene CC-BY-4.0, cuyas condiciones deben respetarse conjuntamente.
- No hay documentación de la arquitectura interna, hiperparámetros, tiempo de entrenamiento ni entorno de inferencia, lo que dificulta la reproducibilidad fuera del entorno del autor.
- Repositorio muy reciente (creado el 2026-12-15, actualizado el 2026-12-17) con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k3p
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Corpus Pinkas (referencia citada en la model card): Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la información proporcionada.
